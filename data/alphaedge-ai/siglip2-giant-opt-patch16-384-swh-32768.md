# alphaedge-ai/siglip2-giant-opt-patch16-384-swh-32768

## Resumen

alphaedge-ai/siglip2-giant-opt-patch16-384-swh-32768 es una version podada (trimmed) del codificador vision-lenguaje google/siglip2-giant-opt-patch16-384, especializada en suajili (codigo de idioma swh). El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que elimina el 87,20% de las entradas lexicas y recorta el numero de parametros un 13,74%, pasando de 1.871.885.426 a 1.614.722.162 parametros. El autor del espacio es alphaedge-ai y la metodologia de trimming proviene del blog de Hugging Face de Loick Bourdois.

La relevancia de esta variante radica en su huella de memoria: al conservar solo los tokens utiles para suajili, el modelo puede desplegarse en entornos con menos VRAM manteniendo un comportamiento cercano al original en tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. La reduccion se calculo minando 200.000 textos del conjunto lbourdois/fineweb-2-trimming. El pipeline declarado es zero-shot-image-classification y la libreria sentence-transformers, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch16, resolucion 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | suajili (swh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base google/siglip2-giant-opt-patch16-384, un codificador vision-lenguaje con vision transformer de parches de 16x16 a 384 pixeles y un codificador de texto acoplado mediante funcion de perdida sigmoide. SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786 (Tschannen et al., 2025).

El proceso de trimming consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, conservando los mas frecuentes en suajili. Para determinar que tokens mantener se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. Tras el recorte se reajustan las matrices de embedding y de proyeccion de salida al nuevo tamano de vocabulario, de modo que el modelo resultante tiene 1.614.722.162 parametros frente a los 1.871.885.426 del original. No se especifica en la informacion disponible si hubo un reentrenamiento posterior del resto de pesos ni detalles de RLHF o DPO.

## Capacidades

- Clasificacion de imagenes zero-shot: el pipeline declarado es zero-shot-image-classification, por lo que el modelo puntua etiquetas candidatas en suajili para una imagen dada.
- Similitud texto-imagen: mediante sentence-transformers se pueden calcular embeddings de imagenes y textos y su similitud coseno.
- Recuperacion multimodal: los embeddings permiten busqueda de imagenes por descripcion textual en suajili.
- Capacidades multilingues limitadas: solo suajili (swh) esta declarado; el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en suajili: dado un catalogo de etiquetas en suajili, el modelo asigna la mas probable a cada imagen, util en moderacion de contenido o etiquetado de archivos fotograficos para mercados de Africa Oriental.
- Busqueda visual por texto en suajili: indexar embeddings de imagenes y consultar con descripciones en suajili para recuperar resultados relevantes en un buscador interno o e-commerce.
- Organizacion de bibliotecas de imagenes: agrupar y etiquetar grandes volumenes de imagenes sin entrenamiento supervisado, aprovechando la naturaleza zero-shot.
- Filtrado de contenido en plataformas locales: detectar categorias de riesgo mediante etiquetas candidatas en suajili, con la ventaja de un modelo mas ligero que el original.
- Sistemas de recomendacion visual: calcular similitud entre imagenes de producto y descripciones en suajili para sugerir articulos relacionados.
- Prototipado de aplicaciones de accesibilidad: describir o clasificar imagenes para usuarios suajiliparlantes en entornos con recursos limitados de GPU gracias a la reduccion de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.614.722.162 parametros en fp16 se requieren aproximadamente 3,2 GB solo para pesos; en fp32 unos 6,5 GB. El tamano del repositorio es de 6,5 GB.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para fp16; A100, H100 o L4 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 o superiores; en tarjetas de 8 GB puede requerir cuantizacion o fp16 con cuidado de memoria.
- Opciones de despliegue: Transformers pipeline, sentence-transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-swh-32768 | 1.614.722.162 | 32.768 | suajili | Apache 2.0 | Version podada del base |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingue | Apache 2.0 | Modelo base original |
| google/siglip2-so400m-patch14-384 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Variante mas pequena de la familia SigLIP 2 |

## Limitaciones y advertencias

- Rendimiento degradado fuera de suajili: al eliminar tokens no frecuentes en el idioma seleccionado, el modelo puede comportarse mal con textos en otros idiomas.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al heredar el modelo base, puede arrastrar sesgos de los datos de entrenamiento originales.
- Riesgo de alucinacion: al ser un codificador y no un generador, el riesgo se traslada a clasificaciones erroneas o similitudes mal calibradas, especialmente con vocabulario reducido.
- Limitaciones de contexto: no se especifica longitud de contexto en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las obligaciones de la licencia del modelo base.
- Caveat de produccion: el modelo tiene 20 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; se recomienda evaluar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-swh-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
