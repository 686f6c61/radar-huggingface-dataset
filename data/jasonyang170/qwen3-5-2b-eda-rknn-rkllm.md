# JasonYANG170/Qwen3.5-2B-EDA-RKNN-RKLLM

## Resumen

Qwen3.5-2B-EDA-RKNN-RKLLM es una variante cuantizada y empaquetada para NPU Rockchip del modelo multimodal JasonYANG170/Qwen3.5-2B-EasyEDA, un ajuste fino de Qwen3.5 (2.000 millones de parametros) especializado en tareas de vision aplicadas a ingenieria electronica: lectura de simbolos de pines, extraccion de medidas de huellas (footprint), lectura de dimensiones mecanicas en planos de componentes y seleccion entre propuestas de diseno de PCB. Lo publica el usuario JasonYANG170 bajo licencia Apache 2.0 y el repositorio ocupa 5,5 GB.

El paquete no contiene pesos BF16, sino un export especifico para el acelerador NPU de los SoC Rockchip RK3576 y RK3588 sobre Linux ARM64: un codificador visual en formato RKNN, el modelo de lenguaje en formato RKLLM cuantizado (W4A16_G128 para RK3576 y W4A8 para RK3588) y un pequeno runtime de inferencia en Python que acepta una imagen y una consigna textual y devuelve texto. La relevancia practica reside en que permite llevar un modelo vision-lenguaje de 2.000 millones a placas embebidas sin GPU, con cielos de archivos de 2,69-2,75 GB.

El autor advierte de que esta version convertida no se ha probado de extremo a extremo en placa fisica; las cifras de precision que acompanian al repositorio proceden de la evaluacion BF16 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de la familia Qwen3.5; incluido como codificador visual RKNN + modelo de lenguaje RKLLM) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (maximo configurado en el runtime) |
| Tipos de cuantizacion | W4A16_G128 (RK3576) y W4A8 (RK3588) para la parte de lenguaje; el codificador visual se entrega como RKNN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (las librerias de Rockchip conservan su propio aviso en `LICENSE.rockchip`) |
| Formato de pesos | RKNN (vision) + RKLLM (lenguaje), empaquetado para RK3576 y RK3588 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El repositorio describe unicamente el pipeline de despliegue: un codificador visual RKNN independiente y un modelo de lenguaje RKLLM, ambos convertidos con RKNN-Toolkit2 2.5.0 y RKLLM-Toolkit 2.0.0. El runtime incluido carga ambos componentes y acepta texto y opcionalmente una imagen; en este ultimo caso aplica un preprocesado que escala manteniendo la relacion de aspecto y rellena con padding hasta 448 x 448.

El modelo base es un ajuste fino de Qwen3.5 en el que se congela el codificador visual y se entrenan LoRA sobre las capas de lenguaje compartidas por cuatro tareas de EasyEDA. Cada tamano parte de su correspondiente checkpoint generico de Qwen3.5. El conjunto de entrenamiento tiene 16.097 ejemplos, e incluye la misma imagen con distintas preguntas y muestras de aumento de datos; los pesos de frecuencias por tarea y la version base estan en `training.json`. Durante el entrenamiento se desactivo el modo de razonamiento (las etiquetas think no se utilizan). No se indica el numero total de tokens vistos ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y dialogo: el runtime permite consignas personalizadas con `--prompt` y conversacion solo textual si se omite la imagen.
- Comprension de imagen: clasificacion de imagen + texto (`image-text-to-text`) con preprocesado a 448 x 448.
- Lectura de simbolos de componentes (`symbol`): devuelve en JSON los nombres de pines ordenados por numero de pin.
- Extraccion de parametros de huella (`footprint`): cuenta de pines, paso dentro de la fila, distancia entre filas, ancho y largo.
- Lectura de cotas anotadas (`callouts`): transcribe dimensiones de planos con lineas de cota y distingue distancia interna, externa y entre centros.
- Lectura de planos mecanicos de componentes (`dual`, `quad`, `small`): devuelve JSON de dimensiones en milimetros.
- Seleccion entre propuestas de diseno de PCB (`layout`, `route`, `layer`, `pair`, `via`, `style`): compara dos alternativas A/B y devuelve la elegida; algunas tareas admiten una tercera opcion de rechazo.
- No realiza tool calling ni function calling: la interfaz de inferencia es la propia de RKLLM, no se documenta soporte de herramientas.
- No se documenta soporte de modo razonamiento ni de audio.

## Casos de uso

- Revision automatica de librerias de simbolos en EasyEDA: dado el dibujo de un simbolo de componente, extraer la lista ordenada de nombres de pines en JSON y compararla con la libreria interna para detectar discrepancias antes de liberar el simbolo.
- Verificacion de huellas (footprints) en un flujo de alta de componentes: alimentar la imagen de la huella recomendada y comprobar que la cuenta de pines, paso y distancia entre filas coinciden con la hoja de datos del fabricante; util antes de ejecutar DRC.
- Extraccion asistida de cotas de planos mecanicos: leer dimensiones de un dibujo de encapsulado (`dual`, `quad`, `small`) en milimetros con tolerancia de 0,1 mm y volcar el resultado a una ficha de componente, revisando despues contra el datasheet oficial.
- Ayuda a la decision en enrutado y apilado de capas: comparar dos propuestas A/B generadas por el ingeniero o por una herramienta CAD y obtener una recomendacion textual que sirva de segunda opinion en revisiones de diseno.
- Integracion en un flujo offline de placa Rockchip: ejecutar las tareas de lectura de imagenes y transcripcion de cotas localmente en un RK3588 o RK3576 con 2,69-2,75 GB de archivos de modelo, sin conexion a internet ni GPU dedicada.
- Clasificacion y triaje documental de componentes: dado un lote de capturas de hojas de datos y simbolos, obtener JSON estructurado para poblar una base de componentes interna con la ayuda de un parser posterior.
- Asistente textual de consultas de diseno: con la imagen omitida, usar el modelo como modelo de lenguaje de 2.000 millones para responder preguntas cortas sobre convenciones de componentes y PCB dentro de una herramienta de escritorio embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El autor si publica una evaluacion de precision por tarea sobre 2.084 preguntas, con la misma consigna y decodificacion voraz, comparando el modelo base con el ajuste fino conjunto; corresponde al modelo BF16 original, no a esta conversion:

| Tarea | Criterio de evaluacion | Nota del autor |
|---|---|---|
| Lectura de simbolos, huella y planos mecanicos | Se elimina el bloque de codigo o el array de objeto unico | Los tres primeros bloques tienen muestras de test escasas |
| Planos mecanicos | Numero de pines correcto y error <= 0,1 mm en las nueve dimensiones | Ejemplo publicado: pata leida como 0,72 mm frente a 0,835 mm de referencia, error de 0,115 mm (fuera de tolerancia) |
| Diseno de PCB | Solo se evalua la eleccion de la propuesta candidata | No se informa de cifras concretas de precision |

La precision de esta version convertida a RKNN/RKLLM no se ha evaluado por separado. Tampoco hay datos de latencia o de rendimiento (tokens por segundo).

## Requisitos de hardware

- Placas objetivo: SoC Rockchip RK3576 y RK3588 sobre Linux ARM64, con drivers RKNPU activos.
- Memoria en disco para los archivos del modelo: 2,75 GB en RK3576 y 2,69 GB en RK3588 (el paquete completo del repositorio es de 5,5 GB porque incluye ambas conversiones). El autor aclara que el tamano de archivo no equivale a la memoria en ejecucion: sistema, cache KV y librerias suman espacio adicional.
- Uso de NPU: 2 nucleos en RK3576 y 3 nucleos en RK3588.
- GPU: no se utiliza GPU; no hay requisitos de VRAM porque la inferencia se ejecuta sobre NPU integrada.
- No cabe en GPU de consumo mediante estos archivos: no se ofrece variante GGUF ni safetensors en este repositorio. Las alternativas para CPU/GPU y ONNX estan en repositorios hermanos del mismo autor.
- Entorno de despliegue: Python con `Pillow>=9.1` y `numpy`; librerias puente Linux ARM64 incluidas en el repositorio, y en placa `libstdc++6` y `libgomp1`. Conversion con RKNN-Toolkit2 2.5.0 y RKLLM-Toolkit 2.0.0. Runtime de inferencia propio (`run_rk.py`) sobre las librerias de Rockchip.
- Generacion por defecto: hasta 256 tokens nuevos, contexto maximo 2048.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EDA-RKNN-RKLLM (este) | 2B | 2048 (configurado) | RKNN + RKLLM | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen3.5-2B-EasyEDA | 2B | no disponible | no disponible (checkpoint BF16) | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.5-2B-EasyEDA-ONNX | 2B | no disponible | ONNX | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-Intel-NPU | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA (y sus variantes) | 4B | no disponible | BF16, ONNX, Intel NPU, RKNN + RKLLM | Apache 2.0 | Hugging Face |

Todas las alternativas comparadas pertenecen a la misma familia y al mismo autor, por lo que comparten datos de entrenamiento y tarea. No se dispone de datos de benchmarks ni de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion a RKNN/RKLLM no se ha probado de extremo a extremo en una placa fisica; el autor lo indica expresamente. Las cifras de precision publicadas pertenecen al modelo BF16 original.
- Los archivos de RK3576 y RK3588 no se deben mezclar: cada chip requiere su propia conversion y sus propios archivos de runtime.
- El contexto maximo es de 2048 tokens y la generacion esta limitada por defecto a 256 tokens nuevos, lo que restringe conversaciones largas y salidas extensas.
- Riesgo de alucinacion en la lectura de imagenes: el ejemplo publicado muestra una desviacion de 0,115 mm en la lectura de una pata cuando la tolerancia es de 0,1 mm, es decir, una lectura incorrecta dentro de una tarea evaluada.
- Las tareas de lectura de simbolos y huellas tienen pocas muestras de test segun el propio autor, de modo que la precision reportada no es estadisticamente robusta.
- Las tareas de PCB solo seleccionan entre opciones candidatas; el modelo no genera archivos completos de PCB. Las tareas mecanicas devuelven lecturas, no modelos 3D: harian falta herramientas de modelado.
- El autor recomienda comprobar todos los valores y pines contra la hoja de datos del fabricante y ejecutar DRC antes de fabricar.
- No se indican los idiomas soportados; ni la model card ni los metadatos del repositorio los documentan.
- La licencia Apache 2.0 se aplica al modelo, pero el repositorio incluye librerias binarias de Rockchip con sus propias condiciones en `LICENSE.rockchip` que deben respetarse en redistribuciones.
- El autor no documenta sesgos conocidos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EDA-RKNN-RKLLM
- Modelo original 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante ONNX 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante Intel NPU 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante RKNN + RKLLM 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Repositorio de Rockchip RKLLM (commit referenciado): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
- Ejemplos de imagen y resultados: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EDA-RKNN-RKLLM/tree/main/examples
