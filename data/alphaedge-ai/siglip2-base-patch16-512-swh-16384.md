# alphaedge-ai/siglip2-base-patch16-512-swh-16384

## Resumen

`siglip2-base-patch16-512-swh-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador original de 256.000 a 16.384 tokens (un 93,60 % menos) para optimizarlo en suajili (código de idioma `swh`), lo que rebaja el número de parámetros de 375.823.874 a 191.798.786 (un 48,97 % menos) y el tamaño del repositorio a unos 0,8 GB.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, minando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en suajili y eliminar el resto del vocabulario. El resultado es un modelo de clasificación de imágenes de cero disparos (zero-shot image classification) y de similitud texto-imagen, pensado para despliegues con restricciones de memoria en contextos de habla suajili.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario para modelos multimodales: mantiene la arquitectura SigLIP 2 y la licencia Apache 2.0 del original, pero reduce drásticamente el coste de almacenamiento y de cálculo del tokenizador y de la capa de proyección textual, a cambio de perder cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con patch embedding de 16x16 y resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se documentan formatos) |
| Idiomas soportados | suajili (`swh`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de visión con parches de 16x16 a resolución 512 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea (SigLIP) para alinear representaciones imagen-texto. La innovación de esta versión no está en la arquitectura, sino en la reducción del vocabulario: se eliminaron 239.616 tokens del tokenizador original (de 256.000 a 16.384), lo que reduce el tamaño de la matriz de embeddings textuales y, con ello, el total de parámetros en un 48,97 %.

El proceso de selección de tokens se basó en el minado de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, orientado al suajili. No se documentan en la información disponible datos sobre reentrenamiento adicional, ajuste fino, RLHF/DPO ni composición detallada del dataset de entrenamiento original de SigLIP 2. El modelo se distribuye a través de la librería `sentence-transformers` y es compatible con el pipeline `zero-shot-image-classification` de Transformers.

## Capacidades

- Clasificación de imágenes de cero disparos (zero-shot image classification) con etiquetas candidatas en suajili.
- Cálculo de similitud texto-imagen mediante embeddings (encode de imágenes y textos, y función `similarity` de sentence-transformers).
- Generación de embeddings multimodales alineados para búsqueda y recuperación imagen-texto.
- Capacidades multilingües limitadas al suajili: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del suajili puede degradarse.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa; es un codificador, no un modelo generativo.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en suajili: el modelo permite etiquetar imágenes con categorías descritas en suajili sin entrenamiento específico, usando el pipeline `zero-shot-image-classification` con una lista de etiquetas candidatas.
- Búsqueda y recuperación imagen-texto en suajili: mediante sentence-transformers se generan embeddings de imágenes y textos y se calcula la similitud, lo que sirve para motores de búsqueda visual en aplicaciones de habla suajili.
- Moderación de contenido visual con etiquetas en suajili: se pueden definir categorías de contenido sensible en suajili y clasificar imágenes entrantes con cero disparos.
- Sistemas de accesibilidad y descripción de imágenes en suajili: el modelo puede puntuar descripciones candidatas en suajili para seleccionar la más adecuada a una imagen, integrándose en pipelines de generación de texto alternativo.
- Organización de archivos fotográficos en entornos con recursos limitados: al reducir el tamaño a unos 0,8 GB, el modelo puede desplegarse en dispositivos con poca memoria para indexar y clasificar imágenes localmente.
- Investigación en compresión de modelos multimodales: sirve como referencia reproducible para evaluar el impacto del trimming de vocabulario en tareas de alineación imagen-texto en idiomas de bajos recursos.
- Clasificación de productos en comercio electrónico local: permite etiquetar imágenes de productos con categorías en suajili sin reentrenamiento, usando etiquetas candidatas definidas por el negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191.798.786 parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,77 GB de pesos, y en fp16/bf16 alrededor de 0,38 GB, a lo que hay que sumar la memoria de activaciones y del codificador de visión.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM libre, aunque no se documenta una cifra oficial.
- Opciones de despliegue: pipeline de Transformers (`zero-shot-image-classification`), librería `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-swh-16384` | 191.798.786 | no disponible | suajili | apache-2.0 | Versión podada del SigLIP 2 base; vocabulario de 16.384 tokens |
| `google/siglip2-base-patch16-512` | 375.823.874 | no disponible | multilingüe | apache-2.0 | Modelo base original; vocabulario de 256.000 tokens |
| `google/siglip2-base-patch16-256` | no disponible | no disponible | multilingüe | apache-2.0 | Variante SigLIP 2 con resolución 256; no confirmada en la información disponible |
| `google/siglip-base-patch16-224` | no disponible | no disponible | multilingüe | apache-2.0 | Generación anterior SigLIP; no confirmada en la información disponible |

La comparativa se limita al modelo base y a variantes de la familia SigLIP; no se dispone de datos de benchmarks para comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens no frecuentes en suajili, por lo que el rendimiento en otros idiomas puede degradarse notablemente; la model card advierte explícitamente de ello.
- Riesgo de alucinación y errores de clasificación en etiquetas fuera del dominio suajili o con vocabulario técnico no representado en los 16.384 tokens.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; al derivar de SigLIP 2, hereda los sesgos del modelo base y de los datos de entrenamiento originales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de minado pueden tener sus propias condiciones que conviene revisar.
- Es un codificador de alineación imagen-texto, no un modelo generativo: no debe usarse para generación de texto, razonamiento ni tareas de agente.
- No se documentan requisitos de contexto ni límites de longitud de texto; la información disponible no permite confirmar el máximo de tokens de entrada.
- El modelo tiene muy pocas descargas (7) y ningún like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-swh-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
