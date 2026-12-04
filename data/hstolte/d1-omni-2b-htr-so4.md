# hstolte/d1-Omni-2B-HTR-SO4

## Resumen

d1-Omni-2B-HTR-SO4 es una cuantizacion derivada del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario hstolte bajo el formato propietario HTR-XDNA-SO4 de 3,000 bits por peso (BPW). El checkpoint empaqueta el backbone del modelo cuantizado para ejecucion en las NPU AMD XDNA2 de la plataforma Strix Halo, junto con las torres de vision y audio extraidas por separado en safetensors, un fichero de calibracion y los modulos Python del pipeline de decision.

El modelo no esta pensado para generacion de texto libre, sino para una API de decisiones (Jev Decisions API, endpoint `/api/v1/decide`) en la que el modelo recibe un estado y un conjunto de preguntas tipadas (`choice`, `score`, `noul`, `text`/`number`, `multiple`, `estimate`, vision `box`, audio) y devuelve respuestas estructuradas sin emitir tokens de salida (`output_tokens = 0`). Sobre el modelo base de 2B parametros, esta variante reduce el peso total del checkpoint a aproximadamente 1,72 GB.

La relevancia de esta publicacion es su enfoque de despliegue: inferencia completamente en CPU+NPU sin GPU, con metricas medidas en hardware Strix Halo (prefill de 7.062 tok/s con M=1024, decodificacion de 72,2 tok/s con M=1 y una latencia de 36,2 ms por decision). Es un artefacto muy especializado, con 2 descargas y sin likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/d1-Omni-2B (modelo multimodal audio-texto con torres de vision y audio); backbone cuantizado en formato HTR-XDNA-SO4 (L=11, LUT `vldb.4x32` de 16 KiB) |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-XDNA-SO4 a 3,000 bits por peso (BPW); KV cache en int8 segun el comando de arranque del servidor |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (identificador `lfm1.0`, `license: other`) |
| Formato de pesos | `weights_so4.bin` (backbone cuantizado) + `omni_mm.safetensors` (torres de vision y audio) + `calibration.json` + modulos Python `d1` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo LiquidAI/d1-Omni-2B, no un modelo entrenado desde cero. El autor no documenta en la model card el proceso de calibracion mas alla de la existencia de `calibration.json`, ni el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica central es el codec HTR-XDNA-SO4, un esquema de cuantizacion a 3,000 BPW con una tabla de busqueda (LUT) `vldb.4x32` de 16 KiB y un slab unificado de decodificacion y prefill, disenado para ejecutarse en las NPU AMD XDNA2. Las torres no-LLM de vision y audio se extraen en safetensors para conservar la atencion bidireccional completa (`"set"`) en la NPU, lo que segun el autor sostiene el grounding visual con IoU 0,87.

El runtime asociado es `HawgAuto/htr-xdna-server`, que expone un servidor compatible con OpenAI y el endpoint `/api/v1/decide`. Segun la model card, el servidor permite el intercambio en caliente (hot-swap) automatico entre este checkpoint y los hermanos `LFM3-Omni-2B` y `LFM3-1.7B` cuando los tres estan presentes en el directorio `models/`.

## Capacidades

- Decisiones tipadas sin generacion de tokens: `choice`, `score`, `noul` (si/no), `text`/`number` con extraccion por JSON pointer, `multiple` y `estimate`.
- Grounding visual: deteccion de cajas (`box`) sobre assets, con IoU 0,87 y confianza 0,937 medidas en el autor.
- Entrada de audio nativa (`media`) a traves de la torre de audio incluida en `omni_mm.safetensors`.
- Procesamiento multimodal combinado de texto, vision y audio en una sola llamada a la API de decisiones.
- Ejecucion en NPU AMD XDNA2 (Strix Halo) sin GPU, con KV cache int8.
- No se documentan capacidades de generacion de texto libre, tool calling generico, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Triaje de tickets de soporte: el ejemplo de la model card envia un texto de ticket como `state` y pregunta por `department` (tipo `choice`) e `is_urgent` (tipo `noul`), devolviendo etiquetas estructuradas en una sola pasada sin generar texto, lo que encaja en un pipeline de enrutamiento de bajo coste.
- Clasificacion de documentos con extraccion de campos: el tipo `text`/`number` con JSON pointer permite extraer importes, fechas o identificadores de un estado textual sin post-procesado de lenguaje natural.
- Inspeccion visual en linea de produccion: el grounding `box` con IoU 0,87 sirve para localizar regiones en imagenes (defectos, elementos de interfaz) en un flujo de control de calidad sobre hardware de borde sin GPU.
- Enrutamiento de audio: la entrada `media` nativa permite clasificar o puntuar fragmentos de audio (por ejemplo, llamadas o notas de voz) dentro de la misma API de decisiones.
- Despliegue en equipos de escritorio o mini-PC con Strix Halo: al no requerir GPU y ocupar unos 1,72 GB, el checkpoint cabe en un equipo personal para inferencia local de decisiones a 36,2 ms por llamada.
- Encuestas y formularios automatizados: los tipos `multiple` y `estimate` permiten responder preguntas de opcion multiple o estimaciones numericas sobre un estado dado, util para anotacion asistida o validacion de datos.
- Evaluacion comparativa de cuantizaciones: el hot-swap con los checkpoints hermanos LFM3 permite alternar modelos en el mismo servidor para medir latencia y fidelidad por caso de uso.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento del autor en AMD Strix Halo con modo de energia `Default` y sin GPU. No se aportan resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Formato | HTR-XDNA-SO4-3.00 (L=11, LUT `vldb.4x32` de 16 KiB, 3,000 BPW) |
| Tamano total del checkpoint | ~1,72 GB (1,13 GB backbone SO4 + ~609 MB `omni_mm.safetensors` + calibracion y modulos) |
| Prefill (M=1024) | 7.062 tok/s |
| Decodificacion (M=1) | 72,2 tok/s |
| Latencia de la API de decisiones | 36,2 ms por decision (108,6 ms para 3 preguntas en paralelo, `output_tokens = 0`) |
| Grounding visual `box` | IoU 0,87, confianza 0,937 |

## Requisitos de hardware

- Inferencia sobre NPU AMD XDNA2 (plataforma Strix Halo); no se documenta soporte para GPU NVIDIA ni para CPU pura.
- Espacio en disco: aproximadamente 1,72 GB para el checkpoint completo.
- VRAM: no aplica en el escenario documentado (ejecucion sin GPU); no disponible para despliegues alternativos.
- GPU recomendadas: no disponible; el autor no documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo tipo Strix Halo (APU con NPU XDNA2); no hay datos de otros equipos de consumo.
- Despliegue: `htr-xdna-server` (servidor compatible con OpenAI y endpoint `/api/v1/decide`), previa compilacion de `libxdna_hal.so`; requiere descarga del checkpoint con `hf download`.
- Latencia y throughput medidos: 36,2 ms por decision, prefill de 7.062 tok/s y decodificacion de 72,2 tok/s en Strix Halo con modo de energia por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-Omni-2B-HTR-SO4 (este) | 2B | no disponible | HTR-XDNA-SO4 (3,000 BPW) | LFM v1.0 | Orientado a NPU XDNA2 y API de decisiones |
| LiquidAI/d1-Omni-2B (base) | 2B | no disponible | safetensors originales | LFM v1.0 | Modelo fuente multimodal audio-texto |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B | no disponible | HTR-XDNA-SO4 | LFM v1.0 | Checkpoint hermano; hot-swap con este modelo |
| hstolte/LFM3-1.7B-HTR-SO4 | 1,7B | no disponible | HTR-XDNA-SO4 | LFM v1.0 | Checkpoint hermano de menor tamano |

Los datos de rendimiento comparativo entre estos modelos no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un generador de texto general y su uso esta ligado al endpoint `/api/v1/decide` y al runtime `htr-xdna-server`.
- Dependencia de hardware concreta: requiere NPU AMD XDNA2 (Strix Halo); no hay evidencia de funcionamiento en GPU o CPU convencionales.
- Formato de pesos propietario HTR-XDNA-SO4, no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al derivar del modelo base, hereda los sesgos de este, que no se detallan.
- Idiomas soportados no declarados; no se garantiza un comportamiento correcto en castellano.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del fichero `LICENSE` antes de un uso comercial, ya que la model card solo remite a dicho fichero.
- Artefacto con muy poca traccion (2 descargas, 0 likes) y sin validacion independiente de las metricas declaradas por el autor.
- Las cifras de rendimiento (latencia, IoU, throughput) son mediciones del autor en un unico entorno y no han sido replicadas publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Runtime y servidor de decisiones: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Especificacion XDNA SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-Omni-2B-HTR-SO4: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano LFM3-1.7B-HTR-SO4: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
