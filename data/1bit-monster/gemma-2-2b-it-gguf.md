# 1bit-MONSTER/gemma-2-2b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-2b-it-GGUF` es un rehost de la cuantizacion Q4_K_M de Gemma 2 2B Instruct, originalmente generada por bartowski a partir del modelo oficial de Google `google/gemma-2-2b-it`. El autor, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: publica los mismos bytes en la revision `855f67caed130e1befc571b52bd181be2e858883` de bartowski, anadiendo mediciones de rendimiento para su propio motor de inferencia (1bit engine) sobre hardware AMD Strix Halo.

El modelo base es un transformer decoder-only de 2.614.341.888 parametros de Google, afinado para instrucciones y conversacion. La relevancia de esta ficha concreta es doble: por un lado, ofrece un GGUF de 1,7 GB que cabe en memoria unificada y GPUs de consumo, y por otro documenta una evaluacion de calidad que situa a esta cuantizacion por debajo del umbral del propio autor (92,6 % de coincidencia top-1 y KL-divergence media de 0,0207 frente al BF16).

La publicacion incluye rendimiento medido en un Ryzen AI Max+ 395 (Radeon 8060S): 1.235 +/- 14 tok/s en prefill (pp512) y 30 +/- 2,7 tok/s en generacion (tg128), datos utiles para dimensionar despliegues locales en equipos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-2-2b-it`; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (un unico archivo `gemma-2-2b-it-Q4_K_M.gguf`; metadato `imatrix`) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,7 GB |
| Modelo base | `google/gemma-2-2b-it` |
| Origen de los pesos | Rehost sin modificaciones de `bartowski/gemma-2-2b-it-GGUF` (revision `855f67caed130e1befc571b52bd181be2e858883`) |
| Etiquetas del Hub | gguf, base_model, quantized, license:gemma, endpoints_compatible, region:us, imatrix, conversational |
| Descargas | 555 |
| Likes | 0 |
| Fecha de creacion | 2026-09-26 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-2-2b-it`, un transformer decoder-only de 2,61 mil millones de parametros entrenado y afinado por Google para uso conversacional. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos se consideran no disponibles.

La contribucion tecnica de esta ficha reside en la cuantizacion y en la medicion. La cuantizacion Q4_K_M fue producida por bartowski con metadatos `imatrix` (matriz de importancia), un metodo que pondera los errores de cuantizacion segun la activacion de cada peso para reducir la perdida de calidad en 4 bits. El autor del rehost ejecuto una comparativa contra el BF16 de `google/gemma-2-2b-it` sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (2026-11-29), obteniendo un 92,6 % de coincidencia en top-1 y una KL-divergence media de 0,0207. El propio autor fija su umbral de aceptacion para una cuantizacion anunciada en el 95 %, de modo que clasifica explicitamente este archivo como por debajo de su calidad minima y recomienda Q8_0 o superior para usos donde la fidelidad importe.

## Capacidades

- Generacion de texto y conversacion multi-turno, al tratarse de una variante `-it` (instruction-tuned) del modelo base.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 2,6 B de parametros.
- Generacion de codigo y matematicas elementales; no hay benchmarks publicados en la informacion disponible que cuantifiquen esta capacidad.
- Capacidades multilingues: no se indican idiomas soportados en la informacion proporcionada.
- Integracion con el ecosistema GGUF: ejecutable con llama.cpp y motores compatibles, incluido el 1bit engine con backend `hrx` / HRX GPU.
- Compatibilidad con endpoints del Hub segun la etiqueta `endpoints_compatible`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: un GGUF de 1,7 GB se carga en un portatil con 8 GB de RAM y permite iterar sobre prompts y plantillas sin depender de la nube, gracias a que el modelo base es instruction-tuned.
- Evaluacion de motores de inferencia GGUF: el repositorio incluye cifras reproducibles (`llama-bench -p 512 -n 128 -r 3`) utiles para validar el rendimiento de una build de llama.cpp o de un backend nuevo frente a una linea base publicada.
- Despliegue en equipos con memoria unificada AMD Strix Halo: el autor publica resultados especificos sobre Ryzen AI Max+ 395 (Radeon 8060S) con `--device HRX0 -ngl 99`, lo que permite dimensionar un asistente local embebido en una workstation sin GPU discreta.
- Clasificacion y resumen de textos cortos en pipelines offline: con 2,6 B de parametros el modelo es viable para tareas acotadas de etiquetado o extraccion ejecutadas en lote sobre CPU o GPU de gama media, donde el coste por token pesa mas que la calidad maxima.
- Generacion asistida en entornos con restricciones de conectividad: al ser un archivo unico autocontenido con licencia Gemma, puede distribuirse en imagenes de contenedor o entornos air-gapped sujetos a los terminos de uso de Google.
- Banco de pruebas para estudiar el efecto de la cuantizacion: las metricas de coincidencia top-1 y KL-divergence frente a BF16 publicadas en la model card sirven como caso de estudio de degradacion en Q4_K_M con `imatrix`.
- Uso docente o de investigacion sobre ajuste fino ligero y cuantizacion, aprovechando que los pesos provienen sin cambios de una cuantizacion ampliamente referenciada (bartowski) y trazable a una revision concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas proporcionadas son de fidelidad de cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Contexto de la medicion |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 92,6 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KL-divergence media frente a BF16 | 0,0207 | Mismo experimento; el umbral propio del autor para publicar es 95 % de coincidencia |
| Prefill, pp512 | 1.235 +/- 14 tok/s | Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, 2026-11-27 |
| Generacion, tg128 | 30 +/- 2,7 tok/s | Misma ejecucion, `llama-bench -p 512 -n 128 -r 3`, una ventana en maquina compartida |
| Prefill historico (backend Vulkan, retirado) | 2.429 tok/s | 2026-09 |
| Generacion historica (backend Vulkan, retirado) | 39,4 tok/s | 2026-09 |

## Requisitos de hardware

- VRAM o memoria necesaria para inferencia: 1,7 GB para el archivo Q4_K_M, mas la cache KV y el margen del runtime; con 4 GB de memoria disponible el modelo se carga con holgura.
- GPUs recomendadas: no hay recomendaciones detalladas para GPUs de servidor en la informacion disponible. El autor valida el archivo en AMD Ryzen AI Max+ 395 (Radeon 8060S, memoria unificada) con el 1bit engine y backend HRX.
- GPU de consumo: un archivo de 1,7 GB cabe sin problema en cualquier GPU de consumo con 4 GB o mas de VRAM (por ejemplo, gamas RTX xx60 en adelante) mediante llama.cpp con offload de capas; no se documentan mediciones especificas en esas tarjetas.
- Opciones de despliegue: llama.cpp (build `5776842df` probada por el autor) y el 1bit engine (`1bit serve -m gemma-2-2b-it-Q4_K_M.gguf --device hrx`). Por el formato GGUF, es compatible con Ollama y con el servidor de llama.cpp. No se referencia vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: 1.235 tok/s de prefill y 30 tok/s de generacion en Strix Halo con el backend HRX; 2.429 y 39,4 tok/s respectivamente con el antiguo backend Vulkan.
- Nota de despliegue: las mediciones se tomaron en una maquina compartida con una unica ventana activa, por lo que las cifras reales en produccion pueden variar.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Calidad medida frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/gemma-2-2b-it-GGUF` (esta ficha) | 2,61 B | GGUF Q4_K_M (rehost de bartowski) | 92,6 % top-1, KLD 0,0207 | Gemma Terms of Use | Hub; rendimiento medido solo en Strix Halo |
| `bartowski/gemma-2-2b-it-GGUF` | 2,61 B | GGUF, catalogo amplio de cuantizaciones | No disponible en la informacion proporcionada | Gemma Terms of Use | Hub, origen de los pesos de esta ficha |
| `google/gemma-2-2b-it` (BF16) | 2,61 B | safetensors BF16 | Linea base | Gemma Terms of Use | Hub oficial; requiere transformers o un runtime que soporte BF16 |
| `google/gemma-2-2b-it` en Q8_0 u otra cuantizacion mayor | 2,61 B | GGUF | No disponible en la informacion proporcionada; el autor lo recomienda para calidad | Gemma Terms of Use | No referenciado en la informacion disponible |

Comparativa ampliada con familias distintas de modelos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 92,6 % de coincidencia top-1 frente al 95 % exigido; para tareas sensibles a fidelidad recomienda Q8_0 o superior.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo de 2,6 B de Google, hereda las limitaciones y sesgos del modelo base.
- Riesgo de alucinacion: inherente a un modelo de este tamano, sin cuantificacion publicada en la informacion disponible.
- Cobertura de idiomas no documentada: se recomienda verificar la model card official de `google/gemma-2-2b-it` antes de desplegar en produccion en idiomas no confirmados.
- Contexto: la longitud de contexto no figura en la informacion proporcionada; no debe asumirse un valor concreto sin consultar el modelo base.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; el repositorio incluye `LICENSE` y `NOTICE` con el texto de Google sin modificar. Cualquier redistribucion debe respetar esas condiciones.
- Trazabilidad: los pesos son un rehost literal de bartowski; el autor declara no haber cuantizado, convertido ni reescrito la model card original.
- Validacion limitada: el rendimiento se ha medido en un unico equipo (Strix Halo) y en maquina compartida, con un solo backend principal (HRX) mas un dato historico con Vulkan ya retirado.
- Soporte de features conversacionales: no se documenta tool calling, function calling ni modo de razonamiento en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-2b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cuantizacion original: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF (revision `855f67caed130e1befc571b52bd181be2e858883`)
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos por 1bit-MONSTER: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales y resultados en CSV: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
