# L3Digital/Agnes-3.1-Flash-MXFP8-DQ8-Basalt-Extended

## Resumen

Agnes-3.1-Flash-MXFP8-DQ8-Basalt-Extended es un empaquetado cuantizado de Agnes-3.1-Flash, un modelo de mezcla de expertos (MoE) multimodal de 48 capas desarrollado por Agnes-AI que procesa texto e imagenes y aplica razonamiento por defecto. La version publicada por L3Digital convierte los pesos BF16 del checkpoint original a 8 bits: expertos enrutados en MXFP8 sin calibracion y el resto de proyecciones junto con la tabla de n-gramas en Q8_0. El resultado es un unico archivo de 68,1 GB (63,5 GiB) que incluye el codificador de vision y la capa de borrador MTP del propio modelo.

La relevancia de este empaquetado es que permite ejecutar el modelo completo, con todos los expertos residentes en memoria, en una sola GPU NVIDIA Blackwell de 96 GB, algo impracticable con el checkpoint BF16 original. El contexto configurable llega a 1.048.576 tokens, con pruebas verificadas en prompts de hasta 245.293 tokens. El pack solo carga en el fork Basalt-Extended, no en el Basalt upstream, lo que condiciona su despliegue a una infraestructura muy concreta.

No se han publicado resultados de benchmarks estandar (GPQA Diamond, GSM8K, HumanEval, tool calling, velocidad) en el momento de escribir esta ficha; las unicas mediciones disponibles son comprobaciones de carga, funcionamiento y casos limite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, 48 capas, con capa de borrador MTP integrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens recomendados; maximo configurado 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 sin calibracion (expertos enrutados) y Q8_0 (proyecciones y tabla de n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Un archivo `.basalt` (formato del motor Basalt-Extended); tamano de 63,5 GiB / 68,1 GB |

## Arquitectura y entrenamiento

Agnes-3.1-Flash es un modelo MoE de 48 capas que acepta entradas de texto e imagen (`image-text-to-text`). Incluye una capa de borrador MTP (multi-token prediction) para decodificacion especulativa y un codificador de vision embebido en el mismo archivo de pesos. El proceso de cuantizacion parte del checkpoint BF16 de Agnes-AI: los expertos enrutados se redondean a 8 bits en formato MXFP8 sin calibracion y las demas proyecciones, junto con la tabla de n-gramas, pasan a Q8_0. El autor indica que no ha medido la distancia entre este pack y el checkpoint BF16 original.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el formato de chat del modelo antepone turnos propios al mensaje de sistema del usuario, entre ellos un prompt de identidad del fabricante, y que el razonamiento esta activado por defecto con nivel `xhigh` (configurable en `none`, `low`, `medium` y `xhigh`).

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto en una misma conversacion (`image-text-to-text`).
- Modo de razonamiento con etiquetas think activado por defecto en `xhigh`, desactivable mediante `enable_thinking: false` y regulable con `reasoning_effort`.
- Soporte de llamadas a herramientas (tool calling), con comprobacion de funcionamiento parcial: 8 de 10 pruebas de funcion pasaron; en una de las fallidas el modelo emitio una llamada a herramienta cuando se le pidieron dos en una sola respuesta.
- Decodificacion especulativa mediante capa MTP propia: en pruebas con 10 prompts y decodificacion voraz se aceptaron 2.816 de 4.024 tokens borrador.
- Manejo de contextos muy largos: prompts de 32.053, 131.183 y 245.293 tokens con codigos plantados superados en la comprobacion de casos limite (11 de 11).
- Soporte de cache de prompt y streaming, con una salvedad detectada en respuestas a prompts mayoritariamente cacheados.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes: informes de cientos de miles de tokens con graficos y tablas, ya que el modelo combina entrada de imagen con contexto de hasta 245.293 tokens verificados y una ventana configurable de 1.048.576.
- Generacion y revision de codigo con tool calling: el modelo puede invocar funciones y ejecutar flujos de varias llamadas; conviene evitar peticiones que exijan multiples llamadas simultaneas en una sola respuesta.
- Agentes con razonamiento de varios pasos: el modo de pensamiento con niveles `low`, `medium` y `xhigh` permite ajustar el presupuesto de razonamiento segun la tarea.
- Asistentes sobre imagenes tecnicas: inspeccion de capturas, planos o diagramas en entornos de escritorio o servidor local con GPU Blackwell, aprovechando el codificador de vision incluido en el archivo.
- Recuperacion de informacion en prompts masivos: con 262.144 tokens por defecto se pueden inyectar bases de conocimiento o logs completos en una sola peticion.
- Despliegue local de un solo usuario: el empaquetado esta dimensionado para una peticion simultanea (`--max-running 1`) en una RTX PRO 6000 Blackwell de 96 GB, apropiado para prototipado y desarrollo individual.
- Investigacion sobre cuantizacion MXFP8 sin calibracion: el autor no ha medido la fidelidad frente al BF16 original, por lo que este pack sirve como material para evaluar el coste de esa cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas estandar (GPQA Diamond, GSM8K, HumanEval, tool calling y velocidad) no habian terminado cuando se escribio la pagina. Las mediciones disponibles son de puesta en marcha:

| Comprobacion | Resultado |
|---|---|
| Tiempo de carga en RTX PRO 6000 Blackwell (96 GB) | 14 s |
| Memoria tras carga | 42.382 MiB en GPU; 23,2 GiB de expertos en RAM |
| Memoria tras pruebas de funcion y casos limite | 48.762 MiB (pico del contador del motor: 53.761 MiB) |
| Borrador MTP, 10 prompts, voraz | mismos 3.923 tokens con y sin borrador; 2.816 de 4.024 tokens aceptados |
| Pruebas de funcion (imagenes, clips, herramientas, niveles de pensamiento, cache) | 8 de 10 superadas |
| Casos limite y prompts largos (streaming, argumentos de herramienta, 4 codigos en 32.053 / 131.183 / 245.293 tokens) | 11 de 11 superadas |
| Velocidad con un usuario | no medida |

## Requisitos de hardware

- VRAM medida para inferencia: 42.382 MiB tras la carga y 48.762 MiB tras las pruebas de funcion, con picos de 53.761 MiB durante prompts largos. El diseno asume que todos los expertos residen en GPU.
- RAM del sistema: 125 GiB en el equipo de pruebas, con 23,2 GiB de expertos tambien en RAM. El codigo recomienda que el archivo de pesos resida en un SSD NVMe rapido, porque el motor lee la tabla de n-gramas durante la ejecucion.
- GPU recomendadas: NVIDIA Blackwell. Concretamente probado en una RTX PRO 6000 Blackwell de 96 GB. No se ha documentado otras GPU.
- Cabe en GPU de consumo: no hay informacion disponible que lo confirme, y el tamano del archivo (68,1 GB) mas la memoria medida lo descartan en tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente el fork Basalt-Extended en el commit `ddb3ec0495ea871c41bf69f71511ae10235bd4e3`. Requiere CUDA 13, CMake 3.30 o superior y GCC 13 o superior en Linux. No es compatible con el Basalt upstream ni se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Configuracion de servicio: `bin/basalt serve models/Agnes-3.1-Flash-MXFP8-DQ8.basalt --max-context 262144 --kv fp16 --vision dynamic --max-running 1`, con una sola peticion en curso simultaneamente.
- Latencia y throughput: no medidos. El unico dato cercano es un tiempo de carga de 14 s.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-MXFP8-DQ8 (este pack) | 68,1 GB | 262.144 por defecto, hasta 1.048.576 | MXFP8 + Q8_0 | Apache 2.0 | Basalt-Extended (commit `ddb3ec04`) |
| Agnes-3.1-Flash-NVFP4-DQ8 | 50,0 GB | no disponible | NVFP4 en expertos + Q8_0 | Apache 2.0 | Basalt-Extended (commit `bbf69c2b`) |
| Agnes-3.1-Flash-abliterated-MXFP8-DQ8 | no disponible | no disponible | MXFP8 + Q8_0 | Apache 2.0 | Basalt-Extended |
| Agnes-3.1-Flash (base, BF16) | no disponible | no disponible | BF16 | no disponible en la informacion | checkpoint original |
| Agnes-3.1-Pro-NVFP4-DQ8-MTP | no disponible | no disponible | NVFP4 + Q8_0 | Apache 2.0 | Basalt-Extended |

La tabla publicada por el autor (dataset `L3Digital/uncensored-local-model-tests`) solo compara ediciones sin censura, por lo que este pack no aparece en ella. El autor tampoco ha medido si mantener los expertos en 8 bits en lugar de 4 mejora las respuestas.

## Limitaciones y advertencias

- Dependencia total del fork Basalt-Extended en un commit concreto: el pack no carga en el Basalt upstream ni en motores estandar, lo que limita portabilidad y mantenimiento futuro.
- Fidelidad no medida frente al checkpoint BF16 original de Agnes-AI; la cuantizacion MXFP8 se aplico sin calibracion.
- Rendimiento no medido: no hay resultados de GPQA Diamond, GSM8K, HumanEval, tool calling ni velocidad.
- Tool calling parcialmente fallido: en una de las pruebas, al pedir dos llamadas en una misma respuesta el modelo emitio solo una.
- Problematica en cache de prompt: una respuesta a un prompt mayoritariamente cacheado no supero la comprobacion correspondiente.
- Concurrencia limitada: configurado para `--max-running 1`, es decir, una peticion simultanea.
- El formato de chat antepone turnos propios al mensaje de sistema del usuario, incluido un prompt de identidad del fabricante, lo que afecta al control del comportamiento del modelo en produccion.
- El modelo razona por defecto en nivel `xhigh`, con lo que el consumo de tokens de salida y la latencia pueden ser altos si no se ajusta `reasoning_effort`.
- La ventana por defecto del motor Basalt es de 8.192 tokens, por lo que hay que configurar `--max-context` explicitamente para aprovechar el contexto largo.
- Riesgo de alucinacion, sesgos conocidos y comportamiento por idioma: no hay informacion disponible en la documentacion revisada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, pero debe verificarse la licencia del modelo base Agnes-3.1-Flash, no disponible en esta ficha.
- El modelo y el pack son muy recientes (creados y actualizados el 2 de enero de 2027, con 0 descargas y 0 likes), sin validacion externa por parte de la comunidad.
- Requiere GPU NVIDIA Blackwell y CUDA 13: no hay ruta de despliegue documentada para hardware anterior ni para entornos Apple o AMD.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Flash-MXFP8-DQ8-Basalt-Extended
- Modelo base Agnes-3.1-Flash: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Repositorio Basalt-Extended: https://github.com/L3DigitalNet/basalt-extended
- Repositorio Basalt upstream: https://github.com/jesdga95/basalt
- Pruebas del pack (TESTS.md): https://huggingface.co/L3Digital/Agnes-3.1-Flash-MXFP8-DQ8-Basalt-Extended/blob/main/TESTS.md
- Notas del proceso de creacion: https://gist.github.com/chrisdpurcell/ba9958c807559862984e9af10ed12d42
- Version de 4 bits (NVFP4): https://huggingface.co/L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended
- Version abliterated en 8 bits: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-MXFP8-DQ8-Basalt-Extended
- Version abliterated en 4 bits: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended
- Agnes 3.1 Pro: https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Agnes 3.1 Pro DERISKED: https://huggingface.co/L3Digital/Agnes-3.1-Pro-DERISKED-NVFP4-DQ8-MTP-Basalt-Extended
- Tabla comparativa de ediciones sin censura: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
