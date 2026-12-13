# kindlingai/mobileclip2-b-text

## Resumen

MobileCLIP2-B Text Encoder es una extracción del codificador de texto del modelo MobileCLIP2-B, desarrollado originalmente por Apple en el marco del proyecto ml-mobileclip. Este repositorio, publicado por el usuario kindlingai, contiene únicamente la torre de texto en formato safetensors (149 tensores float32, 242 MB) junto con su tokenizador BPE de CLIP, prescindiendo de la torre de visión. El objetivo es permitir el uso nativo de prompting de vocabulario abierto en entornos como YOLOE-26 dentro del ecosistema Tessera, sin necesidad de cargar el modelo completo.

El modelo base, MobileCLIP2-B, es una variante de CLIP optimizada para eficiencia computacional en dispositivos móviles, entrenada con la técnica de destilación de OpenCLIP. Este extracto conserva exclusivamente la funcionalidad de codificación de texto: transforma cadenas de texto en embeddings alineados con el espacio latente de la torre de visión de MobileCLIP2, lo que permite tareas de clasificación zero-shot y vocabulario abierto cuando se combina con un codificador visual compatible.

Es relevante para desarrolladores que necesitan un codificador de texto CLIP ligero y de pesos abiertos para pipelines de detección o segmentación de vocabulario abierto, donde cargar la torre de visión resulta innecesario o contraproducente. La verificación bit-exacta de los pesos (max_abs_diff = 0.0) respecto al checkpoint original de Ultralytics garantiza fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto tipo CLIP (codificador de texto de MobileCLIP2-B) |
| Parametros totales | 63.428.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (tokenizador BPE de CLIP, predominantemente ingles) |
| Licencia | Apple Machine Learning Research Model License (AMLR) |
| Formato de pesos | safetensors (float32) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo es la torre de texto de MobileCLIP2-B, una arquitectura transformer de tipo CLIP diseñada para alinear representaciones de texto con representaciones visuales en un espacio latente compartido. MobileCLIP2, desarrollado por Apple, emplea técnicas de destilación multi-etapa y entrenamiento con pares imagen-texto a gran escala, optimizando la eficiencia para despliegue en dispositivos con recursos limitados. Este repositorio no incluye información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en la información proporcionada.

La innovación principal de este extracto es la separación limpia de la torre de texto: los 149 tensores float32 se extrajeron de forma bit-exacta (max_abs_diff = 0.0) desde el checkpoint mobileclip2_b.ts de Ultralytics (v8.4.0), y el tokenizador se copió literalmente desde timm/MobileCLIP2-B-OpenCLIP. Esto permite reutilizar el codificador de texto en pipelines de vocabulario abierto sin arrastrar la torre de visión, reduciendo el tamaño del artefacto a 242 MB frente al modelo completo.

## Capacidades

- Codificación de texto en embeddings alineados con el espacio latente de MobileCLIP2-B.
- Prompting de vocabulario abierto: genera embeddings de clases textuales para clasificación zero-shot cuando se combina con un codificador visual compatible.
- Integración con pipelines de detección y segmentación de vocabulario abierto (por ejemplo, YOLOE-26 en Tessera).
- Tokenización BPE de CLIP incluida (tokenizer.json), lo que facilita el preprocesado de texto sin dependencias externas.
- No incluye torre de visión: no puede realizar tareas multimodales por sí solo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- Capacidades multilingües no documentadas; el tokenizador BPE de CLIP está orientado principalmente al inglés.

## Casos de uso

- Detección de vocabulario abierto en producción: el codificador genera embeddings de las clases definidas en tiempo de ejecución (por ejemplo, "persona", "vehículo", "señal de tráfico") que se comparan con las regiones propuestas por un detector visual como YOLOE-26, permitiendo detectar categorías no vistas durante el entrenamiento sin reentrenar el detector.
- Segmentación zero-shot en pipelines de visión artificial: combinado con un codificador visual y un módulo de segmentación, permite generar máscaras para categorías arbitrarias definidas por texto, útil en inspección industrial donde las clases cambian con frecuencia.
- Clasificación de imágenes por texto en sistemas embebidos: al ser un extracto ligero (242 MB), se puede desplegar en dispositivos con memoria limitada junto a un codificador visual móvil, habilitando búsqueda y etiquetado semántico sin conexión.
- Indexación y búsqueda multimodal: los embeddings de texto generados pueden almacenarse en bases de datos vectoriales para búsqueda de imágenes por descripción textual en aplicaciones de archivo y catalogación.
- Moderación de contenido asistida por texto: los embeddings de texto permiten comparar descripciones o etiquetas con un conjunto de categorías predefinidas para filtrar contenido en plataformas de publicación.
- Prototipado rápido de clasificadores zero-shot: investigadores pueden evaluar la alineación texto-imagen de MobileCLIP2-B sin cargar el modelo completo, reduciendo el consumo de memoria y acelerando la iteración experimental.
- Integración en pipelines de CI/CD de visión: al ser un artefacto safetensors pequeño y verificable (SHA-256 publicado), se puede versionar y desplegar de forma reproducible en entornos de integración continua para pruebas de regresión de modelos de vocabulario abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en float32 (242 MB de pesos), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 funcionan sin problema. También es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en dispositivos integrados con memoria unificada.
- Opciones de despliegue: carga directa con safetensors y PyTorch; integración en pipelines de OpenCLIP o Ultralytics; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un codificador de texto CLIP).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un codificador de texto de ~63 M de parámetros, la latencia por lote pequeño es del orden de milisegundos en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MobileCLIP2-B Text Encoder (este) | 63,4 M | no disponible | Apple AMLR | safetensors | Hugging Face (kindlingai) |
| MobileCLIP2-B completo (timm) | no disponible | no disponible | Apple AMLR | safetensors | Hugging Face (timm) |
| CLIP ViT-B/32 (OpenAI) | ~63 M (torre texto) | 77 tokens | MIT | safetensors, PyTorch | Hugging Face (openai/clip-vit-base-patch32) |
| SigLIP base (Google) | ~100 M (torre texto, aprox.) | no disponible | Apache 2.0 | safetensors | Hugging Face (google/siglip-base-patch16-224) |

La comparativa se limita a modelos de la misma categoría (codificadores de texto para alineación texto-imagen). MobileCLIP2-B destaca por su eficiencia móvil y su licencia AMLR, más restrictiva que MIT o Apache 2.0. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de CLIP entrenado con pares imagen-texto de internet, puede heredar sesgos de género, raza y cultura presentes en esos datos; no se documentan evaluaciones de sesgo en este repositorio.
- Riesgo de alucinación: al ser un codificador de texto (no generativo), el riesgo de alucinación se manifiesta como embeddings poco fiables para conceptos ambiguos o fuera de distribución, no como texto inventado.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el tokenizador BPE de CLIP está orientado al inglés, por lo que el rendimiento en otros idiomas puede degradarse.
- Restricciones de licencia: la licencia Apple AMLR puede imponer restricciones al uso comercial; es necesario revisar LICENSE_MODEL antes de desplegar en producción.
- Caveat importante: este repositorio solo contiene la torre de texto; sin un codificador visual compatible (MobileCLIP2-B), no puede realizar tareas multimodales. La integración con YOLOE-26 u otros pipelines requiere verificar la compatibilidad del espacio latente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación comunitaria; se recomienda verificar los SHA-256 publicados antes de su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/mobileclip2-b-text
- Modelo base en Hugging Face: https://huggingface.co/timm/MobileCLIP2-B-OpenCLIP
- Repositorio oficial de Apple: https://github.com/apple/ml-mobileclip
- Licencia del modelo: https://github.com/apple/ml-mobileclip/blob/main/LICENSE_MODEL
- Checkpoint de origen (Ultralytics assets): https://github.com/ultralytics/assets/releases/tag/v8.4.0
