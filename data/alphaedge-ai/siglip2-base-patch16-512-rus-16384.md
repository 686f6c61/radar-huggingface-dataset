# alphaedge-ai/siglip2-base-patch16-512-rus-16384

## Resumen

`siglip2-base-patch16-512-rus-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384, lo que recorta el numero total de parametros de 375.823.874 a 191.798.786 (un 48,97 % menos) y deja el repositorio en 0,8 GB. El objetivo es disponer de un SigLIP 2 base con una huella de memoria mucho menor para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en ruso.

La poda se realizo con el metodo *trimming* descrito en el blog de Hugging Face, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente utiles en ruso y eliminar el resto del vocabulario. El resultado conserva la arquitectura y los pesos del modelo base (relacion `base_model_relation: quantized`) pero pierde cobertura para idiomas distintos del ruso. Se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje basado en transformer, patch 16, resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de imagenes con parches de 16x16 a resolucion 512 y un codificador de texto acoplado mediante una funcion de perdida sigmoide (SigLIP). SigLIP 2, presentado en el paper arXiv:2502.14786, introduce mejoras de comprension semantica, localizacion y caracteristicas densas respecto al SigLIP original, y esta disenado como codificador multilingue.

El proceso de trimming no reentrena los pesos: se eliminan filas de la matriz de embeddings del tokenizador y del codificador de texto correspondientes a tokens poco frecuentes en ruso, y se reindexa el vocabulario a 16.384 entradas. La seleccion de tokens se hizo minando 200.000 textos en ruso del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento ni sobre si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base de Google y no se detallan en la model card de esta version podada.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en ruso mediante el pipeline `zero-shot-image-classification`.
- Calculo de embeddings de imagen y de texto, y similitud texto-imagen, mediante `sentence-transformers`.
- Recuperacion y ranking imagen-texto en ruso (image-text retrieval) gracias a los embeddings conjuntos.
- Codificacion de imagenes a resolucion 512 con parches de 16x16.
- Soporte de inferencia con Transformers y con sentence-transformers.
- Capacidad multilingue limitada: solo ruso de forma fiable; el resto de idiomas puede degradarse porque se eliminaron tokens.
- No dispone de generacion de texto, tool calling, modo agente ni capacidades de audio.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en ruso: el modelo permite asignar etiquetas candidatas escritas en ruso a imagenes sin entrenamiento especifico, usando el pipeline zero-shot; es adecuado porque el vocabulario podado esta optimizado para ese idioma y reduce el coste de memoria frente al SigLIP 2 base.
- Moderacion de contenido visual con etiquetas en ruso: se pueden definir categorias como contenido sensible o no deseado en ruso y puntuar imagenes entrantes; el modelo es ligero (191,8 M de parametros) y cabe en GPU de consumo.
- Busqueda multimodal en ruso: generando embeddings de imagen y de consultas de texto en ruso con sentence-transformers, se puede construir un indice vectorial para busqueda imagen-texto; la similitud coseno entre embeddings permite recuperar imagenes relevantes.
- Etiquetado de imagenes para datasets de entrenamiento: el modelo puede preetiquetar grandes volumenes de imagenes en ruso con etiquetas candidatas, acelerando la anotacion manual posterior; su tamano reducido permite procesar lotes grandes en una sola GPU.
- Organizacion de archivos fotograficos en ruso: clasificacion de imagenes por categorias definidas por el usuario en ruso (por ejemplo, documentos, paisajes, personas) sin reentrenamiento.
- Filtrado de imagenes en pipelines de datos: integrado en un pipeline de preprocesado, el modelo puede descartar o etiquetar imagenes segun categorias en ruso antes de alimentar otros sistemas; su huella de 0,8 GB facilita el despliegue en contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 191,8 M de parametros en fp32 se necesitan aproximadamente 0,8 GB de pesos; en fp16/bf16 alrededor de 0,4 GB, mas el overhead de activaciones y del codificador de imagen a 512x512.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida, aunque con mayor latencia).
- Opciones de despliegue: Transformers (`pipeline`), sentence-transformers, y servidores de inferencia compatibles con modelos de embedding (por ejemplo, TEI o vLLM para embeddings, si se adapta el formato). No se publican variantes GGUF, por lo que llama.cpp u Ollama no son opciones directas sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-rus-16384` | 191,8 M | 16.384 | ruso | Apache 2.0 | Version podada del SigLIP 2 base; 48,97 % menos de parametros |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingue | Apache 2.0 (segun modelo base) | Modelo original; mayor cobertura idiomatica y mas memoria |
| Otros SigLIP 2 podados por idioma | no disponible | no disponible | segun idioma | Apache 2.0 | Existen variantes de trimming para otros idiomas en el ecosistema, pero no se detallan en la informacion disponible |

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para ruso; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens de sus vocabularios.
- Al ser una poda de vocabulario sin reentrenamiento, puede perder precision en tareas que dependan de tokens poco frecuentes incluso en ruso.
- No se han publicado benchmarks que validen la degradacion real frente al modelo original; se recomienda evaluar en el dominio concreto antes de usarlo en produccion.
- Riesgo de sesgos heredados del modelo base SigLIP 2 y de los datos de minado (`fineweb-2-trimming`); no se documentan analisis de sesgo en esta version.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Google y del dataset de minado.
- El modelo no genera texto ni soporta tool calling; su uso se limita a embeddings y clasificacion zero-shot.
- El repo ocupa 0,8 GB y tiene muy pocas descargas (24) y 0 likes en el momento de la consulta; es un modelo de nicho sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-rus-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
