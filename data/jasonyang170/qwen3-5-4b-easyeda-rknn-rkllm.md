# JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM

## Resumen

Qwen3.5-4B-EasyEDA-RKNN-RKLLM es una conversión a formato de despliegue Rockchip del modelo multimodal Qwen3.5-4B-EasyEDA, un ajuste fino del Qwen3.5-4B orientado a tareas de ingeniería electrónica asistida por ordenador (EDA): lectura de símbolos de pinout, extracción de dimensiones de huellas de soldadura, interpretación de planos mecánicos de componentes y evaluación de propuestas de PCB. El autor es JasonYANG170 y la versión original se distribuye bajo licencia Apache 2.0.

Esta variante concreta no contiene pesos en formato estándar, sino artefactos compilados para el NPU de Rockchip (RKNN para el codificador visual y RKLLM para el modelo de lenguaje), de modo que el modelo pueda ejecutarse en placas Linux ARM64 con RK3576 o RK3588 sin GPU dedicada. Incluye dos directorios de conversión separados: uno para RK3576 con cuantización de lenguaje W4A16_G128 (4,26 GB de archivos) y otro para RK3588 con W4A8 (4,13 GB), junto con las librerías de enlace de Linux ARM64 y un programa de ejecución (`run_rk.py`).

Es relevante ahora porque permite llevar un modelo multimodal de 4.000 millones de parámetros al borde en placas de bajo consumo con NPU de 6 TOPS nominales de la gama RK3588, un escenario habitual en estaciones de trabajo de electrónica embebida. La contrapartida importante es que, según la propia model card, los archivos convertidos se han generado pero no se han probado de extremo a extremo en placa física.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + modelo de lenguaje Qwen3.5), convertido a RKNN (visión) y RKLLM (lenguaje) |
| Parametros totales | 4B (según la nomenclatura del checkpoint base Qwen3.5-4B); desglose por componente no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (límite de ejecución configurado en la model card, valor por defecto) |
| Tipos de cuantizacion | RK3576: W4A16_G128 (lenguaje); RK3588: W4A8 (lenguaje); cuantización del codificador visual RKNN no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (se conserva además `LICENSE.rockchip` para el runtime de Rockchip) |
| Formato de pesos | RKNN (visión) y RKLLM (lenguaje), más runtime ARM64; no hay safetensors ni GGUF en este repositorio |

Detalles adicionales de conversión:

| Chip | Cuantización de lenguaje | Núcleos NPU | Tamaño total de archivos |
|---|---|---|---|
| RK3576 | W4A16_G128 | 2 | 4,26 GB |
| RK3588 | W4A8 | 3 | 4,13 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino multimodal de la familia Qwen3.5 en variante de 4.000 millones de parámetros. La model card del checkpoint base indica que cada tamaño parte de su correspondiente checkpoint general de Qwen3.5 y que se entrena de forma independiente con LoRA sobre las capas del modelo de lenguaje, dejando congelado el codificador visual. Las cuatro tareas de dominio se entrenan conjuntamente sobre la misma LoRA de lenguaje. El conjunto de entrenamiento suma 16.097 muestras, con preguntas distintas sobre la misma imagen y muestras de aumento de datos; el reparto por tarea y la versión de base están en `training.json`. Durante el entrenamiento las imágenes se escalan manteniendo la relación de aspecto y se rellenan hasta 448 × 448, y se desactiva el modo de razonamiento. No se publican detalles sobre número total de tokens de entrenamiento, composición completa del dataset ni uso de RLHF o DPO.

La innovación técnica de este repositorio no está en el modelo, sino en su cadena de despliegue: el codificador visual se compila como grafo RKNN y el modelo de lenguaje como RKLLM con cuantización de pesos en 4 bits y activaciones en 16 bits (RK3576) o 8 bits (RK3588). La conversión se realizó con RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0, e incluye una biblioteca puente ARM64 con su código fuente, dependiente de `libstdc++6` y `libgomp1` en la placa. El preprocesado de imagen rellena a 448 × 448, el texto se genera por defecto con un máximo de 256 tokens y la ventana de contexto se limita a 2.048 tokens. No se ha realizado decodificación especulativa, atención lineal ni otras optimizaciones de decodificación según la información disponible.

## Capacidades

- Generación de texto y respuesta multimodal: recibe imagen y texto (`image-text-to-text`) y devuelve respuestas en formato JSON o elecciones cerradas según la tarea.
- Reconocimiento de pinout: a partir de la imagen de un símbolo de dispositivo devuelve un JSON con los nombres de pin ordenados por número de patilla (`symbol`).
- Extracción de geometría de huellas: cuenta de pads, separación dentro de fila, separación entre filas, ancho y largo (`footprint`).
- Lectura de anotaciones con líneas de cota: transcripción de dimensiones distinguiendo distancia interna, externa y de centro (`callouts`).
- Lectura de planos mecánicos de componentes: salida JSON de dimensiones en mm para encapsulados de dos filas, cuatro filas y de tipo pequeño (`dual`, `quad`, `small`).
- Selección entre propuestas de PCB: elección A/B (y C en tareas que admiten rechazo) para las categorías `layout`, `route`, `layer`, `pair`, `via` y `style`.
- Conversación textual: si se omite la imagen, funciona como chat de texto.
- Prompt de usuario personalizado mediante `--prompt`.
- No se documenta soporte de tool calling, function calling, agentes, capacidades de audio ni multilingüismo explícito.

## Casos de uso

- Revisión automática de símbolos de librería: dado un símbolo capturado de EasyEDA o de un datasheet, el modelo devuelve los nombres de pin ordenados, lo que permite generar o verificar la definición de un componente en la librería de esquemáticos sin transcripción manual.
- Validación de huellas de soldadura: a partir de la imagen de una huella recomendada se extraen número de pads, separación entre pads y dimensiones de pad; estos valores se comparan contra el datasheet para detectar discrepancias antes de la fabricación del PCB.
- Extracción de cotas de planos mecánicos: para componentes de dos, cuatro filas o encapsulados pequeños, el JSON de dimensiones en mm se usa para alimentar un modelo de footprint en el CAD; la model card advierte de que la salida es solo lectura y que hace falta una herramienta de modelado para generar la geometría.
- Elección entre alternativas de enrutado y capas: el modelo compara dos propuestas renderizadas según una paleta fija (`prompts.json`) y selecciona la preferida; encaja como filtro previo en un flujo de generación asistida de PCB que produzca varios candidatos.
- Asistencia en campo para técnicos: ejecutado en una placa RK3588/RK3576, permite consultar una imagen de un componente o de un plano en un dispositivo de baja potencia y sin conexión a GPU, con contexto de 2.048 tokens y respuestas de hasta 256 tokens.
- Chat textual de apoyo en el flujo de diseño: con `--prompt` y sin imagen se usa como asistente local para resolver dudas sobre convenciones de EasyEDA o sobre las propias tareas del modelo.
- Verificación documental previa a DRC: los valores devueltos por `footprint` y `dual` actúan como comprobación cruzada contra el datasheet del fabricante antes de lanzar las reglas de diseño, tal como recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversión. La model card indica explícitamente que la precisión del modelo convertido no se ha evaluado por separado; las cifras que se muestran en `examples/accuracy.png` y `examples/results.png` corresponden al checkpoint BF16 original `JasonYANG170/Qwen3.5-4B-EasyEDA`.

Datos de evaluación del checkpoint original que sí aparecen en la model card (sin tabla numérica disponible):

| Aspecto | Dato |
|---|---|
| Tamaño del conjunto de evaluación | 2.084 preguntas |
| Decodificación | Greedy, mismos prompts que el modelo base |
| Criterio de lectura de imagen | Se elimina el bloque de código externo o el array de un solo objeto |
| Criterio de plano mecánico | Número de patillas correcto y nueve cotas con error ≤ 0,1 mm |
| Criterio de PCB | Solo se evalúa la selección del candidato |
| Resultado destacado | Un plano mecánico leído con 0,835 mm en la cota de longitud de patilla (coincide con referencia) y los diez campos correctos; 5 planos del conjunto completo alcanzan ese nivel |
| Caveat del autor | Las tres primeras tareas tienen pocas muestras de test; resultados solo orientativos |

## Requisitos de hardware

- Plataforma objetivo: placas Linux ARM64 con NPU Rockchip RK3576 (2 núcleos NPU) o RK3588 (3 núcleos NPU) y driver RKNPU instalado. No está pensado para CPU x86 ni para GPU.
- Tamaño en disco de los artefactos: 4,26 GB para RK3576 (W4A16_G128) y 4,13 GB para RK3588 (W4A8). La model card advierte de que el tamaño de archivo no equivale al consumo real de memoria: hay que sumar sistema, caché KV y librerías.
- VRAM/dRAM estimada: no disponible con cifra oficial; los archivos de modelo ocupan más de 4 GB, de modo que en RK3576/RK3588 hacen falta al menos esa cantidad de memoria más el margen del sistema y de la caché KV de 2.048 tokens.
- GPU recomendadas: no aplica (no se ejecuta en GPU NVIDIA, AMD o Intel en este repositorio). Para CPU/GPU genéricas existe la variante `JasonYANG170/Qwen3.5-4B-EasyEDA`; para Intel NPU, `JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU`; para ONNX, `JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX`.
- Opciones de despliegue: runtime RKLLM de airockchip (commit `fb810a5e1233222602a9e54611b9897cfb98de5b`) con el script `run_rk.py` incluido; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias en placa: `Pillow>=9.1` y `numpy` en Python, más `libstdc++6` y `libgomp1` del sistema; la biblioteca puente ARM64 se adjunta con su código fuente.
- Latencia y throughput: no disponible. Los archivos convertidos no se han probado de extremo a extremo en placa física según el propio autor.
- Precaución de despliegue: no mezclar directorios de conversión entre RK3576 y RK3588. Descargar del repositorio únicamente el directorio del chip destino, los archivos de la raíz y `runtime` (y `examples` si se quieren probar los ejemplos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-4B-EasyEDA-RKNN-RKLLM (este) | 4B | 2.048 tokens en runtime | NPU RK3576 / RK3588 | Apache-2.0 | Convertido, sin prueba end-to-end en placa |
| Qwen3.5-4B-EasyEDA | 4B | no disponible | CPU / GPU | Apache-2.0 | Checkpoint BF16 de referencia, evaluado sobre 2.084 preguntas |
| Qwen3.5-4B-EasyEDA-ONNX | 4B | no disponible | ONNX Runtime | Apache-2.0 | Variante de exportación ONNX |
| Qwen3.5-4B-EasyEDA-Intel-NPU | 4B | no disponible | Intel NPU | Apache-2.0 | Variante compilada para NPU de Intel |
| Qwen3.5-2B-EasyEDA-RKNN-RKLLM | 2B | no disponible | NPU RK3576 / RK3588 | Apache-2.0 | Misma tarea, menor tamaño y presumiblemente menos memoria |

No se dispone de datos comparativos de benchmarks frente a otras familias de modelos (Llama, Gemma, Mistral) en la información proporcionada; la única comparación publicada en la model card es la de precisión del modelo base frente al ajuste fino conjunto en las cuatro tareas EasyEDA, presentada en `examples/accuracy.png` sin cifras textuales disponibles.

## Limitaciones y advertencias

- Conversión sin verificación en hardware: la model card afirma que los archivos convertidos se han generado pero no se ha completado una inferencia end-to-end en placa física; el rendimiento real y la corrección de la salida en cuantización de 4 bits no están medidos.
- Degradación esperada por cuantización: las métricas mostradas corresponden al checkpoint BF16 original; el autor avisa de que el resultado puede diferir en la versión convertida.
- Contexto reducido: el runtime limita la ventana a 2.048 tokens y la generación a 256 tokens por defecto, muy por debajo de lo que suele manejar Qwen3.5 en su configuración nativa; no sirve para conversaciones largas ni para documentos extensos.
- Resolución de entrada fija: las imágenes se reescalan con relleno a 448 × 448, lo que limita la legibilidad de planos densos o símbolos con muchos pines.
- Alcance de tareas restringido: el modelo solo cubre las cuatro familias descritas (`symbol`, `footprint`, `callouts`/`dual`/`quad`/`small` y la selección A/B/C en tareas de PCB). No genera archivos de PCB completos, no tiene soporte documentado de tool calling ni capacidades de agente.
- Riesgo de alucinación en cifras: los valores numéricos de cotas y pad counts pueden ser incorrectos, sobre todo en planos con muchas dimensiones; el criterio de éxito publicado exige error ≤ 0,1 mm en nueve cotas y, aun así, solo 5 planos del conjunto completo lo cumplen.
- Idiomas soportados no declarados: el repositorio no lista idiomas, así que no se puede asumir un multilingüismo verificado; el prompt de usuario y las tareas están documentados en chino en la model card.
- Licencia: se debe incluir `LICENSE.rockchip` y conservar los avisos de copyright y terceros al redistribuir el runtime de Rockchip, además de cumplir la Apache-2.0.
- Composición de artefactos obligatoria: mezclar archivos de RK3576 y RK3588 en la misma placa provoca fallos; hay que descargar solo el subdirectorio correcto.
- Entorno de ejecución no portátil: requiere toolchain ke RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0 para regenerar artefactos y driver RKNPU en la placa; el despliegue en x86 o GPU no está soportado por este repositorio.
- Recomendación del autor: verificar manualmente cada valor y pin contra el datasheet del fabricante y pasar DRC antes de fabricar.
- Estado del repositorio: sin descargas ni likes en el momento de la captura, recién publicado (creación y actualización el 2026-12-29), sin avisos de terceros que respalden su uso en producción.

## Enlaces

- Modelo (esta conversión): https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Checkpoint base BF16: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Variante ONNX 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Variante Intel NPU 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Variante RKNN/RKLLM 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Variante CPU/GPU 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante ONNX 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante Intel NPU 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Runtime Rockchip (rknn-llm, commit fb810a5e): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
- Ejemplos del repositorio: `examples/symbol.png`, `examples/footprint.png`, `examples/dual.png`, `examples/route.png`, `examples/outputs.json`, `examples/results.png`, `examples/accuracy.png`
- Metadatos de entrenamiento: `training.json` y `prompts.json` dentro del repositorio
