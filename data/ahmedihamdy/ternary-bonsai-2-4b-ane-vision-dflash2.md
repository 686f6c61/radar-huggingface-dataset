# ahmedihamdy/Ternary-Bonsai-2-4B-ANE-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-4B-ANE-vision-DFLASH2 es una conversión a Core ML del modelo cuantizado Ternary-Bonsai-2-4B-mlx-2bit de Prism ML, derivado a su vez de Qwen3.5-4B, publicada por el usuario ahmedihamdy. El objetivo es ejecutar un modelo multimodal de 4B parámetros cuantizado en ternario (2 bits) íntegramente sobre la Apple Neural Engine (ANE) de los Mac con Apple Silicon, con 0 GB de memoria de GPU y sin operaciones ejecutadas fuera de la ANE.

La pieza diferencial es la combinación de tres técnicas en un único paquete Core ML: decodificación especulativa DFlash2 con bloque de 16 tokens, arquitectura híbrida Gated DeltaNet más atención GQA a lo largo de 32 capas, y una torre de visión de 24 bloques para entrada de imagen y texto. Todo ello empaquetado como ML Programs multifunción con estado persistente (`MLState`) y encadenamiento por `IOSurface` sin copias.

El modelo es relevante para desarrolladores que quieran inferencia local privada en macOS sin ocupar la GPU: según la model card, alcanza 34-41 tokens por segundo en chat y código con modo razonamiento activado, 607 tok/s de prefill a 5K tokens, y contexto nativo de 128K (131.072 tokens) sobre un Mac con M5 Pro y 48 GB de memoria unificada. La licencia Apache 2.0 facilita su uso comercial y su integración en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet agrupadas + 8 capas Grouped-Query Attention (32 capas en total), con torre de visión ViT de 24 bloques y drafter DFlash2 de 6 capas |
| Parametros totales | 4B (modelo base Qwen3.5-4B); vocab del cabezal multifunción: 248.320 tokens |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K (131.072 tokens), con niveles progresivos 8K, 16K, 32K, 64K y 128K; ventana deslizante de 4096 tokens en el drafter |
| Tipos de cuantizacion | Cuantización ternaria (2-bit) heredada de Ternary-Bonsai-2-4B-mlx-2bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program multifunción (`mlprogram`, `mlstate`); repo en Core ML, tamaño 10,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`, una versión cuantizada en ternario (2 bits) de Qwen/Qwen3.5-4B. Sobre esa base se ha recompilado todo el grafo a Core ML: las 32 capas del decoder (24 de Gated DeltaNet agrupadas y 8 de atención GQA), los cinco niveles de contexto (8K, 16K, 32K, 64K y 128K, incluido el `verify_16` de estado diferido), el cabezal multifunción de 248.320 tokens (`main`, `verify_16` y `draft_15`), la torre de visión de 24 bloques y el drafter especulativo DFlash2 de 6 capas (`draft_round_16` + `ingest_context_64`, con ventana deslizante de 4096 tokens). En total, 88 funciones compiladas con `MLComputePlan` que sitúa 0 operaciones fuera de la ANE.

La decodificación especulativa DFlash2 con `block_size = 16` es la innovación de rendimiento principal: como la ANE expande los pesos cuantizados a bancos FP16 que se leen desde memoria unificada (~205 GB/s), un pase de verificación paralelo de 8-16 tokens amortiza mejor los bytes leídos que una decodificación token a token. El drafter dispone de rewind exacto en conversaciones multi-turno. No se detalla en la información disponible el dataset de entrenamiento original ni si hubo RLHF, DPO u otras fases de alineamiento; esos datos pertenecen al modelo base Qwen3.5-4B y a Prism ML.

## Capacidades

- Generación de texto conversacional multi-turno con modo razonamiento activable mediante etiquetas think (el autor recomienda `T = 0.7` en los benchmarks).
- Razonamiento paso a paso y resolución de problemas con modo extendido (footnote `/no_think` para respuestas directas).
- Generación de código Python en contexto de tareas de programación reales (benchmark propio del autor con prompts de 1,3K-5K tokens).
- Capacidad multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión ViT de 24 bloques ejecutada íntegramente en la ANE.
- Ventana de contexto de hasta 128K tokens, con niveles intermedios gestionados y warmup en segundo plano del siguiente nivel.
- Decodificación especulativa con bloque de 16 tokens (DFlash2) y rewind exacto del drafter en multi-turno.
- Caché de prompts en SSD (`astro_ssd_prompt_cache`) que permite restaurar prefijos de 4K tokens sin recomputar.
- Ejecución con estado persistente (`MLState`) que mantiene el modelo residente entre turnos (1,40 s de TTFT tras pausa de inactividad).
- Soporte nativo de la Apple Neural Engine de macOS con 0 GB de memoria GPU.

## Casos de uso

- Asistente de código local en macOS: con 35-41 tok/s en tareas de programación con razonamiento activado y contexto de 128K, permite mantener conversaciones sobre repositorios medianos y autocompletar funciones Python sin salir del equipo ni enviar código a la nube.
- Estudio de IA privado para documentos extensos: el contexto de 128K y el prefill de 607 tok/s a 5K tokens permiten cargar informes, transcripciones o libros completos y mantener Q&A multi-turno con TTFT de 1,40 s tras pausa de inactividad.
- Análisis de capturas y diagramas en escritorio: la torre de visión en ANE permite extraer texto de capturas, describir gráficos o resumir slides sin cargar modelos en la GPU, dejando el 100% de la GPU libre para otras aplicaciones.
- Copiloto de escritura y edición en aplicación nativa: las tasas de 34-38 tok/s en chat creativo con etiquetas think habilitadas permiten generar resúmenes, correos y borradores con razonamiento visible en tiempo cuasi-real.
- Agente de terminal autónomo en Mac: DFlash2 con rewind exacto y caché de prompts en SSD hacen viable un bucle de agente que encadena comandos y edita ficheros manteniendo el prefijo de sistema residente, con pausas largas entre acciones.
- Servicio local con API: el autor publica documentación de API local (`local-api.html`) para exponer el modelo a otras herramientas del Mac; útil para pipelines de automatización personal que requieran privacidad total.
- Evaluación comparativa de cuantización ternaria en Apple Silicon: como artefacto reproducible con 88 funciones y 0 operaciones fuera de ANE, sirve de referencia para investigadores que midan el coste real de cuantizar en ternario frente a FP16 en hardware Apple.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple M5 Pro, 48 GB, `temperature = 0.7`, `top_p = 0.95`, `top_k = 20`, 0,00 GB de GPU):

| Carga de trabajo | Sin DFlash2 | Con DFlash2 (block 16) | Aceleración |
|---|---:|---:|---:|
| Programación Python y razonamiento (etiquetas think, 1,3K-5K prompt) | 18,5-19,3 tok/s | 36,8-40,6 tok/s | 1,9x-2,2x |
| Chat multi-turno y relato creativo | 18,5 tok/s | 34,3-38,5 tok/s | 1,85x-2,08x |
| Seguimiento de código 4K con caché SSD | 18,5 tok/s | 35,1 tok/s | 1,90x |
| Respuestas directas sin think (`/no_think`) | 18,5 tok/s | 52,0-60,4 tok/s | — |
| Turno tras pausa inactiva | — | 1,40 s TTFT (0 recompilaciones) | — |

Otros datos recogidos en la ficha:

| Métrica | Valor |
|---|---:|
| Prefill de texto a 1,5K tokens | 502-524 tok/s |
| Prefill de texto a 5K tokens | 607 tok/s |
| Paridad de logits con referencia GPU (coseno) | 0,999945 |
| Valores no finitos en la paridad | 0 |
| Operaciones fuera de ANE (MLComputePlan) | 0 |
| Funciones compiladas | 88 |
| Huella en disco del bundle residente | 5,76 GB |
| Memoria de GPU utilizada | 0,00 GB |

El autor indica además que la cuantización 2-bit en MLX sobre GPU era más rápida por paso (achable por streaming de pesos de 1 byte), pero DFlash2 compensa el coste del formato FP16 de la ANE. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con macOS y Apple Neural Engine (M-series); pruebas oficiales en Apple M5 Pro con 48 GB de memoria unificada.
- VRAM dedicada: no aplica; 0,00 GB de GPU y 0,00 GB de memoria MLX. El modelo reside en memoria unificada y el bundle en disco ocupa 5,76 GB.
- Memoria unificada recomendada: no disponible explícitamente; las pruebas son sobre una configuración de 48 GB.
- GPU dedicadas (NVIDIA/AMD): no soportadas por este paquete Core ML; esta ficha solo cubre la variante ANE.
- Opciones de despliegue: Core ML nativo, la aplicación Astronomical (macOS, código abierto) y su API local; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia de primer token (TTFT): 1,40 s tras pausa de inactividad en Astronomical con el modelo residente; sin recompilaciones.
- Throughput medido: 34-41 tok/s en uso cotidiano de chat, razonamiento y código; 52-60 tok/s en respuestas sin razonamiento; 607 tok/s de prefill a 5K.
- HW requerido por familia: el autor sitúa 2B (~43-48 tok/s), 4B (~34-41 tok/s) y 9B (~17-29 tok/s) como niveles de la misma colección.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Ternary-Bonsai-2-4B-ANE-vision-DFLASH2 | 4B (ternario, 2-bit) | 128K | 100% ANE, 0 GB GPU | Apache 2.0 | Core ML, HF |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 4B (ternario) | No disponible | MLX sobre GPU | No disponible | HF (origen de esta conversión) |
| Qwen/Qwen3.5-4B | 4B | No disponible en la información | Multi-plataforma | No disponible | HF (modelo base) |
| Familia 2B de la colección ANE | 2B (ternario) | No disponible | 100% ANE | Apache 2.0 (colección) | HF |
| Familia 9B de la colección ANE | 9B (ternario) | No disponible | 100% ANE | Apache 2.0 (colección) | HF |

Comparado con el modelo MLX del que deriva, esta variante renuncia al 2-bit nativo en GPU a cambio de liberar la GPU por completo, con un DFlash2 que devuelve tasas comparables en tok/s. Frente al Qwen3.5-4B original en FP16, gana en huella de memoria (~5,76 GB de bundle) y velocidad previsible en ANE, pero no hay cifras de calidad de razonamiento (perplejidad, benchmarks) publicadas en la información para validar la pérdida de accuracy por la cuantización ternaria.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con ANE y macOS; no es portable a GPUs NVIDIA/AMD ni a Linux, y el pipeline oficial es la aplicación Astronomical (no vLLM / llama.cpp / Ollama).
- La cuantización ternaria (2-bit) introduce pérdida de precisión frente al Qwen3.5-4B original; la ficha no publica benchmarks de calidad (MMLU, HumanEval, GSM8K) ni perplejidad, solo paridad numérica con la referencia GPU (coseno 0,999945).
- El rendimiento "18,5 tok/s sin DFlash2" es más lento que MLX 2-bit sobre GPU en Mac; el beneficio real solo aparece cuando el drafter acepta tokens, así que en tareas muy divergentes la aceleración puede caer.
- No se especifican idiomas soportados; la calidad multilingüe (castellano incluido) no está verificada, solo hereda lo que ofrezca Qwen3.5-4B sin cuantizar la capa de idioma.
- Existen intervalos de concordancia expuestos en la model card como etiquetas: no se ha validado en la información la calidad de outputs con etiquetas think desactivadas más allá de los 52-60 tok/s medidos.
- El paquete expone 88 funciones y API nativa de Core ML con estado: cualquier evolución de macOS o de la ANE puede romper la compatibilidad de las funciones compiladas.
- Repo de autor individual con 97 descargas y 0 likes en el momento de la consulta; no es un artefacto oficial de Apple ni de Qwen, por lo que conviene fijar el commit del repo antes de integrarlo en producción.
- Licencia Apache 2.0 del modelo y su base, pero el software cliente Astronomical y la cadena de build no se detallan en la información; revisar licencia de la aplicación antes de uso comercial cerrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-4B-ANE-vision-DFLASH2
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Colección ANE (2B/4B/9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Astronomical (app): https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de API local: https://getastronomical.com/local-api.html
- Comunidad Discord: https://discord.gg/E8a5qmhRhr
