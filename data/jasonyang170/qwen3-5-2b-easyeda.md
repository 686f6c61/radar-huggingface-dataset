# JasonYANG170/Qwen3.5-2B-EasyEDA

## Resumen

Qwen3.5-2B-EasyEDA es un modelo de vision-lenguaje (pipeline image-text-to-text) especializado en tareas de diseño electronico (EDA) para EasyEDA, desarrollado por el usuario de Hugging Face JasonYANG170 y basado en el modelo Qwen/Qwen3.5-2B. Resuelve tareas concretas de ingenieria: lectura de pines de simbolos de componentes, extraccion de dimensiones de huellas (footprints), lectura de cotas en dibujos mecanicos y eleccion entre alternativas de trazado/routing de PCB. Estas dos ultimas tareas se impulsan por el feed de las notas del autor.

El modelo tiene aproximadamente 2.000 millones de parametros y se distribuye como fine-tuning integral (LoRA conjunto sobre las capas de lenguaje, con el codificador visual congelado) que cubre cuatro familias de tareas: `symbol`, `footprint`/`callouts`, `dual`/`quad`/`small` y `route`/`layout`/`layer`/`pair`/`via`/`style`. Es relevante porque demuestra que un modelo de 2B puede automatizar la lectura de documentacion tecnica de componentes con cuantizacion practica, y porque el autor publica variantes para ONNX, Intel NPU y RK3576/RK3588, facilitando el despliegue en entornos de escritorio y embebidos.

La licencia es Apache 2.0 y el modelo esta disponible con pesos en formato safetensors, junto al adaptador LoRA original para el checkpoint base. No se especifican idiomas soportados ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (transformer multimodal, encoder visual congelado + LoRA en capas de lenguaje) |
| Parametros totales | 2B (aproximadamente 2.000 millones; referencia al nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repositorio principal; existe variante ONNX y variantes para Intel NPU y RK3576/RK3588 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 completo), LoRA en subcarpeta; variantes ONNX disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ha especializado mediante un fine-tuning conjunto con LoRA sobre las capas de lenguaje, manteniendo el codificador visual congelado. Las imagenes se escalan manteniendo la proporcion original y se rellenan (padding) hasta 448 x 448 pixeles. El entrenamiento se realizo con el modo de razonamiento desactivado y con un conjunto de 16.097 muestras que incluyen la misma imagen con distintas preguntas y datos de aumento (aumento de datos). Las cuatro tareas (`symbol`, `footprint`/`callouts`, `dual`/`quad`/`small`, y `layout`/`route`/`layer`/`pair`/`via`/`style`) se entrenan conjuntamente sobre la misma LoRA de lenguaje. La frecuencia de entrenamiento de cada tarea y la version exacta del checkpoint base se documentan en `training.json` del repositorio.

La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal con encoder visual y capas de lenguaje. El modelo se distribuye como pesos BF16 ya fusionados en la raiz del repositorio, con el adaptador LoRA original en la carpeta `lora` para usar sobre el checkpoint base sin fusionar. Los detalles de datos de preentrenamiento, RLHF/DPO o innovaciones tecnicas del backbone no estan disponibles en la informacion proporcionada. El autor evalua el modelo con 2.084 preguntas de test, prompt y decodificacion greedy compartidos entre base y modelo ajustado; los resultados se muestran en la figura `examples/accuracy.png`.

## Capacidades

- Lectura de simbolos de componentes: a partir de una imagen de un dispositivo, devuelve un JSON con los nombres de pines ordenados por numero de pin (`symbol`).
- Extraccion de dimensiones de huellas (footprints): cuenta de pines/pads, paso en la misma fila, distancia entre filas, ancho y largo (`footprint`).
- Lectura de cotas en imagenes con lineas de dimension (`callouts`), distinguiendo distancia interior, exterior y entre centros.
- Lectura de dimensiones mecanicas de dispositivos `dual`, `quad` y `small`, con salida en JSON y unidades en milimetros.
- Seleccion entre alternativas de diseño de PCB (`layout`, `route`, `layer`, `pair`, `via`, `style`): compara dos opciones mostradas en una imagen A/B y devuelve A, B o C cuando la tarea permite rechazar.
- Procesamiento multimodal (imagen + texto) en ingles/chino/ingles segun la model card, sin especificacion publicada.
- Capacidad para responder a preguntas personalizadas mediante `--prompt` en el script de referencia.
- No dispone de modo think activado durante el fine-tuning; el autor indica que se entreno con el modo de razonamiento desactivado.

## Casos de uso

- Catalogacion automatizada de componentes en una libreria EDA: el modelo recibe la imagen del simbolo de un componente y devuelve los pines en JSON directamente utilizable para poblar la base de datos de la libreria.
- Validacion de huellas en pipelines de QA de PCB: dado el dibujo recomendado de un footprint, el modelo extrae pad count, pitch, separacion entre filas, ancho y largo, permitiendo comparar con la especificacion del fabricante antes de validar.
- Lectura de cotas en dibujos mecanicos de conectores y envolventes: el modelo procesa la imagen y devuelve un JSON en milimetros de las dimensiones, util para generar o actualizar modelos 3D sin transcripcion manual.
- Asistente de revision de disenos: el modelo compara pares de alternativas de trazado, capas, vias o estilo en imagenes A/B y emite la eleccion recomendada, actuando como primer filtro en revisiones de layout.
- Reemplazo de busqueda manual en hojas de datos: combinando `symbol` y `dual`/`quad`, un tecnico puede subir una captura del datasheet de un componente y obtener la lista de pines y dimensiones clave sin transcribir la hoja de datos a mano.
- Despliegue en entornos de escritorio o embebidos: las variantes ONNX, Intel NPU y RK3576/RK3588 permiten ejecutar la inferencia en equipos sin GPU dedicada o en placas como Rockchip RK3588, facilitando herramientas locales de apoyo al diseño.
- Generacion de esqueletos de footprint para componentes no estandar: a partir de las dimensiones extraidas, un script posterior puede construir el archivo de huella base, ahorrando tiempo en componentes poco comunes.

## Benchmarks y rendimiento

La model card publica una comparativa de exactitud entre el modelo base Qwen3.5-2B y el modelo ajustado en las cuatro familias de tareas sobre 2.084 preguntas de test con prompts y decodificacion greedy identicos. Los resultados numericos estan en la imagen `examples/accuracy.png`, pero no se enumeran en texto en la informacion proporcionada. El autor indica ademas que las tres primeras tareas tienen pocas muestras de test y que los resultados son solo orientativos. En la muestra de lectura de dimensiones mecanicas se refiere que el modelo leyo 0,72 mm cuando la referencia era 0,835 mm (0,115 mm de diferencia, por encima de la tolerancia de ±0,1 mm), lo que indica que en `dual`/`quad`/`small` el evaluador exige que todas las dimensiones se queden dentro de ±0,1 mm y que cuenta correctamente el numero de pines.

| Aspecto | Comportamiento mostrado |
|---|---|
| Tarea `symbol` | Exactitud del JSON de pines; cifra solo en la figura de accuracy |
| Tarea `footprint`/`callouts` | Extraccion de dimensiones; cifra solo en la figura de accuracy |
| Tarea `dual`/`quad`/`small` | Requiere pin count correcto y error ≤ 0,1 mm en las nueve dimensiones; en la muestra publicado, un valor de 0,72 mm frente a 0,835 mm incumple la tolerancia |
| Tarea `route`/`layout` | Evaluacion de seleccion A/B (C cuando procede) |

No se han publicado valores tabulados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos se distribuyen en BF16 (aproximadamente 4,6 GB de repo), por lo que en BF16 se necesita del orden de 5-6 GB de VRAM incluyendo activaciones. En cuantizacion de 8 bits o 4 bits el requisito baja a qualquiera de los rangos por debajo de 3 GB, pero la informacion proporcionada no publica cuantizaciones GGUF.
- GPU recomendadas: el modelo se puede cargar en CPU o en una GPU con soporte de Qwen3.5; una RTX 3060 de 12 GB o similar es suficiente para BF16 en 2B. En VRAM limitada, las variantes ONNX, Intel NPU o RKNN/RKLLM son las opciones pensadas por el autor.
- GPU de consumo: cabe en GPUs consumer con 6 GB o mas en BF16 (por ejemplo RTX 3060, 4060, 4090); en GPUs con menos VRAM se recomienda usar la variante ONNX o cuantizacion.
- Despliegue: el autor proporciona un script `run.py` con soporte de `--device cpu` y deteccion automatica de CUDA, e indica Python 3.11-3.13 con `requirements.txt`. Existen variantes para ONNX, Intel NPU y Rockchip RK3576/RK3588 (RKNN + RKLLM). No se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EasyEDA (este) | 2B | No disponible | Tareas EDA (pines, huellas, dimensiones, layout) | Apache 2.0 | Hugging Face; variantes ONNX y NPU/RKNN |
| Qwen/Qwen3.5-2B | 2B | No disponible | Vision-lenguaje general | No disponible en la informacion | Hugging Face (referencia en model card) |
| Qwen3.5-2B-EasyEDA (4B) | 4B | No disponible | Igual que el 2B pero con backbone 4B | Apache 2.0 | Hugging Face; variantes ONNX, Intel NPU y RKNN |
| Qwen3.5-4B-EasyEDA | 4B | No disponible | Tareas EDA | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos del mismo autor; no hay informacion proporcionada sobre otros modelos de vision-lenguaje especializados en EDA para contrastar.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos; el modelo hereda los del backbone Qwen3.5-2B, que no esta detallado en la informacion.
- Alucinacion: el modelo puede leer mal una cota. En la muestra publicada, un valor salio 0,115 mm por encima de la tolerancia de ±0,1 mm; el autor recomienda verificar manualmente valores y pines contra el datasheet original antes de usar los resultados.
- Ambito limitado: las tareas PCB solo comparan alternativas A/B/C; el modelo no genera archivos PCB completos. Las tareas de dibujo mecanico devuelven lecturas en JSON que requieren una herramienta de modelado posterior para generar geometria.
- No se ha especificado la longitud de contexto maxima ni los idiomas soportados; el uso en produccion con imagenes grandes o con idiomas distintos de los del entrenamiento no esta garantizado.
- Entrenamiento con modo de razonamiento desactivado: no se espera que el modelo aplique cadenas de pensamiento internas.
- Los resultados de las tres primeras tareas se basan en conjuntos de test pequenos segun el propio autor, por lo que las cifras son orientativas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el backbone Qwen3.5-2B tiene su propia licencia que no se detalla en la informacion proporcionada y conviene revisar antes de distribuir el modelo combinado.
- La carga del adaptador LoRA sobre el modelo fusionado no esta soportada: es necesario usar la LoRA sobre el checkpoint base original.

## Enlaces

- Repositorio principal: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante ONNX (2B): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante Intel NPU (2B): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante RKNN/RKLLM (2B): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Variante 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Variante ONNX (4B): https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Variante Intel NPU (4B): https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Variante RKNN/RKLLM (4B): https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Ejemplos y resultados (en la model card): `examples/results.png`, `examples/accuracy.png`, `examples/symbol.png`, `examples/footprint.png`, `examples/dual.png`, `examples/route.png`, `examples/outputs.json`
- LoRA original (subcarpeta del repo principal): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA/tree/main/lora
