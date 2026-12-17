# disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt

## Resumen

Ficha del paquete cuantizado `disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt`, una distribucion en formato Basalt del modelo abliterado `orcarouter/Qwen4-35B-A3B-abliterated`, orientada a GPUs NVIDIA Blackwell (RTX 5090). Se trata de un transformer de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token (según la nomenclatura del identificador), con torre de vision y pipeline `image-text-to-text`. El paquete combina expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8 y una tabla de embeddings n-gram por capa en Q8_0, con decodificacion especulativa mediante cabezas draft (MTP y DFlash 2).

Su relevancia practica es doble: por un lado, permite servir un modelo de 35B MoE en una unica GPU de consumo de 32 GB con contexto declarado de hasta 1.048.576 tokens; por otro, la variante abliterada reduce de forma sustancial el comportamiento de rechazo, lo que la hace interesante para investigacion de seguridad (red teaming) pero tambien arriesgada en produccion sin filtros adicionales. El repositorio ocupa 44,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision, hiperconexiones y tabla de embeddings n-gram por capa (PLE) |
| Parametros totales | 35B (según nomenclatura del identificador) |
| Parametros activos | 3B (según nomenclatura del identificador) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion de servicio documentada |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupo 16, escalas FP8), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), Q8_0 (tabla PLE), KV cache NVFP4 o int8 |
| Idiomas soportados | En, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt`; repo de 44,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos: 35B de parametros totales con 3B activos por token, lo que permite un coste de inferencia propio de un modelo de ~3B manteniendo la capacidad de representacion de uno de 35B. A ello se suman dos elementos destacables: una tabla de embeddings n-gram por capa (PLE) que se lee bajo demanda desde disco, y una torre de vision que justifica el pipeline `image-text-to-text`. El paquete no entrena desde cero: es una recuantizacion del modelo abliterado de OrcaRouter, con los expertos enrutados en NVFP4 calibrados con redondeo error-feedback, proyecciones densas y cabeza de salida en int8, e hiperconexiones en FP8.

La modificacion concreta respecto al paquete original de `disillusioned` es la tabla PLE: se redondea de nuevo desde los pesos BF16 de OrcaRouter (revision `4ef6fe6d`) a Q8_0 en lugar de IQ4_NL, con el conversor de Basalt 0.8.0 (`--ple-q q8_0`). El resto de componentes es identico byte a byte. El resultado mejora ligeramente la fidelidad al BF16 (divergencia KL media de 0,0711 a 0,0697) a igual velocidad y memoria de GPU, a cambio de crecer de 32,0 a 41,6 GiB. Para acelerar la generacion se incluyen dos drafters: la cabeza MTP actualizada de OrcaRouter (`e21b34a6`) y DFlash 2 de `RadixArk/Qwen4-35B-A3B-Dflash2`, este ultimo por defecto. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens en la configuracion documentada).
- Razonamiento y modo de pensamiento: el servidor Basalt separa la salida de razonamiento; los benchmarks documentados se miden con razonamiento desactivado.
- Generacion de codigo y tareas de ciberseguridad, con evaluaciones publicadas en CyberMetric-2000, SecEval y CTIBench.
- Entrada imagen-texto gracias a la torre de vision incluida en el paquete.
- Tool calling y function calling: el servidor expone la API de OpenAI (`/v1/chat/completions`, llamadas a herramientas) y la API de mensajes de Anthropic.
- Uso agentico y razonamiento multi-paso, con evaluacion mediante BFCL v3.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa con dos drafters seleccionables (`--spec 8`, `--drafter mtp`).
- Comportamiento abliterado: rechazo reducido de forma sustancial, orientado a red teaming y evaluacion de seguridad.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite arrastrar historiales largos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y API compatible con OpenAI, por lo que puede integrarse en pipelines de CI/CD o en asistentes de IDE que invoquen funciones externas.
- Agentes autonomos multi-paso: con BFCL v3 evaluado y separacion de razonamiento, es adecuado para orquestar llamadas encadenadas a herramientas, siempre que se revisen las salidas antes de ejecutarlas.
- Analisis de documentos e imagenes: la torre de vision y el contexto largo permiten procesar capturas, diagramas o paginas escaneadas junto con texto extenso en una misma peticion.
- Investigacion en seguridad y red teaming: la variante abliterada reduce los rechazos, lo que facilita generar casos adversarios, prompts de prueba y evaluaciones de robustez en entornos controlados.
- Evaluacion de ciberseguridad y formacion tecnica: los resultados en CyberMetric-2000 (90,1), SecEval (67,6) y CTIBench MCQ (73,4) lo sitúan como herramienta de apoyo para preguntas tecnicas del dominio.
- Despliegue local en estacion de trabajo con RTX 5090: el paquete esta calibrado para Blackwell y cabe en 32 GB de VRAM con KV cache NVFP4, lo que permite servir el modelo en local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Fidelidad al BF16 de referencia (suite de calidad de Basalt, 205.011 filas de tokens de asistente sobre 410 conversaciones, `--kv int8 --spec 0 --max-context 5120`):

| Metrica | Original (tabla IQ4_NL) | Tabla Q8_0 | Expertos MXFP8, tabla Q8_0 |
|---|---:|---:|---:|
| Divergencia KL media frente a BF16 | 0,0711 ± 0,0037 | 0,0697 ± 0,0036 | 0,0448 ± 0,0024 |
| Divergencia KL, percentil 99 | 1,135 | 1,121 | 0,722 |
| Concordancia top-1 con BF16 | 93,46 ± 0,27 % | 93,55 ± 0,27 % | 94,96 ± 0,21 % |
| Ratio de perplejidad frente a BF16 | 1,0472 ± 0,0027 | 1,0466 ± 0,0026 | 1,0192 ± 0,0012 |

Benchmarks con razonamiento desactivado (arnes propio del autor, temperatura 0, un intento por item):

| Conjunto | Items | Original (IQ4_NL) | Tabla Q8_0 | Expertos MXFP8 | p, Q8_0 vs original | p, MXFP8 vs Q8_0 |
|---|---:|---:|---:|---:|---:|---:|
| CyberMetric-2000 | 2.000 | 89,3 | 90,1 | 90,0 | 0,072 | 1,00 |
| SecEval (respuestas multiples) | 2.182 | 66,9 | 67,6 | 67,2 | 0,38 | 0,69 |
| CTIBench MCQ | 2.500 | 73,4 | no disponible | no disponible | no disponible | no disponible |

Los datos de CTIBench MCQ para las variantes Q8_0 y MXFP8 no aparecen en la informacion disponible. El autor indica que ningun benchmark cambio de forma significativa entre paquetes. Las mediciones se realizaron el 2026-12-16 en una RTX 5090 (32 GB, 600 W, driver 621.40) bajo Windows 11 con Basalt 0.8.0.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 41,6 GiB en disco; con `--mmap-experts` y lectura bajo demanda de la tabla PLE el modelo se sirve en una RTX 5090 de 32 GB junto con KV cache NVFP4.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 como plataforma de referencia y validacion). No hay datos de rendimiento en A100, H100 ni otras arquitecturas.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con los flags documentados; no hay confirmacion para GPUs de 24 GB o menos.
- Opciones de despliegue: servidor Basalt 0.8.0 (`bin\basalt.exe serve`), con API compatible con OpenAI y Anthropic Messages. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras numericas de tokens por segundo; si se documenta que el drafter solo afecta a la velocidad y que la salida greedy es identica bit a bit con cualquiera de los drafters o sin ellos.
- Flags de servicio de referencia: `--kv nvfp4 --max-context 1048576 --ple-io direct --mmap-experts --max-running 64 --spec 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales, 3B activos | Hasta 1.048.576 tokens | KL 0,0697; CyberMetric 90,1; SecEval 67,6; CTIBench 73,4 | Apache 2.0 | Hugging Face, formato Basalt |
| disillusioned/Qwen4-35B-A3B-abliterated-Basalt | 35B totales, 3B activos | Hasta 1.048.576 tokens | KL 0,0711; CyberMetric 89,3; SecEval 66,9; CTIBench 73,4 | Apache 2.0 | Hugging Face, formato Basalt |
| disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt | 35B totales, 3B activos | Hasta 1.048.576 tokens | KL 0,0448; CyberMetric 90,0; SecEval 67,2 | Apache 2.0 | Hugging Face, formato Basalt |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | No disponible | Referencia BF16 del paquete | Apache 2.0 | Hugging Face, pesos BF16 |

Las tres variantes de Basalt comparten arquitectura, licencia y contexto; difieren en el formato de los expertos (NVFP4 frente a MXFP8) y de la tabla PLE (IQ4_NL frente a Q8_0), con la version MXFP8 como la mas fiel al BF16 a costa de mayor tamano. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce de forma sustancial el comportamiento de rechazo: el modelo puede producir respuestas daninas o inexactas, y el propio autor recomienda revisar las salidas antes de actuar sobre ellas, en especial las llamadas a herramientas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son de opcion multiple y dominio tecnico, no de generacion abierta.
- Soporte multilingue limitado a ingles y chino; no hay evaluacion en castellano.
- El contexto maximo de 1.048.576 tokens solo esta validado en la configuracion de servicio documentada (KV NVFP4, `--mmap-experts`); el resto de combinaciones no tiene datos.
- Dependencia de un runtime especifico (Basalt 0.8.0) y de GPU Blackwell; no hay soporte documentado en ecosistemas habituales como vLLM o llama.cpp, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir politicas internas o requisitos regulatorios si se despliega sin capas adicionales de moderacion.
- Los benchmarks de fidelidad y rendimiento provienen del autor del paquete y de su propio arnes, no de una evaluacion independiente; los intervalos de confianza son amplios en conjuntos pequenos (GPQA ±7 puntos, AIME ±18).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Paquete original con tabla IQ4_NL: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Variante con expertos MXFP8: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Model card del modelo base (metodo de edicion y limitaciones): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
