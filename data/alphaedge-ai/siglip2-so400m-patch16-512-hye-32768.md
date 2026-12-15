# alphaedge-ai/siglip2-so400m-patch16-512-hye-32768

## Resumen

`siglip2-so400m-patch16-512-hye-32768` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por alphaedge-ai y optimizada para el idioma armenio (codigo `hy`). El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero de parametros un 22,63% (de 1.136.555.698 a 879.392.434) y reduce la huella de memoria, manteniendo un comportamiento esperado cercano al del modelo original en tareas de correspondencia imagen-texto en armenio.

La reduccion de vocabulario se realizo mediante la tecnica de trimming documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del armenio. El resultado es un modelo de la familia SigLIP 2 (arquitectura de encoder dual imagen-texto) con licencia Apache 2.0, empaquetado en formato safetensors y consumible a traves de `sentence-transformers` o del pipeline de `transformers` para clasificacion de imagenes zero-shot.

Su relevancia radica en que permite desplegar un encoder multimodal SigLIP 2 con un footprint notablemente menor en entornos centrados en armenio, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual imagen-texto, patches de 16x16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`, un encoder vision-lenguaje de tipo dual (dos torres: vision y texto) con patch size de 16x16 y resolucion de entrada de 512. SigLIP 2 introduce mejoras sobre SigLIP en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

El proceso de adaptacion consiste en un trimming de vocabulario: se parte de los 256.000 tokens del tokenizer original y se seleccionan 32.768 tokens relevantes para el armenio, identificados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Esto elimina el 87,20% del vocabulario y reduce el numero de parametros del modelo en un 22,63%. No se documenta en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o solo recorte de pesos; la model card indica que el modelo recortado deberia rendir de forma similar al original en armenio, pero puede degradarse en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en armenio.
- Generacion de embeddings de imagen y de texto para calculo de similitud imagen-texto (via `sentence-transformers`).
- Recuperacion y matching multimodal (image-text similarity) dentro del dominio del armenio.
- Capacidad multilingue limitada: solo armenio (`hy`) de forma fiable; otros idiomas pueden degradarse por el recorte de vocabulario.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni modo thinking.
- No se documentan capacidades de vision densa (segmentacion, deteccion) ni audio.

## Casos de uso

- Clasificacion automatica de imagenes con etiquetas en armenio: usar el pipeline `zero-shot-image-classification` pasando una imagen y una lista de etiquetas candidatas en armenio; adecuado por su entrenamiento en ese idioma y su menor footprint.
- Busqueda multimodal en armenio: indexar embeddings de imagenes y textos con `SentenceTransformer.encode` y recuperar por similitud coseno, aprovechando la reduccion de memoria del modelo recortado.
- Moderacion de contenido visual con categorias en armenio: clasificar imagenes entrantes contra un conjunto de etiquetas definidas por el operador, sin necesidad de reentrenamiento.
- Organizacion de catalogos y archivos fotograficos: etiquetado zero-shot de imagenes con vocabulario armenio para sistemas de gestion documental o bibliotecas.
- Filtrado de datasets para proyectos de IA en armenio: usar similitud imagen-texto para depurar pares imagen-descripcion en corpus armenios.
- Despliegue en entornos con recursos limitados: al ser un 22,63% mas pequeno que el original, encaja mejor en servidores con VRAM reducida o en inferencia por lotes de gran volumen.
- Prototipado rapido de sistemas de recomendacion visual: calcular embeddings de imagenes y descripciones en armenio para sugerir contenido relacionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 879 millones de parametros en fp32 se situa en torno a 3,5 GB de pesos, y en fp16/bf16 en torno a 1,8 GB (estimacion a partir del numero de parametros, no confirmada en la model card).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en fp16.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-hye-32768 | 879.392.434 | no disponible | armenio (`hy`) | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| google/siglip2-so400m-patch16-512 (vocabulario completo) | 1.136.555.698 | no disponible | multilingue | no disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base original, del que este es una version recortada. No se dispone de datos de rendimiento comparativo ni de otros modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en armenio; el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas en zero-shot fuera del dominio armenio.
- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento, codigo ni matematicas.
- La model card no documenta si hubo reentrenamiento tras el trimming; el rendimiento real en armenio no esta verificado con benchmarks publicados.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base `google/siglip2-so400m-patch16-512` (no disponible en la informacion).
- El modelo tiene muy pocas descargas (30) y ningun like, lo que sugiere poca validacion comunitaria.
- Fecha de creacion y actualizacion en el Hub (2026) indica un modelo reciente y poco probado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-hye-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
