# fastforks/ben2-fp16

## Resumen

ben2-fp16 es una conversión a float16 de BEN2 (Background Erase Network), un modelo especializado en matting de imagen (extracción de canal alfa o recorte de primer plano) desarrollado originalmente por Prama LLC (Meyer y Spruyt). El modelo base BEN2_Base resuelve el problema de separar el sujeto del fondo en imágenes con alta calidad de borde, una tarea distinta de la generación de texto: no es un modelo lingüístico ni un transformer generativo, sino una red de segmentación/matting de imágenes.

Esta ficha corresponde a la variante publicada por fastforks, que convierte los pesos originales en float32 a float16 sin reentrenamiento, reduciendo el tamaño del archivo de 380,6 MB a 193,1 MB. La conversión mantiene los nombres de claves, las formas de los tensores y los tensores enteros intactos, y conserva en float32 los tensores sensibles (estadísticas de normalización, embeddings de posición/token y tensores 0-d/1-d como sesgos y afines de normalización).

La relevancia de esta variante es práctica: permite cargar el modelo de matting con la mitad de peso en disco y memoria, con una verificación numérica que muestra diferencias despreciables frente al original. Está pensada para integrarse en el ecosistema fastforks (librería de utilidades de inferencia), aunque el archivo es un safetensors estándar utilizable fuera de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de matting de imagen BEN2_Base (no es un transformer de lenguaje; arquitectura concreta no detallada en la información disponible) |
| Parametros totales | no disponible (el repo pesa 193,1 MB en float16; el original float32, 380,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (conversión desde float32); 179 de 511 tensores de coma flotante en float16, el resto en float32 |
| Idiomas soportados | no aplica (procesa imágenes, no texto) |
| Licencia | MIT (Copyright (c) 2025 Prama LLC; conversión por los mantenedores de fastforks) |
| Formato de pesos | safetensors (`ben2-fp16.safetensors`, 193.078.176 bytes, SHA-256 `1541a280bae5d90f96bdce945fc2f5c5bba077c207e440aa824bbe669d221f6f`) |

## Arquitectura y entrenamiento

BEN2 (Background Erase Network) es un modelo de matting de imagen orientado a la eliminación de fondo y a la extracción de canal alfa. La información disponible no detalla la arquitectura interna (tipo de backbone, mecanismos de atención o diseño de decodificador), por lo que ese dato debe considerarse no disponible. Lo que sí se documenta es el proceso de conversión: fastforks transforma los pesos float32 del `model.safetensors` original en float16 mediante el script determinista `convert_fp16.py`, sin reentrenamiento ni modificación de la topología.

La conversión es selectiva. Se mantienen en float32 los tensores que float16 degradaría: 24 tensores identificados por nombre (estadísticas de normalización y embeddings de posición/token), 308 tensores 0-d/1-d (sesgos, afines de normalización y escalas) y cualquier matriz con valores absolutos superiores a 65504 o error relativo mayor que 1e-3 (ninguna en este archivo). Según la model card, el entrenamiento del modelo base utilizó el dataset DIS5K junto con datos propios de Prama LLC; no se especifican el número de tokens ni detalles de RLHF/DPO, que no aplican a esta tarea.

## Capacidades

- Matting de imagen: genera una máscara alfa (alpha matte) que separa el primer plano del fondo, con énfasis en la calidad de los bordes.
- Eliminación de fondo: uso directo para recortar sujetos y sustituir o eliminar el fondo en flujos de edición de imagen.
- Extracción de canal alfa: produce la transparencia necesaria para composición sobre nuevos fondos.
- Ejecución en dos modos de inferencia dentro de fastforks: `portable` y `kernels`, ambos verificados en la model card.
- Compatibilidad como safetensors estándar: puede cargarse con `load_state_dict`, que convierte los tensores float16 al dtype del modelo original.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente visual de matting.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera la máscara alfa del artículo para colocarlo sobre fondos blancos o de catálogo, aprovechando su especialización en bordes finos.
- Retrato y foto de estudio: separación del sujeto para composición sobre nuevos fondos, con la ventaja de que el modelo está entrenado específicamente para matting y no para segmentación genérica.
- Edición y postproducción de vídeo o imagen fija: generación de máscaras por fotograma o por imagen para pipelines de composición; el bajo peso en float16 (193 MB) facilita el despliegue en máquinas con recursos limitados.
- Automatización de catálogos de e-commerce: procesado por lotes de imágenes de producto para normalizar fondos, integrándose como paso de un pipeline de preprocesado.
- Herramientas de diseño gráfico y aplicaciones de consumo: integración en editores que necesiten recorte automático de sujetos, con la ventaja de una licencia MIT que permite uso comercial.
- Investigación en matting: uso como referencia o baseline al comparar técnicas de extracción de alfa, dado que los pesos son reproducibles y la conversión es determinista (mismo input, mismos bytes).

## Benchmarks y rendimiento

La model card no publica métricas de calidad de matting tipo SAD, MSE o Grad/Conn, sino una verificación numérica de la conversión frente al original. Se reproduce a continuación:

| Modo | Este archivo (media / máx. error) | Original (media / máx. error) | Cota | Este archivo vs original | Resultado |
|---|---|---|---|---|---|
| portable | 7e-06 / 6,3e-05 | 7e-06 / 6,3e-05 | 2,4e-05 / 0,00026 | idéntico | PASS |
| kernels | 1,5e-05 / 0,000159 | 1,4e-05 / 0,000147 | 2,4e-05 / 0,00026 | 4,49e-06 / 0,00197 | PASS |

La verificación se ejecutó en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07, comparando el alpha matte contra la salida de referencia almacenada. No se han publicado resultados de benchmarks de calidad (SAD, MSE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 193,1 MB en float16; la carga completa en memoria es del orden de unos pocos cientos de MB, muy por debajo de cualquier GPU moderna.
- GPU recomendadas: la verificación se realizó en una RTX 5060 Ti; cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente. Para producción a gran escala, GPU de datacenter (A100, H100, L4) aportan margen de sobra, aunque el modelo no las requiere.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM; también es viable en CPU para procesado por lotes no interactivo.
- Opciones de despliegue: la vía documentada es la librería fastforks (`fastforks.matting.load("ben2", weights=path)`); al ser un safetensors estándar, también puede cargarse con `load_state_dict` en el código de los autores. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de matting.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos de matting en la información proporcionada. Como referencia estructural, esta variante se compara con su propio modelo base:

| Modelo | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/ben2-fp16 | safetensors float16 | 193,1 MB | MIT | Hugging Face (fastforks) |
| PramaLLC/BEN2 | safetensors float32 | 380,6 MB | MIT | Hugging Face (Prama LLC) |

No se conocen en la información disponible alternativas de la misma categoría (matting de imagen) con las que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos ámbitos es un error de categoría.
- La información disponible no detalla sesgos del modelo de matting; al trabajar sobre imágenes, puede heredar sesgos de los datos de entrenamiento (DIS5K y datos propios de Prama LLC) en cuanto a tipos de sujetos, iluminación o composición.
- Riesgo de errores en bordes complejos (pelo, transparencias, objetos finos): no se documentan métricas de calidad que permitan acotarlo; conviene validar con imágenes representativas antes de producción.
- La conversión a float16 introduce diferencias numéricas mínimas (verificadas dentro de tolerancia), pero no se ha evaluado su impacto en un conjunto amplio de imágenes fuera del test de referencia.
- Licencia MIT: permite uso comercial, pero el copyright de los pesos permanece con Prama LLC; la conversión es de los mantenedores de fastforks. No se añaden restricciones adicionales conocidas.
- fastforks no usa este repo por defecto: la model card de `ben2` sigue apuntando al archivo float32 original, por lo que hay que indicar explícitamente la ruta de estos pesos.
- Al cargar con `load_state_dict`, los tensores float16 se convierten al dtype del modelo original; verificar que el entorno de inferencia soporte esa conversión sin pérdida adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/ben2-fp16
- Modelo base: https://huggingface.co/PramaLLC/BEN2
- Revisión concreta del modelo base: https://huggingface.co/PramaLLC/BEN2/tree/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f
- Repositorio de código de BEN2: https://github.com/PramaLLC/BEN2
- Licencia del código de BEN2: https://github.com/PramaLLC/BEN2/blob/main/LICENSE
- Herramienta fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
