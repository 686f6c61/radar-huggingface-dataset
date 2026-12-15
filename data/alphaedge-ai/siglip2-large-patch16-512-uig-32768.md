# alphaedge-ai/siglip2-large-patch16-512-uig-32768

## Resumen

`siglip2-large-patch16-512-uig-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens para optimizarlo en uigur (código ISO `ug`), lo que recorta el número de parámetros un 25,91 % (de 882.313.218 a 653.723.650) y disminuye de forma notable la huella de memoria. La poda se realizó con el método de trimming descrito por Loïck Bourdois y colaboradores, usando 24.729 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma.

Al tratarse de un modelo SigLIP 2, su función principal es la clasificación de imágenes en zero-shot y la generación de embeddings conjuntos imagen-texto, no la generación de texto autoregresiva. Puede cargarse tanto con la pipeline `zero-shot-image-classification` de Transformers como con `SentenceTransformer` para calcular similitudes entre imágenes y textos. Su relevancia actual radica en que permite desplegar un codificador multimodal de calidad en entornos con recursos limitados para un idioma de bajos recursos como el uigur, a costa de perder cobertura léxica en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje de tipo ViT con cabezal de proyección, base `google/siglip2-large-patch16-512`) |
| Parametros totales | 653.723.650 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; la longitud depende de la secuencia de texto y del tamaño de parche de imagen de 16 px a 512 px) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; la cuantización en GGUF u otros formatos no está documentada) |
| Idiomas soportados | Uigur (`ug`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 2,6 GB |
| Librería | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Vocabulario | 32.768 tokens (reducción del 87,20 % frente a los 256.000 originales) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-large-patch16-512`: un codificador de imágenes basado en Vision Transformer con parches de 16×16 sobre entradas de 512×512 píxeles, emparejado con un codificador de texto y entrenado con la función de pérdida sigmoidea (sigmoide loss) característica de la familia SigLIP. SigLIP 2, presentado en el artículo arXiv:2502.14786 (Tschannen et al., 2025), introduce mejoras en comprensión semántica multilingüe, localización y características densas respecto a SigLIP original.

El proceso de trimming no reentrena el modelo desde cero: parte de los pesos del checkpoint base y elimina las filas de la matriz de embeddings del tokenizador que no son relevantes para el uigur, conservando 32.768 tokens. Los tokens descartados se seleccionaron a partir de 24.729 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento original, la composición del dataset de SigLIP 2 ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de imágenes en zero-shot mediante etiquetas candidatas en uigur.
- Generación de embeddings conjuntos imagen-texto para búsqueda y similitud semántica.
- Recuperación de imágenes por texto y viceversa (image-text retrieval).
- Comprensión visual multilingüe limitada al uigur tras la poda del vocabulario.
- Extracción de características densas y localización heredadas de SigLIP 2 (según el artículo base).
- No es un modelo generativo de texto: no produce respuestas conversacionales ni código.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en uigur: etiquetar fotografías de catálogos, archivos o redes sociales con categorías escritas en uigur usando la pipeline de zero-shot-image-classification, sin necesidad de entrenar un clasificador específico.
- Búsqueda visual en aplicaciones en uigur: indexar un corpus de imágenes y recuperar las más relevantes para una consulta textual en uigur mediante similitud de embeddings con `SentenceTransformer`.
- Moderación de contenido visual: filtrar imágenes por categorías predefinidas en uigur en plataformas que operan en ese idioma, aprovechando la reducción de memoria para desplegar en servidores modestos.
- Organización de archivos fotográficos: agrupar y etiquetar automáticamente imágenes en repositorios documentales en uigur, con inferencia por lotes sobre embeddings precalculados.
- Accesibilidad y descripción de imágenes: asociar descripciones textuales en uigur a imágenes para sistemas de lectura asistida, usando la similitud imagen-texto del modelo.
- Prototipado de sistemas multimodales para idiomas de bajos recursos: servir como componente de visión en pipelines de investigación sobre uigur, donde el tamaño reducido (653 M de parámetros) facilita la experimentación en GPU de gama media.
- Filtrado de datasets: clasificar imágenes de un corpus de entrenamiento según etiquetas en uigur antes de alimentar otros modelos, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,6 GB de pesos más overhead de activaciones; en fp16/bf16 alrededor de 1,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo GTX 1650 de 4 GB, RTX 3050, RTX 4060). En CPU es viable para inferencia por lotes pequeños, aunque más lenta.
- Opciones de despliegue: Transformers (`pipeline`), sentence-transformers, y potencialmente ONNX u otros runtimes si se exporta; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un codificador de embeddings de este tipo sin adaptación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-uig-32768` | 653.723.650 | 32.768 | Uigur | Apache 2.0 | Versión podada del base, 25,91 % más pequeña |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | Multilingüe | Apache 2.0 (según el repo base) | Modelo original completo, mayor huella de memoria |
| Otros SigLIP 2 podados por idioma | No disponible | No disponible | Según idioma | Apache 2.0 (previsible) | Familia de variantes trimming publicadas por la comunidad |

La comparativa se limita al modelo base y a la propia familia de variantes podadas; no se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- El vocabulario reducido a 32.768 tokens está optimizado para uigur; el rendimiento en otros idiomas puede degradarse gravemente porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinación en la clasificación: en zero-shot, el modelo asigna probabilidades a etiquetas candidatas aunque ninguna sea correcta; conviene fijar umbrales de confianza.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, código o razonamiento.
- La poda del vocabulario puede afectar a la calidad de los embeddings de texto para términos poco representados en el corpus de minería (24.729 textos), especialmente en dominios especializados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `google/siglip2-large-patch16-512`.
- El modelo tiene muy pocas descargas (27) y ningún like en el momento de la consulta; no hay evidencia pública de validación en producción.
- No se documentan resultados de benchmarks ni evaluaciones comparativas, por lo que el rendimiento real frente al modelo original no está verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-uig-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
