# jordimas/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, conocido como Mistral 5 Nano, publicado por el usuario jordimas. Se trata de una version solo de texto (sin proyector de vision) generada con llama.cpp para poder ejecutar el modelo en entornos de inferencia locales y compararlo con otros modelos en el benchmark ai-eval-catalan.

El modelo base es un modelo de arquitectura Mixture of Experts (MoE) con 98.492.739.727 parametros totales y aproximadamente 7B parametros activos por token, segun indica el sufijo A7B del nombre. El checkpoint original almacena los pesos de los expertos en MXFP4, por lo que esta cuantizacion se ha recuantizado desde MXFP4 a Q4_K en lugar de partir de una fuente de precision completa.

Es relevante porque permite ejecutar un modelo MoE de casi 100B parametros en hardware consumer mediante cuantizacion de 4 bits, manteniendo un coste de computo por token propio de un modelo de 7B activos. El modelo razona por defecto, segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el sufijo A7B del nombre |
| Parametros totales | 98.492.739.727 |
| Parametros activos | Aproximadamente 7B (indicado por el sufijo A7B; no se detalla en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible (la model card no lista idiomas; se menciona evaluacion en catalan) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un modelo Mistral 5 Nano con arquitectura Mixture of Experts de 98.492.739.727 parametros totales. El sufijo A7B indica que activa aproximadamente 7B parametros por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano total. Los pesos de los expertos se almacenan en el checkpoint original en formato MXFP4.

La cuantizacion GGUF se construyo con llama.cpp (build b13462-9f7ebbcb9) mediante `convert_hf_to_gguf.py --mistral-format --outtype auto` y posteriormente `llama-quantize --allow-requantize` a Q4_K_M. Al partir de MXFP4 y no de precision completa, el archivo resultante es ligeramente mayor que el archivo MXFP4 nativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (el repo esta etiquetado como "conversational").
- Razonamiento por defecto: la model card indica que el modelo razona por defecto, lo que implica un modo de pensamiento integrado.
- Capacidades multilingues: no disponibles en la informacion proporcionada; se menciona uso en catalan para evaluacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: no soportada en esta version (la model card indica explicitamente "text-only, no vision projector").
- Audio: no disponible.

## Casos de uso

- Evaluacion comparativa en catalan: el archivo se creo especificamente para comparar el modelo frente a otros modelos Q4_K_M en el benchmark ai-eval-catalan, por lo que su uso principal documentado es la evaluacion de calidad en catalan.
- Inferencia local en hardware consumer: al ser un GGUF Q4_K_M de un MoE con unos 7B parametros activos, puede ejecutarse con llama.cpp en equipos con GPU de gama alta consumer o incluso en CPU con suficiente RAM.
- Asistente conversacional local: el modelo esta etiquetado como conversacional y razona por defecto, lo que lo hace adecuado para chat multi-turno en entornos sin conexion.
- Prototipado de aplicaciones de razonamiento: el modo de razonamiento por defecto permite usarlo en tareas que requieren cadenas de pensamiento antes de responder.
- Despliegue con endpoints compatibles: el repo incluye la etiqueta endpoints_compatible, lo que facilita su integracion en infraestructuras de inferencia compatibles con la API de llama.cpp.
- Experimentacion con cuantizacion MoE: util para estudiar el impacto de recuantizar pesos de expertos desde MXFP4 a Q4_K en calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repo: 61.3 GB, lo que da una referencia del espacio en disco necesario para el archivo GGUF Q4_K_M.
- VRAM estimada para inferencia: no disponible de forma exacta; con un archivo de aproximadamente 61 GB, se requiere al menos esa cantidad de memoria (VRAM o RAM) para cargar los pesos completos, aunque el numero de parametros activos (unos 7B) reduce el coste computacional por token.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del archivo, no cabe en GPUs consumer de 24 GB (RTX 4090) sin offloading a RAM o sin una cuantizacion mas agresiva.
- Cabe en consumer GPU: no en su totalidad con Q4_K_M; requeriria offloading parcial o GPUs con 80 GB (A100, H100) para carga completa.
- Opciones de despliegue: llama.cpp (herramienta con la que se genero el archivo), y cualquier runtime compatible con GGUF (Ollama, entre otros). El repo esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (Q4_K_M) | 98.492.739.727 | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 98.492.739.727 | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | MXFP4 (checkpoint original) |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion se realizo desde MXFP4, no desde precision completa, por lo que puede acumular perdida adicional de calidad respecto al checkpoint original.
- El archivo es ligeramente mayor que el MXFP4 nativo, lo que implica un mayor requisito de memoria que el original.
- Solo texto: no incluye proyector de vision.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License incluye restricciones de uso como Model-as-a-Service y restricciones de ingresos; es necesario revisar LICENSE.md antes de uso comercial.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a los modelos de lenguaje.
- Idiomas soportados no documentados; el uso en catalan se menciona solo como contexto de evaluacion.
- El modelo razona por defecto, lo que puede aumentar la latencia y el consumo de tokens en respuestas.
- Repo con 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jordimas/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmark ai-eval-catalan: https://github.com/Softcatala/ai-eval-catalan
- Licencia: LICENSE.md (en el repositorio del modelo)
