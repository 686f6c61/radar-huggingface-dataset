# JayKayDude/Notesmith-Lite-1.7B-GGUF

## Resumen

Notesmith-Lite-1.7B es un modelo de generacion de texto afinado para convertir transcripciones de reuniones, llamadas, notas de voz y clases en notas estructuradas: un resumen breve, secciones tematicas, decisiones y elementos de accion en el formato `Owner: task (deadline)`. Lo desarrolla JayKayDude como hermano pequeno de Notesmith-4B, entrenado con los mismos datos y receta sobre el modelo base LiquidAI/LFM3-1.7B (1.728.801.600 parametros), pensado para despliegue local con poca memoria y alta velocidad de generacion.

Esta publicacion concreta es la version cuantizada en GGUF Q4_K_M (1,1 GB), que permite ejecutarlo en portatiles y equipos de consumo con llama.cpp. El modelo prioriza velocidad y baja huella de memoria frente a cobertura de hechos: en evaluacion ciega con juez LLM sobre 60 grabaciones, obtiene 79,7 % de cobertura de hechos clave y 5,42 errores por nota, frente al 4B sin afinar con 90,0 % y 4,20 errores, aunque genera menos afirmaciones inventadas (28 frente a 84 en 60 notas).

Es relevante ahora porque consolida el patron de modelos pequenos hyper-especializados para tareas de toma de notas en local, con soporte de contexto largo (entrenado con ejemplos de hasta 32K tokens) y un formato de salida controlable mediante prompts de sistema, donde los modelos generalistas de bolsillo siguen cometiendo errores de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 hibrida: 24 capas (13 de convolucion, 6 de atencion completa y 5 de atencion con ventana deslizante de 256) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado con ejemplos de hasta 32K tokens; la arquitectura acepta hasta 262K |
| Tipos de cuantizacion | GGUF Q4_K_M (esta publicacion); bf16 safetensors y MLX 4-bit DWQ en los repos hermanos |
| Idiomas soportados | Ingles; espanol entrenado ligeramente |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en el Hub, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (Q4_K_M, 1,1 GB); bf16 safetensors (3,5 GB) en el repo de precision completa |

Otros metadatos del Hub: pipeline `text-generation`, tags `gguf`, `notes`, `summarization`, `meeting-notes`, `transcripts`, `on-device`, `lfm3`, `q4_k_m`, `endpoints_compatible`, `conversational`; descargas acumuladas 258; creado el 2026-12-22 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de LiquidAI, una arquitectura hibrida con 24 capas que combina 13 capas de convolucion, 6 de atencion completa y 5 de atencion con ventana deslizante de 256 tokens. Esta mezcla reduce el coste de atencion cuadratica y permite una ventana teorica de 262K tokens, aunque el afinado se ha realizado con ejemplos de hasta 32K tokens.

El entrenamiento de Notesmith se divide en dos etapas: SFT sobre datos de notas estructuradas y posterior ajuste por preferencias. Segun la model card, en un panel anterior la fase de SFT igualaba la cobertura del LFM3-1.7B sin afinar (75,4 % frente a 75,0 %) mientras reducia a la mitad las afirmaciones inventadas; el ajuste por preferencias aporto el resto de las mejoras relatadas (79,7 % de cobertura). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el algoritmo de preferencias empleado (RLHF, DPO u otro). El modelo usa siempre modo "thinking off" (en las plantillas de chat con etiquetas think de LFM3, se desactiva con `enable_thinking=False`) en todas las tareas. Los prompts de sistema e input siguen el formato de Notesmith-4B: un prompt de sistema por tipo de nota y la transcripcion como mensaje de usuario, un turno de hablante por linea (`Speaker 1: ...`); los documentos adjuntos van tras una linea `---` con cabecera `Document "name" contents:`.

## Capacidades

- Generacion de notas estructuradas a partir de transcripciones: resumen breve, secciones por tema, decisiones y tareas accionables en formato `Owner: task (deadline)`.
- Resumen y extraccion de hechos en notas de voz, reuniones cortas, llamadas y clases.
- Generacion de texto conversacional en ingles y espanol (espanol con entrenamiento ligero).
- Procesamiento de entradas largas: transcripciones de hasta 32K tokens en la practica de entrenamiento y soporte de documentos adjuntos con la linea `---`.
- Mode "thinking off" obligatorio; no se recomienda activar el razonamiento explicito de LFM3.
- No dispone (segun la informacion disponible) de vision, audio nativo, soporte de tool calling/function calling, agentes ni multi-step reasoning.
- Control de salida por parametros de muestreo sugeridos: temperatura 0.1, top-k 50, repetition penalty 1.1, hasta 4096 tokens nuevos.

## Casos de uso

- Notas de voz rapidas: transcribir un memo y pasar el texto como mensaje de usuario para obtener una nota limpia con resumen y acciones; el 1.7B es casi tan completo como el 4B en memos (96,6 % de hechos clave frente a 97,3 % del 4B sin afinar), por lo que es adecuado cuando la latencia importa.
- Reuniones y llamadas cortas: generar decisiones y elementos de accion con responsables y plazos usando el prompt de sistema por tipo de nota y lineas `Speaker 1: ...` por turno.
- Despliegue on-device en portatiles modestos: el GGUF Q4_K_M de 1,1 GB cabe en equipos de consumo y se sirve con `llama-server -c 32768`, util para tomar notas sin enviar datos a la nube.
- Procesamiento por lotes de grabaciones de alta demanda: la model card indica aproximadamente el doble de velocidad que el 4B, adecuado para lotes grandes donde el 4B resultaria demasiado lento o grande.
- Integracion con documentos adjuntos: una linea `---` seguida de cabeceras `Document "name" contents:` permite resumir una transcripcion junto a un documento de referencia (acta previa, agenda) para el mismo tipo de nota.
- Aplicaciones en Apple Silicon via MLX: el repo hermano MLX-DWQ-4bit (1,0 GB) permite integrar el modelo en apps macOS/iOS con mlx-lm (soporte LFM3 desde el GitHub main del 16 de diciembre de 2026) o mlx-swift-lm 3.33.0+.
- Filtro previo antes de pasar a un modelo mayor: se puede usar el 1.7B para notas rapidas y remitir grabaciones largas, conversaciones y clases al 4B cuando se necesite mayor fidelidad.

## Benchmarks y rendimiento

Evaluacion ciega con juez LLM sobre 60 grabaciones reservadas de siete tipos de nota, comparando contra el propio modelo tras SFT y un 4B sin afinar (NeoHorse-1-4B):

| Metrica | Notesmith-Lite-1.7B | Solo SFT | 4B sin afinar (NeoHorse-1-4B) |
|---|---|---|---|
| Cobertura de hechos clave | 79,7 % | 75,3 % | 90,0 % |
| Errores por nota | 5,42 | 7,02 | 4,20 |
| Errores mayores por nota | 1,72 | 2,20 | 0,88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1-5) | 3,40 | 3,08 | 4,15 |
| Posicion media (de 3 modelos) | 2,05 | 2,48 | 1,37 |

- Las cifras proceden del GGUF Q4_K_M.
- La version MLX DWQ 4-bit mantiene divergencia KL de 0,53 frente a bf16 (frente a 0,70 del 4-bit plano) y concordancia top-1 del 70 % (frente al 66 %).
- Se menciona una comparacion adicional contra el modelo on-device de Apple Foundation Models (Core Advanced, Mac M5) sobre las mismas grabaciones, sin resultados numericos completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en GGUF Q4_K_M, mas el contexto KV (se sugiere configurar `-c 32768`); 3,5 GB en bf16 safetensors; alrededor de 1,0 GB en MLX DWQ 4-bit.
- GPU recomendadas: no se listan en la informacion disponible; el formato GGUF permite ejecutar en CPU y GPU domesticas, y MLX en Apple Silicon (probado en un Mac M5 en la comparativa citada).
- Cabe en GPU de consumo: si, por el tamano del GGUF Q4_K_M (1,1 GB); no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp/llama-server (build con soporte LFM3 de finales de octubre de 2026 o posterior), MLX con mlx-lm (GitHub main desde el 16 de diciembre de 2026) y mlx-swift-lm 3.33.0+, y Transformers con `trust_remote_code=True` para precision completa.
- Configuracion recomendada de generacion: temperatura 0.1, top-k 50, repetition penalty 1.1, max 4096 tokens nuevos, `enable_thinking=False`.
- Latencia y throughput: no se publican numeros concretos; la model card afirma aproximadamente el doble de velocidad que el 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion Notesmith) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B (GGUF Q4_K_M) | 1,73B | 32K entrenado / 262K arquitectura | Cobertura 79,7 %; 5,42 errores/nota; utilidad 3,40 | LFM Open License v1.0 | GGUF, bf16, MLX 4-bit en el Hub |
| Notesmith-4B | 4B | No disponible en la informacion | Referencia de la familia; cobertura superior en grabaciones largas | No disponible | Repos en el Hub |
| NeoHorse-1-4B (sin afinar) | 4B | No disponible en la informacion | Cobertura 90,0 %; 4,20 errores/nota; utilidad 4,15 | No disponible | Usado como comparador |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262K arquitectura | Cobertura 75,0 % (panel anterior) | LFM Open License v1.0 | Hub de LiquidAI |
| Modelo on-device de Apple Foundation Models (Core Advanced) | No disponible | Ventana de 8K | Comparado en panel ciego, resultados numericos no disponibles | Propietaria | Integrado en el framework de Apple |

Notesmith-Lite-1.7B pierde en cobertura y utilidad frente al 4B sin afinar, pero gana en afirmaciones inventadas (28 frente a 84) y en velocidad (aproximadamente el doble segun el autor), lo que define su nicho: notas rapidas en hardware pequeno.

## Limitaciones y advertencias

- En grabaciones largas, conversaciones y clases captura notablemente menos hechos que el 4B; el autor recomienda usar el 4B en esos casos.
- Fidelidad limitada: 5,42 errores por nota y 1,72 errores mayores por nota en el panel de evaluacion, con 28 afirmaciones inventadas en 60 notas; riesgo de alucinacion en tareas fuera del dominio de notas.
- Soporte de espanol solo ligeramente entrenado; el rendimiento en castellano no esta evaluado en la informacion disponible.
- No se debe activar el razonamiento de LFM3: `enable_thinking=False` es obligatorio en todas las tareas.
- Requiere prompts de sistema especificos por tipo de nota y transcripciones con formato de hablante por linea; fuera de ese formato la calidad no esta garantizada.
- Licencia LFM Open License v1.0: revisar las condiciones y restricciones del texto de licencia antes de uso comercial; el Hub la etiqueta como `other`.
- Las herramientas de inferencia deben tener soporte LFM3 (llama.cpp desde finales de octubre de 2026, mlx-lm desde el 16 de diciembre de 2026, mlx-swift-lm 3.33.0+); versiones anteriores pueden fallar.
- El repo de precision completa requiere `trust_remote_code=True` porque incluye el codigo del modelo LFM3.
- Pocas senales de adopcion hasta la fecha: 258 descargas y 0 likes.

## Enlaces

- [JayKayDude/Notesmith-Lite-1.7B-GGUF en Hugging Face](https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF)
- [Notesmith-Lite-1.7B (precision completa)](https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B)
- [Notesmith-Lite-1.7B-MLX-DWQ-4bit](https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit)
- [Notesmith-4B](https://huggingface.co/JayKayDude/Notesmith-4B)
- [Modelo base LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
