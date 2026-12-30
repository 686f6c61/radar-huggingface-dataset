# Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit es una reconstrucción calibrada en 6 bits para Apple Silicon del modelo multimodal Muse-Glimmer 1.5 de 30B en su variante "uncensored", publicado por Marino4k sobre el trabajo previo de spellbreak y el modelo original de meta-models. Se distribuye en formato MLX, compatible con `mlx-vlm` y `oMLX`, y cubre la tarea image-text-to-text: acepta imagenes y texto como entrada y genera texto.

Su aportacion principal, la calibracion "Lockstep", no toca los pesos cuantizados (5 shards `.safetensors`, 24,69 GiB, cuantizacion afina de 6 bits con `group_size=64` y torre de vision en BF16) y actua sobre las plantillas de esfuerzo de razonamiento. El objetivo es doble: eliminar los bloqueos de "scratchpad" que producian salidas vacias en la version base y reducir entre un 31 % y un 35 % los tokens de pensamiento desperdiciados, manteniendo intacta la decodificacion especulativa nativa con el drafter DFlash-2.

Es relevante ahora porque demuestra que se puede estabilizar el razonamiento en modelos cuantizados para consumo local sin re-cuantizar ni degradar el conteo de palabras clave, un problema tipico cuando se aplican ajustes LoRA sobre capas de 6 bits. El resultado es un paquete listo para ejecutarse en equipos Apple Silicon con memoria unificada alta, con un perfil de fiabilidad medido frente a la version stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision en BF16; arquitectura interna detallada no disponible |
| Parametros totales | 30B segun el nombre del modelo; recuento no verificado |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina (`group_size=64`) en pesos de lenguaje; BF16 en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 24,69 GiB |

## Arquitectura y entrenamiento

El modelo es un fine-tune multimodal derivado de `meta-models/Muse-Glimmer-1.5-30B`, pasando por `spellbreak/Muse-Glimmer-1.5-30B-uncensored` y su build MLX de 6 bits. La arquitectura interna (tipo de atencion, capas, composicion del encoder de vision) no se detalla en la informacion disponible; si se explicita que los pesos de lenguaje se almacenan en cuantizacion afina de 6 bits con `group_size=64` y que la pila de vision permanece en BF16, por lo que el wrapper `mlx-vlm` puede procesar imagenes y texto conjuntamente.

El entrenamiento de la capa de calibracion se realizo por ablaciones sistematicas. Se probaron cuatro generaciones de ediciones quirurgicas con LoRA y LN-DPOP (v2.1, v3, v4 y v4.1) sobre modulos concretos (L46-L51 y L48-L51, Q8-12/Q8-8) y todas se descartaron porque re-cuantizar capas de 6 bits degradaba el conteo multi-palabra clave (caidas de 2 a 4 puntos en IFBench). La version final mantiene los pesos bit a bit sin tocar y solo ajusta los umbrales de esfuerzo de la plantilla (`8/32/256/512` en stock frente a `8/16/24/48` en Lockstep). El ajuste de inferencia se valido con decodificacion especulativa DFlash-2 de 4 bits con `draft_block_size=8`, sin datos publicados sobre composicion del dataset de preentrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento configurable mediante niveles de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`).
- Razonamiento de matematicas: la suite Hard Math de 50 problemas alcanza un 80,0 % (40/50) con `effort=medium`.
- Cumplimiento estricto de instrucciones con restricciones multiples: IFBench Strict logra 100,0 % (15/15) en la version de 15 items.
- Entrada multimodal image-text-to-text (procesamiento de imagenes y texto) mediante `mlx-vlm`.
- Decodificacion especulativa nativa con el drafter DFlash-2, que acelera la generacion y reduce el tiempo hasta el primer token.
- Estrategia de muestreo recomendada por el autor: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `seed=42`.
- Variante "uncensored" con menor rechazo sobre prompts de contenido sensible.
- Soporte de etiquetas think para el pensamiento interno, con mapas de esfuerzo: `default -> 16`, `low -> 8`, `medium -> 16`, `high -> 24`, `xhigh -> 48`, y `enable_thinking=False -> 8`.
- Soporte de tool calling y de agentes: no disponible (no se documenta en la informacion proporcionada).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el paquete esta pensado para `oMLX` y `mlx-vlm` en memoria unificada alta, con 26,41 GB residentes en prueba real y 61 tok/s en chat a `medium`, por lo que es adecuado como asistente diario sin conexion en un M5 Max de 128 GB.
- Programacion asistida en local: el smoke test de `oMLX` con DFlash-2 registro 88 tok/s en tareas de codigo (2.192 tokens, 0,40 s de TTFT) y un 71,5 % de aceptacion del drafter, lo que lo hace viable para autocompletado y generacion de codigo en flujos de desarrollo sin nube.
- Razonamiento matematico de dificultad media: con un 80,0 % en Hard Math y 53,7 tok/s de media (pico de 75,8 tok/s), sirve para resolucion de problemas paso a paso con justificacion en local, integrable en cuadernos o pipelines de analisis.
- Cumplimiento de instrucciones con muchas restricciones: IFBench Strict alcanza el 100 % en 15 items y el modelo elimina los bloqueos de salida vacia, por lo que es adecuado para generacion de textos con formatos, longitudes y listas de palabras clave obligatorias.
- Flujos de razonamiento agente y DFIR: el smoke test con `effort=max` dio 52 tok/s y 0,45 s de TTFT, lo que permite encadenar pasos con presupuestos de tokens controlados gracias a la reduccion del 27-35 % en tokens de pensamiento.
- Analisis de imagenes y documentos con texto asociado: al ser image-text-to-text, puede extraer y razonar sobre contenido visual junto a instrucciones textuales, siempre que la tarea no exija una ventana de contexto mayor de la que ofrece (dato no disponible).
- Experimentacion de investigacion sobre cuantizacion: la model card documenta comparativas de ablaciones LoRA y de perfiles de esfuerzo, lo que lo convierte en una referencia practica para estudiar el impacto de calibraciones en modelos cuantizados a 6 bits.

## Benchmarks y rendimiento

Tabla comparativa Base (`8/32/256/512`) frente a Lockstep (`8/16/24/48`), medida en Apple Silicon M5 Max de 128 GB con drafter DFlash-2 de 4 bits (`draft_block_size=8`) e idéntico muestreo:

| Suite | Base | Lockstep | Delta / notas |
|---|---|---|---|
| Daily Driver (n=10, esfuerzos mixtos) | 5/10 congelaciones en blanco, 6/10 cortes, 36,9 t/s | 0/10 congelaciones en blanco, 1/10 tope de 1.536, 36,7 t/s | Congelaciones eliminadas; 4/5 pasa estricto |
| IQ Suite (n=40, `medium`) | 100,0 % (40/40), 48,0 t/s | 100,0 % (40/40), 50,4 t/s | Paridad; -31 % de tokens de pensamiento, +2,4 t/s |
| Hard Math (n=50, `medium`) | 80,0 % (40/50), 50,1 t/s, 1 truncada | 80,0 % (40/50), 53,7 t/s, 0 truncadas | Paridad exacta; -33 % tokens de pensamiento, +3,6 t/s |
| IFBench Strict (n=15, `medium`) | 93,3 % (14/15), 41,5 t/s, 1 truncada | 100,0 % (15/15), 39,0 t/s, 0 truncadas | +6,7 puntos; -27 % tokens de pensamiento |
| IFBench Strict (n=50, `medium`) | 84,0 % (42/50), 41,2 t/s, 2 truncadas | 80,0 % (40/50), 36,9 t/s, 1 truncada | -4,0 puntos; +4/-6 cambios, -35 % tokens de pensamiento |
| Pico de RAM MLX (con DFlash-2) | 26,94 GiB | 26,94 GiB | Paridad (+0,00 GiB) |

Nota del autor: en la suite IFBench Strict de 50 items el `medium` stock usa fuerza 32 frente al 16 de Lockstep, lo que favorece a los items de conteo denso, pero provoca congelaciones en uso diario; con Lockstep los niveles `high` (24) y `xhigh` (48) completan sin bloqueos.

Validacion local declarada:

| Comprobacion | Resultado | Telemetria |
|---|---|---|
| Renderizado de plantilla y alias | 7/7 PASS | `default -> 16`, `low -> 8`, `medium -> 16`, `high -> 24`, `xhigh -> 48`, `enable_thinking=False -> 8` |
| Daily Driver (`medium`/`high`/`xhigh`) | 0/10 salidas vacias | 36,7 t/s media, 44,6 t/s en `dd_10`, 26,94 GiB de pico |
| Hard Math (n=50, `medium`) | 40/50 (80,0 %) | 53,7 t/s media, pico de 75,8 t/s, 0 truncadas, 27,12 GiB de pico |
| Smoke test `oMLX` + DFlash-2 (`medium`/`max`) | PASS, 0 congelaciones | 61 tok/s chat, 88 tok/s codigo (2.192 t, 0,40 s TTFT), 52 tok/s DFIR (0,45 s TTFT), 71,5 % de aceptacion, 26,41 GB residentes |

Ablaciones de pesos descartadas (por que se dejaron los pesos sin tocar):

| Candidato | Pesos | Daily Driver (n=10) | IFBench (n=15) | Velocidad media DD | Resultado |
|---|---|---|---|---|---|
| Stock `tplv1` (`8/32/256/512`) | 6 bits sin tocar | 5/10 vacias, 6/10 trunc, 3/6 pasan | 14/15 (93,3 %) | 36,9 t/s | Linea base con congelaciones graves |
| Cal (`8/20/28/48`) | 6 bits sin tocar | 1/10 vacia, 3/10 trunc, 4/5 pasan | no disponible | 35,5 t/s | Choca con el acantilado de congelacion en `medium=20` |
| Lockstep Cal (`8/16/24/48`) | 6 bits sin tocar | 0/10 vacias, 1/10 trunc, 4/5 pasan | 15/15 (100,0 %) | 36,7 t/s | Publicada |
| v3 ep2 * 0,75 (Q8-12, x64) | LoRA en 12 modulos L46..51 | 2/10 vacias, 4/10 trunc, 5/5 pasan | 12/15 (80,0 %) | 40,5 t/s | Rechazada (-3 fallos de conteo) |
| v4 ep2 * 1,0 (Q8-12, x48) | 12 modulos + 6 anclas IF | 0/10 vacias, 2/10 trunc, 4/5 pasan | 13/15 (86,7 %) | 36,8 t/s | Rechazada (-2 IFBench, fallo en `dd_03`) |
| v4.1 ep3 * 1,0 (Q8-8, x48) | 8 modulos L48..51 | 2/10 vacias, 5/10 trunc, 5/5 pasan | 11/15 (73,3 %) | 36,7 t/s | Rechazada (-4 IFBench y congelaciones) |

No hay datos de benchmarks estandar tipo MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 26,5 GB y 5 shards de pesos suman 24,69 GiB; el pico residente medido con DFlash-2 es de 26,94 GiB en MLX y 26,41 GB en `oMLX`, por lo que se recomienda un equipo con al menos 32 GB de memoria unificada y margen para el sistema.
- Equipo de referencia: todas las mediciones se hicieron en un Apple Silicon M5 Max con 128 GB de memoria unificada.
- GPU: este build es exclusivo para Apple Silicon mediante MLX; no esta preparado para CUDA ni para GPUs dedicadas como A100, H100 o RTX 4090. La VRAM equivalente en esas plataformas no disponible.
- Opciones de despliegue: `mlx-vlm` y `oMLX` (multimodal), con decodificacion especulativa DFlash-2 mediante `Muse-Glimmer-1.5-30B-assistant-MLX-4bit` (`draft_block_size=8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Rendimiento: 36,7 tok/s de media en Daily Driver, 53,7 tok/s en Hard Math (pico de 75,8 tok/s), 61 tok/s en chat, 88 tok/s en generacion de codigo y 52 tok/s en DFIR; TTFT de 0,40 s en codigo y 0,45 s en DFIR con drafter activo; aceptacion del drafter del 71,5 %.
- Almacenamiento: preve al menos 27 GB libres para pesos y ficheros auxiliares (15 ficheros en el repo, 5 de ellos shards de pesos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit | 30B (no verificado) | no disponible | MLX safetensors 6 bits | Apache 2.0 | Build calibrado, 0/10 congelaciones, 36,7 t/s |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B (no verificado) | no disponible | MLX safetensors 6 bits | no disponible | Version base: 5/10 congelaciones en Daily Driver, 93,3 % IFBench (n=15) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | no disponible | no disponible | no disponible | no disponible | Variante sin cuantizar de partida |
| meta-models/Muse-Glimmer-1.5-30B | 30B (segun nombre) | no disponible | no disponible | no disponible | Modelo original no afinado |

No hay datos de rendimiento publicados para los modelos intermedios que permitan comparar mas alla de las cifras de la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de una variante "uncensored" es previsible una menor tasa de rechazo ante contenido sensible, por lo que conviene añadir filtros propios en produccion.
- Riesgo de alucinacion: no se documenta tasa de alucinacion; los modos de razonamiento `medium` en la version stock provocaban congelaciones, reducidas con Lockstep.
- Trade-off medido: en IFBench Strict (n=50) Lockstep obtiene 80,0 % frente al 84,0 % de la version stock con `medium=32`, una perdida de 4 puntos atribuida a los items de conteo denso; el autor recomienda subir a `high` (24) o `xhigh` (48) para tareas con muchas restricciones.
- Conteo multi-palabra clave: las ablaciones con LoRA sobre capas de 6 bits degradaban esta capacidad, lo que indica sensibilidad del modelo a alteraciones de cuantizacion.
- Plataforma: solo MLX/Apple Silicon; no es viable en GPUs CUDA sin reconversión, y el proceso de reconversión no esta documentado.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar el rendimiento en ventanas largas o en idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones de los modelos base y de la variante "uncensored" no se detallan en la informacion disponible; conviene revisarlas antes de redistribuir.
- Recuento de parametros sin verificar y modelo publicado el 29 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- Codigos de muestreo candidatos: el autor fija `temperature=1.0`, `top_p=0.95`, `top_k=64` y `seed=42` para las metricas; variar los hiperparametros puede alterar el comportamiento de razonamiento y de conteo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit
- Modelo base directo: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Variante intermedia: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter mencionado en la validacion: `Muse-Glimmer-1.5-30B-assistant-MLX-4bit` (ID sin enlace directo en la informacion disponible)
- Papers, blogs, repos y demos: no disponibles en la informacion proporcionada (solo etiquetas `mlx` y `mlx-vlm` como referencias de libreria)
