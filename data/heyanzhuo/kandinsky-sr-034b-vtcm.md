# heyanzhuo/kandinsky-sr-034b-vtcm

## Resumen

Kandinsky-sr-034b-vtcm es un modelo de superresolución de imágenes destilado y podado por el usuario heyanzhuo a partir del profesor kandinskylab/Kandinsky-ImageSR-2.0-Flash. Se trata de un estudiante de un solo paso que opera en el espacio latente FLUX de 16 canales y que, según la model card, cuenta con 255,30 millones de parámetros (pese a que el identificador del repositorio indica 034b) distribuidos en 31 capas con atención Global-SDPA pura de 576x704 y sin dependencias de NATTEN.

El modelo está diseñado para emparejarse con el decodificador madebyollin/taef1 (1,2 millones de parámetros) y ejecutarse en el Hexagon HTP de un Snapdragon 8 Gen 3, lo que lo orienta a despliegue en dispositivos móviles con aceleración QNN y TPU. El repositorio, de 13,3 GB, incluye pesos en formato ONNX y acumula 104 descargas desde su publicación el 28 de diciembre de 2026.

Su relevancia radica en que traslada una tarea de superresolución generativa de alta calidad a un presupuesto de cómputo muy reducido y a un objetivo de hardware móvil concreto, algo poco habitual en la familia Kandinsky-ImageSR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion destilado a un paso, atencion Global-SDPA pura (576x704, sin NATTEN), espacio latente FLUX de 16 canales |
| Parametros totales | 255,30 M (segun la model card; el identificador del repo indica 034b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de trabajo 576x704 en la etapa de atencion) |
| Tipos de cuantizacion | no disponible de forma explicita; el modelo esta exportado a ONNX para QNN, lo que implica cuantizacion para Hexagon HTP |
| Idiomas soportados | no disponible (modelo de imagen sin condicionamiento textual) |
| Licencia | other |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El estudiante es un transformer de difusion podado y destilado a un solo paso, derivado del profesor kandinskylab/Kandinsky-ImageSR-2.0-Flash con factor de escala 2x, condicionamiento c=4 y t=0,15. Consta de 31 capas con atención Global-SDPA pura sobre una ventana de 576x704, sin utilizar NATTEN, lo que simplifica el grafo de ejecución y facilita la exportación a ONNX y la ejecución en aceleradores móviles como el Hexagon HTP de Qualcomm mediante QNN.

El entrenamiento se realizó sobre el conjunto heyanzhuo/kandinsky-sr-flash-latents, con 29.998 pares de entrenamiento y 48 de validación, en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 30 épocas, 37.470 pasos y batch de 24, con un tiempo total de 217,2 minutos. Las mejores métricas de validación reportadas son Huber 0,018123, L1 0,046459 y gradiente 0,115522. No se documenta el uso de RLHF ni DPO, ni la composición detallada del conjunto de datos más allá del número de pares.

## Capacidades

- Superresolución de imágenes 2x en el espacio latente FLUX de 16 canales.
- Generación en un solo paso (destilación de difusión a 1-step), sin necesidad de muestreo iterativo.
- Operación en resolución de trabajo 576x704 con atención Global-SDPA pura.
- Emparejamiento con el decodificador TAEF1 (madebyollin/taef1) para reconstruir la imagen final.
- Exportación a ONNX y ejecución en aceleradores QNN / Hexagon HTP en Snapdragon 8 Gen 3.
- Soporte de tool calling, agentes, razonamiento multi-step, capacidades multilingües, visión o audio: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Mejora de fotos en dispositivos móviles: el estudiante de un paso y 255,30 M de parámetros puede ejecutarse en el Hexagon HTP de un Snapdragon 8 Gen 3 vía QNN, permitiendo superresolución 2x en la propia cámara o galería sin depender de la nube.
- Restauración de miniaturas y previsualizaciones: al operar en latente FLUX de 16 canales y con un solo paso, es adecuado para escalar miniaturas de catálogos o previsualizaciones web a 576x704 antes de mostrarlas al usuario.
- Compresión y transmisión eficiente de imágenes: se puede enviar una imagen a baja resolución y reconstruirla en el cliente con este modelo, reduciendo el ancho de banda en aplicaciones de mensajería o streaming de imágenes.
- Integración en pipelines de generación aumentada con FLUX: al compartir el espacio latente de 16 canales, el modelo encaja como etapa de superresolución posterior a un generador basado en latentes FLUX, emparejado con el decodificador TAEF1.
- Prototipado de superresolución en investigación: el repositorio incluye los latentes de entrenamiento y validación, lo que facilita reproducir o ajustar el proceso de destilación con 29.998 pares y métricas Huber, L1 y gradiente.
- Evaluación de despliegues QNN/TPU en borde: sirve como referencia para medir el coste real de un modelo de difusión destilado en aceleradores móviles Qualcomm antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (PSNR, SSIM, LPIPS, MMLU, etc.) en la información disponible. La model card solo proporciona métricas de validación del entrenamiento:

| Metrica | Valor |
|---|---|
| Val Huber (mejor) | 0,018123 |
| Val L1 (mejor) | 0,046459 |
| Val Grad (mejor) | 0,115522 |
| Pares de validacion | 48 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 255,30 M de parámetros, el peso en precisión completa rondaría 1 GB y en cuantización de 8 bits unos 250 MB, valores calculados a partir del tamaño y no confirmados por el autor.
- GPU recomendadas: el autor entrenó en una NVIDIA RTX PRO 6000 Blackwell Server Edition; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: por tamaño de parámetros, es compatible con GPU de consumo como RTX 4090 siempre que el entorno soporte ONNX Runtime; no se confirma en la model card.
- Objetivo principal de despliegue: Snapdragon 8 Gen 3 con Hexagon HTP vía QNN y TPU, emparejado con el decodificador TAEF1 (1,2 M de parámetros).
- Opciones de despliegue: exportación a ONNX, QNN para Hexagon HTP; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| heyanzhuo/kandinsky-sr-034b-vtcm | 255,30 M (model card) | 576x704, latente FLUX 16ch | other | ONNX, repo HF, 104 descargas |
| kandinskylab/Kandinsky-ImageSR-2.0-Flash (profesor) | no disponible | 2x, c=4, t=0,15 | no disponible | referenciado como profesor, no verificado en este fichero |
| madebyollin/taef1 (decodificador complementario) | 1,2 M | decodificador TAEF1 | no disponible | repo HF referenciado |
| Otros modelos de superresolucion 2x | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other" sin texto de licencia incluido en la información disponible; es imprescindible revisar los términos del repositorio antes de cualquier uso comercial.
- El modelo no incluye el decodificador; requiere emparejarse con madebyollin/taef1 para obtener la imagen final.
- El tamaño de parámetros de la model card (255,30 M) no coincide con el nombre del repositorio (034b); conviene verificarlo en el propio repositorio.
- El modelo está orientado a un hardware concreto (Snapdragon 8 Gen 3 con Hexagon HTP y QNN); su comportamiento en otras plataformas no está documentado.
- Al ser un modelo de difusión destilado a un solo paso, no se dispone de evaluación pública de calidad perceptual frente a muestreo iterativo; el conjunto de validación es muy pequeño (48 pares).
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas, al no tratarse de un modelo de lenguaje.
- Riesgo de artefactos o pérdida de fidelidad en bordes y texturas finas no evaluado con métricas estándar de superresolución.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-034b-vtcm
- Profesor: kandinskylab/Kandinsky-ImageSR-2.0-Flash (referenciado en la model card)
- Decodificador: https://huggingface.co/madebyollin/taef1
- Conjunto de latentes: heyanzhuo/kandinsky-sr-flash-latents (referenciado en la model card)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
