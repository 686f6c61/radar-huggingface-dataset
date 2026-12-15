# alphaedge-ai/siglip2-so400m-patch16-512-kaz-32768

## Resumen

`siglip2-so400m-patch16-512-kaz-32768` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai`. El ajuste consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, conservando unicamente los tokens relevantes para el kazajo (codigo de idioma `kk`). El resultado es un modelo un 22,63 % mas pequeno en parametros (879.392.434 frente a 1.136.555.698) y con una huella de memoria notablemente inferior.

El modelo mantiene la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud texto-imagen mediante embeddings. Es relevante para despliegues en kazajo donde el coste de almacenamiento y de inferencia importa, ya que elimina el 87,20 % de las entradas del vocabulario sin cambiar la arquitectura del encoder. La contrapartida es que el rendimiento fuera del kazajo puede degradarse, porque los tokens eliminados no estan disponibles para otros idiomas.

La ficha se apoya en los metadatos del Hub y en la model card del autor; no se han publicado curvas de evaluacion ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje basado en transformer, variante so400m, patch 16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `quantized` del Hub indica relacion con el modelo base, no un formato de cuantizacion concreto) |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Vocabulario | 32.768 tokens (frente a 256.000 del original) |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Dataset de mineria | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-so400m-patch16-512`: un encoder de vision con parches de 16x16 a resolucion 512 y un encoder de texto acoplado mediante una funcion de perdida sigmoidea, disenado para producir embeddings alineados de imagen y texto. No se ha reentrenado la red desde cero; el proceso aplicado es el de *trimming* descrito en el blog de Hugging Face, que reduce el vocabulario del tokenizador y recorta las filas correspondientes de la matriz de embeddings.

La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el kazajo, de modo que el vocabulario final de 32.768 entradas cubre los tokens mas frecuentes en ese idioma. El recorte supone una reduccion del 87,20 % en el vocabulario y del 22,63 % en el numero total de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento original de SigLIP 2 ni sobre si hubo etapas de ajuste adicionales posteriores al recorte.

## Capacidades

- Clasificacion de imagenes zero-shot: el modelo puntua etiquetas candidatas en kazajo para una imagen dada.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `SentenceTransformer`, utiles para busqueda y recuperacion multimodal.
- Representaciones densas de imagen y texto alineadas en un espacio comun.
- Soporte de inferencia mediante `transformers` (`pipeline` de `zero-shot-image-classification`) y `sentence-transformers`.
- Capacidad multilingue limitada: el vocabulario recortado esta optimizado para kazajo; el rendimiento en otros idiomas no esta garantizado.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni modo de pensamiento: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en kazajo: etiquetar fotos de producto, documentos escaneados o imagenes de archivo con un conjunto cerrado de categorias escritas en kazajo, usando el pipeline zero-shot sin necesidad de entrenamiento adicional.
- Busqueda multimodal en kazajo: indexar un catalogo de imagenes con embeddings del modelo y recuperar imagenes a partir de consultas textuales en kazajo mediante similitud coseno.
- Moderacion de contenido visual: puntuar imagenes frente a etiquetas de politicas en kazajo para filtrar contenido no deseado en plataformas orientadas a ese idioma.
- Organizacion de archivos y bibliotecas: agrupar automaticamente imagenes por tematica comparando sus embeddings con descripciones textuales en kazajo.
- Accesibilidad y descripcion asistida: asociar imagenes a etiquetas o frases cortas en kazajo para generar alternativas textuales basicas en interfaces.
- Despliegue en entornos con recursos limitados: al ser un 22,63 % mas pequeno que el modelo base, es adecuado para servir en infraestructura con VRAM o almacenamiento restringidos donde el SigLIP 2 completo no cabe con holgura.
- Filtrado de datasets: usar la similitud texto-imagen para depurar corpus multimodales en kazajo antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo recortado "deberia comportarse de forma similar" al original, sin cifras de evaluacion que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 879 millones de parametros, la inferencia en fp32 ronda los 3,5 GB de pesos y en fp16/bf16 aproximadamente 1,8 GB, a lo que hay que sumar la memoria de activaciones y del encoder de vision a 512x512.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo con al menos 4-6 GB de VRAM en fp16, y para GPU de datacenter (A100, H100) en despliegues por lotes.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas en fp16, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son el objetivo natural de un encoder de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-kaz-32768 | 879.392.434 | 32.768 | no disponible | Apache 2.0 | Recorte para kazajo, 22,63 % menos parametros |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | no disponible | Apache 2.0 | Modelo base original, multilingue |
| Otros recortes de SigLIP 2 por idioma | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | No hay datos en la informacion proporcionada |

La comparativa se limita al modelo base porque no se han facilitado datos de otros recortes ni de alternativas comparables en kazajo.

## Limitaciones y advertencias

- Rendimiento degradado fuera del kazajo: los tokens eliminados del vocabulario no estan disponibles, por lo que el modelo puede fallar en otros idiomas.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en etiquetas ambiguas o fuera de dominio.
- Sesgos: no se documentan sesgos especificos; al heredar el modelo base y el corpus de mineria, puede arrastrar sesgos de representacion de fineweb-2.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las condiciones del modelo base y del dataset de mineria.
- Caveat de produccion: la afirmacion de que el rendimiento es similar al original no esta respaldada por evaluaciones publicadas; se recomienda validar con un conjunto propio en kazajo antes de desplegar.
- El tag `quantized` del Hub refleja la relacion con el modelo base, no un formato de cuantizacion listo para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kaz-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
