# geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt

## Resumen

OrcaRouter Qwen4 35B A3B para Basalt es un empaquetado cuantizado del modelo orcarouter/Qwen4-35B-A3B-abliterated, un fine-tune del base Qwen/Qwen4-35B-A3B, preparado especificamente para el motor de inferencia Basalt. El autor del empaquetado es geoffsym, y el artefacto resultante sigue el mismo esquema de secciones que el pack oficial jesdga/Qwen4-35B-A3B-Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla de n-gramas en IQ4_NL, torre de vision en BF16 y un drafter de decodificacion especulativa basado en RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token, y soporta entrada de imagen y texto (pipeline image-text-to-text). La variante "abliterated" elimina los rechazos del fine-tune original, lo que cambia el perfil de comportamiento en produccion y exige controles adicionales de seguridad y moderacion.

La relevancia actual de este artefacto es fundamentalmente de infraestructura: no es un modelo nuevo, sino una conversion de pesos optimizada para Basalt 0.7.0 o superior sobre NVIDIA Blackwell (sm_120), con un tamano de 32,02 GiB y una ventana de contexto que el autor demuestra hasta 1.048.576 tokens. Su interes practico esta en el rendimiento medido en hardware de consumo (RTX 5060 Ti de 16 GB) y en la integracion de decodificacion especulativa, no en mejoras de capacidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; empaquetado Basalt |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion de servicio de ejemplo (`--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), IQ4_NL (tabla de n-gramas), BF16 (torre de vision), KV int8 o fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamano 34.384.266.248 bytes (32,02 GiB) |

## Arquitectura y entrenamiento

La arquitectura de base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, al que se anade una torre de vision para el procesamiento de imagenes. El pack Basalt reorganiza los pesos en secciones con precisiones mixtas: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla de n-gramas en IQ4_NL y torre de vision en BF16. Ademas incorpora un drafter Dflash2 para decodificacion especulativa, que en las mediciones del autor alcanza una tasa de aceptacion de borradores del 63,9% al 68,6%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en el modelo base. El autor documenta un detalle tecnico relevante sobre la calibracion: la calibracion NVFP4 oficial de los expertos (`--expert-stats`) requiere ejecutar los pesos en BF16 en vLLM, algo inviable en su hardware, por lo que los expertos enrutados se redondearon con escalas de minimos cuadrados. Segun el autor, esto anade aproximadamente 0,007 KLD (0,4% en top-1) respecto al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. El proceso de construccion se documenta en cuatro pasos encadenados de conversion (`--ple-q iq4_nl`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter`, y `--one-copy`).

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4 35B A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Decodificacion especulativa integrada mediante el drafter Dflash2, con tasas de aceptacion medidas del 63,9% al 68,6%.
- Servicio con contexto largo: la configuracion de ejemplo admite hasta 1.048.576 tokens con KV en int8.
- Perfil "abliterated": el fine-tune elimina los rechazos del modelo original, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagen: el modelo puede procesar entradas de hasta 1.048.576 tokens con KV en int8, lo que permite cargar manuales tecnicos, expedientes o informes con figuras en una sola ventana y hacer preguntas sobre el conjunto completo.
- Procesamiento de imagenes en pipelines de accesibilidad: la torre de vision en BF16 permite describir capturas, diagramas o graficos y generar texto alternativo o resumenes estructurados en lote.
- Despliegue en hardware de consumo: con 13,99 GiB de VRAM y 22,12-22,30 GiB de RAM medidos en una RTX 5060 Ti de 16 GB, es viable ejecutar un MoE de 35B en una unica GPU de gama media-alta con Basalt.
- Prototipado de asistentes con contexto masivo: la ventana de 1M tokens y el KV int8 permiten construir demos de agentes que mantienen historiales largos sin truncado agresivo.
- Evaluacion de decodificacion especulativa: el pack incluye el drafter Dflash2 y sirve como banco de pruebas para medir tasas de aceptacion y throughput en Blackwell (sm_120).
- Investigacion sobre alineacion y rechazos: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar los rechazos, siempre en entornos controlados y con moderacion externa.
- Servicio de inferencia en produccion con Basalt: el comando de servicio documentado (`basalt-inference serve`) permite levantar el modelo con alias, contexto maximo y reserva de VRAM configurables.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borradores | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1786,8 | 167,9 | 63,9% | 13,99 | 22,12 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1858,9 | 184,2 | 68,6% | 13,99 | 22,30 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento de inferencia, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB medidos en la configuracion de servicio con `--vision dynamic` y `--vram-reserve-mib 1024`.
- RAM del sistema: 22,12 GiB con KV fp16 y 22,30 GiB con KV int8 en las pruebas del autor.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt 0.7.0 o superior; el autor valida en RTX 5060 Ti de 16 GB. Otras GPU Blackwell (por ejemplo, serie RTX 50 o datacenter Blackwell) no estan verificadas en la informacion disponible.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB segun las mediciones del autor.
- Opciones de despliegue: Basalt (`basalt-inference serve`). vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato `.basalt` segun la informacion disponible.
- Throughput medido: 1786,8 t/s de prefill y 167,9 t/s de decode con contexto de 262.144 y KV fp16; 1858,9 t/s de prefill y 184,2 t/s de decode con contexto de 1.048.576 y KV int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt (este) | 35B totales / 3B activos | hasta 1.048.576 | `.basalt` | Apache 2.0 | Conversion no calibrada de expertos NVFP4; requiere Basalt 0.7.0+ en Blackwell |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | no disponible | Pack de referencia con calibracion NVFP4 oficial de expertos |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base del que deriva este pack, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Modelo original de Qwen, sin fine-tune abliterated |

## Limitaciones y advertencias

- El pack no usa la calibracion NVFP4 oficial de expertos: el autor estima unas 0,007 KLD adicionales (0,4% en top-1) respecto al pack calibrado.
- La variante abliterated elimina los rechazos del modelo original, lo que incrementa el riesgo de generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Dependencia de hardware y software muy especifica: Basalt 0.7.0 o superior y NVIDIA Blackwell (sm_120). No es portable a vLLM, llama.cpp, Ollama o TGI.
- El formato `.basalt` es propietario del motor Basalt; la integracion en stacks existentes exige adaptadores.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las mediciones del autor.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede incumplir politicas de plataformas o normativas sectoriales; conviene revision legal antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
