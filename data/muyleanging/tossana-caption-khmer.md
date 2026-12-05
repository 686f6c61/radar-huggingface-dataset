# muyleanging/Tossana-Caption-Khmer

## Resumen

Tossana-Caption-Khmer (Tossana ទស្សនៈ) es un modelo de generación de descripciones de imágenes (image captioning) especializado en jemer (khmer), desarrollado por Ing Muyleang. Resuelve un problema concreto: la práctica ausencia de modelos de visión-lenguaje de calidad para jemer, un idioma sin separación entre palabras que requiere tokenización por clústeres de letras. El modelo produce descripciones en dos estilos: una frase corta o una descripción detallada de 2 a 4 frases con objetos, colores y posiciones.

Técnicamente es un `VisionEncoderDecoderModel` de 120,6 millones de parámetros que combina un codificador de imagen SigLIP-base/16 preentrenado con un decodificador Transformer de 6 capas con atención cruzada. El vocabulario es de 3.402 clústeres de letras jemer, compartido con los modelos Sota y Chakkhu del mismo autor, más dos tokens de estilo que seleccionan el modo corto o detallado.

Se trata de la versión v3 de una serie que empezó con un ViT-S de 33M y siguió con un SigLIP de 104M. La relevancia actual reside en que es una publicación de vista previa orientada a investigación y evaluación, con métricas declaradas por el autor sobre conjuntos de prueba traducidos automáticamente al jemer, y con la advertencia explícita de que el modo detallado puede inventar elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (SigLIP-base/16 + decodificador Transformer de 6 capas con cross-attention) |
| Parametros totales | 120.646.732 (92,9M codificador + 27,8M proyección y decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256 clústeres de salida (no se especifica contexto de entrada más allá de los 196 tokens de imagen) |
| Tipos de cuantizacion | No disponible en la información proporcionada (existe versión ONNX para CPU, móvil y navegador) |
| Idiomas soportados | Jemer (km) |
| Licencia | Tossana-preview (license: other, con nombre propio "tossana-preview") |
| Formato de pesos | safetensors (PyTorch), con versión ONNX en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue el patrón clásico de `VisionEncoderDecoderModel`. El codificador es la torre de visión SigLIP-base/16 preentrenada con pares imagen-texto, que procesa imágenes de 224×224 píxeles en 196 tokens con dimensión 768. Una proyección reduce de 768 a 512 dimensiones y alimenta un decodificador de 6 capas Transformer con atención cruzada, 8 cabezas y dimensión 512. El vocabulario consta de 3.402 tokens de clúster de letras jemer más los tokens de control `<short>` y `<detail>` (ids 3402 y 3403 en `tokens.json`), con un máximo de 256 clústeres por salida.

El entrenamiento se dividió en dos fases. Para las descripciones cortas se usaron 62.519 pares: 15.000 fotos de COCO (×2) y Flickr8k traducidas al jemer con MADLAD-400, el dataset phonsobon/khmer_Images_Captioning v1 y v2 (escenas camboyanas, ×4) y Darayut/khmer-historical-heritage-image-captioning (×2); se corrigieron errores de traducción conocidos de MADLAD en 2.478 descripciones. Para las descripciones detalladas se usaron 47.490 pares nuevos en v3: DOCCI (escritas por humanos), Localized Narratives de las fotos de entrenamiento de COCO, PixMo-Cap y descripciones generadas con Qwen2.5-VL-7B-Instruct sobre las fotos camboyanas y de Flickr8k, recortadas a un máximo de 4 frases y traducidas frase a frase con MADLAD-400. El entrenamiento fue de 16.000 pasos con batch 64 y AdamW (lr 3e-5 en el codificador; el resto de hiperparámetros no se detalla). La separación de conjuntos garantiza que cada foto está en un único split (test > dev > train).

## Capacidades

- Generación de descripciones de imágenes en jemer en dos estilos: frase corta (una oración) y descripción detallada (2 a 4 frases con objetos, colores y posiciones).
- Comprensión de escenas cotidianas, objetos de interior, escenas camboyanas y patrimonio histórico (gracias a los datasets de entrenamiento).
- Tokenización nativa por clústeres de letras jemer, adaptada a un idioma sin espacios entre palabras.
- Selección de estilo mediante token de control (`<short>` o `<detail>`), no mediante prompting en lenguaje natural.
- Salida limitada a 256 clústeres con bloqueo de n-gramas repetidos de 4 clústeres en modo detallado para evitar bucles.
- Capacidad multilingüe: únicamente jemer.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión más allá de la descripción, audio ni modo thinking.

## Casos de uso

- Accesibilidad para personas con discapacidad visual en Camboya: el modelo puede describir el contenido de una foto en jemer, idioma para el que apenas existen alternativas de código abierto, con la salvedad de que el modo detallado es de vista previa.
- Etiquetado y catalogación de archivos fotográficos camboyanos: descripciones cortas automáticas de imágenes de patrimonio (templos como Bayon, escenas cotidianas) para metadatos de bibliotecas digitales, aprovechando el entrenamiento específico con datasets de patrimonio histórico.
- Moderación y análisis de contenido en plataformas locales: generación de descripciones de imágenes subidas por usuarios para sistemas de revisión o búsqueda, con la ventaja de operar en jemer sin traducción intermedia.
- Investigación en visión-lenguaje de bajos recursos: el modelo sirve como línea base reproducible para jemer, con métricas CIDEr y BLEU declaradas y una arquitectura estándar de `transformers` fácil de modificar.
- Despliegue en dispositivos sin GPU: la versión ONNX del mismo autor permite inferencia en CPU, móvil o navegador, adecuada para aplicaciones de campo con conectividad limitada.
- Generación de texto alternativo para sitios web y aplicaciones jemer: integración en un pipeline que reciba una imagen y devuelva una frase corta como atributo `alt`, dado el bajo coste computacional de 121M de parámetros.
- Docencia y demostración: el Space oficial permite comparar los modos corto y detallado y las variantes ONNX y PyTorch, útil para formación en modelos multimodales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre clústeres de letras jemer, beam 5 y las mismas fotos de prueba para todas las versiones. Formato BLEU-4 / CIDEr.

| Conjunto de prueba | Fotos | v1 (ViT-S, 33M) | v2 (SigLIP, 104M) | v3 (este, 121M) |
|---|---:|---:|---:|---:|
| COCO test traducido a jemer | 1.000 | — | 49,6 / 115,1 | 50,8 / 116,0 |
| Flickr8k test traducido a jemer | 1.000 | 45,3 / 71,0 | 51,1 / 86,9 | 52,1 / 88,1 |
| phonsobon (escenas camboyanas), test v1 | 57 | 22,6 / 63,5 | 27,9 / 72,2 | 29,2 / 108,3 |
| phonsobon, test v2 (una referencia larga por foto) | 853 | 11,0 / 18,9 | 11,2 / 18,5 | 10,4 / 15,1 |
| Todas las fotos (2.910) | 2.910 | — / 50,5 | — / 81,3 | 34,5 / 81,2 |

Descripciones detalladas (nuevo en v3), sobre 231 fotos retenidas de DOCCI con descripciones humanas traducidas al jemer: v3 obtiene 18,3 / 18,6, frente a 0,9 / 3,1 de v2 (que solo hacía descripciones cortas). El autor advierte que las referencias de Flickr8k, COCO y DOCCI son traducciones automáticas y que las cifras deben tratarse como una comprobación de progreso, no como evaluación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en safetensors ocupa aproximadamente 1,0 GB (el repositorio pesa 1,0 GB), por lo que en fp32 necesita del orden de 0,5 GB de pesos más activaciones; en fp16 o bf16 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El cuello de botella no es la memoria sino el número de pasos de decodificación.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con la versión ONNX.
- Opciones de despliegue: `transformers` con PyTorch (script `tossana_caption.py` incluido en el repo), ONNX Runtime para CPU, móvil o navegador mediante el repositorio `Tossana-Caption-Khmer-ONNX`, y el Space de demostración. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tossana-Caption-Khmer v3 | 121M | Hasta 256 clústeres | Jemer | Tossana-preview (other) | Hugging Face, ONNX, Space |
| Tossana-Caption-Khmer v2 | 104M | Hasta 256 clústeres | Jemer | Tossana-preview | Historial del mismo repositorio |
| Tossana-Caption-Khmer v1 | 33M | No disponible | Jemer | Tossana-preview | Historial del mismo repositorio |
| Sota / Chakkhu (mismo autor) | No disponible | No disponible | Jemer | No disponible | Mencionados en la model card, sin enlace directo |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada; el autor solo compara contra sus propias versiones anteriores.

## Limitaciones y advertencias

- El modo detallado es una vista previa y puede inventar detalles, como una habitación u objeto que no está en la imagen; no conoce la mayoría de nombres de marcas.
- Las métricas no han sido verificadas por personas: las referencias de Flickr8k, COCO y DOCCI son traducciones automáticas de MADLAD-400 y las de phonsobon provienen del dataset tal como se publicó.
- El rendimiento cae notablemente en el test v2 de phonsobon (853 fotos con una referencia larga por foto): 10,4 / 15,1, por debajo de v2 en BLEU-4 y CIDEr, lo que sugiere dificultades con referencias largas y escenas camboyanas específicas.
- Modelo monolingüe: solo genera jemer; no acepta instrucciones en otros idiomas ni produce salidas en castellano o inglés.
- Licencia "tossana-preview" con nombre propio: es una licencia `other` y no se detallan en la información disponible los términos de uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente a los modelos generativos de descripción, agravado en el modo detallado por el uso de descripciones sintéticas generadas con Qwen2.5-VL-7B-Instruct en el entrenamiento.
- Entrenamiento parcial con datos traducidos automáticamente, lo que puede arrastrar errores de traducción residuales pese a las 2.478 correcciones aplicadas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no es un modelo de propósito general.
- Sin datos publicados sobre sesgos demográficos, geográficos o culturales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Tossana-Caption-Khmer
- Versión ONNX (CPU, móvil, navegador): https://huggingface.co/muyleanging/Tossana-Caption-Khmer-ONNX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/Tossana-Caption-Demo
- Sitio web del proyecto: https://muyleanging.github.io/tossana-web/
- Codificador SigLIP base: https://huggingface.co/google/siglip-base-patch16-224
- Dataset DOCCI: https://huggingface.co/datasets/google/docci
- Dataset PixMo-Cap: https://huggingface.co/datasets/allenai/pixmo-cap
- Dataset phonsobon/khmer_Images_Captioning: https://huggingface.co/datasets/phonsobon/khmer_Images_Captioning
- Dataset Darayut/khmer-historical-heritage-image-captioning: https://huggingface.co/datasets/Darayut/khmer-historical-heritage-image-captioning
- Modelo Qwen2.5-VL-7B-Instruct (usado para generar descripciones de entrenamiento): https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
