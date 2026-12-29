# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw

## Resumen
`Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw` es un checkpoint cuantizado del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, a su vez derivado de `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos con capacidad de vision (pipeline image-text-to-text). Lo publica el usuario `karwin7664` el 25 de diciembre de 2026 mediante la herramienta `fitq v1.0.2`, aplicando una cuantizacion trellis denominada FITQ 1.0 (Fewest-Instruction Trellis Quantization) con un objetivo de 3,0 bits por peso (bpw) en el tronco y cuantizacion int8 en el codificador de vision.

El modelo resuelve un problema practico de despliegue: conserva una ventana de contexto suficiente para tareas de razonamiento multimodal y reduce el peso del checkpoint a 35,76 GB (33,30 GiB), un tamano manejable en GPUs de gama alta para consumo o en aceleradores de centro de datos, mientras el formato `.fitq` es determinista y agnostico al hardware (se ejecuta en CUDA `sm_70` hasta `sm_120` y en Apple Metal a traves de los motores CUDAXceed).

Es relevante ahora porque representa una variante "uncensored" del Qwen4-35B-A3B que elimina los filtros de rechazo del modelo base, y porque introduce un formato de cuantizacion portable que evita reconvertir pesos por arquitectura. La licencia es Apache 2.0 y los idiomas declarados son ingles, coreano, chino y japones; no se declara soporte de castellano. El repositorio acumula 57 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal (image-text-to-text) |
| Parametros totales | 35B (denominacion del nombre del modelo; dato no desglosado en la model card) |
| Parametros activos | 3B (denominacion A3B; dato no desglosado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis) a 3,0 bpw en el tronco; int8 en el codificador de vision |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (FITQ v1, 33.166 tensores, 35.742.006.568 bytes de tensor); repositorio de 35,8 GB |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de 35B parametros totales con 3B activos por token, orientado a tareas de entrada imagen+texto y salida de texto (pipeline `image-text-to-text`). La model card no documenta la arquitectura interna del transformer (numero de capas, configuracion de expertos, mecanismo de atencion) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco detalla si el modelo original emplea decodificacion especulativa o atencion lineal.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: FITQ 1.0 (Fewest-Instruction Trellis Quantization) genera checkpoints deterministas y neutrales al hardware, de modo que el mismo `model.fitq` se ejecuta en CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, y en Apple Metal, sin reconversion especifica. La receta exacta reportada es `fitq quantize --model OpenUncensored/Qwen4-35B-A3B-Uncensored --bpw 3.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`, con una verificacion end-to-end mediante `python -m fitq.verify` (resultado PASS) e inspeccion `vx inspect`.

## Capacidades
- Generacion de texto multimodal: entrada de imagen + texto y salida de texto (image-text-to-text).
- Razonamiento y generacion de texto en general, al proceder de la familia Qwen4 con arquitectura MoE.
- Capacidad "uncensored": el modelo base elimina los filtros de rechazo, lo que permite respuestas sin las negativas por defecto del modelo original.
- Multilingue en ingles, coreano, chino y japones; castellano no declarado.
- El formato FITQ 1.0 es portable entre arquitecturas CUDA y Apple Metal.
- Soporte de tool calling, agentes, modo thinking o capacidades de audio: no disponible (no declarado en la model card).

## Casos de uso
- Analisis de imagenes y documentos tecnicos: el pipeline image-text-to-text permite enviar capturas, diagramas o paginas escaneadas junto con una pregunta y obtener descripciones o extracciones de texto en ingles, coreano, chino o japones.
- Atencion al cliente multilingue en Asia Oriental: las cuatro lenguas soportadas (en, ko, zh, ja) cubren mercados de Corea, China y Japon en un unico checkpoint, con la ventaja de que el modelo no responde con negativas automaticas por defecto.
- Asistencia en tareas de contenido y analisis sin filtros editoriales: la variante uncensored es adecuada para entornos de investigacion, redaccion tecnica o analisis de seguridad donde se requiere evaluar contenido sensible sin que el modelo se niegue a responder.
- Investigacion academica en seguridad y alineamiento: disponer de una version uncensored con la misma base permite comparar el impacto de los filtros originales frente a la variante libre en tareas de analisis de sesgos.
- Despliegue en servidores con multiples generaciones de GPU: el formato FITQ 1.0 portable permite usar el mismo `model.fitq` en Volta, Turing, Ampere, Ada, Hopper o Blackwell sin reconvertir pesos, simplificando entornos heterogeneos de centro de datos.
- Prototipado en estaciones de trabajo con CUDA o Apple Silicon: los motores CUDAXceed y sus forks (VoltaXceed, AmpereXceed, Turbo/AdaXceed, HopperXceed, BlackwellXceed) permiten ejecutar el checkpoint en una sola GPU de gama alta o, con Metal, en equipos Apple.
- Razonamiento multimodal en aplicaciones de vision por computador: clasificacion asistida, descripcion de escenas y preguntas sobre imagenes con un modelo de 3B parametros activos, lo que reduce los costes de inferencia frente a un modelo denso de 35B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de integridad del checkpoint (verificacion PASS, SHA-256 y estadisticas `vx inspect`), sin cifras de MMLU, HumanEval, GSM8K ni comparativas de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero `model.fitq` ocupa 35.756.732.224 bytes (33,30 GiB), por lo que se necesita al menos esa VRAM mas los estados de activacion y cache KV; con 35B totales y 3B activos, la huella de calculo efectiva es menor que la de un modelo denso de 35B.
- GPU recomendadas (segun los motores CUDAXceed disponibles): Hopper (H100 SXM5 / PCIe / NVL, H200, GH200), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark), Volta (V100, Titan V) y Turing (Quadro RTX 6000/8000, 2080 Ti, T4). En Volta, Turing y Ampere los forks se declaran "Primary (Native)"; en Ada y Blackwell, "Compatible" (con ejecucion portable en `sm_100a/103a`).
- Cabe en GPU de consumo?: en GPUs de consumo solo es viable en placas con 40-48 GB o mas (RTX 50 con cuantizacion reducida adicional, A6000, RTX PRO 6000) o mediante ejecucion en Metal en Apple Silicon con memoria unificada suficiente; en una RTX 4090 (24 GB) no cabe el checkpoint a 33,30 GiB sin reduccion adicional de cuantizacion.
- Opciones de despliegue: el formato solo funciona con el ecosistema CUDAXceed y forks (CUDAXceed hub, VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed) y Apple Metal. No se declara soporte para vLLM, llama.cpp, Ollama o TGI, que no reconocen el formato `.fitq`.
- Latencia y throughput estimados: no disponible. El modelo activa 3B parametros por token, lo que deberia reducir el coste por token frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (formato FITQ) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa detallada con modelos de otros proveedores (Llama, DeepSeek, Mixtral) no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de contenido sensible: el modelo es una variante "uncensored" que elimina los filtros de rechazo del modelo base; no debe desplegarse en aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasa de alucinacion, por lo que no hay garantia de precision factual en tareas abiertas.
- Idiomas limitados: solo se declaran en, ko, zh y ja; el castellano no esta soportado oficialmente.
- Longitud de contexto desconocida: la model card no indica la ventana de contexto, lo que impide dimensionar la cache KV y la memoria necesaria para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero al ser un derivado "uncensored" conviene revisar la licencia del modelo base comunitario y la responsabilidad legal del contenido generado.
- Ecosistema cerrado de ejecucion: el formato `.fitq` solo se ejecuta con los motores CUDAXceed, de lo que se derivan dependencias de terceros y riesgo de mantenimiento si el proyecto no se actualiza.
- Ausencia de benchmarks: no hay datos publicados de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la degradacion introducida por la cuantizacion a 3,0 bpw frente al checkpoint original.
- Baja adopcion: 57 descargas y 0 likes en el momento de redactar la ficha; poca validacion comunitaria.
- Vision cuantizada a int8: el codificador de vision recibe cuantizacion int8, lo que puede degradar la precision en tareas de imagen frente al modelo base sin cuantizar.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-3.0bpw
- Modelo base comunitario: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
