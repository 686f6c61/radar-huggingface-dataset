# alphaedge-ai/siglip2-large-patch16-512-ydd-32768

## Resumen

`siglip2-large-patch16-512-ydd-32768` es una version podada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, concretamente del checkpoint `google/siglip2-large-patch16-512`, adaptada por alphaedge-ai para el idioma yiddish (codigo ISO 639-3 `ydd`). El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que se traduce en una rebaja del 87,20% en el tamano del vocabulario y del 25,91% en el numero total de parametros (de 882.313.218 a 653.723.650). El resultado es un modelo un 25,91% mas pequeno y con menor huella de memoria, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen.

SigLIP 2 es una familia de codificadores vision-lenguaje de tipo contrastivo que sustituye la perdida sigmoidea por la softmax clasica de CLIP, mejorando el rendimiento en tareas de comprension semantica, localizacion y caracteristicas densas. La version podada mantiene la arquitectura del original (ViT-Large con patch de 16x16 y resolucion de 512x512) pero elimina los tokens del vocabulario poco frecuentes en yiddish, seleccionados mediante mineria sobre 125.061 textos del dataset `lbourdois/fineweb-2-trimming`.

La relevancia de este modelo radica en su eficiencia para un nicho linguistico poco cubierto: permite desplegar un codificador vision-lenguaje de calidad en entornos con recursos limitados para aplicaciones en yiddish, aunque sacrifica el rendimiento multilingue del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT-Large, patch 16x16, resolucion 512x512) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion, pero no se especifican variantes publicadas) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-large-patch16-512`: un codificador de vision ViT-Large con parches de 16x16 a resolucion 512x512 y un codificador de texto, entrenados de forma contrastiva con la funcion de perdida sigmoidea de SigLIP. SigLIP 2 introduce mejoras sobre SigLIP original en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

El proceso de trimming consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, conservando los mas frecuentes en yiddish. Para ello se minaron 125.061 textos del dataset `lbourdois/fineweb-2-trimming`. Tras la poda, los embeddings de tokens eliminados se descartan y el modelo se ajusta (o se mantiene) con el vocabulario reducido. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion exacta del dataset de ajuste ni si hubo RLHF/DPO (en un modelo contrastivo no aplica habitualmente). Tampoco se detalla si se realizo un fine-tuning posterior a la poda o si solo se recorto el vocabulario.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en yiddish.
- Similitud texto-imagen (embeddings conjuntos) mediante `sentence-transformers`.
- Generacion de embeddings de imagen y de texto para busqueda y recuperacion multimodal.
- Comprension semantica y localizacion de objetos (heredadas de SigLIP 2).
- Capacidades multilingues limitadas al yiddish tras la poda; el rendimiento en otros idiomas puede degradarse.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de texto).
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificacion automatica de imagenes en yiddish: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en yiddish para categorizar imagenes sin entrenamiento especifico, aprovechando el vocabulario podado para reducir latencia y memoria.
- Busqueda multimodal en yiddish: generar embeddings de imagenes y textos con `SentenceTransformer` para construir un indice vectorial y recuperar imagenes a partir de consultas en yiddish.
- Moderacion de contenido visual con etiquetas en yiddish: clasificar imagenes en categorias predefinidas (por ejemplo, contenido sensible) usando zero-shot, con un modelo mas ligero que el original.
- Organizacion de archivos fotograficos: etiquetar automaticamente imagenes con descripciones en yiddish para facilitar la busqueda y el archivado.
- Sistemas de recomendacion visual: calcular similitudes entre imagenes y descripciones en yiddish para sugerir productos o contenidos.
- Accesibilidad: generar descripciones o etiquetas en yiddish para imagenes en aplicaciones de lectura asistida.
- Investigacion linguistica: estudiar el impacto del trimming en un idioma de bajos recursos como el yiddish, comparando el rendimiento con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 653,7 millones de parametros; en precision FP16/BF16 requiere aproximadamente 1,3 GB solo para pesos, mas overhead de activaciones y el codificador de texto. En cuantizacion de 8 bits, alrededor de 0,65 GB; en 4 bits, unos 0,33 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; RTX 3060, RTX 4090, A100, H100 son suficientes. El modelo cabe en GPU de consumo.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo (es un codificador, no un modelo generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-ydd-32768` | 653,7 M | no disponible | yiddish | Apache 2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` (original) | 882,3 M | no disponible | multilingue | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | no disponible | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo podado es un 25,91% mas pequeno que el original y esta especializado en yiddish, pero pierde cobertura multilingue. El modelo base de SigLIP 2 es la alternativa natural si se necesita soporte para varios idiomas.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en yiddish; el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado benchmarks que confirmen que el rendimiento en yiddish sea equivalente al del modelo original.
- Riesgo de alucinacion: al ser un modelo contrastivo, no genera texto, pero las clasificaciones zero-shot pueden ser erroneas si las etiquetas no estan bien alineadas con el vocabulario podado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- No se especifican requisitos de contexto ni limitaciones de longitud de texto; el modelo esta pensado para textos cortos (etiquetas o descripciones).
- El modelo tiene muy pocas descargas (12) y ningun like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-ydd-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
