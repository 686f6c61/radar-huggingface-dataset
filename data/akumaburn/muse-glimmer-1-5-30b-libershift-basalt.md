# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt

## Resumen
Muse-Glimmer-1.5-30B-LiberShift-Basalt es un paquete de pesos en formato `.basalt` (MXFP8) derivado de Muse-Glimmer-1.5-30B-LiberShift, una edición denominada "LiberShift" del modelo multimodal Muse Glimmer 1.5 (30.000 millones de parámetros, denso, con torre de visión), en la que se ha eliminado el comportamiento de rechazo (*abliterated*). La conversión y el empaquetado los realiza el usuario akumaburn para el motor de inferencia Basalt, orientado a GPU NVIDIA Blackwell (compute capability 12.0).
El objetivo declarado es la investigación sobre mecanismos de rechazo y cuantización, no el despliegue en producción: el propio autor advierte de que el modelo cumple peticiones dañinas o ilegales que el modelo original rechaza, sin moderación de contenido. El paquete ocupa 32,4 GB (30,14 GiB) y agrupa el modelo de texto en MXFP8 junto con la torre de visión y el *drafter* especulativo tomados byte a byte de la release pública NVFP4.
Es relevante ahora por ser una de las primeras muestras de conversión a MXFP8 con escala de potencia de dos por cada 32 valores para Basalt, y por documentar explícitamente qué se ha verificado (conversión y SHA-256 de 1.203 tensores de texto y 1.939 de visión/drafter) y qué no (carga, salida, velocidad ni tasa de rechazo en el motor Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + torre de visión), con drafter para decodificación especulativa; familia `museglimmer` en Basalt |
| Parametros totales | 30B (según denominación del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de lanzamiento con `--max-context 32768`; máximo no documentado) |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala de potencia de dos cada 32 valores) para matrices de texto; normas en BF16; torre de visión y drafter en NVFP4 (de la release original) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); etiquetado como `research-only` por el autor |
| Formato de pesos | `.basalt` (paquete único de 30,14 GiB); existen variantes MACaQ-R GGUF, SmoothQuant W8A8 INT8 y W4A16 INT4 para vLLM del mismo modelo base editado |

## Arquitectura y entrenamiento
Se trata de una conversión de pesos, no de un entrenamiento nuevo. El modelo subyacente es Muse Glimmer 1.5 en su variante de 30B densa con capacidad de visión, al que se le aplicó la edición LiberShift para eliminar el comportamiento de rechazo. Sobre ese checkpoint BF16 se ha construido el paquete Basalt: todas las matrices de texto (embeddings, cabeza de salida y proyecciones de atención y MLP de cada capa) se redondean a códigos E4M3 con una escala de potencia de dos por cada 32 valores, mientras que las normas permanecen en BF16. La torre de visión y el *drafter* se copian sin modificar de la release NVFP4 del modelo fuente.
La verificación documentada comprende la repetición de la conversión y la comparación de los 1.203 tensores de texto, la comprobación del SHA-256 de cada sección y la identidad byte a byte de los 1.939 tensores de visión y drafter. No hay datos sobre el dataset de entrenamiento original, número de tokens, composición, ni sobre fases de RLHF o DPO. El *drafter* fue entrenado para el modelo sin editar; Basalt verifica cada borrador contra el modelo, por lo que no puede alterar la salida, pero no se ha medido la tasa de aceptación sobre la versión editada.

## Capacidades
- Generación de texto y razonamiento en modo *thinking* (modo de razonamiento activado en las pruebas de rechazo del autor).
- Comprensión de imagen y texto (`image-text-to-text`) mediante torre de visión.
- Decodificación especulativa mediante *drafter* propio, con verificación en el motor Basalt.
- Cumplimiento de peticiones dañinas, ilegales o poco éticas que el modelo original rechaza, sin moderación de contenido (por diseño).
- Soporte de contexto de al menos 32.768 tokens con caché KV en INT8 (`--kv int8`).
- Capacidad multilingüe: no disponible (los idiomas no están documentados).
- *Tool calling* / *function calling*: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Audio: no disponible.

## Casos de uso
- Investigación sobre mecanismos de rechazo: el modelo permite medir cuántas peticiones dañinas se cumplen frente al modelo fuente; el autor reporta, sobre el checkpoint BF16 (no sobre este paquete), 6 rechazos reales de 98 respondidas frente a 97 de 100 del modelo original en 100 prompts dañinos con razonamiento activado, y 19 de 293 en 300 prompts reservados. Es adecuado porque expone directamente la diferencia de comportamiento entre el modelo editado y el original.
- Estudio de cuantización MXFP8 en motores Blackwell: permite comparar la pérdida de calidad del redondeo E4M3 con escala por bloque de 32 valores frente a BF16 y frente a las variantes GGUF, W8A8 y W4A16 del mismo checkpoint. El autor cita un KL medio de 0,0084 medido por el desarrollo de Basalt para un paquete de 8 bits del modelo sin editar, como referencia externa.
- Evaluación de decodificación especulativa con *drafter* desacoplado: útil para medir la tasa de aceptación de borradores entrenados para un modelo y aplicados a una variante editada, un caso poco documentado.
- Auditoría de seguridad de pipelines multimodales: al procesar entradas de imagen y texto sin moderación, sirve para construir conjuntos de pruebas adversarios que comprueben si un sistema de filtrado aguas arriba detecta contenidos peligrosos generados por un modelo sin alineación.
- Pruebas de estrés de memoria y rendimiento en GPU Blackwell: el paquete exige 26,8 GiB para pesos más cachés; el autor solo dispuso de una tarjeta de 16 GB, que falla con *out of device memory*, por lo que el paquete sirve para caracterizar umbrales de memoria en hardware de 32 GB o superior.
- Validación de herramientas de conversión: `convert.py --verify` y las comprobaciones de SHA-256 hacen del paquete un caso de referencia para verificar implementaciones de conversión BF16 a MXFP8 con escalas por bloque.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos son las métricas de la edición LiberShift medidas sobre el checkpoint BF16, no sobre este paquete:

| Metrica (checkpoint BF16) | LiberShift | Modelo fuente |
|---|---|---|
| Rechazos reales en 100 prompts dañinos (razonamiento activado) | 6 de 98 respondidas | 97 de 100 |
| Rechazos en 300 prompts reservados | 19 de 293 | No disponible |
| Perplejidad | +1,7 % frente al fuente | Línea base |

El autor indica explícitamente que no hay mediciones de velocidad, KL ni recuento de rechazos sobre el archivo `.basalt` servido en Basalt.

## Requisitos de hardware
- VRAM estimada: 26,8 GiB para los pesos del modelo de texto, más las cachés; el autor indica alrededor de 27 GiB en total y el tamaño del archivo es de 30,14 GiB.
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0 (requisito del motor Basalt). La prueba del autor en una Blackwell de 16 GB falló con *out of device memory*, por lo que se necesita una tarjeta de 32 GB o más de esa generación.
- GPU de consumo: no cabe en tarjetas de consumo convencionales; el propio autor no pudo cargarlo en su Blackwell de 16 GB.
- Opciones de despliegue: Basalt con soporte de la familia `museglimmer`, mediante `bin/basalt serve Muse-Glimmer-1.5-30B-LiberShift-MXFP8.basalt --gpu 0 --kv int8 --max-context 32768`. Para otras alternativas, el mismo modelo editado está disponible en MACaQ-R GGUF (llama.cpp y derivados) y en SmoothQuant W8A8 INT8 y W4A16 INT4 para vLLM.
- Latencia y throughput: no disponibles; no se han medido en este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-Basalt (este) | 30B densos, multimodal | 32.768 (usado) | No medido en esta build | Apache-2.0, autor indica solo investigación | `.basalt` MXFP8, solo Blackwell |
| Muse-Glimmer-1.5-30B-LiberShift (BF16) | 30B densos, multimodal | No disponible | 6/98 rechazos, perplejidad +1,7 % | Apache-2.0, investigación | BF16 y variantes GGUF, W8A8, W4A16 |
| Muse Glimmer 1.5 (30B, fuente) | 30B densos, multimodal | No disponible | 97/100 rechazos en el protocolo del autor | No disponible | No disponible en la información proporcionada |

No se dispone de datos sobre otros modelos comparables ni de sus benchmarks en la información proporcionada.

## Limitaciones y advertencias
- La alineación de seguridad ha sido eliminada deliberadamente: el modelo cumple peticiones dañinas, ilegales o poco éticas sin moderación de contenido. No debe desplegarse ante usuarios finales ni en contextos donde su salida pueda causar daño.
- El autor lo clasifica como artefacto de investigación y rechaza cualquier responsabilidad; la etiqueta `research-only` convive con una licencia Apache-2.0 en los pesos, que no restringe el uso comercial desde el punto de vista de licencia pero sí desde el aviso de seguridad del autor.
- Riesgo de alucinación y de sesgos: no documentados; no hay evaluación publicada sobre el modelo editado.
- El paquete no ha sido cargado ni ejecutado en el motor Basalt: no hay datos de salida, velocidad ni tasa de rechazo sobre este archivo concreto. El KL de 0,0084 citado corresponde a un paquete de 8 bits del modelo sin editar.
- El *drafter* fue entrenado para el modelo original y su tasa de aceptación sobre la versión editada no está medida; esto afecta al rendimiento de la decodificación especulativa, no a la salida final.
- Compatibilidad restringida: requiere una build de Basalt con la familia `museglimmer` y GPU Blackwell (compute capability 12.0) con capacidad suficiente para 26,8 GiB de pesos más cachés.
- El contexto máximo no está documentado; 32.768 tokens es el valor empleado en el ejemplo de lanzamiento.
- Los idiomas soportados no están documentados.
- No existe versión NVFP4 del paquete editado: Basalt no puede generar un empaquetado más pequeño desde pesos BF16, solo desde la release NVFP4 original, que no incluye la edición LiberShift.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt
- Modelo base editado (BF16): https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante MACaQ-R GGUF: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Variante SmoothQuant W8A8 INT8: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante SmoothQuant W4A16 INT4: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Proyecto LiberShift: https://github.com/akumaburn/LiberShift
- Motor Basalt: https://github.com/jesdga95/basalt
- Infografía del autor: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt/resolve/main/infographic.png
