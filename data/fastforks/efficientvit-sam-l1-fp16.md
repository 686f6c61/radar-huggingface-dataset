# fastforks/efficientvit-sam-l1-fp16

## Resumen

efficientvit-sam-l1-fp16 es una conversión a precisión float16 del modelo EfficientViT-SAM L1, un sistema de segmentación de imágenes guiada por prompts desarrollado originalmente por el MIT HAN Lab. Esta versión concreta la publica el usuario fastforks, que no está afiliado a los autores originales, y aplica un plegado de capas BatchNorm sobre las capas convolucionales y lineales previas, seguido de una conversión selectiva a float16 sin reentrenamiento. El resultado reduce el peso del checkpoint de 190,9 MB a 140,3 MB.

El modelo resuelve el problema de la segmentación interactiva: dado un prompt (puntos, cajas o máscaras de baja resolución), genera máscaras de segmentación de alta calidad. EfficientViT-SAM es una variante de Segment Anything Model (SAM) que sustituye el codificador de imagen ViT por una arquitectura EfficientViT, mucho más ligera computacionalmente, manteniendo el decodificador de máscaras y el codificador de prompts del SAM original.

La relevancia de esta ficha radica en que se trata de un artefacto de pesos empaquetado para el ecosistema fastforks, no de un modelo nuevo. La conversión preserva la semántica numérica de las capas que el runner de fastforks ejecuta en float32 y solo convierte a float16 aquellas que no sufren degradación significativa, lo que la hace útil para despliegues con restricciones de memoria sin sacrificar fidelidad en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (codificador de imagen) + prompt encoder + mask decoder, estilo SAM |
| Parametros totales | no disponible (checkpoint de 140,3 MB en fp16; el original float32 es de 190,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no usa contexto textual) |
| Tipos de cuantizacion | float16 con capas selectivas retenidas en float32; BatchNorm plegado |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con tensores float32) |

## Arquitectura y entrenamiento

El modelo base EfficientViT-SAM combina un codificador de imagen EfficientViT con el codificador de prompts y el decodificador de máscaras del SAM original. EfficientViT emplea bloques con atención lineal, convoluciones depthwise y módulos de contexto local/global, lo que reduce drásticamente el coste computacional frente al ViT de SAM. La variante L1 corresponde a uno de los tamaños de la familia L (large), con 50 capas BatchNorm identificadas en el proceso de plegado.

Esta conversión no implica reentrenamiento. El proceso aplica primero un plegado de BatchNorm en float32 sobre las capas convolucionales y lineales precedentes, con la fórmula estándar w' = w · gamma / sqrt(var + eps), b' = (b − mean) · gamma / sqrt(var + eps) + beta. Después convierte a float16 solo 16 de los 315 tensores de punto flotante; el resto se mantiene en float32 porque corresponde a estadísticas de normalización, embeddings, tensores 0-d/1-d, matrices que float16 alteraría de forma notable (|x| > 65504 o error relativo > 1e-3) o tensores que el runner de fastforks computa en float32 (neck, mask_decoder, prompt_encoder y varias etapas del backbone). El script de conversión verifica que los plegados dejan cada tensor bit-idéntico en los modos portable y kernels del runner.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas delimitadoras y máscaras de baja resolución.
- Generación de máscaras de alta calidad para objetos individuales o múltiples.
- Segmentación automática de todo lo visible en una imagen (modo "everything") cuando se combina con muestreo de prompts.
- Segmentación interactiva iterativa: el usuario refina la máscara añadiendo puntos positivos o negativos.
- No soporta tool calling ni function calling: es un modelo puramente visual.
- No soporta agentes ni razonamiento multi-paso textual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión descriptiva, audio ni otras modalidades.

## Casos de uso

- Edición fotográfica asistida: el usuario hace clic sobre un objeto y el modelo devuelve una máscara precisa que se usa para recortar, reemplazar fondo o aplicar ajustes locales en herramientas de retoque.
- Anotación de datasets de visión: acelerar el etiquetado semiautomático de imágenes en proyectos de detección o segmentación, con el modelo generando máscaras candidatas que un humano valida o corrige con prompts adicionales.
- Segmentación médica asistida: delimitar estructuras en imágenes (por ejemplo, órganos o lesiones) a partir de cajas o puntos aportados por el especialista, reduciendo el tiempo de delineado manual.
- Robótica y manipulación: identificar y aislar objetos sobre una mesa a partir de un punto o caja para planificar agarres, aprovechando el bajo coste del codificador EfficientViT en hardware embebido.
- Análisis de imágenes satelitales o de dron: extraer máscaras de edificios, cultivos o masas de agua con prompts por cajas, en pipelines que procesan muchas imágenes por lote.
- Preprocesado en sistemas de realidad aumentada: separar personas u objetos del fondo en tiempo real para composición de capas, gracias a la eficiencia del codificador y al menor peso del checkpoint fp16.
- Control de calidad industrial: segmentar defectos o piezas en imágenes de inspección con prompts de caja para aislar regiones de interés antes de la clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 140,3 MB; con activaciones y buffers de inferencia, el consumo típico se sitúa en el rango de 1 a 3 GB, aunque no se dispone de una cifra medida en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo es lo bastante pequeño para ejecutarse en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: el ecosistema fastforks (runner propio con modos portable y kernels); al ser un safetensors con nombres y formas preservados, puede cargarse con PyTorch estándar adaptando el mapeo de claves. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientvit-sam-l1-fp16 | 140,3 MB (fp16 mixto) | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (L1 original) | 190,9 MB (float32) | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (MIT HAN Lab) |
| Segment Anything (SAM) ViT-H | ~2,4 GB | no aplica | Segmentación promptable | Apache-2.0 | Meta AI |
| MobileSAM | ~40 MB | no aplica | Segmentación promptable | Apache-2.0 | Repositorio académico |

La comparativa se basa en datos públicos de tamaño y licencia; no se dispone de métricas de rendimiento comparadas en la información proporcionada. EfficientViT-SAM L1 se sitúa entre MobileSAM (más ligero) y SAM ViT-H (más pesado), ofreciendo un equilibrio entre coste y calidad de máscara.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto, por lo que no admite prompts en lenguaje natural ni tareas de generación.
- La conversión a float16 es selectiva: 299 de los 315 tensores de punto flotante permanecen en float32, de modo que el ahorro de memoria es moderado (un 26,5 % menos de tamaño) y no equivale a una cuantización agresiva.
- El plegado de BatchNorm elimina esas capas del checkpoint; cargar los pesos en un runner que espere la arquitectura original sin plegar requiere reinsertar las estadísticas listadas en los metadatos `fastforks_folded_bn`.
- fastforks no está afiliado a los autores originales; la reproducibilidad depende de la versión del runner y del commit indicado.
- Riesgo de máscaras imprecisas en objetos muy pequeños, oclusivos o con bordes poco definidos, inherente a la familia SAM.
- Sesgos heredados del dataset de entrenamiento del modelo base (SA-1B y datos propios de EfficientViT-SAM), no documentados en esta conversión.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se han publicado evaluaciones de esta conversión concreta; la fidelidad numérica se limita a la verificación de bit-identidad de los plegados en el runner de fastforks.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-l1-fp16
- Modelo base: https://huggingface.co/mit-han-lab/efficientvit-sam
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Commit de referencia: https://github.com/kleinicke/fastforks/commit/2d336cac46fc4adf2f242c197ff615e1a09e6a71
