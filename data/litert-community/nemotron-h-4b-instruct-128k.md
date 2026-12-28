# litert-community/Nemotron-H-4B-Instruct-128K

## Resumen
Nemotron-H-4B-Instruct-128K es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA, aqui en su variante convertida y cuantizada a int8 para el runtime LiteRT-LM de Google. La arquitectura es un hibrido de tres tipos de capas: 24 capas Mamba2 de escaneo selectivo, 24 capas MLP convencionales y 4 capas de atencion agrupada por consultas (GQA), que suman 52 capas en total. El modelo original se presento con una ventana de contexto de 128K tokens (de ahi el sufijo 128K) y una orientacion clara hacia inferencia en dispositivo.

La relevancia de esta ficha radica en dos factores. Por un lado, permite ejecutar un modelo hibrido Mamba2 sobre GPU y CPU de movil y portatil con el formato `.litertlm` y unos 4,81 GB en disco. Por otro, contiene una advertencia de licencia muy relevante: el archivo `Nemotron-H-4B-Instruct-128K_int8.litertlm` se retiro del repositorio el 15 de octubre de 2026 porque la licencia de la revision de NVIDIA desde la que se convirtio (la NVIDIA Internal Scientific Research and Development Model License) no permite redistribuir modelos derivados. El modelo no esta disponible para descarga desde este repositorio; las mediciones publicadas son un registro historico del archivo eliminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido: 24 capas Mamba2 (escaneo selectivo) + 24 capas MLP + 4 capas de atencion GQA (52 capas en total) |
| Parametros totales | ~4.000 millones (4B, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; presupuesto de KV de 4096 tokens en la conversion del archivo publicado |
| Tipos de cuantizacion | int8 dinamico en capas lineales y embedding; convoluciones y barrido (scan) en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Internal Scientific Research and Development Model License |
| Formato de pesos | `.litertlm` (LiteRT-LM, runtime `litert-lm` >= 0.15); cuantizacion int8 |

## Arquitectura y entrenamiento
El modelo sigue la familia Nemotron-H de NVIDIA: un hibrido de estado recurrente y atencion. Las 24 capas Mamba2 mantenienen un estado recurrente conv+SSM de tamano constante, las 24 capas MLP no mantienen estado y solo las 4 capas de atencion GQA conservan clave-valor, lo que reduce de forma drastica el crecimiento de memoria con la longitud de contexto. Segun la model card, el estado KV en el archivo publicado esta limitado a un presupuesto de 4096 tokens.

La model card de la conversion recoge medidas de fidelidad: la exportacion en float iguala al modelo original de Hugging Face en 8 posiciones de decodificacion con una diferencia maxima de logits de 5,8e-05, correlacion 1.000000, y el mismo top-1 y top-5 en todas las posiciones. Tambien documenta una prueba de 8 preguntas con 8 de 8 aciertos en CPU y 8 de 8 en GPU (Mac, litert-lm 0.16.0), y 7 de 8 clases en iPhone 17 Pro sobre Metal, con una casi-falta aritmetica identica en ambos backends. No se detallan en la informacion proporcionada los datos de preentrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto en ingles con plantilla de chat de Nemotron-H.
- Conversacion multi-turno segun la model card; el aviso sobre "un Engine por conversacion" afecta a la gestion del estado recurrente del runtime.
- Interaccion con tool calling: el modelo genero marcados `<TOOLCALL>[]</TOOLCALL>` durante las pruebas, lo que confirma que emitter como formato de llamadas a herramientas.
- Adecuado para tareas de razonamiento basico y aritmetica, aunque la model card documenta fallos en pruebas aritmeticas compuestas.
- Ejecucion totalmente delegada en GPU con el runtime LiteRT-LM, y tambien en CPU.
- Idiomas distintos del ingles: no disponible en la informacion.

## Casos de uso
- Inferencia en dispositivo movil: ejecutar un modelo de 4B y 128K de contexto teorico en un telefono o portatil sin conexion a servidores, aprovechando que solo 4 capas mantienen KV y la memoria queda casi plana con la longitud de contexto.
- Asistentes de chat locales con estado: construir un asistente conversacional en una aplicacion movil o de escritorio donde la latencia de prefill (0,37 s con 256 tokens en M4 Max GPU) permite respuestas casi inmediatas.
- Clasificacion y resumen de documentos largos: usar la ventana de contexto nominal de 128K en el modelo base para tareas de lectura y extraccion, teniendo en cuenta que el archivo convertido limita la KV a 4096 tokens.
- Prototipado en bordes con ahorro de memoria: escenarios donde la memoria RAM/VRAM sea restringida y un transformer puro de 4B no quepa, gracias al estado constante de Mamba2.
- Integracion de tool calling en agentes locales: el soporte de formato de llamadas a herramientas permite conectar el modelo a APIs del dispositivo (calendario, correo, ficheros) desde un runtime LiteRT-LM.
- Experimentacion en investigacion sobre arquitecturas hibridas: comparar el rendimiento Mamba2+MLP+atencion frente a transformers en tareas de generacion en CPU/GPU, con el aviso de que el archivo int8 ya no se puede redistribuir.
- Evaluacion de cuantizacion int8: usar los datos de paridad de logits (5,8e-05 de diferencia maxima) como referencia para estudiar la degradacion de cuantizacion en modelos hibridos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Los unicos datos de rendimiento proporcionados son del benchmark `litert-lm benchmark` (litert-lm 0.16.0) en Apple M4 Max, con `-p 256 -d 256 --runs 3 --cache no`:

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU | 724 tok/s | 75,0 tok/s | 0,37 s |
| CPU | 99 tok/s | 20,1 tok/s | 2,63 s |

## Requisitos de hardware
- Tamano del archivo convertido: 4.806.777.392 bytes (~4,81 GB) en int8, suficiente para memoria de pesos en GPU de 8 GB o incluso 6 GB con overhead reducido.
- GPU recomendadas: GPU integrada de Apple M4 Max (se proporcionan datos de 75 tok/s en decodificacion), iPhone 17 Pro con Metal (ejecucion verificada). No se han facilitado datos para GPU NVIDIA como A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, con 6-8 GB VRAM deberia caber el archivo int8; no se dan mediciones especificas.
- Opciones de despliegue: `litert-lm` (>= 0.15, con backends CPU y GPU) sobre macOS, iOS/Android; el modelo base puede desplegarse con el ecosistema Hugging Face, aunque la informacion disponible no detalla runtime.
- Latencia y throughput: TTFT 0,37 s en GPU y 2,63 s en CPU en M4 Max; decode 75 tok/s en GPU y 20,1 tok/s en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa. La comparativa se limita a dimensiones estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-H-4B-Instruct-128K (LiteRT) | 4B | 128K nominal; 4096 KV en archivo convertido | NVIDIA Internal Scientific R&D | Archivo eliminado del repo el 15-10-2026 |
| Nemotron-H-4B-Instruct-128K (original) | 4B | 128K | NVIDIA Internal Scientific R&D | En nvidia/Nemotron-H-4B-Instruct-128K |
| Alternativas de 4B en formato LiteRT | no disponible en la informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia restrictiva: la NVIDIA Internal Scientific Research and Development Model License no permite redistribuir el modelo ni modelos derivados, motivo por el que la conversion fue retirada. No se puede usar comercialmente sin autorizacion de NVIDIA.
- El archivo `Nemotron-H-4B-Instruct-128K_int8.litertlm` no esta disponible en el repositorio; los datos de rendimiento son historicos.
- Riesgo de alucinacion y errores aritmeticos: la model card documenta una "casi-falta" aritmetica en una prueba compuesta identica en ambos backends.
- Limitacion de contexto en la conversion: el presupuesto KV de 4096 tokens difiere de los 128K nominales del modelo base, por lo que tareas de contexto largo no se deben asumir en el formato convertido.
- Bug del runtime: en litert-lm 0.18.0, reutilizar un Engine para varias conversaciones no resetea el estado recurrente; hay que crear un Engine nuevo por conversacion. Existe parche en main (e1f86b05, 3-11-2026), no incluido en v0.19.1.
- Idiomas: la informacion disponible no indica soporte multilingue; se debe asumir ingles como idioma principal.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/litert-community/Nemotron-H-4B-Instruct-128K
- Modelo base: https://huggingface.co/nvidia/Nemotron-H-4B-Instruct-128K
- Licencia NVIDIA: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue sobre estado entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con el parche: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Medicion de LiteRT en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
