# devenahmad/listingpass-qwen3-1.7b-gpsr

## Resumen

ListingPass es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario devenahmad. Su proposito es leer listados de productos en ingles y extraer de forma estructurada la informacion que el Articulo 19 del Reglamento General de Seguridad de Productos (GPSR) de la Union Europea exige que aparezca en una oferta en linea. Los campos ausentes se devuelven como `null`, lo que permite usar el modelo como herramienta de pre-verificacion de cumplimiento normativo.

El modelo es relevante en el contexto de la entrada en vigor del GPSR para vendedores y marketplaces que operan en la UE: automatiza una comprobacion repetitiva sobre catalogos grandes sin necesidad de infraestructura costosa, ya que sus 1.700 millones de parametros caben en una GPU de consumo. Se distribuye tanto el adaptador LoRA como una version fusionada cuantizada en Q4_K_M para Ollama y llama.cpp, con licencia Apache 2.0.

La model card es explicita: se trata de una herramienta de pre-chequeo y no de asesoramiento legal, y no puede verificar imagenes de producto. Los conjuntos de evaluacion son sinteticos o creados para el proyecto, no listados reales de marketplaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en safetensors; fp16 en evaluacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador y modelo fusionado), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, sobre el que se aplica un ajuste fino con LoRA de rango 16. El entrenamiento uso 1.600 ejemplos sinteticos durante 2 epocas, con batch de 8 y tasa de aprendizaje 0,0002, completandose en 1.276 segundos sobre una Tesla T4 con un pico de memoria GPU de 11,27 GB. La revision del modelo base empleada fue `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.

La tarea se formula como extraccion de informacion con salida JSON: el modelo cita los campos exigidos por el Articulo 19 del GPSR y devuelve `null` cuando el dato no aparece en el listado. No se documentan fases de RLHF o DPO, ni innovaciones de decodificacion; la contribucion principal es el dataset de instrucciones especifico del dominio y el adaptador resultante.

## Capacidades

- Extraccion de informacion estructurada en JSON a partir de texto de listados de productos en ingles.
- Identificacion de campos obligatorios del Articulo 19 del GPSR y marcado de ausencias con `null`.
- Salida JSON valida en el 100% de los casos medidos, tanto en el conjunto de test como en el de desafio.
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no documentado; el ajuste esta orientado a una tarea unica de extraccion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio.

## Casos de uso

- Pre-verificacion de catalogos en marketplaces: procesar en lote los listados de producto y detectar que ofertas carecen de los campos exigidos por el GPSR antes de su publicacion, usando la salida JSON para generar informes de cumplimiento.
- Validacion en el momento de crear un listado: integrar el modelo en el formulario de alta de producto para avisar al vendedor de campos ausentes (fabricante, direccion de contacto, identificadores, etc.) antes de guardar.
- Auditoria de catalogos heredados: ejecutar el modelo sobre listados ya publicados para priorizar cuales requieren revision manual, dado su bajo coste de inferencia con 1.700 millones de parametros.
- Enriquecimiento de datos de producto: extraer de forma estructurada informacion ya presente en descripciones no estructuradas para poblar bases de datos internas de cumplimiento.
- Filtrado previo en pipelines de moderacion: usar la salida del modelo como primera etapa que descarta listados claramente completos y deriva el resto a revision humana o a un modelo mayor.
- Despliegue en local o en el borde: al distribuirse en GGUF Q4_K_M, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU dedicada para herramientas internas de compliance.
- Prototipado de flujos de extraccion especificos de dominio: servir de base para adaptar el enfoque LoRA a otras normativas o idiomas partiendo del mismo esqueleto de entrenamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor con Transformers en fp16, antes de la cuantizacion:

| Split | Sistema | Precision por campo | Listado completo correcto | F1 de informacion ausente | JSON valido |
|---|---|---:|---:|---:|---:|
| test (200) | reglas | 73,9% | 28,0% | 68,2% | 100,0% |
| test (200) | base | 80,6% | 40,5% | 71,6% | 100,0% |
| test (200) | ajustado | 99,2% | 97,0% | 99,0% | 100,0% |
| challenge (12) | reglas | 72,9% | 33,3% | 77,6% | 100,0% |
| challenge (12) | base | 76,0% | 25,0% | 70,1% | 100,0% |
| challenge (12) | ajustado | 99,0% | 91,7% | 98,9% | 100,0% |

Ambos conjuntos son sinteticos o creados para el proyecto; no son listados reales de marketplaces. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos, mas memoria de activaciones y contexto; el entrenamiento requirio 11,27 GB de pico en una Tesla T4.
- VRAM estimada con la cuantizacion Q4_K_M incluida: en torno a 1,2 GB para pesos, apta para GPUs de consumo con 4-6 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) para la version GGUF; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, tanto en fp16 como en Q4_K_M.
- Opciones de despliegue: Ollama y llama.cpp mediante el GGUF Q4_K_M; Transformers con el adaptador LoRA o el modelo fusionado; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ListingPass (este modelo) | 1.720.574.976 | no disponible | LoRA especializado en pre-chequeo GPSR | Apache 2.0 | Hugging Face, GGUF incluido |
| Qwen/Qwen3-1.7B (base) | 1.700 millones aprox. | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Reglas heuristicas (linea base del autor) | no aplica | no aplica | Extraccion por patrones | no aplica | no aplica |

La comparativa con otros ajustes especializados en cumplimiento normativo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: la model card lo define como herramienta de pre-chequeo y no sustituye la revision de un experto en cumplimiento.
- No puede verificar imagenes de producto, solo texto de listados.
- Solo soporta ingles; listados en otros idiomas de la UE quedan fuera de su alcance declarado.
- Los conjuntos de evaluacion son sinteticos o creados para el proyecto, por lo que el rendimiento en listados reales de marketplaces puede diferir de las cifras reportadas.
- Riesgo de alucinacion: aunque el diseno devuelve `null` para informacion ausente, no se documenta una evaluacion especifica de falsos positivos en campos inventados sobre datos reales.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-1.7B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad legal del resultado.
- Para produccion se recomienda validar la salida JSON contra un esquema y mantener un paso de revision humana en listados marcados como incompletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devenahmad/listingpass-qwen3-1.7b-gpsr
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
