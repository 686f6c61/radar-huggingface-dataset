# btmanfo/400M_model

## Resumen

400M Chat v2 es un modelo de generacion de texto en ingles de 392 millones de parametros, entrenado desde cero por el usuario btmanfo y publicado en Hugging Face bajo el identificador `btmanfo/400M_model`. Se trata de un checkpoint de la version v2, concretamente el paso 2250, ajustado posteriormente para conversacion (chat) con una ventana de contexto de 512 tokens. El modelo esta orientado a tareas de generacion de texto y chat en ingles, con mejoras declaradas en tareas de JSON y codigo corto.

El modelo no utiliza la libreria Transformers de Hugging Face para su carga: requiere codigo PyTorch personalizado incluido en el repositorio (`chat.py`, `model.pt`, `tokenizer.json`). El repositorio ocupa 9,4 GB, un tamano desproporcionado para un modelo de 392M de parametros, lo que sugiere la inclusion de checkpoints de entrenamiento u otros artefactos auxiliares. Su relevancia es limitada: se trata de un experimento de entrenamiento desde cero de un modelo pequeno, con solo 96 descargas y 1 like, sin licencia declarada y con limitaciones reconocidas por el autor en hechos y aritmetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante; codigo PyTorch personalizado) |
| Parametros totales | 392M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | Ingles (segun model card y tag `en`) |
| Licencia | no disponible (el manifiesto de datos incluye SciQ CC-BY-NC-3.0) |
| Formato de pesos | PyTorch (`model.pt`) con tokenizador `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo de 392M de parametros entrenado desde cero y posteriormente ajustado para chat. No se detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones, atencion, etc.), por lo que esos datos no estan disponibles. El checkpoint publicado corresponde al paso 2250 de la version v2, con contexto de 512 tokens.

El autor menciona que las fuentes de entrenamiento y sus licencias estan en `training_data_manifest.json`, e incluye SciQ bajo licencia CC-BY-NC-3.0. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los detalles del checkpoint y la exportacion se registran en `training_info.json`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (con comandos `/reset` y `/quit` en el script de chat).
- Mejoras declaradas en tareas de generacion de JSON y codigo corto.
- Ajuste para chat tras el entrenamiento base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue no disponible: el modelo esta orientado a ingles.

## Casos de uso

- Prototipado de chat en ingles: el script `chat.py` permite lanzar conversaciones interactivas con temperatura configurable, util para experimentar con modelos pequenos en entornos de investigacion.
- Generacion de JSON estructurado en tareas simples: el autor reporta mejoras en tareas JSON, por lo que puede emplearse para producir respuestas con formato en prototipos de baja exigencia.
- Generacion de fragmentos de codigo corto: adecuado para autocompletado o ejemplos minimos en entornos de prueba, no para produccion.
- Experimentos academicos de entrenamiento desde cero: el repositorio incluye manifiestos de datos y metadatos de entrenamiento, util para estudiar el proceso de entrenamiento de modelos pequenos.
- Evaluacion comparativa de modelos de ~400M: sirve como linea base en benchmarks de generacion de texto en ingles.
- Despliegue en CPU para pruebas: el script admite `--device cpu`, lo que permite ejecutar el modelo sin GPU en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica cualitativamente que las tareas de JSON y codigo corto mejoraron, y que los hechos y la aritmetica siguen siendo poco fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (392M de parametros), en precision FP32 rondaria ~1,6 GB de pesos y en FP16 ~0,8 GB, mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; el script acepta `--device cuda`.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque no hay datos oficiales.
- Opciones de despliegue: solo el script PyTorch personalizado `chat.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 400M Chat v2 (btmanfo) | 392M | 512 | no disponible | Hugging Face, codigo PyTorch propio |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 | MIT | Transformers, ampliamente soportado |
| SmolLM-360M (HuggingFace) | 360M | 2048 | Apache 2.0 | Transformers, vLLM, llama.cpp |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | Transformers, amplio ecosistema |

Los modelos comparables de la misma categoria (~400M) ofrecen contextos mucho mayores, licencias claras y soporte en el ecosistema estandar de Transformers, ventajas que 400M Chat v2 no presenta segun la informacion disponible.

## Limitaciones y advertencias

- El autor reconoce que los hechos y la aritmetica son poco fiables: alto riesgo de alucinacion en preguntas factuales y calculos.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia no disponible: no se puede confirmar el uso comercial. El manifiesto de datos incluye SciQ bajo CC-BY-NC-3.0, lo que puede restringir usos comerciales.
- Requiere codigo PyTorch personalizado y no es compatible con `AutoModel` de Transformers, lo que complica su integracion en pipelines estandar.
- Repositorio de 9,4 GB para un modelo de 392M: posible inclusion de artefactos de entrenamiento no necesarios para inferencia.
- Sin benchmarks publicados ni datos de sesgos conocidos.
- Proyecto con muy baja adopcion (96 descargas, 1 like): sin mantenimiento ni soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/btmanfo/400M_model
