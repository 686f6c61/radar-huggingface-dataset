# alphaedge-ai/gemma-3-270m-it-tur-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-tur-32768` es una version podada (trimmed) del modelo `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai` y optimizada para turco mediante reduccion del vocabulario del tokenizador. El proceso reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que elimina el 87,50% de las entradas y reduce el numero total de parametros de 268.098.176 a 121.297.536, un 54,76% menos. El resultado es un modelo de generacion de texto conversacional de tamano muy reducido (repo de 0,2 GB) pensado para despliegue con poca memoria.

La tecnica de trimming, documentada en el blog de Hugging Face, consiste en identificar los tokens mas frecuentes en un corpus del idioma objetivo y reconstruir el modelo conservando unicamente esos tokens y las filas y columnas correspondientes de las matrices de embeddings y de la capa de salida. Para la seleccion se emplearon 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo hereda la arquitectura transformer del Gemma 3 270M original y mantiene la licencia Gemma.

Su relevancia practica es acotada pero clara: sirve como ejemplo reproducible de como adaptar un modelo pequeno a un idioma concreto reduciendo el coste de memoria, y como modelo de juguete o de pruebas para pipelines en turco. No es un modelo de proposito general ni compite en calidad con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, variante de texto `gemma3_text`) |
| Parametros totales | 121.297.536 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el modelo se distribuye en safetensors y admite carga con `torch_dtype="auto"` |
| Idiomas soportados | turco (`tr`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 262.144) |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |
| Modelo base | `google/gemma-3-270m-it` (relacion: quantized) |
| Dataset de minado | `lbourdois/fineweb-2-trimming` (200.000 textos) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Gemma 3 270M instruct original: un transformer de texto (`gemma3_text`) con el mismo numero de capas y dimensiones ocultas, pero con las matrices de embedding y de proyeccion de salida recortadas a 32.768 filas. La reduccion se aplica tras seleccionar los tokens mas frecuentes en turco a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se eliminan del tokenizador y de los pesos todas las entradas no seleccionadas. No se ha realizado un reentrenamiento completo posterior al recorte; el autor indica que el modelo deberia comportarse de forma similar al original dentro del vocabulario conservado.

No hay informacion en la model card sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni sobre si hubo RLHF o DPO en el Gemma 3 270M-it. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio procedimiento de trimming. El modelo base se cita mediante el informe tecnico de Gemma 3 (arXiv:2503.19786).

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instruct original, limitadas por el tamano de 121 millones de parametros.
- Generacion de codigo y matematicas: no documentado de forma especifica para esta variante; las capacidades del modelo base de 270M son muy limitadas en estas tareas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al turco; el propio autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; la variante es exclusivamente de texto.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en turco: el modelo cabe en menos de 1 GB en precision completa y permite iterar sobre prompts y plantillas de chat en una GPU de consumo o incluso en CPU, con `transformers` y `device_map="auto"`.
- Pruebas de pipelines de generacion de texto en turco: util como modelo de sustitucion en tests de integracion de servidores compatibles con text-generation-inference o endpoints, ya que el repo esta marcado como `endpoints_compatible`.
- Experimentos academicos sobre poda de vocabulario: sirve como referencia reproducible para comparar el efecto del trimming en calidad frente al Gemma 3 270M-it original, usando el mismo dataset de minado.
- Generacion de texto en entornos con memoria muy limitada: con 121 millones de parametros y un repo de 0,2 GB, es adecuado para demos en portatiles, contenedores pequenos o dispositivos edge donde no cabe un modelo de miles de millones de parametros.
- Clasificacion y etiquetado ligero de texto turco mediante prompts: se puede usar para tareas de extraccion o categorizacion simple en lotes, siempre que la precision requerida sea baja.
- Educacion y formacion: ejemplo practico para explicar tokenizacion, vocabularios y tecnicas de compresion de modelos en cursos de NLP, con codigo de carga y generacion incluido en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de calidad como MMLU, HumanEval o GSM8K, ni comparaciones numericas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en fp16 para los 121,3 millones de parametros, mas el overhead de activaciones y del tokenizador; en la practica, menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, T4, L4 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), text-generation-inference (el repo esta marcado como `endpoints_compatible`) y, en principio, cualquier runtime que cargue safetensors; no se documenta soporte especifico de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-tur-32768` | 121,3 M | 32.768 | no disponible | turco | Gemma |
| `google/gemma-3-270m-it` | 268,1 M | 262.144 | no disponible | multilingue | Gemma |
| Otros modelos podados por trimming | no disponible | no disponible | no disponible | segun variante | segun modelo base |

La comparativa natural es con el modelo base: esta variante reduce parametros un 54,76% y vocabulario un 87,50% a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar calidad con el original ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para turco; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas al haberse eliminado tokens poco frecuentes en el idioma seleccionado.
- Con 121 millones de parametros, la capacidad de razonamiento, codigo y matematicas es muy limitada; es probable que falle en tareas complejas.
- Riesgo de alucinacion alto en tareas abiertas, como corresponde a un modelo de este tamano.
- No se han publicado benchmarks que validen la calidad tras el trimming; el rendimiento real frente al original es desconocido.
- La licencia Gemma Terms of Use impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar el modelo en produccion; el modelo no esta afiliado ni respaldado por Google.
- El modelo se publica bajo el usuario `alphaedge-ai`, no bajo Google; conviene verificar la integridad de los pesos antes de usarlo en entornos sensibles.
- No hay informacion sobre sesgos especificos, longitud de contexto efectiva ni soporte de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tur-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
