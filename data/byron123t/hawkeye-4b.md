# byron123t/Hawkeye-4B

## Resumen

Hawkeye-4B es un modelo de visión-lenguaje especializado en reconocimiento de texto en escena (scene text recognition) sobre imágenes degradadas: texto borroso, de baja resolución o capturado a distancia, típico de cámaras de teléfono y gafas inteligentes. Lo desarrolla byron123t (Universidad de Michigan, según el paper asociado) y parte de Qwen/Qwen3-VL-4B-Instruct, sobre el que se aplica un ajuste fino supervisado seguido de un refinamiento con GRPO. El resultado es un modelo de 4.437.815.808 parámetros (4,4 mil millones) con licencia Apache-2.0.

El problema que resuelve es concreto y medible: los modelos VLM generalistas tienden a entrar en bucles de repetición y a fallar cuando el texto ocupa pocos píxeles. Hawkeye-4B reduce esos bucles del 14,3% al 7,2% en texto de vídeo de 20 píxeles o menos, y mejora el F1 de bag-of-words en el benchmark BSTRB de 0,627 a 0,728 (+10,1 puntos porcentuales) frente a su modelo base.

Es relevante ahora porque demuestra que un modelo de 4B parámetros, desplegable en hardware de consumo, puede igualar a APIs de varios cientos de miles de millones de parámetros en lectura de texto degradado sobre el conjunto de test completo, y superarlas en los casos más extremos de baja resolución. Se distribuye en formato safetensors para transformers (>= 4.57) y con un paquete de inferencia propio (`hawkeye`) que reproduce el protocolo exacto del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), encoder visual + LLM con proyector |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,9 GB) |
| Idiomas soportados | en (ingles; el entrenamiento esta dominado por texto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-VL-4B-Instruct: un encoder visual acoplado mediante un proyector a un modelo de lenguaje. El autor no modifica la topologia, sino que ajusta los pesos. El pipeline de entrenamiento tiene dos fases. Primero, un SFT sobre 6.734 fotogramas de vídeo de entrenamiento de BSTRB (procedentes de 1.133 vídeos), con el encoder visual descongelado, learning rate de 1e-6 para LLM y ViT y 1e-5 para el proyector, y las entradas reescaladas ×3. Después, un refinamiento con GRPO usando LoRA (rango 64, alpha 128, sobre las proyecciones q/k/v/o, learning rate pico de 2e-5) durante 300 pasos, con una recompensa igual al F1 de bag-of-words contra la transcripción de referencia. El adaptador LoRA se fusiona en los pesos publicados.

La innovación técnica no está en la arquitectura sino en el protocolo de inferencia y en el dato: el modelo espera la imagen reescalada ×3 con interpolación bicúbica (el procesador la limita después a 1.003.520 píxeles), una instrucción de OCR estricta como system prompt que prohíbe preámbulos y descripciones, y decodificación greedy con hasta 4.096 tokens nuevos. Para reproducir exactamente las cifras del paper, la evaluación recodifica además cada imagen como JPEG (calidad 92, lado mayor máximo de 2.048 px) antes del reescalado. El dataset BSTRB (Blurry Scene Text Recognition Benchmark) es la aportación de datos que hace posible el ajuste.

## Capacidades

- Transcripción de texto en imágenes (OCR) con salida literal, preservando saltos de línea y sin corrección ortográfica ni expansión de abreviaturas.
- Lectura de texto borroso, de baja resolución o capturado a distancia, incluido texto de menos de 7 píxeles de altura en cartas de Snellen.
- Reconocimiento de texto en escena (scene text recognition) sobre fotogramas de vídeo y fotografías.
- Manejo de imágenes de gafas inteligentes y cámaras de teléfono en condiciones de uso cotidiano.
- Conversación multimodal multi-turno, heredada del modelo base Qwen3-VL-4B-Instruct.
- Capacidades generales del modelo base (razonamiento visual, descripción de imágenes), aunque el ajuste está orientado a OCR.
- Tool calling y capacidades de agente: no documentadas específicamente para este fine-tune; disponibles en la medida en que lo estén en Qwen3-VL-4B-Instruct.
- Modo thinking: no documentado en la información proporcionada.
- Multilingüe: limitado; el modelo está entrenado para inglés y texto latino, con scripts no latinos raros en los datos.

## Casos de uso

- Accesibilidad con gafas inteligentes: el modelo transcribe en tiempo real carteles, menús y etiquetas que el usuario tiene delante, incluso a distancia y con movimiento, aprovechando su entrenamiento específico sobre capturas de gafas inteligentes (mejora de +14,7 pp de F1 BoW en datos fuera de distribución).
- Lectura de etiquetas de producto y envases: nutrición, ingredientes, instrucciones de uso y caducidades en fotos de móvil con poca luz o desenfoque, el dominio dominante del entrenamiento.
- Digitalización de documentos fotografiados con el móvil: digitalización de recibos, carteles y páginas de libro donde el texto aparece pequeño o inclinado, con salida línea a línea lista para posprocesar.
- Extracción de texto de fotogramas de vídeo: subtítulos, rótulos y texto en pantalla en archivos audiovisuales, donde el modelo reduce los bucles de repetición que degradan la salida de los VLM generalistas.
- Pipelines de moderación y auditoría de contenido: lectura automática de texto incrustado en imágenes subidas por usuarios (anuncios, memes, capturas) para clasificación posterior.
- Asistencia a personas con baja visión: transcripción a voz del texto de carteles y pantallas, con la ventaja de ejecutarse en local sin enviar imágenes a una API externa.
- Procesamiento por lotes en entornos con requisitos de privacidad: al ser Apache-2.0 y de 4B parámetros, puede desplegarse en infraestructura propia para digitalizar archivos de imágenes sin salida a terceros.

## Benchmarks y rendimiento

Resultados del split de test reservado de BSTRB (1.331 fotogramas de 224 vídeos, 241 fotos, etiquetas verificadas por humanos), diferencias pareadas contra el modelo base con intervalos de confianza bootstrap del 95% agrupados por vídeo y corrección de Holm.

| Benchmark | Modelo base | Hawkeye-4B | Diferencia |
|---|---|---|---|
| BSTRB video, F1 BoW | 0,627 | 0,728 | +10,1 pp [+8,7, +11,6] |
| BSTRB fotos, F1 BoW | no disponible | no disponible | +6,0 pp [+3,2, +8,6] |
| 10 benchmarks OCR generales, F1 BoW | no disponible | no disponible | 4 mejores, 6 sin cambio, 0 peores (HierText +12,9; COCO-Text +5,8; MapText +4,7; RIMES +1,8 pp) |
| Capturas de gafas inteligentes (37 objetos, fuera de distribución) | no disponible | no disponible | +14,7 pp F1 BoW; +16,6 pp F1 alineado |
| Cartas de Snellen, texto ≤ 7 px (accuracy por carácter) | no disponible | no disponible | +7,2 pp [+4,5, +9,9] |
| Bucles de repetición, texto de vídeo ≤ 20 px | 14,3% | 7,2% | −7,1 pp |

Frente a las APIs más potentes, según el autor: Hawkeye 8B (variante mayor) queda a la par en el test completo (F1 BoW 0,730 frente a 0,731 de Qwen3-VL-235B, 0,719 de GPT-6 Astra y 0,718 de Kimi K2.6, sin significación estadística) y por delante de forma significativa en fotogramas con texto de 20 px o menos (+3,7 a +6,0 pp). En las fotos piloto, excluidas del entrenamiento, las APIs grandes siguen por delante (0,655 frente a 0,773 de GPT-6 Astra). No se publican resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 8,9 GB de pesos, más overhead de activaciones y del encoder visual; en la práctica unos 10-12 GB con imágenes de resolución completa.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ publicadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 o H100 para throughput alto en lote; RTX 4090 (24 GB) para inferencia cómoda en bf16; RTX 3090 (24 GB) igualmente viable.
- GPU de consumo: cabe en tarjetas de 16 GB con margen ajustado en bf16 y en tarjetas de 12 GB si se cuantiza a 8 bits, aunque esta última ruta no está validada por el autor.
- Despliegue: transformers >= 4.57 con `Qwen3VLForConditionalGeneration`, o el paquete `hawkeye` (`pip install "hawkeye[infer] @ git+https://github.com/byron123t/hawkeye"`), que aplica el protocolo exacto del paper. No se documenta soporte explícito para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación es greedy con hasta 4.096 tokens nuevos, lo que acota la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 BoW en BSTRB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hawkeye-4B | 4,4B | no disponible | 0,728 (vídeo) | Apache-2.0 | Pesos abiertos en HF |
| Qwen3-VL-4B-Instruct (base) | 4,4B | no disponible | 0,627 (vídeo) | Apache-2.0 | Pesos abiertos en HF |
| Qwen3-VL-235B | 235B | no disponible | 0,731 | no disponible | API / pesos según variante |
| GPT-6 Astra | no disponible | no disponible | 0,719 | propietaria | Solo API |
| Kimi K2.6 | no disponible | no disponible | 0,718 | propietaria | Solo API |

La comparación relevante es doble: frente a su base, Hawkeye-4B gana 10,1 puntos de F1 en vídeo sin degradar ninguno de los 10 benchmarks OCR generales; frente a las APIs de referencia, un modelo de 4B iguala el rendimiento agregado y supera en texto de muy baja resolución, a costa de quedarse atrás en fotos fuera de distribución.

## Limitaciones y advertencias

- Entrenado para envases de consumo, carteles, libros y pantallas en inglés; los scripts no latinos son raros en los datos y el rendimiento fuera de ese dominio no está garantizado.
- Las etiquetas de entrenamiento son transcripciones de GPT-5, no verificadas por humanos (solo val/test lo están), lo que puede introducir sesgos sistemáticos del profesor.
- La mejora en precisión proviene sobre todo de reducir bucles de repetición; en salidas que no entran en bucle, la proporción de palabras ausentes en la referencia es similar a la del modelo base.
- El fallo más común es detenerse antes de tiempo en texto denso, dejando parte de la transcripción sin generar.
- En texto muy pequeño o ilegible puede producir completados plausibles pero falsos (por ejemplo, valores nutricionales); no debe usarse sin verificación en dominios donde un error tiene consecuencias (medicación, textos legales).
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial; conviene revisar igualmente los términos de Qwen3-VL-4B-Instruct por si el modelo base añade condiciones adicionales.
- El modelo está ajustado para una tarea estrecha; para descripción de imágenes, VQA general o razonamiento visual conviene usar el modelo base sin ajustar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byron123t/Hawkeye-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset BSTRB: https://huggingface.co/datasets/byron123t/BSTRB
- Paper: https://arxiv.org/abs/2610.41254
- Código: https://github.com/byron123t/hawkeye
- Página del proyecto: https://byron123t.github.io/hawkeye/
