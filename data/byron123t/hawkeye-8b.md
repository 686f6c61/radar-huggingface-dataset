# byron123t/Hawkeye-8B

## Resumen

Hawkeye-8B es un modelo de visión-lenguaje especializado en lectura de texto degradado: texto borroso, de baja resolución o capturado a distancia, el tipo de imagen que produce una cámara de gafas inteligentes o de teléfono en uso cotidiano. Lo desarrolla byron123t (Universidad de Michigan, autores Tang y Shin) y parte de Qwen/Qwen3-VL-8B-Instruct, sobre el que se aplica un ajuste fino supervisado seguido de RL con GRPO. El modelo acompaña al paper *Hawkeye: Reading Illegible Text with Vision Language Models* y al benchmark BSTRB (Blurry Scene Text Recognition Benchmark).

El problema que aborda es concreto: los modelos OCR generalistas pierden precisión cuando el texto es pequeño o está desenfocado, y tienden a entrar en bucles de repetición. Hawkeye-8B mejora el F1 bag-of-words de 0,675 a 0,744 en el split de test de BSTRB (vídeo) respecto a su modelo base, con una reducción de bucles de repetición del 8,5% al 5,2% en texto de vídeo de 20 píxeles o menos.

Con 8.767 millones de parámetros, licencia Apache-2.0 y un pipeline image-text-to-text estándar sobre transformers, es un modelo manejable en hardware de gama alta de consumo y pensado para integrarse en aplicaciones de lectura asistida, accesibilidad y captura de texto en movilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL: encoder ViT + LLM decoder) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | en (ingles; entrenado sobre todo con texto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers >= 4.57) |

## Arquitectura y entrenamiento

Hawkeye-8B hereda la arquitectura Qwen3-VL-8B-Instruct: un encoder visual tipo ViT conectado mediante un proyector a un decoder de lenguaje de 8B parámetros. El procesamiento de imagen aplica un upscale bicúbico ×3 y después limita la imagen a 1.003.520 píxeles; la generación es greedy con hasta 4.096 tokens nuevos. El entrenamiento consta de dos fases. Primero, SFT sobre 6.734 fotogramas de vídeo del split de entrenamiento de BSTRB (procedentes de 1.133 vídeos), con el encoder visual descongelado, learning rate de 1e-6 para LLM y ViT y 1e-5 para el proyector, e imágenes escaladas ×3. Después, GRPO con LoRA (rango 64, alpha 128, sobre las proyecciones q/k/v/o, learning rate pico 2e-5) durante 300 pasos, usando como recompensa el F1 bag-of-words contra la transcripción de referencia; el adaptador LoRA se fusiona en los pesos publicados.

La innovación principal no está en la arquitectura sino en el protocolo y en el objetivo de recompensa: el modelo se optimiza explícitamente para transcripción literal sin preámbulos, preservando saltos de línea y sin corregir ortografía ni expandir abreviaturas, y el RL penaliza implícitamente los bucles de repetición, que son el fallo dominante de los VLM en OCR de texto pequeño. Las etiquetas de entrenamiento son transcripciones de GPT-5 (las etiquetas verificadas por humanos existen solo en validación y test).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de escena, con énfasis en texto borroso, de baja resolución y a distancia.
- Transcripción literal: respeta saltos de línea, no corrige faltas ni expande abreviaturas, no añade Markdown ni comentarios.
- Lectura de texto en vídeo (fotogramas) y en fotografías.
- Lectura de carteles, etiquetas de producto, envases, pantallas y libros.
- Lectura de cartas de optotipo Snellen con texto de 7 píxeles o menos (mejora de +7,5 pp en precisión de carácter).
- Conversación multimodal multi-turno (hereda la interfaz chat de Qwen3-VL-Instruct).
- Capacidades de tool calling y agentes: no documentadas específicamente para este fine-tune; disponibles solo en la medida en que las conserve el modelo base.
- Capacidad multilingüe: limitada; el modelo está entrenado para inglés y texto latino, con scripts no latinos escasos en los datos.

## Casos de uso

- Gafas inteligentes y wearables: transcripción en tiempo real de carteles, menús y etiquetas que la cámara captura a distancia y con movimiento; el modelo está entrenado precisamente con ese dominio y reduce los bucles de repetición que arruinan la salida en texto de 20 píxeles o menos.
- Accesibilidad para personas con baja visión: lectura en voz alta de texto pequeño o desenfocado de envases, prospectos y señalética, con la salvedad de que no debe usarse como única fuente en contextos críticos.
- Digitalización de inventario y logística: lectura de etiquetas y códigos impresos en almacén capturados con cámara de móvil, donde la distancia y el enfoque deficiente degradan el texto.
- Extracción de datos de envases y nutrición: transcripción de tablas de ingredientes y valores nutricionales para bases de datos de producto, con verificación humana obligatoria por el riesgo de completaciones plausibles pero erróneas.
- Procesamiento de fotogramas de vídeo para subtitulado o indexación: el modelo opera sobre frames individuales y mantiene la estructura de líneas, lo que facilita el alineado posterior con el audio o con marcas de tiempo.
- Automatización de back office documental: lectura de documentos fotografiados con poca luz o resolución en flujos de validación, siempre con un paso de revisión humana en campos sensibles.
- Investigación en OCR: reproducción exacta del protocolo del paper (upscale ×3, JPEG calidad 92, side máximo 2.048 px, decodificación greedy) mediante el paquete `hawkeye`, útil para comparativas controladas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de BSTRB (1.331 fotogramas de vídeo de 224 vídeos, 241 fotos, etiquetas verificadas por humanos). Diferencias emparejadas contra el modelo base, IC bootstrap del 95% agrupado por vídeo y corrección de Holm.

| Benchmark | Base Qwen3-VL-8B | Hawkeye-8B | Diferencia |
|---|---|---|---|
| BSTRB vídeo, BoW F1 | 0,675 | 0,744 | +6,9 pp [+5,8, +8,2] |
| BSTRB fotos, BoW F1 | no disponible | no disponible | +5,3 pp [+3,1, +7,6] |
| 10 benchmarks OCR generales, BoW F1 | no disponible | no disponible | 2 mejores, 8 sin cambio, 0 peores (HierText +6,4; MapText +4,4 pp) |
| Gafas inteligentes (37 objetos, fuera de distribución) | no disponible | no disponible | inclusión de palabra +13,0 pp; BoW F1 +11,5 pp; F1 alineado +12,3 pp |
| Cartas Snellen, texto ≤ 7 px (precisión de carácter) | no disponible | no disponible | +7,5 pp [+4,7, +10,2] |
| Bucles de repetición, vídeo ≤ 20 px | 8,5% | 5,2% | -3,3 pp |

Frente a APIs de gran tamaño (Qwen3-VL-235B, GPT-6 Astra, Kimi K2.6), Hawkeye 8B queda a la par en el test completo (BoW F1 0,730 frente a 0,731, 0,719 y 0,718; diferencia no significativa) y por delante de forma significativa en fotogramas con texto de 20 px o menos (+3,7 a +6,0 pp). En las fotos piloto, excluidas del entrenamiento, los modelos API grandes siguen por delante (0,655 frente a 0,773 de GPT-6 Astra).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 17,5 GB solo para pesos, más el coste del encoder visual y de la caché de imagen (procesa hasta 1.003.520 píxeles por imagen), por lo que conviene prever 20-24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB o menos haría falta cuantización, no documentada por el autor.
- Despliegue: transformers >= 4.57 con `Qwen3VLForConditionalGeneration` y `AutoProcessor`; el paquete `hawkeye` (`pip install "hawkeye[infer] @ git+https://github.com/byron123t/hawkeye"`) encapsula el protocolo del paper. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La generación es greedy con hasta 4.096 tokens nuevos, lo que fija un límite superior de coste por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hawkeye-8B | 8,77B | no disponible | OCR de texto degradado (fine-tune de Qwen3-VL-8B) | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generalista, base del anterior | no disponible en la información | Hugging Face |
| Qwen3-VL-235B | 235B (aproximado) | no disponible | VLM generalista de gran escala | no disponible en la información | API |
| GPT-6 Astra | no disponible | no disponible | VLM propietario de gran escala | propietaria | API |
| Kimi K2.6 | no disponible | no disponible | VLM propietario de gran escala | propietaria | API |

En BSTRB completo, Hawkeye-8B (0,730) iguala a Qwen3-VL-235B (0,731), GPT-6 Astra (0,719) y Kimi K2.6 (0,718), y les supera en texto de 20 px o menos; en fotos piloto fuera de distribución, los modelos API grandes conservan ventaja. Frente a su base Qwen3-VL-8B, la mejora es de +6,9 pp en vídeo sin degradar ninguno de los 10 benchmarks OCR generales evaluados.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado para envases, carteles, libros y pantallas de consumo en inglés; los scripts no latinos son raros en los datos y su rendimiento ahí es incierto.
- Etiquetas de entrenamiento generadas por GPT-5; solo validación y test tienen verificación humana, lo que puede introducir errores sistemáticos en el estilo de transcripción aprendido.
- La mejora de precisión procede sobre todo de reducir bucles de repetición; en salidas que no entran en bucle, la proporción de palabras ausentes en la referencia es similar a la del modelo base.
- Fallo más común: detenerse antes de tiempo en texto denso, dejando parte de la transcripción sin generar.
- En texto muy pequeño o ilegible puede producir completaciones plausibles pero falsas (por ejemplo, valores nutricionales). No debe usarse como única fuente en contextos donde el error tenga consecuencias: medicación, texto legal, datos clínicos.
- Contexto máximo no documentado en la información proporcionada; el protocolo del paper asume una imagen por consulta con hasta 4.096 tokens de salida.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct y las condiciones de sus datos de entrenamiento deben revisarse por separado antes de un despliegue en producción.
- Solo 36 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación independiente y riesgo de que el repo o las dependencias evolucionen sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byron123t/Hawkeye-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset BSTRB: https://huggingface.co/datasets/byron123t/BSTRB
- Paper (arXiv): https://arxiv.org/abs/2610.41254
- Código: https://github.com/byron123t/hawkeye
- Página del proyecto: https://byron123t.github.io/hawkeye/
