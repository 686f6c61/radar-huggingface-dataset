# junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp es un checkpoint cuantizado en formato MLX de tipo oQh (trellis v2) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario junmo-k. Se trata de una cuantizacion de clase 2 bits construida con oMLX (`oQ2h`) que reduce el modelo original a 35,30 GB repartidos en 38 shards y 1.732 tensores, manteniendo unicamente la parte de texto (el encoder de vision no se incluye) y conservando la cabeza de borrador Lightning MTP (multi-token prediction) del modelo base.

El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos, segun la nomenclatura A7B del identificador. La relevancia de esta publicacion radica en que permite ejecutar un MoE de ese tamano en un unico Mac Studio con Apple Silicon (el autor reporta pruebas en un M5 Ultra de 256 GB) mediante cuantizacion trellis v2 en los expertos enrutados y cuantizacion afine de MLX en el resto de tensores, a costa de una penalizacion en el throughput de prefill.

La ficha se centra en el checkpoint cuantizado; los datos de entrenamiento, composicion del dataset y capacidades detalladas del modelo original no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (el modelo base es MoE; la cuantizacion conserva la estructura) |
| Parametros totales | 95B (segun el identificador del modelo base) |
| Parametros activos | 7B (segun el identificador A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis v2 (255 tensores: expertos MoE enrutados con 50x t2p5 y 6x t3; atencion, MLP denso y otros pesos proyectados con 199x t6) mas cuantizacion afine de MLX por tensor con bits y group sizes definidos en `config.json` |
| Idiomas soportados | no disponible (el autor menciona coreano en su conjunto privado de comprobacion, pero no se declara una lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors en 38 shards (35.296.652.599 bytes), libreria mlx |

## Arquitectura y entrenamiento

El checkpoint deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo Mixture-of-Experts con 95B de parametros totales y 7B activos. La cuantizacion se realizo con oMLX (`quantize_oq_streaming`, nivel 2) usando una imatrix extraida de los pesos de la release. Los expertos MoE enrutados (`switch_mlp` gate_up / down) se codificaron con trellis v2 en dos niveles de precision (50 modulos t2p5 y 6 modulos t3), mientras que los pesos de atencion, el MLP denso y el resto de proyecciones usan trellis t6 (199 modulos). El resto de tensores emplea cuantizacion afine estandar de MLX. Los expertos se codificaron con un constructor por unidad reanudable cuyo resultado se verifico bit a bit frente al escritor estandar de oMLX en 92 unidades antes de la ejecucion completa.

El checkpoint conserva la cabeza de borrador Lightning MTP del modelo base, lo que habilita decodificacion especulativa con multi-token prediction. En carga, oMLX 0.8.7 (`ac72c2f80`) registra la carga de 227 modulos trellis. El encoder de vision del modelo base se ha eliminado, por lo que el checkpoint es solo de texto. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto en modo solo texto (sin vision, al haberse excluido el encoder).
- Razonamiento y generacion de codigo, segun el conjunto privado de comprobacion del autor que incluye tareas de codigo, llamadas a herramientas, coreano y razonamiento.
- Soporte de tool calling / function calling, evidenciado por las tareas de llamadas a herramientas del conjunto de comprobacion.
- Decodificacion especulativa mediante la cabeza Lightning MTP conservada, con tasas de aceptacion del 45-59% en el harness del autor.
- Capacidad multilingue no documentada de forma explicita; el autor menciona coreano en sus pruebas privadas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de un MoE de 95B: el checkpoint ocupa 35,30 GB y esta disenado para ejecutarse en oMLX sobre un Mac Studio con memoria unificada amplia (el autor lo prueba en un M5 Ultra de 256 GB), lo que permite disponer de un modelo de gran escala sin GPU dedicada.
- Generacion de codigo asistida en local: el conjunto privado de comprobacion del autor incluye tareas de codigo y el modelo pasa 26/26 en 13 tareas, por lo que es adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Agentes con llamadas a herramientas: el soporte de tool calling y la decodificacion especulativa con MTP reducen la latencia por paso en flujos multi-paso, util para agentes que encadenan llamadas a APIs.
- Procesamiento de prompts largos en local: el autor mide prefill de 29,5k tokens a 2.719 tok/s, lo que permite resumir o analizar documentos extensos en una sola pasada, aunque con penalizacion frente a la variante afine.
- Prototipado de investigacion sobre cuantizacion trellis: el checkpoint sirve como referencia reproducible de oQh v2 con verificacion bit a bit del escritor, util para estudiar el compromiso entre precision y throughput.
- Despliegue de bajo consumo en estaciones de trabajo Mac: con decodificacion de ~144 tok/s en un solo equipo, es viable para asistentes interactivos de un usuario con un modelo de 95B, algo inalcanzable en ese hardware con pesos sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones de inferencia en un Mac Studio (M5 Ultra, 256 GB) con oMLX 0.8.7, Lightning MTP activado y una peticion a la vez:

| Metrica | oQ2h (este repo) | oQ2e-mtp, mismo harness |
|---|---:|---:|
| Decode, 512 tokens, mediana de 4 prompts | ~144 tok/s | ~167 tok/s |
| Prefill, 29,5k tokens | 2.719 tok/s | 5.280 tok/s |
| Aceptacion MTP | 45-59% | 53-73% |

El autor indica que la desquantizacion trellis v2 penaliza el throughput de prefill frente a la cuantizacion afine oQ2e. En un conjunto privado de 13 tareas (codigo, llamadas a herramientas, coreano, razonamiento; 2 ejecuciones cada una) el modelo paso 26/26 con una completacion mediana de 332 tokens; el propio autor advierte que ese conjunto es pequeno y no constituye un benchmark.

## Requisitos de hardware

- VRAM/memoria necesaria: 35,30 GB de pesos, mas overhead de runtime y cache KV; el autor lo ejecuta en un Mac Studio con 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra probado por el autor); no hay datos de rendimiento en GPU NVIDIA o AMD porque el formato es MLX.
- Cabe en GPU de consumo: no hay datos para GPU de consumo; en Apple Silicon requiere equipos con memoria unificada muy superior a los 36 GB, por lo que no cabe en configuraciones base de Mac.
- Opciones de despliegue: oMLX con soporte de oQh trellis v2 (probado en 0.8.7, commit `ac72c2f80`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX y la cuantizacion trellis.
- Latencia y throughput: ~144 tok/s en decode y 2.719 tok/s en prefill de 29,5k tokens segun las mediciones del autor en el hardware citado.
- Parametros de muestreo recomendados por el autor (heredados de la model card del modelo base): temperature 1.0, top_p 1.0, min_p 0.005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp (este) | 95B totales / 7B activos (cuantizado a 35,30 GB) | no disponible | ~144 tok/s decode, 2.719 tok/s prefill (M5 Ultra) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95B totales / 7B activos | no disponible | ~167 tok/s decode, 5.280 tok/s prefill (mismo harness) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion proporcionada; no se dispone de datos de otros modelos de la misma categoria para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo texto: el encoder de vision del modelo base no esta incluido, por lo que no puede procesar imagenes.
- Cuantizacion agresiva de clase 2 bits en los expertos enrutados: puede degradar la calidad frente al modelo base sin cuantizar; el autor solo aporta un conjunto privado de 13 tareas como comprobacion, insuficiente como evaluacion.
- Penalizacion de prefill: la desquantizacion trellis v2 reduce el throughput de prefill a aproximadamente la mitad frente a la variante afine oQ2e (2.719 frente a 5.280 tok/s en 29,5k tokens).
- Compatibilidad restringida: requiere oMLX con soporte de oQh trellis v2; no hay evidencia de funcionamiento en otros runtimes.
- Licencia: mistral-5-ecosystem-open-weight-license, con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE.md del repositorio.
- Sin datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Longitud de contexto no documentada, lo que impide planificar despliegues que dependan de ventanas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Los datos de rendimiento provienen de un unico equipo y de un unico harness, sin repeticiones independientes.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia (LICENSE.md en el repositorio del checkpoint): https://huggingface.co/junmo-k/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp/blob/main/LICENSE.md
