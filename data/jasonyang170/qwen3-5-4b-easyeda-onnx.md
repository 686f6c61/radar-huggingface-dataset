# JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX

## Resumen

Qwen3.5-4B-EasyEDA-ONNX es la conversion a formato ONNX en FP16 del modelo Qwen3.5-4B-EasyEDA, un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen3.5 y ajustado por JasonYANG170 para tareas especificas de diseno electronico en EasyEDA. Resuelve tareas de lectura de documentacion tecnica de componentes: identificacion de pines en simbolos esquematicos, extraccion de dimensiones de huellas (footprints), lectura de cotas en dibujos mecanicos y seleccion entre方案es candidatas de diseno de PCB.

El modelo parte de un checkpoint general Qwen3.5 de 4.000 millones de parametros y aplica LoRA conjunto sobre la capa de lenguaje para cuatro familias de tareas, manteniendo congelado el codificador visual. Esta version ONNX esta pensada para ejecutarse con Transformers.js en entornos Node.js de 64 bits y en dispositivos compatibles con ONNX Runtime con extensiones de Microsoft, lo que facilita el despliegue local sin GPU dedicada.

Su relevancia actual radica en que traslada capacidades de vision-lenguaje de 4B a un nicho de ingenieria electronica con requisitos de precision numerica (tolerancias de 0,1 mm en cotas mecanicas), y lo empaqueta en un formato portable (ONNX FP16, repo de 10,4 GB) que puede correr en CPU, GPU o aceleradores de borde. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-encoder + decoder de lenguaje) basado en Qwen3.5, con LoRA fusionado en el decoder |
| Parametros totales | 4B (segun denominacion del modelo y checkpoint base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX); el repositorio base soporta BF16 segun la model card |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) con directorio `onnx` y ficheros de datos externos; repo de 10,4 GB |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Qwen3.5-4B multimodal con arquitectura encoder visual + decoder de lenguaje. Para la version ONNX se reutilizan la estructura de grafo, el encoder, los embeddings y la configuracion de ejecucion del repositorio ONNX Community (Qwen3.5-4B-ONNX, commit 23ac3352f288351eddcdf141b32f4f66587f7e2d), escribiendo las proyecciones de la capa de lenguaje segun el layout de los pesos originales. Todos los pesos objetivo de LoRA de la version EasyEDA estan fusionados en el decoder.

El ajuste se realizo de forma independiente para cada tamano (2B y 4B) desde su checkpoint general Qwen3.5 correspondiente, con LoRA conjunto sobre la capa de lenguaje para las cuatro tareas y el encoder visual congelado. Las imagenes de entrenamiento se escalan manteniendo la relacion de aspecto y se rellenan hasta 448 x 448, con el modo de pensamiento (etiquetas think) desactivado. El conjunto de entrenamiento consta de 16.097 ejemplos, incluyendo la misma imagen con distintas preguntas y muestras aumentadas. El detalle de frecuencia por tarea y version base esta en `training.json` del repositorio. La evaluacion del modelo base reporta un caso de lectura de mecanica con 10 de 10 campos correctos (por ejemplo, longitud de pata leida como 0,835 mm, coincidente con la referencia) y 5 imagenes que cumplen ese criterio en el conjunto de prueba completo. Las comparaciones base frente a modelo afinado se hicieron sobre 2.084 preguntas con las mismas instrucciones y decodificacion greedy, eliminando solo bloques de codigo externos o arrays de un objeto; en dibujos mecanicos se exige numero de patas correcto y error inferior a 0,1 mm en nueve dimensiones, y en PCB solo se evalua la seleccion de candidato.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Reconocimiento de pines en simbolos de componentes electronicos, devolviendo JSON con nombres de pines ordenados por numero.
- Extraccion de dimensiones de huellas de dos filas de pads: numero de pads, separacion en fila, separacion entre filas, ancho y largo.
- Lectura de cotas con lineas de llamada, distinguiendo distancia interna, externa y entre centros.
- Lectura de dimensiones mecanicas de encapsulados de tipo dual, quad y small, con salida JSON en milimetros.
- Seleccion entre方案es candidatas de diseno de PCB (A/B, con opcion C donde la tarea lo permite) para tareas de layout, route, layer, pair, via y style.
- Modo conversacional y soporte para Transformers.js con carga en FP16 explicita.
- Modo de pensamiento desactivado durante el entrenamiento; no se documenta thinking mode en la version publicada.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Extraccion de pines de simbolos esquematicos en un EDA: dado el dibujo de un componente, el modelo devuelve un JSON con los nombres de pin ordenados por numero, utilizable para autocompletar librerias de componentes en EasyEDA o en pipelines de importacion de esquematicos.
- Generacion asistida de huellas: a partir de una imagen de dos filas de pads, el modelo produce numero de pads, pitch, distancia entre filas y dimensiones de pad, que se pueden volcar directamente a un archivo de footprint y revisar con DRC.
- Lectura de dibujos mecanicos de datasheet: para encapsulados dual, quad y small, el modelo extrae las cotas en milimetros y las entrega en JSON, reduciendo la transcripcion manual de dimensiones con tolerancia objetivo de 0,1 mm en nueve campos.
- Seleccion de方案 de diseno de PCB: en tareas de layout, route, layer, pair, via o style, el modelo compara las方案es A y B presentadas en la imagen y elige la candidata adecuada, sirviendo como asistente en revisiones de diseno.
- Revision previa de especificaciones de componentes: integrado en un flujo de ingenieria, el modelo permite contrastar rapidamente pinout y dimensiones de varios encapsulados antes de la compra o del diseno de placa.
- Despliegue local en escritorio o en placas de borde: la version ONNX FP16 con Transformers.js corre en Node.js de 64 bits sobre CPU o GPU, o en aceleradores Intel NPU y RK3576/RK3588 mediante las variantes correspondientes del mismo modelo.
- Herramienta de soporte en laboratorio electronico: permite fotografi ar un esquematico o un dibujo de encapsulado y obtener pines o cotas en formato estructurado sin salir del entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para una comparativa estandar (MMLU, HumanEval, GSM8K, etc.). La model card incluye evaluaciones especificas de la tarea EasyEDA del modelo base 4B en BF16 (2.084 preguntas, decodificacion greedy), pero no de esta conversion ONNX, para la cual el autor indica explicitamente que "转换后的精度尚未单独评测". Tampoco se ha realizado una prueba de inferencia de extremo a extremo segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 10,4 GB, pero la carga se hace en FP16 con `dtype: "fp16"`, por lo que el pico de memoria de trabajo es notablemente inferior al peso del repo; no se publica una cifra de VRAM exacta.
- GPU recomendadas: no especificadas en la informacion disponible; el script de ejemplo arranca en CPU por defecto y permite seleccionar el dispositivo con la variable de entorno `DEVICE` entre los soportados por el runtime.
- Encaje en GPU de consumo: no disponible; el codigo de ejemplo corre en CPU por defecto, lo que sugiere que no requiere GPU dedicada para funcionar, aunque no se aportan mediciones.
- Opciones de despliegue: Transformers.js 4 via npm (`@huggingface/transformers@4`), Node.js de 64 bits, ONNX Runtime con extensiones de Microsoft para operadores del modelo. Existen variantes oficiales del autor para Intel NPU y para RKNN + RKLLM (RK3576/RK3588), pero no para esta version ONNX.
- Latencia y throughput: no disponible.
- Nota de despliegue: es necesario descargar el repositorio completo y conservar el directorio `onnx` junto a todos los ficheros de datos externos; el script de ejemplo carga `examples/symbol.png` con la tarea `symbol`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-EasyEDA-ONNX (este) | 4B | No disponible | No publicado para la conversion ONNX; el base 4B reporta 10/10 en un caso de lectura mecanica y 5 imagenes con ese criterio en el conjunto completo | Apache 2.0 | Hugging Face, formato ONNX FP16 |
| Qwen3.5-4B-EasyEDA | 4B | No disponible | Evaluado en BF16 sobre 2.084 preguntas en cuatro tareas EasyEDA | Apache 2.0 | Hugging Face, pesos base |
| Qwen3.5-2B-EasyEDA-ONNX | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face, version reducida para CPU, Intel NPU y RKNPU |
| Qwen3.5-4B-ONNX (onnx-community) | 4B | No disponible | Modelo general, sin ajuste EasyEDA | Apache 2.0 | Hugging Face, origen de la estructura ONNX |

## Limitaciones y advertencias

- La conversion ONNX no ha sido medida ni verificada de extremo a extremo; los resultados informados (0,835 mm en longitud de pata, 10 de 10 campos, 5 imagenes con ese criterio en el conjunto completo) corresponden al modelo base 4B en BF16 y no a esta version.
- Los resultados de las tres primeras tareas provienen de pocos ejemplos y el autor recomienda tratarlos solo como referencia.
- El modelo no genera archivos completos de PCB: en las tareas de PCB solo elige entre方案es candidato (A/B, y C cuando la tarea lo permite).
- En tareas de dibujos mecanicos el modelo emite lecturas; construir la pieza requiere una herramienta de modelado adicional.
- El autor recomienda revisar los valores y pines contra el datasheet original y realizar verificacion DRC; no se debe confiar en la salida para produccion sin revisar.
- La evaluacion de tareas PCB solo puntua la eleccion de candidato, no la correccion del diseño resultante.
- Los idiomas soportados no estan declarados y no hay informacion sobre sesgos.
- El script de ejemplo no ha ejecutado una prueba de inferencia completa; solo se documenta como ejemplo de uso.
- No se especifican datos de alucinacion ni limites de contexto; el entrenamiento se realizo con imagenes reescaladas y con relleno a 448 x 448, lo que puede limitar la lectura en imagenes de alta resolucion.
- Se requiere ONNX Runtime con extensiones de Microsoft; algunos dispositivos o backends pueden no soportar los operadores incluidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las restricciones y caracteristicas del checkpoint base de Qwen3.5 sobre el que se construye.

## Enlaces

- Repositorio Hugging Face (ONNX, este modelo): https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Modelo base 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Variante 2B ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante 4B ONNX para Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Variante 4B RKNN + RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Repositorio ONNX Community con grafo y procesadores: https://huggingface.co/onnx-community/Qwen3.5-4B-ONNX/tree/23ac3352f288351eddcdf141b32f4f66587f7e2d
- Ejemplos y salidas del modelo base: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA/tree/main/examples
