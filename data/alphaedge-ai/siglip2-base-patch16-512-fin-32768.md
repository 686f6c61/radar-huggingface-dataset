# alphaedge-ai/siglip2-base-patch16-512-fin-32768

## Resumen

`siglip2-base-patch16-512-fin-32768` es una version podada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, publicada por el usuario alphaedge-ai y especializada en finlandes. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que elimina el 87,20% de las entradas del vocabulario y reduce el numero de parametros de 375.823.874 a 204.381.698, un 45,62% menos. El resultado es un checkpoint mucho mas ligero en memoria, pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en finlandes.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente utiles en finlandes y descartar el resto. El modelo hereda la arquitectura SigLIP 2 base con parches de 16x16 y resolucion de 512 pixeles, y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia practica es acotada pero clara: para aplicaciones en finlandes que necesitan un codificador multimodal compacto, este checkpoint ofrece una huella de memoria notablemente menor que el original sin cambiar la interfaz de uso (pipeline de transformers o sentence-transformers). Para cualquier otro idioma, el rendimiento se degrada porque los tokens no finlandeses fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje tipo transformer, patch 16, resolucion 512) |
| Parametros totales | 204.381.698 (original: 375.823.874) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,8 GB |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Libreria | sentence-transformers / transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-512`, un codificador SigLIP 2 con dos torres (vision y texto) entrenado con la funcion de perdida sigmoide de SigLIP 2, que mejora la comprension semantica, la localizacion y las caracteristicas densas respecto a SigLIP 1. La torre de vision procesa imagenes de 512x512 divididas en parches de 16x16; la torre de texto es un transformer que proyecta las etiquetas o frases a un espacio de embeddings compartido con las imagenes.

Sobre ese checkpoint base, alphaedge-ai aplico trimming: se minaron 200.000 textos en finlandes del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original de 256.000 aparecen realmente en el idioma objetivo. Los tokens no utilizados se eliminaron, y las matrices de embedding de la torre de texto se recortaron en consecuencia. No se indica en la model card si hubo reentrenamiento adicional tras la poda, ni datos sobre RLHF o DPO; el metodo descrito es puramente de reduccion de vocabulario y pesos asociados.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas arbitrarias en finlandes.
- Calculo de embeddings de imagen y de texto en un espacio compartido para similitud texto-imagen.
- Recuperacion de imagenes a partir de consultas textuales en finlandes (text-to-image retrieval).
- Deteccion y localizacion de objetos mediante etiquetas candidatas (heredado de SigLIP 2).
- Caracteristicas densas para tareas de segmentacion o grounding (heredado de SigLIP 2).
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No soporta tool calling ni flujos de agentes.
- Capacidad multilingue limitada al finlandes: el vocabulario podado elimina tokens de otros idiomas.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos finlandeses: dado un conjunto de etiquetas en finlandes (por ejemplo, categorias de producto), el modelo asigna la etiqueta mas probable a cada imagen sin necesidad de entrenamiento adicional, gracias a su pipeline zero-shot.
- Moderacion de contenido visual: definir etiquetas en finlandes como "contenido violento", "desnudo", "texto ofensivo" y clasificar imagenes entrantes; la reduccion de tamano permite desplegarlo en infraestructura modesta.
- Busqueda semantica de imagenes en archivos finlandeses: generar embeddings de imagen y de consultas textuales en finlandes y ordenar por similitud coseno, usando la API de sentence-transformers.
- Organizacion de archivos fotograficos personales o corporativos: etiquetar automaticamente fotos con categorias en finlandes y construir indices de busqueda por texto.
- Clasificacion de imagenes medicas o industriales con etiquetas en finlandes: el modelo sirve como base zero-shot o como extractor de caracteristicas para un clasificador ligero posterior.
- Sistemas de recomendacion visual: calcular similitud entre imagenes de productos y descripciones textuales en finlandes para sugerir articulos relacionados.
- Filtrado de datasets: usar el modelo para etiquetar o depurar grandes colecciones de imagenes con etiquetas en finlandes antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de MMLU, ImageNet zero-shot, COCO retrieval ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos (204 millones de parametros x 4 bytes), mas overhead de activaciones; en fp16/bf16, alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, RTX 4060, T4, L4, A10, A100, H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline zero-shot-image-classification), sentence-transformers, y exportacion a ONNX o TensorRT para produccion; no se han publicado variantes GGUF ni soporte nativo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-fin-32768` | 204.381.698 | 32.768 | finlandes | Apache 2.0 | Embeddings y zero-shot |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | Embeddings y zero-shot |
| SigLIP 2 base (otras podas por idioma) | variable | variable | idioma especifico | Apache 2.0 | Embeddings y zero-shot |

La ventaja del modelo podado es el menor consumo de memoria (45,62% menos parametros) y un vocabulario ajustado al finlandes; la desventaja es la perdida de capacidad multilingue y la ausencia de benchmarks publicados que confirmen la equivalencia de rendimiento frente al original. Para aplicaciones fuera del finlandes, el modelo original de Google es la opcion recomendada.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens no finlandeses: el rendimiento en otros idiomas puede degradarse gravemente.
- No se han publicado benchmarks que validen la equivalencia de rendimiento con el modelo original; la afirmacion de la model card es una expectativa, no un dato medido.
- Riesgo de sesgos heredados del checkpoint base SigLIP 2 y de los datos de minado (fineweb-2): posibles sesgos de genero, raza o cultura en las etiquetas.
- Al ser un modelo de embeddings y clasificacion, no genera texto; no debe usarse para tareas generativas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del dataset de minado.
- El modelo tiene muy pocas descargas (25) y ningun like en el Hub: no hay evidencia comunitaria de validacion en produccion.
- No hay variantes cuantizadas publicadas (GGUF, ONNX) en la informacion disponible, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fin-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
