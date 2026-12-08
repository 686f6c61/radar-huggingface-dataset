# bascilly-pebble/Pebble-50M-Chat-beta

## Resumen

Pebble-50M-Chat-beta es un modelo de generacion de texto de pequeno tamano (49.334.448 parametros) desarrollado por bascilly AI y distribuido a traves de la organizacion espejo bascilly-pebble en Hugging Face. Se trata de un modelo conversacional en ingles construido sobre una arquitectura hibrida que combina capas Mamba2 con capas de atencion en una proporcion 3:1, lo que lo situa en la familia de modelos de espacio de estados (SSM) hibridos, una alternativa a los transformers puros que busca reducir el coste computacional en contextos largos.

El modelo deriva de la version original publicada por bascilly-experimental y este repositorio constituye unicamente un espejo oficial bajo la suborganizacion bascilly-pebble. Su interes practico radica en ser un modelo extremadamente ligero (el repositorio ocupa 0,1 GB) que puede ejecutarse en hardware muy modesto, incluso en CPU o GPUs de gama baja, lo que lo hace util para experimentacion, prototipado rapido y despliegues con restricciones severas de recursos.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los resultados de evaluacion. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que facilita su integracion en productos derivados siempre que se respeten las condiciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + Attention (proporcion 3:1) |
| Parametros totales | 49.334.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y combina bloques Mamba2 con bloques de atencion en una proporcion de 3:1, segun indica la model card. Mamba2 es un modelo de espacio de estados selectivo que procesa secuencias con coste lineal respecto a la longitud de contexto, frente al coste cuadratico de la atencion tradicional. La mezcla 3:1 implica que por cada capa de atencion hay tres capas Mamba2, un diseno que busca conservar la capacidad de recuperacion exacta de informacion de la atencion mientras se reduce el coste global del modelo.

El modelo requiere `custom_code` para cargarse, lo que indica que la implementacion de la arquitectura no esta integrada de forma nativa en la libreria `transformers` y depende de codigo personalizado del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni innovaciones adicionales como decodificacion especulativa. El sufijo "Chat" y "beta" sugiere un ajuste conversacional en fase temprana.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico de corto alcance, limitado por el tamano reducido del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Prototipado de pipelines de generacion de texto: por su tamano minimo (49M de parametros) permite iterar rapidamente sobre la logica de aplicacion antes de migrar a un modelo mayor.
- Experimentacion educativa con arquitecturas hibridas SSM: util para estudiar el comportamiento de una mezcla 3:1 Mamba2/Atencion en entornos con recursos limitados.
- Despliegue en dispositivos edge o CPU: el repositorio de 0,1 GB y el bajo numero de parametros permiten ejecucion en hardware sin GPU dedicada.
- Generacion de respuestas cortas en ingles para asistentes simples o chatbots de dominio acotado donde la latencia y el coste sean criticos.
- Pruebas de integracion en pipelines de CI/CD: sirve como modelo de sustitucion (mock) barato para validar infraestructura de inferencia sin consumir GPUs caras.
- Filtrado o clasificacion de texto auxiliar: puede emplearse como componente ligero en tareas de preprocesado o generacion de etiquetas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP16 (49M de parametros ocupan aproximadamente 100 MB en pesos); en cuantizacion a 8 bits o 4 bits el consumo es aun menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; incluso una GTX 1650 o una iGPU puede ejecutar el modelo.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: al requerir `custom_code`, la carga via `transformers` con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura hibrida Mamba2 puede no estar soportada en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-50M-Chat-beta | 49,3M | no disponible | Hibrida Mamba2/Atencion 3:1 | Apache 2.0 | Hugging Face |
| Modelos de ~50M tipo GPT-2 small | ~124M | 1024 tokens | Transformer | MIT / Apache 2.0 | Hugging Face |
| Modelos Mamba2 pequenos de referencia | variable | variable | Mamba2 puro | variable | Hugging Face / repos academicos |

La comparativa es orientativa: no se dispone de datos de rendimiento de Pebble-50M-Chat-beta que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo en fase beta: la model card no garantiza estabilidad ni calidad conversacional.
- Riesgo elevado de alucinacion y respuestas incoherentes por el tamano reducido (49M de parametros).
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con contexto largo.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento (no documentada).
- Sin informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-50M-Chat-beta
- Repositorio original: https://huggingface.co/bascilly-experimental/Pebble-50M-Chat-beta
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
