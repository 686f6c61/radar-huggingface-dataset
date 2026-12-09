# DavidAU/NVIDIA-Nemotron-3.5-Bolt-Turbo-Brilliance-50x-74B-A9B-24GB-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-Turbo-Brilliance-50x-74B-A9B-24GB-GGUF es una cuantización GGUF del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, publicada por el usuario DavidAU. Se trata de una variante de 74.042.720.848 parámetros totales con arquitectura MoE (mezcla de expertos), de la que se activan aproximadamente 9B parámetros por token (según el sufijo A9B del nombre), empaquetada en un repositorio de 24,8 GB mediante una cuantización QAT IQ2_S de 2 bits. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

El valor diferencial de esta publicación no es el modelo base, sino el sistema propietario "Turbo Brilliance" que el autor superpone mediante prompting estructurado: 27 modos de razonamiento, 27 modos instruct y 15 "AI Constructs" (personalidades o especializaciones preingenierizadas de 2.000 a 4.000 tokens cada una), entre ellas Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder. El autor afirma que estos modos se activan "on the fly" desde el propio prompt o vía API, y que reducen el consumo de tokens mejorando la calidad de respuesta.

Es relevante ahora porque demuestra que es viable ejecutar un MoE de 74B con solo 9B activos en una GPU de consumo (el autor cita 150 t/s en una RTX 5090) gracias a cuantización QAT de 2 bits, un formato que NVIDIA habría publicado específicamente para preservar precisión en regímenes de muy baja profundidad de bits. La licencia es openmdw-1.1, con restricciones que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 74.042.720.848 (74B) |
| Parametros activos | ~9B por token (sufijo A9B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT IQ2_S (2 bits); el repo distribuye GGUF de 24,8 GB |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 74B parámetros totales y aproximadamente 9B activos por token, según la nomenclatura A9B. El pipeline image-text-to-text confirma que acepta imágenes además de texto, aunque la model card no detalla el codificador visual ni la resolución de entrada. Los datasets de referencia citados son nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3, lo que sugiere un pipeline de preentrenamiento a gran escala seguido de postentrenamiento (probablemente SFT y preferencias, aunque la composición exacta no se detalla). Se referencian cuatro papers en arXiv (2605.07182, 2601.20088, 2502.02631, 2502.05003) sin que la model card explique su contenido.

La innovación técnica más destacable es la cuantización QAT IQ2_S de 2 bits: según el autor, NVIDIA publicó un quant QAT específico que mantiene precisión cercana a BF16 en un régimen de 2 bits, lo que permite reducir un modelo de 74B a 24,8 GB. Sobre esa base, DavidAU añade el sistema Turbo Brilliance, que no modifica los pesos sino que inyecta instrucciones de sistema y plantillas de prompt para forzar modos de razonamiento o instruct concretos antes de que el modelo empiece a generar. El autor menciona además compatibilidad con decodificación especulativa mediante un decodificador separado ("LiLiCorr") alojado en su repositorio, aunque la velocidad de 150 t/s citada se midió sin él.

## Capacidades

- Generación de texto conversacional multi-turno en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Entrada multimodal imagen-texto: el pipeline image-text-to-text indica que puede procesar imágenes junto con instrucciones textuales.
- Razonamiento explícito mediante 27 modos de razonamiento seleccionables desde el prompt o la API.
- 27 modos instruct para tareas de instrucción directa, con sugerencias de contexto integradas ("context help").
- 15 AI Constructs especializados: Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder y otros diez no detallados en la información disponible.
- Soporte de agentes y razonamiento multi-paso a través del Agent AI Construct.
- Generación de código mediante el Coder AI Construct.
- Compatibilidad con endpoints y APIs estándar (endpoints_compatible).
- Capacidad de decodificación especulativa opcional mediante el decodificador LiLiCorr del mismo autor.

## Casos de uso

- Asistente de atención al cliente multilingüe: el soporte de seis idiomas y el modo conversacional permiten gestionar conversaciones multi-turno en español, francés, alemán, italiano, inglés y japonés sin cambiar de modelo, con la ventaja de que el MoE activa solo ~9B parámetros por token y reduce coste de inferencia.
- Generación de código en producción: el Coder AI Construct y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para autocompletar, revisar parches o generar tests, ejecutándose en una sola GPU de consumo gracias a los 24,8 GB del GGUF IQ2.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados y resumirlos en texto, útil en back-office administrativo.
- Agente autónomo de investigación: el Agent AI Construct y los modos de razonamiento permiten encadenar pasos (buscar, sintetizar, verificar) en tareas de recopilación de información, con la ventana de contexto como principal restricción no documentada.
- Tutoría educativa: el Universal Teacher AI Construct está diseñado para explicar conceptos con progresión pedagógica, adecuado para plataformas de aprendizaje que necesiten adaptar el nivel de explicación al alumno.
- Ideación y brainstorming de negocio: los constructos Brainstorm y Brainstorm Business permiten sesiones de generación de ideas con encuadre empresarial, aprovechando los modos de razonamiento para estructurar propuestas.
- Despliegue en estación de trabajo local: con 24,8 GB de pesos, cabe en GPUs de 24 GB o más (RTX 4090, RTX 5090) y permite prototipado offline sin depender de la nube.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`accuracy.png`) que compara el quant IQ2 QAT de 2 bits contra BF16, pero no se proporcionan los valores numéricos en texto. El autor afirma que los benchmarks de Turbo Brilliance serán "iguales o mejores" que los de NVIDIA, sin cifras concretas. El único dato de rendimiento explícito es la velocidad: 150 tokens por segundo en una RTX 5090 sin decodificación especulativa.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~24,8 GB solo para los pesos en IQ2_S; añadir overhead de contexto KV, que para un MoE de 74B con contexto largo puede sumar varios GB adicionales.
- GPU recomendadas: RTX 5090 (24 GB, citada por el autor a 150 t/s), RTX 4090 (24 GB, al límite), A100 40/80 GB, H100 80 GB para mayor margen de contexto.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 de 24 GB, siempre que se limite la longitud de contexto para no desbordar la VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (el autor menciona VLLM y protocolos de cambio de keyword). El formato GGUF es directamente compatible con llama.cpp y Ollama.
- Latencia y throughput: 150 t/s en RTX 5090 sin decodificación especulativa según el autor; con el decodificador LiLiCorr se espera mejora, sin cifra publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt Turbo Brilliance (este) | 74B | ~9B | no disponible | openmdw-1.1 | GGUF IQ2 |
| Nemotron-3.5-Bolt-74B-A9B base | 74B | ~9B | no disponible | openmdw-1.1 | BF16 safetensors |
| Qwen4-35B-A3B Turbo Brilliance (mismo autor) | 35B | ~3B | no disponible | no disponible | GGUF |
| Qwen3.8-27B Turbo Brilliance (mismo autor) | 27B | denso | no disponible | no disponible | GGUF |

La comparación con alternativas de otros fabricantes (Mixtral, DeepSeek MoE, Llama) no está disponible en la información proporcionada, ya que no se aportan sus especificaciones ni resultados.

## Limitaciones y advertencias

- La licencia openmdw-1.1 ("other") impone condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- La cuantización IQ2_S de 2 bits, aunque sea QAT, introduce pérdida de precisión frente a BF16; el autor afirma paridad pero no publica cifras verificables en texto.
- El sistema Turbo Brilliance y los AI Constructs son añadidos del publicador, no de NVIDIA; su calidad y comportamiento no están avalados por el fabricante del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño, agravado por la cuantización agresiva y por los modos de razonamiento que pueden generar cadenas largas de tokens.
- Longitud de contexto no documentada: planificar despliegues con contexto corto hasta verificar el límite real.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos de los datasets de preentrenamiento de NVIDIA.
- El modelo está pensado para uso conversacional y multimodal, pero la model card no detalla limitaciones de idioma más allá de los seis declarados; el rendimiento en español, aunque soportado, no está cuantificado.
- La decodificación especulativa requiere un decodificador externo (LiLiCorr) alojado en el repositorio del autor, lo que añade una dependencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/NVIDIA-Nemotron-3.5-Bolt-Turbo-Brilliance-50x-74B-A9B-24GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Perfil del autor: https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Paper arXiv 2605.07182: https://arxiv.org/abs/2605.07182
- Paper arXiv 2601.20088: https://arxiv.org/abs/2601.20088
- Paper arXiv 2502.02631: https://arxiv.org/abs/2502.02631
- Paper arXiv 2502.05003: https://arxiv.org/abs/2502.05003
