# hymnli/Muse-Glimmer-1.5-30B-INT4-vLLM

## Resumen

Muse-Glimmer-1.5-30B-INT4-vLLM es una reconstrucción comunitaria del punto de control INT4 de Muse Glimmer 1.5 30B de Meta, republicada por el usuario «hymnli» en Hugging Face. No es un lanzamiento oficial de Meta ni está respaldada por la compañía: los pesos derivan del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` (licencia Apache-2.0) y conservan los códigos de 4 bits y los desplazamientos de la cuantización original, pero se reorganizan para que vLLM pueda servirlos con sus propios kernels Marlin (torre de visión y drafter incluidos) en lugar de un lector personalizado. La arquitectura declara ser `muse_glimmer` con pipeline `image-text-to-text`.

El problema que resuelve es de despliegue en GPUs Ampere de consumo (RTX 3090): el formato NVFP4 de Meta está orientado a Blackwell y no se ejecuta de forma nativa en Ampere, mientras que el INT4 de Meta requiere un lector propio. Esta build ejecuta un modelo multimodal de ~30B en un espacio de pesos de 15,51 GiB con activaciones de 16 bits, lo que permite inferencia con contexto de hasta 1M de tokens en dos tarjetas. La contrapartida técnica es un ligero alejamiento numérico frente al BF16: 93,79% de coincidencia top-1 en el modo asistente y 90,21% en texto.

Es relevante porque demuestra que una cuantización de 4 bits entrenada con QAT por el fabricante puede servirse con el stack estándar de vLLM (kernels Marlin, decodificación especulativa con el drafter INT4 y caché KV en FP8) en hardware de 24 GB por tarjeta, con rendimientos medidos de 81 a 95 tok/s en prosa y de 333 tok/s en código con dos RTX 3090. El repositorio tiene 16,7 GB y no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (no se detallan capas, atención ni configuración interna en la información disponible); el autor referencia explícitamente torre de visión, capas globales y un modelo drafter |
| Parametros totales | No disponible. El identificador indica 30B, pero el autor advierte que el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos a partir de él |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | Hasta 1M de tokens en las pruebas de velocidad; cita 7,75M de tokens de pool KV con cuatro tarjetas y visión habilitada |
| Tipos de cuantizacion | Weights INT4 (QAT de Meta, códigos y offets intactos), activaciones de 16 bits, caché KV FP8 en capas globales; formato `compressed-tensors`; publicados además checkpoints de la familia en W4, W4W6, W6 y W8 |
| Idiomas soportados | No disponible en la metadata. Las evaluaciones cubren modo asistente, texto general y portugués de Brasil (PT-BR) |
| Licencia | apache-2.0 (con política de uso de Meta aplicable, `USAGE_POLICY.md`) |
| Formato de pesos | safetensors, reempaquetado para vLLM con kernels Marlin; tamaño de pesos 15,51 GiB |

## Arquitectura y entrenamiento

La ficha no ofrece detalles internos de la arquitectura (`muse_glimmer`): no se especifica si es transformer denso, híbrido o MoE, ni el número de capas o cabezas. Lo que sí se documenta es la naturaleza multimodal del modelo: pipeline `image-text-to-text`, una torre de visión que forma parte del checkpoint servido y un modelo drafter separado (`Muse-Glimmer-1.5-30B-INT4-assistant-vLLM`, 1,67 GiB) empleado para decodificación especulativa con siete tokens de borrador. La cuantización es QAT de Meta en INT4, originalmente entrenada con activaciones INT8; esta reconstrucción la ejecuta con activaciones de 16 bits sin recalibrar ni modificar los códigos de 4 bits.

El entrenamiento y la composición del dataset no se detallan, salvo que el modelo original fue entrenado con cuantización consciente (QAT) en INT4 e INT8 por parte de Meta. En el diseño de servido se distinguen capas globales, sobre las que se aplica la caché KV en FP8, y el resto de capas con caché convencional. El autor indica que no hubo reentrenamiento ni ajuste fino en esta build: el objetivo era el reempaquetado de pesos para que vLLM use sus kernels Marlin estándar en lugar de un lector ad hoc.

## Capacidades

- Generación de texto y modo conversacional multiturno, con contexto de hasta 1M de tokens.
- Comprensión de imágenes: el pipeline es `image-text-to-text` y la torre de visión se sirve integrada en el checkpoint.
- Decodificación especulativa con drafter INT4: 1,78 tokens aceptados por paso medidos con esta build.
- Generación de código con rendimiento notablemente superior a la prosa (333 tok/s frente a 95 tok/s en dos RTX 3090).
- Comportamiento multilingüe con cobertura evaluada en inglés y portugués de Brasil; el listado formal de idiomas no está publicado.
- Modo asistente alternativo al modo texto, evaluado por separado frente al BF16.
- Soporte de cuantización y caché KV en FP8 vía `compressed-tensors`, orientado a vLLM.

No hay información disponible sobre tool calling, function calling, razonamiento multi-paso, modo de pensamiento, audio u otras capacidades especiales.

## Casos de uso

- Asistencia conversacional de contexto largo: con ventanas de hasta 1M de tokens y un pool KV de 3,23M de tokens en dos RTX 3090, permite mantener sesiones con documentos extensos o históricos largos sin truncar, manteniendo una calidad top-1 del 93,79% respecto al BF16.
- Procesamiento de documentos con imágenes: al ser `image-text-to-text` y servirse la torre de visión dentro del mismo checkpoint, sirve para extraer información de capturas, facturas, diagramas o páginas escaneadas en un flujo vLLM único, con 21 de 24 imágenes correctas en la comprobación de visión del autor.
- Generación de código a alta velocidad: los 333 tok/s en código con dos RTX 3090 hacen viable completar código en entornos de desarrollo interactivos o en tareas de reescritura masiva, donde la penalización de calidad frente al BF16 (90,21% top-1 en texto) es aceptable.
- Despliegue en flotas de GPUs Ampere de consumo: la build está pensada para RTX 3090 sin NVLink, con PCIe 3.0, de modo que un equipo pequeño puede instalar el modelo en vLLM y obtener 81 tok/s agregados a una petición y 269 tok/s a dieciséis peticiones concurrentes.
- Evaluación de cuantizaciones y pipelines: el autor publica mediciones reproducibles de perplejidad, KL y coincidencia top-1 frente al BF16, útiles como plantilla para comparar variantes propias en el mismo hardware.
- Investigación en decodificación especulativa: el drafter INT4 de 1,67 GiB y la métrica de 1,78 tokens por paso permiten estudiar la interacción entre cuantización de 4 bits y aceptación de borradores en modelos multimodales.
- Servicio de bajo presupuesto de memoria: con 15,51 GiB de pesos y caché KV FP8, cabe en configuraciones de dos tarjetas de 24 GB para un modelo de ~30B multimodal, algo inviable con el BF16 de 55,46 GiB.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en inferencia offline frente al BF16 sobre 48 secuencias reservadas de 4.096 tokens. Top-1 es la coincidencia del token más probable con el BF16; perplejidad es el cambio porcentual en la log-verosimilitud del token real (positivo es peor); KL es la divergencia media frente a la distribución del BF16.

| Metrica | BF16 (original) | INT4 de Meta (16-bit act.) | Esta build (INT4-vLLM) |
|---|---:|---:|---:|
| Tamano | 55,46 GiB | 14,92 GiB | 15,51 GiB |
| Top-1 asistente / texto / PT-BR | 100% | 93,76% / 90,13% / 89,74% | 93,79% / 90,21% / 89,85% |
| Perplejidad asistente / texto / PT-BR / codigo | 0 | -2,6% / +2,6% / +2,0% / -0,3% (ns) | -2,6% / +2,7% / +2,1% / -0,4% (ns) |
| KL asistente / texto / PT-BR | 0 | 0,0720 / 0,0677 / 0,0867 | 0,0720 / 0,0683 / 0,0877 |
| GSM8K (1.319 preguntas) | 0,9750 | 0,9727 (plugin comunitario) | No medido |

Velocidad con dos RTX 3090 por PCIe 3.0 sin NVLink, contexto de 1M de tokens, siete tokens de borrador, caché KV FP8 en capas globales y muestreo de Meta (temperatura 1,0, top_p 0,95, top_k 64). Las diferencias inferiores al 10% no se consideran resueltas.

| Metrica | INT4 de Meta (plugin, act. INT8) | Esta build |
|---|---:|---:|
| Pool KV | 3,38M tokens | 3,23M tokens |
| Tok/s en prosa / codigo (dos tarjetas) | 79 / 324 | 95 / 333 |
| Tok/s totales a 1 / 4 / 8 / 16 peticiones | 77 / 171 / 257 / 258 | 81 / 206 / 252 / 269 |
| Pool KV con cuatro tarjetas y visión | No medido | 7,75M tokens |
| Comprobación de visión (24 imágenes) | No medido | 21/24 |

Nota del autor: el NVFP4 de Meta se orienta a Blackwell y no se ejecuta de forma nativa en Ampere; se evaluó solo en pesos y no se sirvió. Los datos de GSM8K de otras variantes de la familia oscilan entre 0,9712 y 0,9750.

## Requisitos de hardware

- Peso del checkpoint: 15,51 GiB (frente a 14,92 GiB del INT4 de Meta y 55,46 GiB del BF16). El repositorio ocupa 16,7 GB.
- VRAM estimada de inferencia: no disponible como cifra cerrada; con dos tarjetas RTX 3090 (24 GB cada una) el modelo cabe junto con un pool KV de 3,23M tokens. El BF16 no cabe en ese par de tarjetas.
- GPU recomendadas: RTX 3090 (el autor etiqueta la build como `rtx-3090` y todas las mediciones se hicieron en tarjetas de esa clase en PCIe 3.0 sin NVLink). El NVFP4 de Meta no se sirve nativamente en Ampere.
- Configuración de cuatro tarjetas: con visión habilitada, el pool KV llega a 7,75M tokens; el drafter cuesta 1,67 GiB adicionales.
- Opciones de despliegue: vLLM con kernels Marlin (texto, torre de visión y drafter), formato `compressed-tensors`, caché KV en FP8 en las capas globales. El autor remite a un repositorio con parches y recetas en GitHub.
- Throughput medido: dos tarjetas, 95 tok/s en prosa y 333 tok/s en código; a 1, 4, 8 y 16 peticiones simultáneas, 81, 206, 252 y 269 tok/s totales. El drafter acepta 1,78 tokens por paso. No hay datos de latencia de primera pregunta.

## Comparativa con modelos similares

El autor publica una tabla de familia que compara todos los checkpoints del proyecto frente a los oficiales de Meta. Las cifras son las mismas mediciones descritas en la sección de benchmarks.

| Modelo | GiB | Top-1 asistente / texto / PT-BR | Perplejidad asistente / texto / PT-BR | GSM8K | 2x RTX 3090 prosa / codigo (tok/s) |
|---|---:|---|---|---:|---|
| Meta BF16 | 55,46 | 100% | 0 | 0,9750 | No cabe |
| Meta NVFP4 (eval. solo en pesos) | 16,21 | 94,19% / 92,17% / 91,59% | +5,4% / +2,2% / +3,8% | No medido | No servido en Ampere |
| Meta INT4 | 14,92 | 93,76% / 90,13% / 89,74% | -2,6% / +2,6% / +2,0% | 0,9727 | 79 / 324 (plugin) |
| Esta build (INT4-vLLM) | 15,51 | 93,79% / 90,21% / 89,85% | -2,6% / +2,7% / +2,1% | No medido | 95 / 333 |
| INT4-Hybrid | 16,64 | 93,78% / 90,57% / 90,24% | -3,1% / +1,8% / +1,6% | 0,9719 | 84 / 231 |
| W4 | 16,99 | 95,14% / 92,67% / 92,45% | +0,6% / +2,0% / +1,5% | 0,9727 | 99 / 277 |
| W4W6 | 18,38 | 95,76% / 94,10% / 93,80% | 0,0% (ns) / +1,1% / +0,7% | 0,9712 | No medido |
| W6 | 23,47 | 98,15% / 97,67% / 97,39% | -0,3% / +0,2% (ns) / 0,0% (ns) | 0,9735 | No medido |
| W8 | 29,39 | 98,93% / 98,68% / 98,50% | +0,1% (ns) / 0,0% (ns) / 0,0% (ns) | 0,9750 | No medido |

Lectura práctica: frente al INT4 de Meta, esta build no mejora la fidelidad numérica (diferencias de 0,03 a 0,11 puntos en top-1), pero sube de 79 a 95 tok/s en prosa y de 324 a 333 en código con el mismo par de tarjetas. Frente a W4, renuncia a ~1,4 puntos de top-1 y a algo de velocidad para ocupar 1,5 GiB menos. Frente a W6 y W8 se mueve en el extremo de mayor compresión y menor fidelidad. No se han facilitado comparaciones con modelos de otros fabricantes de tamaño o tarea equivalente.

## Limitaciones y advertencias

- Build comunitaria: no está lanzada, respaldada ni afiliada a Meta. Aunque la licencia es Apache-2.0, el autor indica que se aplica la política de uso de Meta (`USAGE_POLICY.md`), que puede imponer condiciones adicionales al uso comercial.
- Degradación numérica respecto al BF16: top-1 del 90,13-90,21% en texto y del 89,85% en portugués de Brasil, con aumentos de perplejidad del 2,1-2,7% en esos ámbitos. En tareas sensibles a la exactitud del token no es equivalente al modelo original.
- Discrepancia de activaciones: Meta entrenó el INT4 con activaciones INT8 y esta build lo ejecuta con activaciones de 16 bits. El autor documenta el efecto en la tabla, pero no lo desaconseja; conviene verificarlo en el caso de uso propio.
- El primer token de cada respuesta tiene el 93,79% de probabilidad de coincidir con el BF16 en modo asistente; la deriva acumulada en generaciones largas no se cuantifica en la ficha.
- GSM8K no se midió en esta build: no hay cifra de razonamiento matemático propia, solo la de variantes hermanas (0,9712-0,9750).
- Comprobación de visión: 21 de 24 imágenes correctas en la prueba del autor, tanto con dos como con cuatro tarjetas. Es una muestra pequeña y no hay desglose de tipos de imagen ni de fallos.
- Dependencia de kernels Marlin y del drafter INT4: fuera de vLLM no hay ruta de servido documentada para esta build.
- Las mediciones de velocidad se hicieron en un solo host, PCIe 3.0 sin NVLink y con el muestreo de Meta; diferencias inferiores al 10% no son concluyentes y no debe esperarse escalado lineal con NVLink ni con GPUs más recientes.
- Idiomas: solo hay evidencia de inglés y portugués de Brasil. El comportamiento en castellano no está validado y la lista de idiomas no se publica.
- Riesgo de alucinación, sesgos y modo de razonamiento: no disponibles en la información proporcionada.
- Repositorio con 0 descargas y 0 «likes» en la consulta: no hay señales de terceros sobre estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hymnli/Muse-Glimmer-1.5-30B-INT4-vLLM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio de código, parches y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Menciones de la misma familia citadas en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8, https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
