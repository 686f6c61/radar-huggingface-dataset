# JasonYANG170/Qwen3.5-4B-EDA-RKNN-RKLLM

## Resumen

Qwen3.5-4B-EDA-RKNN-RKLLM es una conversión para NPU de Rockchip del modelo multimodal Qwen3.5-4B-EasyEDA, un ajuste fino especializado en tareas de diseño electrónico asistido por ordenador (EDA) sobre la base Qwen3.5-4B. Lo publica el usuario JasonYANG170 y está empaquetado para ejecutarse en SoCs Rockchip RK3576 y RK3588, que integran NPU propia (RKNPU), mediante dos artefactos independientes: un codificador visual en formato RKNN y el modelo de lenguaje en formato RKLLM.

El modelo original resuelve cuatro familias de tareas de lectura de documentación electrónica: identificación de pines en símbolos de componentes, extracción de dimensiones de huellas (footprint), lectura de cotas en dibujos mecánicos de componentes y selección entre propuestas de diseño de PCB. La conversión conserva esa especialización y añade la posibilidad de ejecutar inferencia mixta imagen-texto en placas ARM64 Linux de bajo consumo, sin GPU dedicada.

Su relevancia radica en que demuestra un flujo completo de cuantización y despliegue de un modelo multimodal de 4.000 millones de parámetros sobre NPU de gama baja, con cuantizaciones W4A16_G128 para RK3576 y W4A8 para RK3588 y un peso total de entre 4,13 y 4,26 GB por chip. No obstante, el autor advierte explícitamente de que los archivos convertidos aún no se han validado con inferencia extremo a extremo en placa física.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal tipo transformer con codificador visual y modelo de lenguaje; detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | 4B (según el nombre del modelo y la tabla de versiones del autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2048 tokens (máximo configurado en el runtime de ejemplo) |
| Tipos de cuantización | RK3576: W4A16_G128; RK3588: W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (codificador visual) y RKLLM (modelo de lenguaje); el modelo base se distribuye además en BF16 y ONNX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-EasyEDA, un ajuste fino del Qwen3.5-4B multimodal. Según la model card, el ajuste se entrenó de forma independiente por tamaño desde los checkpoints genéricos de Qwen3.5 y aplica LoRA sobre las capas de lenguaje, manteniendo congelado el codificador visual. El entrenamiento conjunto cubre cuatro tareas EDA con un total de 16.097 ejemplos que incluyen la misma imagen con distintas preguntas y muestras aumentadas. Las imágenes se redimensionan manteniendo proporción y se rellenan hasta 448 × 448 píxeles, y el modo de razonamiento (etiquetas think) se desactiva durante el entrenamiento. El detalle de frecuencia de cada tarea y versiones de base está en `training.json` del repositorio.

La conversión a NPU se realizó con RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0. El paquete incluye un codificador visual RKNN independiente, el modelo de lenguaje RKLLM y un programa de ejecución (`run_rk.py`) con bibliotecas puente ARM64 Linux. En RK3576 se usan dos núcleos NPU con cuantización W4A16_G128 (4,26 GB en total); en RK3588 se usan tres núcleos NPU con W4A8 (4,13 GB). El preprocesado redimensiona a 448 × 448 con relleno, la generación por defecto es de 256 tokens y el contexto máximo de 2048.

## Capacidades

- Generación de texto y conversación multimodal imagen-texto; es posible omitir la imagen para mantener una conversación solo textual.
- Identificación de pines: a partir de un diagrama de símbolo de componente devuelve un JSON con los nombres de pin ordenados por número.
- Extracción de huellas: de un diagrama de footprint con dos filas de pads devuelve número de pads, paso dentro de fila, distancia entre filas, ancho y largo.
- Lectura de cotas: transcripción de dimensiones con líneas de llamada, distinguiendo distancias internas, externas y de centro.
- Lectura de dibujos mecánicos (tipos dual, quad y small) y devolución de cotas en milímetros en JSON.
- Selección de propuestas de PCB (tareas layout, route, layer, pair, via y style): compara dos opciones A y B dispuestas verticalmente y elige A, B o, cuando se permite, C.
- Procesamiento de una única imagen por petición, redimensionada y rellenada a 448 × 448.
- No dispone de soporte documentado de tool calling, uso de agentes ni razonamiento multi-paso; el entrenamiento desactiva explícitamente el modo de razonamiento.

## Casos de uso

- Digitalización de esquemas electrónicos: subir el PNG de un símbolo de componente y obtener automáticamente el mapeo de nombre de pin a número, útil para generar librerías de componentes en formato KiCad o Altium a partir de capturas de hojas de datos.
- Generación asistida de footprints: dado un dibujo de footprint con dos filas de pads, obtener en JSON los parámetros geométricos (paso, distancia entre filas, dimensiones de pad) para alimentar un script que cree la huella con verificación posterior en DRC.
- Extracción de cotas de dibujos mecánicos: procesar planos de encapsulados dual, quad o small y volcar las dimensiones en milímetros a una tabla, reduciendo el trabajo manual de transcribir hojas de datos.
- Revisión preliminar de propuestas de PCB: presentar dos variantes de trazado, capas o vías para que el modelo elija la mejor candidata como primer filtro antes de la revisión humana y del DRC.
- Ejecución local en placa embebida: desplegar en una RK3588 o RK3576 Linux ARM64 con NPU para tareas de lectura de documentación en planta, sin dependencia de la nube y con un peso de modelo de unos 4,1-4,3 GB.
- Integración en pipelines de bibliotecas de componentes: encadenar extracción de pines, huella y cotas sobre un lote de imágenes de hojas de datos para prellenar catálogos internos que después se validan manualmente.

## Benchmarks y rendimiento

El autor indica que las métricas mostradas corresponden al modelo 4B original en BF16 y que la versión convertida a RKNN/RKLLM no se ha evaluado por separado. Las pruebas del ajuste fino frente a la base emplearon 2.084 preguntas de test con los mismos prompts y decodificación voraz. Los resultados cualitativos descritos en la model card incluyen una lectura de 0,835 mm de longitud de pata coincidente con la referencia y 5 imágenes del conjunto de prueba que cumplen las diez comprobaciones de cota mecánica con error inferior a 0,1 mm y número correcto de patas. No se publican cifras numéricas agregadas de MMLU, HumanEval ni otros benchmarks estándar.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Precisión en tareas EDA (base frente a ajuste) | disponible solo en forma de gráfica en el repositorio, sin cifras transcritas |
| Inferencia en placa RK3576/RK3588 | no realizada según el autor |

## Requisitos de hardware

- Tamaño de los artefactos: 4,26 GB en RK3576 (W4A16_G128, 2 núcleos NPU) y 4,13 GB en RK3588 (W4A8, 3 núcleos NPU). El autor aclara que el tamaño de archivo no equivale a memoria en ejecución, ya que hay que sumar sistema operativo, caché KV y librerías.
- Placas objetivo: Rockchip RK3576 y RK3588 con Linux ARM64 y driver RKNPU. No se declara compatibilidad con GPU ni CPU genéricas en esta conversión.
- Dependencias en placa: `libstdc++6` y `libgomp1`, además de las bibliotecas puente ARM64 incluidas y de Python con `Pillow>=9.1` y `numpy`.
- Lanzamiento: `python3 run_rk.py --platform rk3588 examples/symbol.png --task symbol`, cambiando `rk3588` por `rk3576`; también acepta `--prompt` y entrada únicamente de texto.
- No cabe en GPU de consumo con este formato; para GPU o CPU hay que usar el repositorio original en BF16 o la versión ONNX.
- Rendimiento y latencia en placa: no disponibles, ya que el autor indica que la inferencia extremo a extremo no se ha probado todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-4B-EDA-RKNN-RKLLM | 4B | 2048 | RKNN + RKLLM / RK3576 y RK3588 | Apache 2.0 | Conversión sin verificar en placa |
| Qwen3.5-4B-EasyEDA | 4B | no disponible | BF16 / CPU y GPU | Apache 2.0 | Modelo base ajustado, sí validado en BF16 |
| Qwen3.5-4B-EasyEDA-ONNX | 4B | no disponible | ONNX / CPU y GPU | Apache 2.0 | Conversión ONNX |
| Qwen3.5-4B-EasyEDA-Intel-NPU | 4B | no disponible | Intel NPU | Apache 2.0 | Conversión para NPU de Intel |
| Qwen3.5-2B-EasyEDA-RKNN-RKLLM | 2B | no disponible | RKNN + RKLLM / RK3576 y RK3588 | Apache 2.0 | Versión reducida para las mismas placas |

Los cinco modelos comparados son del mismo autor y comparten la mezcla de tareas EDA; la diferenciación está en el tamaño (2B frente a 4B) y en la plataforma de inferencia (RKNPU, Intel NPU, ONNX o CPU/GPU).

## Limitaciones y advertencias

- La conversión a RKNN/RKLLM no se ha ejecutado extremo a extremo en placa física; los archivos están generados y empaquetados, pero los resultados pueden diferir de los del modelo BF16 de referencia.
- Los archivos de RK3576 y RK3588 no son intercambiables; mezclarlos entre placas puede provocar fallos de carga o de inferencia.
- El modelo no genera proyectos completos de PCB ni modelos 3D: solo compara propuestas y extrae lecturas. El autor recomienda validar los valores con la hoja de datos del fabricante y ejecutar DRC antes de usar los resultados.
- El contexto máximo está configurado a 2048 tokens y la generación por defecto a 256, lo que limita conversaciones largas y respuestas extensas.
- El entrenamiento se hizo con el modo de razonamiento desactivado, por lo que no se debe esperar un comportamiento de pensamiento extendido ni agentes multi-paso.
- El preprocesado fija 448 × 448 con relleno; las imágenes con anotaciones muy pequeñas pueden perder detalle.
- Los idiomas soportados no se detallan en la información disponible; la documentación está en chino y la salida JSON viene determinada por los esquemas de entrenamiento.
- Los benchmarks presentados corresponden al modelo de 4B sin cuantizar, no a esta conversión.
- Riesgos habituales de alucinación en modelos de 4B aplicados a lectura de esquemas; conviene verificar pin a pin.
- Apartado: la licencia Apache 2.0 permite uso comercial, pero debe conservarse la licencia y las notas de copyright de Rockchip y de terceros (`LICENSE.rockchip`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EDA-RKNN-RKLLM
- Modelo base 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Versión ONNX 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Versión Intel NPU 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Versión RKNN/RKLLM 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Ejemplos de imagen: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EDA-RKNN-RKLLM/tree/main/examples
- Runtime de Rockchip RKNN-LLM: https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
