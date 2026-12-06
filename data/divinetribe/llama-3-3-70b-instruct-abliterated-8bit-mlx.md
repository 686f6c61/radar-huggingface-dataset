# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits para MLX del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva del Llama-3.3-70B-Instruct de Meta. Lo publica el usuario divinetribe en Hugging Face con el objetivo de ejecutar un modelo de 70.000 millones de parametros en hardware Apple Silicon (MacBook con chip M-series) mediante la libreria mlx-lm. El prefijo "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, lo que elimina total o parcialmente el comportamiento de negativa del modelo ante peticiones que el modelo original rechazaria. El resultado es un modelo "uncensored" orientado a generacion de texto y conversacion sin las restricciones de alineamiento del modelo base.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es viable ejecutar un modelo denso de 70B en formato 8-bit sobre un unico equipo consumer de gama alta con memoria unificada suficiente (el repositorio pesa 75 GB, por lo que requiere al menos 96 GB de RAM unificada). Por otro, ejemplifica la cadena de derivaciones que caracteriza al ecosistema open source: modelo base de Meta, version abliterated de huihui-ai y cuantizacion MLX de un tercero. La licencia sigue siendo la Llama 3.3 Community License, con las obligaciones de atribucion y la restriccion de los 700 millones de usuarios mensuales activos que impone Meta.

El modelo conserva la arquitectura transformer densa de Llama 3.3, con 70.553.706.496 parametros totales confirmados en los safetensors del repositorio. No es un modelo MoE: todos los parametros se activan en cada token. La ventana de contexto, los idiomas declarados (ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman) y el resto de capacidades heredan las del modelo base, aunque la model card del repositorio no detalla especificaciones adicionales mas alla de los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.3) |
| Tipos de cuantizacion | 8 bits (MLX); el repositorio no documenta otras variantes |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3-70B-Instruct de Meta: un transformer denso decoder-only con atencion por grupos (GQA) y las innovaciones habituales de la familia Llama 3. Sobre esa base, huihui-ai aplico una ablacion de la direccion de rechazo (abliteration), una tecnica que identifica la direccion en el espacio de activaciones asociada a la negativa del modelo y la proyecta fuera de los pesos, reduciendo la tendencia a rechazar peticiones. Esta intervencion no requiere reentrenamiento completo y se aplica sobre los pesos del modelo ya alineado. Posteriormente, divinetribe cuantizo el resultado a 8 bits en formato MLX para su ejecucion en Apple Silicon.

La model card del repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los procesos de RLHF o DPO aplicados en el modelo original. Tampoco detalla el metodo exacto de abliteration empleado ni el proceso de cuantizacion (calibracion, granularidad de grupos, etc.). Todo ello debe consultarse en las model cards de los modelos base encadenados. La innovacion tecnica destacable de esta publicacion concreta es la propia cuantizacion MLX en 8 bits, que permite cargar un modelo de 75 GB en memoria unificada de Apple Silicon manteniendo una fidelidad numerica alta respecto al modelo en bfloat16.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Llama 3.3-70B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media-alta, con el rendimiento propio de un modelo denso de 70B.
- Generacion de codigo y matematicas, aunque sin datos de benchmarks publicados en esta ficha.
- Capacidades multilingues limitadas a los ocho idiomas declarados: ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman.
- Comportamiento "uncensored": la abliteracion reduce las negativas ante peticiones que el modelo original rechazaria, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y function calling: no documentado en la model card de este repositorio; debe verificarse en la del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Modo thinking explicito: no documentado; la model card no menciona etiquetas think.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Inferencia local en MacBook con Apple Silicon: el formato MLX 8-bit permite cargar el modelo en equipos con al menos 96 GB de memoria unificada, habilitando un asistente de 70B sin conexion a la nube y con los datos permaneciendo en el dispositivo.
- Investigacion sobre alineamiento y seguridad: la version abliterated sirve para estudiar como la ablacion de la direccion de rechazo afecta a la distribucion de respuestas, comparando el comportamiento con el modelo original en tareas de evaluacion de seguridad.
- Generacion de contenido creativo sin restricciones de rechazo: guiones, narrativa o dialogos donde el modelo original tiende a negarse, aprovechando la ventana de contexto heredada de Llama 3.3.
- Prototipado de asistentes conversacionales en local: desarrollo y pruebas de chatbots multi-turno en un portatil, sin costes de API y con control total sobre el modelo.
- Procesamiento de documentos multilingues en ocho idiomas: resumen, extraccion y reescritura de textos en ingles, espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir la perdida de calidad de una cuantizacion 8-bit MLX frente al modelo en bfloat16 en tareas de generacion y razonamiento.
- Educacion e investigacion academica: ejecucion de un modelo de 70B en hardware de escritorio para experimentos docentes o de laboratorio sin acceso a clusters de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio pesa 75 GB, por lo que se recomienda un minimo de 96 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime.
- Hardware objetivo: Apple Silicon con memoria unificada de 96 GB o superior (por ejemplo, MacBook Pro o Mac Studio con chip M3/M4 Max o Ultra). No es ejecutable en GPUs consumer convencionales de 24 GB o 48 GB en este formato.
- GPUs NVIDIA: este repositorio concreto no es compatible con CUDA; para GPU NVIDIA habria que usar otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base.
- Opciones de despliegue: mlx-lm (libreria nativa del repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del chip Apple Silicon concreto, del ancho de banda de memoria y de la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70,55B | no disponible | MLX 8-bit | Llama 3.3 Community | Hugging Face |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70,55B | no disponible | safetensors (bfloat16) | Llama 3.3 Community | Hugging Face |
| Llama-3.3-70B-Instruct (Meta) | 70,55B | no disponible | safetensors | Llama 3.3 Community | Hugging Face, llama.com |
| Cuantizaciones GGUF del mismo modelo | 70,55B | no disponible | GGUF (4-8 bits) | Llama 3.3 Community | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes. La diferencia principal entre las filas es el formato y el nivel de cuantizacion, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- La abliteration elimina o reduce el comportamiento de rechazo del modelo, lo que puede producir contenido ofensivo, ilegal o danino sin filtros. No es apta para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 70B, no mitigado por la cuantizacion ni por la ablacion.
- La cuantizacion a 8 bits puede introducir una degradacion leve de calidad respecto al modelo en bfloat16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Licencia Llama 3.3 Community: obliga a incluir el aviso "Built with Llama", a mantener la atribucion y a solicitar licencia a Meta si el producto supera los 700 millones de usuarios mensuales activos. El uso comercial esta permitido con esas condiciones.
- El modelo solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a otros runtimes sin reconvertir los pesos.
- Idiomas limitados a los ocho declarados; el rendimiento en espanol puede ser inferior al del ingles, como es habitual en la familia Llama.
- La model card no documenta el proceso de cuantizacion ni el de abliteration, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- El repositorio tiene pocas descargas y likes (3.785 descargas, 5 likes en el momento de la consulta), lo que reduce la validacion comunitaria frente a alternativas mas establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Documentacion de Llama: https://www.llama.com/docs/overview
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Descarga de Llama: https://www.llama.com/llama-downloads
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
