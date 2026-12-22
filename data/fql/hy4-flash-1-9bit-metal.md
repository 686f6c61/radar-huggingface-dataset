# fql/Hy4-flash-1.9bit-Metal

## Resumen

Hy4-flash-1.9bit-Metal es una cuantizacion post-entrenamiento del modelo Hy4-flash de Tencent, un mixture-of-experts (MoE) de 512 expertos, publicada por el usuario fql en Hugging Face. El objetivo es reducir el peso del modelo de 311 GB (en 16 bits, solo el modelo de lenguaje) a 39,7 GB de pesos cuantizados, permitiendo su ejecucion en GPUs de Apple Silicon mediante kernels de Metal escritos a medida. La cuantizacion emplea codigos trellis con tail-biting sobre teselas de 16 x 16, con realimentacion de error de segundo momento, escalas por fila y por columna y una transformada de Hadamard en un lado de la proyeccion `down`.

El modelo base es un MoE de 512 expertos orientado a generacion de texto, con modo de razonamiento ("thinking") y capacidades de tool calling y agentes. La cuantizacion es agresiva: los expertos enrutados promedian 1,88 bits por peso (entre 1 y 4 bits por panel de 16 neuronas), mientras que el trunk y la cabeza de salida promedian 4,1 bits. Se eliminaron 841 de los 20.992 expertos y se estrecharon 4.027.

Es relevante porque demuestra una via de compresion extrema (por debajo de 2 bits por peso en los expertos) disenada conjuntamente con kernels de Metal, algo poco comun en el ecosistema abierto. La advertencia principal es que el formato no es GGUF, MLX ni un checkpoint de Transformers, y en el momento de la subida ningun motor publico lo cargaba: solo existe una especificacion (`FORMAT.md`) y un decodificador de referencia en Python y NumPy (`hy4_decode.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de 512 expertos, transformer (modelo base Hy4-flash) |
| Parametros totales | No disponible en la informacion proporcionada (se citan 148,6 B en expertos enrutados y 6,4 B en trunk y cabeza de salida) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis-coded quantization con tail-biting, 1,88 bits/peso de media en expertos (1 a 4 bits por panel de 16 neuronas), 4,1 bits/peso de media en trunk y cabeza (3 a 6 bits), 4 a 16 bits en embedding, drafter, vision y tensores pequenos |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (con terminos adicionales para servicios comerciales grandes, seccion 10) |
| Formato de pesos | Formato propietario `pack/` (no GGUF, no MLX, no safetensors de Transformers); especificacion en `FORMAT.md` y decodificador de referencia `hy4_decode.py` |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un MoE de 512 expertos. La cuantizacion se aplica sobre el checkpoint BF16 sin entrenamiento ni destilacion adicional: es una cuantizacion post-entrenamiento pura. Los codigos trellis con tail-biting se aplican sobre teselas de 16 x 16, con realimentacion de error de segundo momento, escalas por fila y por columna, y una transformada de Hadamard en un lado de la proyeccion `down`. El codigo se diseno junto con los kernels de Metal de forma que una multiplicacion produce cuatro pesos y no se usan tablas de busqueda (lookup tables).

La estructura del repositorio separa los pesos cuantizados (`pack/`, 39,7 GB) de las cuatro tablas de busqueda de n-gramas del modelo (`engram/`, 126,7 GB, sin modificar, que el motor lee desde el SSD) y del tokenizador, plantilla de chat y configuracion (`tokenizer/`, 9 MB). Ademas del modelo principal, el paquete incluye un drafter (para decodificacion especulativa) y pesos de vision. Durante la cuantizacion se eliminaron 841 de los 20.992 expertos y se estrecharon 4.027. La tecnica se apoya en QTIP, QuIP#, GPTQ y EXL3, y algunos codigos de expertos y del trunk usan constantes de Sushi (licencia MIT).

## Capacidades

- Generacion de texto en modo estandar y en modo de razonamiento ("thinking"), con etiquetas think en el prompt.
- Razonamiento de varios pasos y resolucion de problemas complejos (evaluado en GPQA Diamond y LiveCodeBench).
- Generacion y edicion de codigo, con buen rendimiento en LiveCodeBench v6 y DeepSWE.
- Tool calling y function calling, evaluado en BFCL en sus variantes single-turn, multi-turn y memory.
- Comportamiento de agente y automatizacion (evaluado en AutomationBench).
- Seguimiento de instrucciones (IFBench), con una diferencia notable entre modo thinking y modo sin thinking.
- Capacidades de vision (el paquete incluye pesos de vision cuantizados a 4-16 bits).
- Decodificacion especulativa mediante un drafter incluido en el paquete.
- Contexto largo (evaluado en LongBench v2); la longitud exacta de contexto no esta disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local sobre Mac con Apple Silicon: el modelo cabe en 39,7 GB de pesos cuantizados, por lo que puede ejecutarse en equipos con memoria unificada de 64 GB o superior, ofreciendo generacion de codigo y razonamiento sin depender de la nube.
- Automatizacion de flujos de trabajo con agentes: su soporte de tool calling (BFCL single-turn 75,0; multi-turn 58,3; memory 83,0) permite encadenar llamadas a APIs y herramientas en tareas de automatizacion, aunque AutomationBench baja respecto al FP8 (46,8 frente a 50,3).
- Razonamiento tecnico y cientifico: GPQA Diamond al 90,6% lo hace adecuado para preguntas de dominio experto en un entorno local, con la ventaja de privacidad al no salir los datos del equipo.
- Analisis de documentos largos: LongBench v2 al 63,4% indica capacidad para tareas de comprension sobre contextos extensos, util en revision de codigo o analisis de informes.
- Investigacion en cuantizacion extrema: el repositorio incluye `FORMAT.md` y `hy4_decode.py`, lo que lo convierte en material de referencia para estudiar cuantizacion trellis por debajo de 2 bits y su implementacion en Metal.
- Evaluacion de decodificacion especulativa: al incluir un drafter cuantizado, sirve para medir el impacto de la decodificacion especulativa en modelos MoE comprimidos.
- Prototipado de inferencia en Metal: util para desarrolladores que quieran implementar motores de inferencia para Apple Silicon partiendo de la especificacion del formato.

## Benchmarks y rendimiento

| Benchmark, % correct | FP8 release | Este modelo |
|---|---|---|
| DeepSWE 1.1 | 58,0 | 61,9 |
| AutomationBench | 50,3 | 46,8 |
| LiveCodeBench v6 | 68,3 | 68,8 |
| GPQA Diamond | 92,2 | 90,6 |
| LongBench v2 | 65,6 | 63,4 |
| IFBench, thinking | 76,4 | 75,8 |
| IFBench, no thinking | 37,0 | 33,5 |
| BFCL memory | 83,4 | 83,0 |
| BFCL multi-turn | 58,6 | 58,3 |
| BFCL single-turn | 74,5 | 75,0 |

La perdida de calidad respecto a la version FP8 es moderada en la mayoria de tareas (0,3 a 3,5 puntos), con una mejora en DeepSWE 1.1 (+3,9) y LiveCodeBench v6 (+0,5). Las mayores caidas se dan en AutomationBench (-3,5) e IFBench sin thinking (-3,5).

## Requisitos de hardware

- Pesos cuantizados: 39,7 GB en `pack/`. Las tablas de n-gramas (`engram/`) suman 126,7 GB y el motor las lee desde el SSD, por lo que se necesita espacio en disco para el total de 166,4 GB.
- Memoria: para inferencia en Apple Silicon se requiere memoria unificada suficiente para los 39,7 GB de pesos mas la cache KV y el estado de ejecucion; no se especifica un minimo exacto en la informacion disponible. Un Mac con 64 GB de memoria unificada es el punto de partida razonable; 96 GB o 128 GB dan mas margen.
- GPU recomendadas: Apple Silicon con soporte Metal (series M). No se proporcionan modelos concretos ni resultados de latencia.
- GPU consumer NVIDIA: no aplica, ya que los kernels estan disenados para Metal y el formato no es compatible con llama.cpp, vLLM ni TGI.
- Opciones de despliegue: no hay motor publico que cargue este formato en el momento de la subida. Solo existe el decodificador de referencia `hy4_decode.py` (Python y NumPy), que convierte tensores a punto flotante pero no es un motor de inferencia optimizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Hy4-flash-1.9bit-Metal | MoE de 512 expertos; 148,6 B en expertos enrutados; 6,4 B en trunk y cabeza | No disponible | Tencent Hy License 1.0 | Formato propietario `pack/`; sin motor publico |
| tencent/Hy4-flash (BF16) | Mismo modelo base; 311 GB solo el modelo de lenguaje | No disponible | Tencent Hy License 1.0 | Checkpoint estandar |
| tencent/Hy4-flash-FP8 | Mismo modelo base en FP8 | No disponible | Tencent Hy License 1.0 | Safetensors; sus cuatro primeros shards coinciden con `engram/` |

La comparativa se limita a las variantes del mismo modelo base, porque no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. Frente a la version FP8, este modelo reduce el peso de los pesos cuantizados a 39,7 GB con una perdida de calidad de entre 0 y 3,5 puntos en la mayoria de benchmarks, a cambio de requerir un motor especifico para Metal.

## Limitaciones y advertencias

- El formato no es GGUF, MLX ni Transformers, y en el momento de la subida ningun motor publico lo cargaba. Sin implementar un motor propio a partir de `FORMAT.md`, el modelo no es directamente utilizable.
- Requiere leer 126,7 GB de tablas de n-gramas desde el SSD durante la inferencia, lo que puede limitar el rendimiento si el almacenamiento no es rapido.
- La cuantizacion a 1,88 bits de media en los expertos implica una perdida de calidad medible: AutomationBench cae 3,5 puntos e IFBench sin thinking cae 3,5 puntos respecto al FP8.
- El modo sin thinking rinde mucho peor que el modo thinking (33,5 frente a 75,8 en IFBench), por lo que conviene activar el razonamiento en tareas de instrucciones.
- Se eliminaron 841 expertos y se estrecharon 4.027, lo que puede afectar a dominios poco representados.
- La licencia Tencent Hy License 1.0 incluye terminos adicionales para servicios comerciales grandes (seccion 10); es necesario revisarlos antes de un uso comercial a escala.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que no hay validacion comunitaria del funcionamiento del formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fql/Hy4-flash-1.9bit-Metal
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Version FP8 del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Paper QuIP#: https://arxiv.org/abs/2402.04396
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Repositorio EXL3: https://github.com/turboderp-org/exllamav3
- Repositorio Sushi: https://github.com/beamivalice/sushi
