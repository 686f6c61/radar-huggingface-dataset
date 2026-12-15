# alphaedge-ai/siglip2-base-patch16-512-nld-16384

## Resumen

`siglip2-base-patch16-512-nld-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada específicamente para neerlandés mediante reducción del vocabulario. El recorte elimina los tokens poco frecuentes en ese idioma y deja el vocabulario en 16.384 entradas frente a las 256.000 del original, lo que reduce el tamaño del modelo un 48,97 % (de 375,8 M a 191,8 M de parámetros) y el repositorio a 0,8 GB.

El modelo conserva la tarea original de SigLIP 2: clasificación de imágenes zero-shot y cálculo de similitud imagen-texto mediante embeddings conjuntos. Es relevante porque permite desplegar un codificador SigLIP 2 en entornos con memoria limitada o en aplicaciones centradas en neerlandés, manteniendo la arquitectura y el pipeline de `sentence-transformers` del modelo base con una huella mucho menor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje transformer con atención SigLIP) |
| Parametros totales | 191.798.786 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; longitud de secuencia de texto no especificada en la información) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | zero-shot-image-classification |
| Librería | sentence-transformers |
| Modelo base | google/siglip2-base-patch16-512 |
| Relación con el base | quantized (recorte de vocabulario) |
| Tamaño de vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Tamaño de parche | patch16, resolución 512 |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16×16 a resolución 512 y un codificador de texto, entrenados conjuntamente con la función de pérdida sigmoidea de SigLIP para producir embeddings alineados imagen-texto. No se ha reentrenado la arquitectura; la modificación consiste exclusivamente en el recorte del vocabulario del tokenizador y de la matriz de embeddings de texto asociada.

El proceso de trimming se realizó con el método descrito en el blog de Hugging Face "Introduction to Trimming", usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original son relevantes en neerlandés. Los tokens no utilizados en ese idioma se eliminan, reduciendo el vocabulario un 93,60 % (de 256.000 a 16.384 tokens). No se documentan datos sobre reentrenamiento adicional, RLHF, DPO ni innovaciones técnicas más allá del propio recorte.

## Capacidades

- Clasificación de imágenes zero-shot: asigna una imagen a etiquetas candidatas en neerlandés mediante similitud de embeddings.
- Similitud imagen-texto: generación de embeddings conjuntos para búsqueda y recuperación multimodal.
- Búsqueda semántica de imágenes a partir de consultas en neerlandés.
- Embeddings de imagen y de texto compatibles con el ecosistema `sentence-transformers`.
- Capacidad multilingüe limitada: solo neerlandés; el vocabulario recortado elimina tokens de otros idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en neerlandés: etiquetar catálogos de productos o archivos fotográficos con etiquetas candidatas en neerlandés usando el pipeline `zero-shot-image-classification`.
- Búsqueda multimodal en neerlandés: indexar imágenes con embeddings y recuperarlas mediante consultas textuales en neerlandés usando `SentenceTransformer.encode` y `similarity`.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en neerlandés con un modelo de 191,8 M de parámetros que cabe en memoria reducida.
- Organización de archivos multimedia: agrupar imágenes por similitud semántica en flujos de gestión documental para organizaciones neerlandófonas.
- Filtrado de datasets: usar la similitud imagen-texto para depurar o etiquetar conjuntos de datos con descripciones en neerlandés.
- Despliegue en entornos con recursos limitados: al ser un 48,97 % más pequeño que el original, es adecuado para servicios en contenedores con poca memoria o para inferencia en CPU.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones de producto en neerlandés para ranking de catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 191,8 M de parámetros y el repositorio ocupa 0,8 GB; en precisión completa (fp32) requiere aproximadamente 0,8 GB de pesos, y en fp16/bf16 alrededor de 0,4 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 2 GB o más de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no son habituales para modelos de embeddings de este tipo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-nld-16384 | 191,8 M | 16.384 | Neerlandés | Apache 2.0 | No disponible |
| google/siglip2-base-patch16-512 | 375,8 M | 256.000 | Multilingüe | Apache 2.0 | No disponible |
| SigLIP 2 base (otras variantes recortadas) | No disponible | No disponible | Según recorte | Apache 2.0 | No disponible |

El modelo recortado reduce parámetros y vocabulario respecto al original de Google, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens elimina tokens de otros idiomas; el rendimiento fuera del neerlandés puede degradarse notablemente.
- Solo se declara soporte para neerlandés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un modelo de embeddings y clasificación, no genera texto ni razona; no debe usarse para tareas generativas.
- No se han publicado benchmarks que verifiquen que el rendimiento se mantiene respecto al modelo original tras el recorte.
- Riesgo de alucinación no aplica en sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas si las etiquetas candidatas no cubren bien el contenido de la imagen.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google.
- El modelo tiene pocas descargas (20) y ningún like en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- No se documentan cuantizaciones publicadas ni requisitos de contexto de texto; la longitud máxima de secuencia debe consultarse en la documentación de SigLIP 2.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-nld-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
