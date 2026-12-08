# darkmaniac7/Qwen3.5-27B-MNN

## Resumen

Qwen3.5-27B-MNN es la conversión al formato MNN (Mobile Neural Network) del modelo Qwen3.5-27B de Alibaba, empaquetada en cuantización de 4 bits para inferencia en dispositivo (on-device) sobre teléfonos Android de alta gama. El paquete lo publica TokForge (usuario darkmaniac7) a partir de la conversión original del equipo taobao-mnn, y añade una cabeza de predicción multi-token (MTP) opcional para acelerar la decodificación en la ruta de CPU de MNN.

El modelo subyacente es un transformer denso de 27.000 millones de parámetros con arquitectura híbrida: 64 capas, de las cuales 48 son Gated DeltaNet (atención lineal) y 16 son atención completa, más un codificador visual que lo convierte en un modelo image-text-to-text. El contexto original del modelo base alcanza los 262.144 tokens y el vocabulario es de 248.320 tokens.

Su relevancia radica en que demuestra que un modelo multimodal de 27B puede ejecutarse íntegramente en un teléfono con 22 GB de RAM o más, sin conexión tras la descarga, gracias a los 16 GB de pesos cuantizados a 4 bits con HQQ (block size 64) y embeddings en bf16. Es una pieza orientada a desarrolladores de aplicaciones móviles que quieran integrar chat con texto e imágenes local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida: 64 capas (48 Gated DeltaNet + 16 full attention) con codificador visual |
| Parámetros totales | 27B (modelo denso, no MoE) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo original |
| Tipos de cuantización | 4 bits, block size 64, HQQ; embeddings en bf16 |
| Idiomas soportados | multilingüe (201 idiomas y dialectos según el modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | MNN bundle (`llm.mnn.weight`, `embeddings_bf16.bin`, `visual.mnn.weight`, `mtp-v32k.mnn.weight`) |
| Vocabulario | 248.320 tokens |
| Tamaño del repo | 19,2 GB (13 archivos) |
| Librería de inferencia | MNN |
| Plataforma objetivo | Android (CPU) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-27B combina capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción 48:16 sobre 64 capas totales, lo que reduce el coste computacional y de memoria del contexto largo frente a un transformer de atención completa puro. Incorpora además un codificador visual para entrada de imágenes. El modelo base piensa antes de responder por defecto (modo de razonamiento con etiquetas think).

Los datos concretos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Lo que sí se documenta es el proceso de conversión: la cuantización se realizó con los ajustes de exportación de taobao-mnn (`--quant_bit 4 --quant_block 64`, HQQ), y la cabeza MTP se exportó desde el checkpoint `Qwen/Qwen3.5-27B` en el commit `fc05daec18b0a78c049392ed2e771dde82bdf654` mediante un fork de MNN de TokForge, con vocabulario de borrador de 32k tokens en int32.

La innovación destacable es la cabeza MTP opcional (`mtp-v32k.*`): redacta el siguiente token y el tronco verifica cada token redactado, de modo que la cabeza nunca añade un token que el tronco no haya elegido. TokForge la descarga junto con el modelo, verifica tamaño y sha256 de cada archivo y decide por teléfono si usarla. Los archivos del tronco son copia byte a byte de taobao-mnn/Qwen3.5-27B-MNN (mismos sha256).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento previo por defecto (etiquetas think).
- Comprensión de imágenes junto con texto (pipeline image-text-to-text) mediante codificador visual.
- Capacidades multilingües amplias: el modelo base cubre 201 idiomas y dialectos.
- Razonamiento multi-paso y matemáticas (heredadas del modelo base Qwen3.5).
- Generación de código (capacidad del modelo base; no se detalla en la model card).
- Decodificación especulativa mediante cabeza MTP opcional que acelera la generación en CPU.
- Ejecución totalmente local y offline tras la descarga.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Chat multimodal local en móvil: el modelo procesa texto e imágenes en el propio teléfono, sin enviar datos a servidores, lo que resulta adecuado para aplicaciones de privacidad estricta en dispositivos con 22 GB de RAM o más.
- Asistente personal offline: una vez descargado el bundle de 19,2 GB, el usuario puede mantener conversaciones multi-turno sin conexión, útil en entornos sin red o con conectividad intermitente.
- Descripción y análisis de imágenes en campo: técnicos que fotografían equipos o documentos y necesitan una explicación en el dispositivo, sin subir imágenes a la nube.
- Accesibilidad: lectura de imágenes y documentos para usuarios con discapacidad visual, con respuestas generadas localmente y latencia controlada por la CPU del teléfono.
- Traducción y asistencia multilingüe: aprovechando la cobertura de 201 idiomas del modelo base para traducción y reescritura en conversaciones, sin depender de servicios externos.
- Prototipado de aplicaciones on-device: desarrolladores que integran el bundle MNN en TokForge o en su propio runtime MNN para validar experiencias de IA local antes de escalar a otros modelos.
- Evaluación de decodificación especulativa en móvil: usar la cabeza MTP para medir la ganancia de throughput en CPU y decidir si activarla por modelo de teléfono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM: 22 GB o más en teléfonos Android según el catálogo de TokForge; el bundle completo ocupa 19,2 GB en disco.
- GPU recomendadas: no aplica para el caso de uso previsto; el runtime MNN de este paquete está orientado a CPU de teléfono. Para el modelo base sin cuantizar se requerirían aceleradores de datacenter (A100, H100), pero no hay datos de despliegue en la información proporcionada.
- ¿Cabe en GPU de consumo? Los pesos cuantizados a 4 bits ocupan 16 GB, por lo que en teoría cabrían en una RTX 4090 de 24 GB, pero el formato MNN está pensado para CPU móvil y no se documenta soporte de GPU de escritorio.
- Opciones de despliegue: runtime MNN (librería `mnn`), app TokForge en Android (Google Play) e iOS (TestFlight). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-MNN (este) | 27B denso, 4 bits HQQ | 262.144 tokens (modelo base) | MNN, Android CPU | Apache-2.0 | Hugging Face, app TokForge |
| taobao-mnn/Qwen3.5-27B-MNN | 27B denso, 4 bits | 262.144 tokens | MNN, Android CPU | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B denso | 262.144 tokens | safetensors (bf16/fp16) | Apache-2.0 | Hugging Face |

La diferencia principal frente a la conversión original de taobao-mnn es la adición de la cabeza MTP opcional y la distribución vía TokForge; los archivos del tronco son idénticos byte a byte. Frente al modelo base, este bundle sacrifica precisión (4 bits) a cambio de caber en memoria de teléfono.

## Limitaciones y advertencias

- La cuantización a 4 bits con HQQ introduce pérdida de precisión frente al modelo base en bf16; no se han publicado evaluaciones de esa degradación.
- Requiere teléfonos con 22 GB de RAM o más, lo que excluye a la gran mayoría del parque móvil actual.
- El formato MNN limita el despliegue a runtimes compatibles; no es directamente usable en vLLM, llama.cpp u Ollama.
- Riesgo de alucinación inherente a los modelos generativos; el modo de pensamiento por defecto añade latencia y tokens de salida.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: aunque el modelo base cubre 201 idiomas, no hay evaluación específica del bundle cuantizado por idioma.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los archivos de taobao-mnn por separado.
- La cabeza MTP es opcional y su uso lo decide la app por teléfono; su activación puede alterar el rendimiento de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkmaniac7/Qwen3.5-27B-MNN
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Conversión original de taobao-mnn: https://huggingface.co/taobao-mnn/Qwen3.5-27B-MNN
- Web de TokForge: https://tokforge.ai
- Discord de TokForge: https://discord.gg/Acv3CBtfVm
- Google Play (TokForge): https://play.google.com/store/apps/details?id=dev.tokforge
- iOS TestFlight: https://testflight.apple.com/join/jnufjzRr
- Colección TokForge Chat Models (MNN): https://huggingface.co/collections/darkmaniac7/tokforge-chat-models-mnn-69cdcddc86ea126668a5e9e8
- Colección TokForge Qwen Models (MNN): https://huggingface.co/collections/darkmaniac7/tokforge-qwen-models-mnn-69cc8b98317551109a7ae907
- Colección TokForge Vision Models: https://huggingface.co/collections/darkmaniac7/tokforge-vision-models-6af3fdd73fff746c25bdd4fd
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
