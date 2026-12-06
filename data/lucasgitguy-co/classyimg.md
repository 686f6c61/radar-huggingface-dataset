# Lucasgitguy-co/ClassyImg

## Resumen

ClassyImg es un modelo de clasificación de imágenes zero-shot construido sobre el backbone SigLIP 2 Base (patch16-224) de Google. Lo desarrolla Lucasgitguy-co y su aportación consiste en un conjunto de 768 ganancias de características aprendidas que se aplican sobre un backbone congelado, de modo que el modelo puede ordenar una imagen frente a etiquetas candidatas arbitrarias que el usuario introduce en tiempo de inferencia. No es un modelo generativo ni un clasificador de clases fijas: es un adaptador ligero que reajusta la similitud imagen-texto del backbone original.

El modelo resuelve el problema de la clasificación flexible sin reentrenamiento: las etiquetas candidatas pueden cambiar entre imágenes y cada puntuación devuelta es una cuota softmax sobre el conjunto de etiquetas proporcionado, por lo que las puntuaciones varían si cambia el conjunto candidato. Incluye además un modo de documento que combina el clasificador con IBM Granite Docling v2 2B para transcribir páginas y aplicar una regla de coincidencia textual que duplica las probabilidades relativas de las etiquetas presentes en el texto extraído.

Es relevante por su enfoque minimalista: en lugar de ajustar el backbone completo, aprende ganancias acotadas por dimensión minimizando entropía cruzada contra embeddings de texto. El checkpoint incluido se entrenó en CPU sobre CIFAR-100 con una partición que retiene 20 clases completas para evaluación, y mejora ligeramente el top-1 del SigLIP 2 preentrenado (90,16 % frente a 89,22 %) a costa de un top-5 algo inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Base (vision transformer patch16-224) con ganancias de características aprendidas |
| Parametros totales | no disponible (el checkpoint adaptador contiene 768 ganancias; el backbone SigLIP 2 Base no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; el modo documento decodifica hasta 2.048 tokens nuevos de DocLang) |
| Tipos de cuantizacion | no disponible (existen variantes GGUF y MLX, sin detalle de niveles) |
| Idiomas soportados | no disponible (las etiquetas candidatas son texto libre; el modo documento usa Granite Docling) |
| Licencia | MIT |
| Formato de pesos | JSON (checkpoint original), GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura parte de los codificadores visual y de texto de Google SigLIP 2 Base (patch16-224), que permanecen congelados. Sobre ellos se aprende un vector de 768 ganancias por dimensión que reescala las características antes del cálculo de similitud imagen-texto. El entrenamiento ajusta estas ganancias acotadas minimizando entropía cruzada contra los embeddings de texto de las clases, sin modificar los pesos del backbone.

El proceso de adaptación se realizó sobre CIFAR-100 con una partición sembrada de 80 clases para entrenamiento y 20 clases completas retenidas para evaluación, con 2.560 imágenes de entrenamiento y 640 de test, ordenando las 20 candidatas no vistas para cada imagen. El checkpoint incluido se entrenó localmente en CPU con la misma partición y recuento de muestras que el trabajo por defecto en Modal (una GPU L4 con timeout de 30 minutos). El checkpoint registra las clases ajustadas y evaluadas, el número de imágenes, el dispositivo, la revisión del modelo y las puntuaciones top-1/top-5 de base y adaptado. No se documenta en la información disponible el uso de RLHF o DPO, ni el volumen de datos de preentrenamiento del backbone original.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas arbitrarias definidas en tiempo de predicción.
- Puntuaciones softmax relativas al conjunto de etiquetas proporcionado (cambian si cambia el conjunto).
- Modo documento: transcripción de páginas con IBM Granite Docling v2 2B y refuerzo de etiquetas por coincidencia textual exacta (duplica las probabilidades relativas de la etiqueta completa encontrada).
- Ejecución en CUDA, CPU y Metal (MPS) en Apple silicon.
- Variantes de pesos en GGUF y MLX para despliegue en distintos entornos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre; es un clasificador.

## Casos de uso

- Moderación y etiquetado de imágenes en pipelines: el modelo permite definir categorías en tiempo de ejecución y reordenar una imagen frente a ellas sin reentrenar, útil cuando el catálogo de etiquetas cambia con frecuencia.
- Organización de archivos fotográficos: con etiquetas como "zorro rojo", "mapache" o "gato doméstico" se puede clasificar un lote de imágenes y agrupar por categoría usando el CLI incluido.
- Clasificación de documentos escaneados: el modo documento transcribe la página con Granite Docling y refuerza etiquetas como "factura", "recibo" o "menú" cuando el texto aparece impreso, adecuado para triaje de documentos administrativos.
- Prototipado rápido de clasificadores: al no requerir entrenamiento del backbone, sirve para validar un conjunto de etiquetas antes de invertir en un modelo supervisado específico.
- Evaluación comparativa de backbones: el checkpoint registra métricas base y adaptadas, lo que permite medir la ganancia de la adaptación frente al SigLIP 2 preentrenado en un conjunto controlado.
- Despliegue en dispositivos Apple: la variante MLX y el soporte `--device mps` permiten ejecutar la clasificación en portátiles con silicio de Apple sin GPU dedicada.
- Investigación sobre adaptadores ligeros: el código de entrenamiento y calibración publicado permite reproducir y extender el método de ganancias acotadas sobre otros backbones.

## Benchmarks y rendimiento

Evaluación sobre 640 imágenes de CIFAR-100, ordenando las 20 categorías retenidas no vistas durante el ajuste:

| Modelo | Top-1 | Top-5 |
|---|---:|---:|
| SigLIP 2 preentrenado | 89,22 % | 99,38 % |
| ClassyImg | 90,16 % | 98,91 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- El backbone SigLIP 2 Base es un modelo de visión de tamaño moderado; el adaptador añade solo 768 ganancias, por lo que el coste adicional es despreciable.
- Entrenamiento de referencia: una GPU L4 con timeout de 30 minutos en Modal; también se entrenó en CPU.
- El modo documento requiere descargar el peso de Granite Docling v2 2B (5,37 GB en un único archivo), lo que condiciona el espacio en disco y el sistema de archivos (evitar FAT32).
- Despliegue: CLI de Python 3.12 con dependencias del repositorio; soporte de CUDA, CPU y Metal (MPS). Existen variantes GGUF y MLX, lo que abre la puerta a llama.cpp y al ecosistema MLX, aunque la información no detalla los comandos de despliegue.
- VRAM y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassyImg | Adaptador sobre SigLIP 2 Base | Imagen + etiquetas libres; documento hasta 2.048 tokens | Top-1 90,16 % / Top-5 98,91 % en CIFAR-100 (20 clases retenidas) | MIT | Hugging Face (original, GGUF, MLX) |
| google/siglip2-base-patch16-224 | Modelo base zero-shot | Imagen + texto | Top-1 89,22 % / Top-5 99,38 % en la misma evaluación | no disponible en la información | Hugging Face |
| IBM Granite Docling v2 2B | Modelo de transcripción de documentos | Hasta 2.048 tokens nuevos de DocLang | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de otros clasificadores zero-shot comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son cuotas softmax relativas al conjunto de etiquetas proporcionado; no son probabilidades absolutas y cambian al modificar el conjunto candidato.
- La regla de refuerzo en modo documento depende de coincidencia textual exacta: una paráfrasis o un error de OCR puede impedir la coincidencia.
- El modo documento requiere una imagen de página renderizada para PDF y la descarga del peso de Granite Docling (5,37 GB), que excede el límite de archivo de FAT32.
- La adaptación se validó sobre CIFAR-100 con 20 clases retenidas; el comportamiento en dominios distintos (documentos, imágenes médicas, etc.) no está documentado.
- Riesgo de alucinación en la transcripción de documentos atribuible al modelo Granite Docling, no al clasificador.
- No se documentan sesgos conocidos ni limitaciones idiomáticas en la información disponible.
- Licencia MIT, que permite uso comercial, pero conviene verificar las licencias de los componentes subyacentes (SigLIP 2 y Granite Docling) antes de producción.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- IBM Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/classyimg
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
