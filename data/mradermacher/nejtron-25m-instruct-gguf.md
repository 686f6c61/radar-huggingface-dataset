# mradermacher/Nejtron-25M-Instruct-GGUF

## Resumen

Nejtron-25M-Instruct-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Nejtron-25M-Instruct, publicado originalmente por Jadro-ML y convertido por mradermacher. Se trata de un modelo conversacional de tamano muy reducido, con 24.648.192 parametros totales (aproximadamente 25 millones), lo que lo situa en la categoria de modelos ultraligeros pensados para entornos con recursos muy limitados.

El modelo base es un instruct ajustado para conversacion, segun indican las etiquetas del repositorio (conversational, endpoints_compatible). Al estar distribuido en GGUF, esta pensado para su uso con llama.cpp y sus derivados (Ollama, LM Studio, entre otros), lo que facilita el despliegue en CPU, dispositivos de borde y sistemas embebidos.

La relevancia de este modelo radica en su tamano: con unos 25 millones de parametros, es viable ejecutarlo en hardware de gama muy baja, incluso en microcontroladores con suficiente memoria o en moviles. Sin embargo, la informacion publica disponible es muy escasa: no se detallan arquitectura exacta, datos de entrenamiento, licencia ni idiomas soportados, lo que limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo no especificado) |
| Parametros totales | 24.648.192 (aprox. 25 M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Nejtron-25M-Instruct. Por el tamano (25 M de parametros) y su naturaleza conversacional, se trata presumiblemente de un transformer decoder-only de dimensiones muy reducidas, pero no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible proviene de los metadatos de la conversion a GGUF: se indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las cuantizaciones se generaron a partir de pesos en formato Hugging Face (safetensors) mediante el pipeline estandar de llama.cpp. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y `Instruct`, por lo que esta orientado a mantener dialogos de tipo instruct.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face / llama.cpp.
- Ejecucion en CPU y hardware de borde: al distribuirse en GGUF con cuantizaciones de 2 a 8 bits, es apto para inferencia sin GPU.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado rapido de chatbots: gracias a su tamano minimo, permite validar pipelines conversacionales completos (tokenizacion, plantillas de chat, generacion) en cuestion de segundos y sin GPU.
- Inferencia en dispositivos de borde: con cuantizaciones Q4_K_S o Q2_K, el modelo ocupa pocos megabytes y puede desplegarse en Raspberry Pi, routers o moviles para tareas de respuesta acotada.
- Filtrado y clasificacion de texto ligera: util para etiquetar o resumir entradas cortas en entornos donde no es viable invocar un modelo mayor.
- Educacion y experimentacion: sirve como modelo de juguete para ensenar conceptos de cuantizacion GGUF, plantillas de chat y despliegue con llama.cpp u Ollama.
- Pruebas de integracion de endpoints: al ser compatible con endpoints, permite validar infraestructura de serving (Ollama, llama.cpp server) antes de migrar a modelos mayores.
- Generacion de texto en entornos offline: su reducido peso facilita incluirlo en aplicaciones distribuidas sin conexion que necesiten respuestas simples y deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; en Q4_K_M el modelo ronda decenas de MB de pesos, mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; tambien funciona exclusivamente en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; tambien puede servirse via endpoints compatibles.
- Latencia y throughput: no disponibles; por el tamano, se espera latencia de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nejtron-25M-Instruct-GGUF | 24,6 M | no disponible | no disponible | GGUF |
| SmolLM-135M-Instruct | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF |

Nejtron-25M es aproximadamente cinco veces menor que SmolLM-135M, el comparable mas cercano en la categoria ultraligera. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa; los modelos alternativos citados cuentan con benchmarks publicos y licencias permisivas documentadas, a diferencia de este modelo.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura, datos de entrenamiento, idiomas ni licencia, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor original (Jadro-ML) antes de cualquier despliegue comercial.
- Riesgo elevado de alucinacion: con 25 M de parametros, la capacidad de conocimiento factual es muy limitada y las respuestas pueden ser incoherentes o inventadas.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar conversaciones multi-turno largas.
- Idiomas no confirmados: no hay garantia de soporte correcto del castellano ni de otros idiomas.
- Sin benchmarks: no existen metricas publicas que respalden su calidad frente a alternativas.
- Modelo de nicho: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
