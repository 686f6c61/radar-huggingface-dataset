# JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU

## Resumen

Qwen3.5-2B-EasyEDA-Intel-NPU es un paquete de inferencia híbrida Intel NPU/CPU derivado de JasonYANG170/Qwen3.5-2B-EasyEDA, un modelo multimodal de 2.000 millones de parámetros ajustado para tareas de lectura de documentación electrónica (símbolos de pines, huellas de soldadura, dimensiones mecánicas y selección de propuestas de diseño y enrutado de PCB). Lo publica el desarrollador JasonYANG170 con licencia Apache 2.0 y está orientado a ejecutar este modelo especializado en aceleradores Intel NPU mediante OpenVINO, sin necesidad de GPU.

El modelo resuelve un problema muy concreto: extraer datos estructurados y tomar decisiones a partir de imágenes técnicas de componentes electrónicos. Incluye 248 capas de proyección convertidas a FP16, los pesos de host, el IR de OpenVINO y un punto de entrada en Python. El repositorio ocupa 4,4 GB y el pipeline declarado es image-text-to-text.

Es relevante ahora porque muestra una vía práctica de despliegue de modelos multimodales pequeños en hardware de consumo y portátil con NPU integrada (Intel Core Ultra), evitando GPU dedicada, con una especialización vertical poco común en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + lenguaje) con capas de proyección convertidas a FP16 para Intel NPU vía OpenVINO; la arquitectura exacta del motor de atención no se detalla |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos convertidos en el IR de OpenVINO); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tags), OpenVINO IR (carpeta `ir`), `npu.json` con el mapeo de pesos a proyecciones; repositorio de 4,4 GB |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5 de 2.000 millones de parámetros con codificador de visión congelado y capa de lenguaje ajustada mediante LoRA. El entrenamiento se realizó con cuatro grupos de tareas de EasyEDA (pinout, footprint, dimensiones mecánicas y selección de propuestas PCB) sobre un conjunto de 16.097 muestras que incluyen la misma imagen con diferentes preguntas y datos aumentados. Las imágenes se reescalan con relación de aspecto original y relleno a 448 × 448, y el modo de razonamiento (etiquetas think) se desactiva durante el entrenamiento. La evaluación reportada para el 2B original se hizo con BF16 y 2.084 preguntas de prueba, greedy decoding; para determinadas tareas se exige tolerancia de ±0,1 mm.

Esta variante no reentrena el modelo: conserva los pesos de Qwen3.5-2B-EasyEDA y los empaqueta para un runtime híbrido. La carpeta `ir` contiene grafos FP16 de multiplicación de matrices reutilizados por dimensiones de entrada y salida, y `npu.json` mapea los pesos a los ficheros de proyecciones. Las proyecciones principales y los módulos feed-forward de las redes de visión y lenguaje se ejecutan en la NPU; la CPU se encarga del preprocesado, embeddings, estado de atención, normalización y cabeza de vocabulario. El procesamiento se hace en bloques de 64 posiciones o una única posición en generación.

## Capacidades

- Lectura de símbolos de componentes electrónicos: extracción ordenada de nombres de pines por número (`--task symbol`).
- Lectura de huellas y pads de soldadura: número de pads, separación dentro de la fila, separación entre filas, anchura y longitud (`footprint`).
- Lectura de cotas con líneas de dimensión: distingue distancia interior, exterior y entre centros (`callouts`).
- Lectura de dibujos mecánicos de encapsulados (dual, quad, small) con salida en JSON en milímetros.
- Selección entre propuestas PCB presentadas en colores (A/B, con opción C en tareas que permiten rechazo): `layout`, `route`, `layer`, `pair`, `via`, `style`.
- Entrada multimodal imagen-texto con pipeline `image-text-to-text`.
- Ejecución en Intel NPU mediante OpenVINO con acoplamiento CPU para las operaciones no matriciales.
- No genera ficheros de PCB completos: la tarea `layout`/`route` solo elige entre candidatos ya dados.

## Casos de uso

- **Comprobación automática de símbolos de biblioteca**: alimentar el símbolo del componente como imagen y obtener JSON de pinout para contrastar contra el librería del EDA. Adecuado porque la tarea está aislada y el modelo tiene un formato de salida fijo validado en entrenamiento.
- **Generación asistida de huellas**: a partir de la imagen del footprint recomendado por el fabricante, extraer número de pads, separaciones y dimensiones para prellenar una huella en EasyEDA o KiCad. Ahorra transcripción manual susceptible de errores tipográficos.
- **Indexado de dimensiones mecánicas de encapsulados**: procesar dibujos de paquetes SOT, QFN o similares y convertir cotas a JSON para un catálogo técnico o para comprobaciones de espacio en placa.
- **Revisión de cotas con líneas de dimensión**: en fichas de componente con cotas marcadas con flechas, distinguir distancias interiores, exteriores y entre centros, útil para verificaciones previas a DRC.
- **Selección entre rutas candidatas en un asistente de diseño**: el modelo elige A o B (o C cuando proceda) entre dos propuestas de enrutado coloreadas, como filtro de revisión previa en un equipo de diseño.
- **Despliegue en equipos sin GPU dedicada**: en portátiles con Intel Core Ultra y NPU, el paquete permitiría ejecutar inferencia local sin tarjeta gráfica, reduciendo consumo y coste respecto a ejecutar con CPU o GPU.
- **Pipeline de verificación de librería interna**: integrar el script `run.py` en un proceso que compare símbolos y huellas del catálogo EDA con las imágenes de datasheet y señale discrepancias de pinout o de aquellas cotas fuera de la tolerancia de ±0,1 mm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión. La model card muestra comparativas de precisión del modelo 2B original (BF16) frente a la base general en cuatro tareas sobre 2.084 preguntas, pero los valores numéricos no se incluyen en el texto; la propia ficha advierte de que la variante convertida no se ha evaluado en local de extremo a extremo y que el resultado puede diferir. Las tareas `symbol`, `footprint` y `dual`/`quad`/`small` tienen pocas muestras de test y los datos son orientativos.

## Requisitos de hardware

- **Intel NPU** (requerida para las 248 capas de proyección convertidas): se enlaza explícitamente con la ruta NPU. Si la compilación del IR para la NPU falla, el script termina con error; no hay fallback silencioso a CPU para las proyecciones.
- **CPU**: dimensionada para alojar pesos de host, embeddings, estado de atención, normalización y cabeza de vocabulario. El propio autor avisa de que se requiere memoria de host suficiente; no se publica cifra exacta.
- **Memoria de sistema**: el repositorio ocupa 4,4 GB y debe descargarse completo; la model card advierte de que el modelo y los datos intermedios ocupan RAM de host y conviene reservar espacio.
- **GPU dedicada**: no es necesaria ni se usa en este paquete.
- **Sistema y software**: driver de Intel NPU y Python 3.11–3.13 de 64 bits; instalación con `pip install -r requirements.txt`; use `python run.py examples/symbol.png --task symbol`.
- **Latencia y throughput**: no disponibles. La ficha indica que la primera carga compila y cachea el IR de OpenVINO y que no se ha hecho prueba end-to-end en local.
- **Despliegue**: solo vía `run.py`; cargar con Transformers no activa la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EasyEDA-Intel-NPU (este) | 2B | No disponible | NPU Intel + CPU, OpenVINO FP16 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA (base) | 2B | No disponible | CPU/GPU, BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-ONNX | 2B | No disponible | ONNX runtime | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-RKNN-RKLLM | 2B | No disponible | Rockchip RK3576/RK3588 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA-Intel-NPU | 4B | No disponible | NPU Intel + CPU | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información encontrada.

## Limitaciones y advertencias

- La model card indica explícitamente que el paquete convertido no ha sido evaluado end-to-end en local; la precisión esperada es la del modelo 2B original en BF16, no necesariamente la de esta conversión.
- No genera ficheros de PCB completos. En las tareas `layout`/`route`, `layer`, `pair`, `via` y `style`, únicamente elige entre las opciones ya proporcionadas (A/B, con opción C en las que admiten rechazo).
- Las tareas mecánicas devuelven lecturas de cotas, no modelos sólidos; para generar geometrías hace falta una herramienta de CAD aparte.
- Los ejemplos publicados muestran un error de hasta 0,115 mm (0,72 mm frente a 0,835 mm) en un valor de referencia, fuera de la tolerancia de ±0,1 mm, por lo que las lecturas deben contrastarse con la ficha de datos del fabricante.
- La tarea `symbol` se obtuvo de datos con 16.097 muestras en total, repartidas entre cuatro grupos; el propio autor señala que algunas tareas tienen pocas muestras de test y los resultados son solo orientativos.
- El modo de razonamiento queda desactivado en el entrenamiento; la etiquetas think no forman parte del uso esperado.
- Requiere NPU Intel compatible con la compilación de los grafos OpenVINO; si falla la compilación, el script termina con error en lugar de degradar a CPU.
- No se documenta la longitud de contexto ni el conjunto de idiomas soportados.
- No se indica el comportamiento de licencia adicional; la ficha solo declara Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Modelo base (CPU/GPU, BF16): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Versión ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Versión RKNN/RKLLM (Rockchip RK3576/RK3588): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Versión Intel NPU de 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
