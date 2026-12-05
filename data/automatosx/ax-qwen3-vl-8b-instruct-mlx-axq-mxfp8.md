# AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP8

## Resumen

AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP8 es una cuantizacion mixta del modelo Qwen3-VL-8B-Instruct de Alibaba Qwen, empaquetada en formato MLX Safetensors para su ejecucion en Apple Silicon. La desarrolla AutomatosX mediante su toolkit propietario AXQuant (version 1.9.0), que aplica precision mixta sobre el modelo original en BF16: la ruta de lenguaje se cuantiza a 8 bits con metodos afines y tamano de grupo 32, mientras que la torre de vision se preserva en BF16. El checkpoint resultante ocupa 10,20 GB y presenta un BPW medido de 9,31 sobre 8,77 mil millones de parametros logicos.

El modelo base es un transformer denso multimodal de la familia Qwen3-VL, capaz de procesar entradas de imagen y texto y generar texto, con una longitud de contexto configurada de 262.144 tokens. Esta version cuantizada hereda esas capacidades pero las restringe al ecosistema MLX, es decir, a equipos Mac con chips de la serie M. No incluye pesos PyTorch ni GGUF, por lo que no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.

La relevancia de este pack es acotada y debe interpretarse con cautela: el propio autor lo etiqueta como evidencia de desarrollo, no como una release certificada de AXQuant. No publica mediciones de calidad, de rendimiento en contexto largo ni de velocidad de kernels, y anuncia una reconstruccion futura del paquete con un toolkit mejorado. Resulta util para quienes experimentan con cuantizacion MLX en Mac, pero no como base para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3VLForConditionalGeneration), ruta de texto optimizada |
| Parametros totales | 8.767.123.696 (8,77B logicos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; el limite practico depende de la memoria unificada |
| Tipos de cuantizacion | Mixta: 8 bits afines (86,32% de los pesos, 7,57B) y BF16 (13,68%, 1,20B); grupo 32; BPW medido 9,31 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| Tamano del repo | 10,2 GB (descarga completa aproximada 10,22 GB) |
| Cuantizador | AXQuant 1.9.0, clase de presupuesto MXFP8 |
| Vision | Presente, torre preservada en BF16 dentro de los shards principales |
| Audio | No presente |
| MTP | No presente |
| Runtime principal | MLX-VLM (MLX 0.32.1 registrado) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso de la familia Qwen3-VL con arquitectura Qwen3VLForConditionalGeneration, que combina una torre de vision con un decodificador de lenguaje para tareas de imagen-a-texto. Esta version no reentrena el modelo: AutomatosX parte del checkpoint BF16 oficial (revision 0c351dd01ed87e9c1b53cbc748cba10e6187ff3b) y aplica cuantizacion post-entrenamiento con AXQuant 1.9.0. La innovacion tecnica del pack es el esquema de precision mixta: el 86,32% de los pesos (7,57B parametros) se cuantiza a 8 bits con metodos afines y grupo 32, mientras que el 13,68% restante (1,20B) se mantiene en BF16, presumiblemente tensores protegidos por sensibilidad. La torre de vision queda integrada en BF16 en los shards principales, sin sidecar separado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. El autor tampoco publica detalles sobre decodificacion especulativa ni tecnicas de atencion lineal. El paquete no incluye un manifiesto nativo validado para AX Engine, por lo que la ejecucion nativa en ese motor no esta establecida; el contrato de compatibilidad descrito en axquant_runtime.json es intencional, no evidencia observada de runtime.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes junto con texto y genera descripciones, respuestas y analisis.
- Comprension de imagen-a-texto: pipeline image-text-to-text, con la torre de vision intacta en BF16 para preservar fidelidad visual.
- Conversacion multi-turno: etiquetado como conversational, admite dialogos con historial.
- Contexto largo: ventana configurada de 262.144 tokens, sujeta a la memoria unificada disponible en el Mac.
- Capacidades de codigo y matematicas: heredadas del modelo base Qwen3-VL-8B-Instruct, aunque no se documentan mediciones especificas en este pack.
- Multilingue: no se especifican los idiomas soportados en la informacion disponible.
- Tool calling y function calling: no documentado en la model card de esta cuantizacion.
- Modo thinking: no documentado en esta ficha.
- Audio: no soportado.
- MTP (multi-token prediction): no presente.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo recibe una imagen y un prompt de texto y genera una descripcion o respuesta, con la torre de vision en BF16 para evitar degradacion. Adecuado para prototipos en Mac sin conexion.
- Procesamiento de documentos escaneados: extraccion de texto y estructura a partir de capturas o digitalizaciones, aprovechando la ventana de 262.144 tokens para documentos extensos si la memoria lo permite.
- Asistentes conversacionales multimodales: dialogos multi-turno donde el usuario adjunta imagenes, con contexto largo para mantener el hilo de la conversacion.
- Automatizacion de tareas de vision por lotes en estaciones Mac: clasificacion y anotacion de imagenes en pipelines locales mediante MLX-VLM, sin depender de servicios en la nube.
- Evaluacion y experimentacion con cuantizacion: banco de pruebas para estudiar el impacto de la precision mixta 8 bits/BF16 en tareas de vision-lenguaje sobre Apple Silicon.
- Investigacion en eficiencia de inferencia: comparacion del BPW medido (9,31) frente a los hermanos de 4 y 6 bits del mismo autor para analizar el equilibrio precision-almacenamiento.
- Desarrollo de aplicaciones macOS nativas: integracion del checkpoint en herramientas que usan MLX como backend de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica mediciones de calidad, de contexto largo, de velocidad de kernels ni de velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 10,20 GB; para inferencia con contexto largo hay que sumar la cache KV, que puede crecer de forma significativa con 262.144 tokens. Se recomienda un minimo de 16 GB de memoria unificada y, para contexto extendido, 32 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (chips de la serie M). No es compatible con GPUs NVIDIA ni AMD por el formato MLX.
- Cabe en consumer GPU: no aplica; el equivalente consumer es un Mac con chip M1/M2/M3/M4 con memoria unificada suficiente. En un Mac de 16 GB cabe con contexto moderado; en 8 GB no es viable.
- Opciones de despliegue: MLX-VLM como runtime principal (MLX 0.32.1 registrado). No incluye pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente. AX Engine no esta establecido por falta de manifiesto nativo validado.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP8 | 8,77B | 262.144 | Mixta 8 bits/BF16, BPW 9,31 | Apache 2.0 | Apple Silicon (MLX) |
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-6bit (mismo autor) | 8,77B | 262.144 | Mixta con presupuesto cercano a 6 BPW | Apache 2.0 | Apple Silicon (MLX) |
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-4bit (mismo autor) | 8,77B | 262.144 | Mixta con presupuesto de 4 bits | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-VL-8B-Instruct (original) | 8,77B | 262.144 | BF16 sin cuantizar | Apache 2.0 | Multiples (PyTorch, etc.) |

Los tres hermanos AXQ comparten modelo base y licencia; la diferencia esta en el presupuesto de almacenamiento y la precision resultante. El original en BF16 ofrece la referencia sin perdida de cuantizacion pero ocupa aproximadamente el doble de espacio y no esta empaquetado para MLX. No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- Evidencia de desarrollo: el autor califica el pack como evidencia de desarrollo, no como release certificada de AXQuant; no hay mediciones de calidad ni de velocidad.
- Reconstruccion anunciada: el paquete sera reconstruido con un toolkit AXQuant mejorado y reemplazado como nueva revision; los archivos actuales quedan en el historial, por lo que conviene fijar un commit concreto.
- Plataforma restringida: solo funciona en Apple Silicon con MLX; no hay pesos PyTorch ni GGUF, lo que impide su uso en GPUs NVIDIA o servidores convencionales.
- AX Engine no establecido: no incluye model-manifest.json validado; la ejecucion nativa en AX Engine no esta demostrada.
- Contexto practico incierto: aunque se configuran 262.144 tokens, el limite real depende de la memoria unificada y no se han publicado pruebas de contexto largo.
- Idiomas no especificados: la model card no detalla los idiomas soportados.
- Tool calling y agentes no documentados: no hay evidencia en esta ficha de soporte de function calling o razonamiento multi-paso.
- Riesgo de alucinacion y sesgos: inherentes al modelo base Qwen3-VL-8B-Instruct; no se han publicado evaluaciones especificas para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar las condiciones del modelo base y citar adecuadamente.
- Sin sidecars de vision ni MTP: la torre de vision va integrada en BF16 en los shards principales; no hay archivos sidecar separados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP8
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Hermano 4 bits: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-4bit
- Hermano 6 bits: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Runtime MLX-VLM: https://github.com/Blaizzy/mlx-vlm
