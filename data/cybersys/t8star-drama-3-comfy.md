# CyberSys/T8star-Drama-3-Comfy

## Resumen

T8star-Drama-3-Comfy es una conversión de los pesos de Drama-3, el modelo de texto-a-voz (TTS) y clonación de voz desarrollado por Fish Audio, empaquetada por CyberSys para su uso nativo en ComfyUI y en el entorno T8 Studio. No se trata de un checkpoint estándar de Transformers: requiere el cargador nativo de T8, ya que el autor ha convertido los pesos originales a formatos optimizados (FP8 y W4A8) junto con cabezales de control y un códec de audio propios.

El modelo resuelve la generación de voz sintética de alta calidad con clonación a partir de una referencia, orientada a producción de audio conversacional, doblaje, audiolibros y segmentación de grabaciones largas. La información disponible indica un total de 1.720.574.976 parámetros reales en los safetensors, aunque el repositorio completo ocupa 77,3 GB por incluir múltiples variantes de pesos, códecs, modelos ASR opcionales, alineadores y detectores de actividad de voz.

Es relevante ahora porque el ecosistema ComfyUI está absorbiendo tareas de audio además de imagen y vídeo, y esta conversión permite integrar un TTS con clonación de voz dentro de flujos de nodos sin depender de un puente HTTP externo. La licencia Fish Audio Community License v1.0 impone condiciones estrictas para uso comercial y servicios alojados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión/transformer para TTS, según nomenclatura de pesos "diffusion_models"; detalles no publicados en la información disponible) |
| Parámetros totales | 1.720.574.976 (dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (38,58 GB), W4A8 (24,60 GB); herramientas W6A8/INT8 en el repositorio de código, no subidas |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Fish Audio Community License v1.0 (uso comercial condicional; umbral de 500.000 USD de ingresos anuales; servicios alojados requieren licencia aparte) |
| Formato de pesos | safetensors, GGUF, ONNX (componentes auxiliares) |
| Librería | comfyui |
| Modelo base | fishaudio/drama-3 (revisión 78e5ab7) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna de Drama-3 más allá de la nomenclatura de los artefactos: los pesos principales se colocan en `models/diffusion_models/`, lo que sugiere un componente generativo de tipo difusión, acompañado de un códec de audio (`drama3-codec.safetensors`, 1,57 GB) en `models/vae/`. Existen dos cabezales: uno compacto de escena/control (`drama3-line-head.safetensors`, 8,46 KB) y uno de texto completo (`drama3-text-head.safetensors`, 1,03 GB). Esta separación indica un diseño modular con un núcleo generativo y cabezales de condicionamiento, aunque no se especifican capas, atención ni tipo de transformer.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La conversión de CyberSys parte de los pesos oficiales de Fish Audio en la revisión `78e5ab7`; los pesos FP8 conservan los bytes y escalas de origen, y W4A8 se cuantiza a partir de esa conversión FP8 emparejada. El registro de procedencia (`provenance/t8-native-20261029.json`) contiene revisiones exactas, hashes y alcance de validación. La pila soportada en Windows es Torch 2.8 + CUDA 12.8, Transformers 4.57.1, tokenizers 0.22.2 y huggingface-hub 0.36.2.

## Capacidades

- Síntesis de voz (text-to-speech) en chino e inglés.
- Clonación de voz a partir de una referencia de audio limpia con transcripción precisa; si se aporta transcripción, no se requiere ASR.
- Generación con contexto: el modo Studio permite generación consciente del contexto y edición de guion.
- Múltiples tomas (multiple takes) y casting fijo de voces.
- Segmentación de grabaciones largas mediante R2T2 (modelo Confucius4-R2T2-GGUF y proyector emparejado) y detección de actividad de voz (FireRedVAD-ONNX).
- Transcripción opcional con Qwen3 ASR (0,6B o 1,7B) y alineación temporal de palabras con Qwen3 forced aligner (0,6B) o alineador en directorio.
- Agrupación de hablantes opcional en CPU mediante CAM++ (ONNX).
- Entrega en WAV, stems y subtítulos desde Studio.
- Integración nativa en ComfyUI mediante nodos, sin puente HTTP de Studio.
- Soporte de rutas absolutas configurables para modelos, biblioteca de voces y espacio de trabajo.

## Casos de uso

- Doblaje y localización zh-en: el modelo genera voz en ambos idiomas con clonación de referencia, lo que permite mantener la identidad vocal de un actor entre versiones lingüísticas de un mismo contenido.
- Audiolibros y narración larga: la segmentación de grabaciones largas con FireRedVAD y la alineación de palabras facilitan dividir un texto extenso en fragmentos coherentes y generar subtítulos sincronizados.
- Producción de pódcast y contenido conversacional: el casting fijo y las múltiples tomas permiten iterar sobre una misma voz hasta obtener la entrega deseada, con edición de guion en Studio.
- Flujos de ComfyUI para vídeo con voz: al ejecutarse como nodos nativos, el TTS puede encadenarse con pipelines de imagen o vídeo para generar narración sincronizada sin salir del grafo.
- Clonación de voz para prototipado de asistentes: con una referencia limpia y su transcripción, se puede construir un prototipo de asistente conversacional en zh/en antes de decidir una solución comercial.
- Preprocesado de datasets de audio: los componentes ASR, alineador y VAD permiten transcribir, alinear y segmentar grabaciones, generando material de entrenamiento o subtítulos de forma local.
- Accesibilidad y lectura de documentos: conversión de texto a voz con voces personalizadas para lectura de contenidos, con entrega en WAV y subtítulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor advierte que el tamaño de la caché de expertos no equivale al uso total de memoria. Como referencia orientativa, el peso del modelo principal es de 38,58 GB en FP8 y 24,60 GB en W4A8, a lo que se suman códec y cabezales.
- GPU recomendadas: no especificadas en la información disponible. Por el volumen de pesos, se requiere hardware de gama alta con amplia memoria; no se confirma compatibilidad con GPU de consumo.
- ¿Cabe en GPU de consumo? No confirmado; el FP8 de 38,58 GB excede la VRAM de las GPU de consumo habituales, y W4A8 (24,60 GB) queda en el límite de las de 24 GB, sin datos oficiales de ajuste.
- Opciones de despliegue: cargador nativo de T8 en ComfyUI y T8 Studio; no son checkpoints estándar de Transformers. El runtime CUDA multiarquitectura de R2T2 se distribuye con la release de código v0.3.3.
- Latencia y throughput: no disponibles.
- Pila soportada: Torch 2.8 + CUDA 12.8, Transformers 4.57.1, tokenizers 0.22.2, huggingface-hub 0.36.2 (Windows).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay soporte multilingüe adicional documentado.
- No es un checkpoint estándar de Transformers: requiere el cargador nativo de T8 y la pila de software indicada; no funcionará con vLLM, TGI ni llama.cpp convencionales.
- Licencia Fish Audio Community License v1.0: el uso comercial es condicional, con umbral de 500.000 USD de ingresos anuales, y los servicios alojados generalmente requieren licencia separada. Revisar la licencia completa antes de desplegar.
- Los componentes auxiliares tienen licencias distintas: Qwen ASR/alineador, FireRedVAD y CAM++ son Apache-2.0; Confucius retiene la NetEase Youdao model license con sus propios umbrales.
- Riesgo de alucinación y errores de pronunciación no cuantificado; el autor recomienda revisar el habla generada antes de la entrega.
- Los resultados de release existentes no certifican todas las funcionalidades o grabaciones nuevas.
- La actualización automática de código no actualiza los pesos; hay que descargar por separado los archivos de modelo correspondientes.
- El bundle completo de Windows se distribuye por un enlace externo (Quark); los ZIP de release de GitHub no incluyen Python ni modelos.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CyberSys/T8star-Drama-3-Comfy
- Modelo base: https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Repositorio de código: https://github.com/T8mars/Comfyui-Drama-3
- Release v0.3.3: https://github.com/T8mars/Comfyui-Drama-3/releases/tag/v0.3.3
- Bundle completo de Windows: https://pan.quark.cn/s/264edb7e36bd
- Registro de procedencia: provenance/t8-native-20261029.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
