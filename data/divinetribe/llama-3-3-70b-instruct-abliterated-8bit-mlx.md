# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits para MLX del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva del Llama-3.3-70B-Instruct de Meta. El autor de esta publicacion es el usuario divinetribe, mientras que la modificacion "abliterated" (eliminacion de la direccion de rechazo en el espacio de activaciones) proviene de huihui-ai. El objetivo es ofrecer el modelo de 70.000 millones de parametros ejecutable en Apple Silicon mediante la libreria mlx-lm, con pesos en formato safetensors de 8 bits y un tamano de repositorio de 75 GB.

El modelo conserva la arquitectura transformer densa de Llama 3.3, con 70.553.706.496 parametros totales y una ventana de contexto que no se especifica en la informacion disponible. La cuantizacion a 8 bits reduce el peso en memoria respecto a los pesos originales en bf16, lo que permite su despliegue en equipos Mac con memoria unificada de gran capacidad, aunque sigue siendo un modelo exigente.

La relevancia actual reside en dos factores: por un lado, la posibilidad de ejecutar un modelo de 70B en local sobre hardware de Apple sin GPU dedicada; por otro, la variante "abliterated", que elimina parte de los mecanismos de rechazo del modelo original, lo que cambia sustancialmente el perfil de seguridad y las consideraciones de uso en produccion. La licencia subyacente es la Llama 3.3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Llama 3.3) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.3, un transformer denso con atencion por cabezas agrupadas (GQA) y las innovaciones habituales de la familia Llama 3, si bien la informacion proporcionada no detalla la configuracion exacta de capas, cabezas ni dimension oculta. El modelo original fue entrenado por Meta con un corpus multilingue y posteriormente ajustado con instrucciones y tecnicas de alineacion (RLHF/DPO), aunque los detalles concretos de tokens de entrenamiento y composicion del dataset no estan disponibles en la informacion suministrada.

Sobre esa base, huihui-ai aplico la tecnica de "abliteration", que consiste en identificar y restar la direccion de activacion asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante ciertos contenidos. Posteriormente, divinetribe convirtio los pesos a 8 bits para MLX. No se dispone de informacion sobre el proceso exacto de cuantizacion, el algoritmo empleado ni las metricas de degradacion tras la misma.

## Capacidades

- Generacion de texto conversacional y de instrucciones en los ocho idiomas declarados (ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman).
- Razonamiento general y respuesta a preguntas, heredado del ajuste de instrucciones de Llama 3.3.
- Generacion de codigo y matematicas, capacidades propias del modelo base, aunque no se aportan benchmarks que las cuantifiquen.
- Comportamiento "uncensored": la variante abliterated reduce los rechazos ante peticiones que el modelo original declinaria.
- Ejecucion local en Apple Silicon mediante mlx-lm, con soporte para generacion en streaming y conversacion multi-turno.
- No se documenta soporte explicito de tool calling, function calling ni de modos de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Inferencia local en Mac de gama alta: el modelo puede ejecutarse con mlx-lm en equipos con memoria unificada suficiente (del orden de 80 GB o mas para los 75 GB de pesos), lo que permite disponer de un 70B sin conexion a la nube.
- Prototipado de asistentes conversacionales multilingues: al cubrir espanol, aleman, frances, italiano y portugues, sirve para probar flujos de atencion en varios idiomas europeos antes de desplegar en infraestructura dedicada.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparandolo con el Llama 3.3 Instruct original.
- Generacion de texto creativo y redaccion asistida en local, aprovechando la ventana de contexto del modelo base (no cuantificada en la informacion disponible) para documentos de cierta extension.
- Experimentacion academica con cuantizacion: permite medir la perdida de calidad de un 70B en 8 bits frente a bf16 en tareas de razonamiento y generacion de codigo.
- Desarrollo de herramientas de escritorio para macOS que integren un LLM sin depender de APIs externas, usando el ecosistema MLX y los formatos safetensors compatibles con mlx-lm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 75 GB en 8 bits, por lo que se necesita un Mac con al menos 96 GB de memoria unificada para dejar margen al contexto y a la caché KV; con 64 GB no es viable.
- GPU recomendadas: Apple Silicon de gama alta (familias M2 Ultra y M3/M4 Max o Ultra con 96 GB o mas). No es un formato pensado para GPU NVIDIA, ya que los pesos estan en MLX.
- Cabe en GPU de consumo: no en el sentido habitual; requiere equipos Apple con memoria unificada muy alta. No cabe en una RTX 4090 (24 GB) ni en una RTX 3090.
- Opciones de despliegue: mlx-lm es la via principal; para GPU no Apple habria que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no incluidas en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70,55 B | no disponible | safetensors MLX 8 bits | llama3.3 | Hugging Face, 3.684 descargas |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated (modelo base) | 70,55 B | no disponible | safetensors (bf16) | llama3.3 | Hugging Face |
| Llama-3.3-70B-Instruct (Meta) | 70,55 B | no disponible | safetensors | llama3.3 | Hugging Face, amplia adopcion |

La comparativa se limita a la familia Llama 3.3 porque la informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La variante abliterated elimina parte de los mecanismos de rechazo, por lo que puede generar contenido que el modelo original bloquearia; no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- La cuantizacion a 8 bits puede introducir degradacion en tareas sensibles, como razonamiento matematico o generacion de codigo, sin que se hayan documentado mediciones.
- La licencia Llama 3.3 Community License impone obligaciones de atribucion ("Built with Llama"), inclusion del termino "Llama" en el nombre de modelos derivados y un umbral de 700 millones de usuarios activos mensuales para solicitar licencia adicional a Meta; revisar antes de uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar su uso en tareas de contexto largo.
- No se documentan sesgos especificos de esta variante; los sesgos del modelo base no se detallan en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentacion de Llama: https://www.llama.com/docs/overview
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Descarga de Llama: https://www.llama.com/llama-downloads
