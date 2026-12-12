# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB

## Resumen
Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB es un pack de cuantizacion de la comunidad, publicado por JRamirez-UAB, sobre el modelo base ukisai/Swift-Qwen4-35B-A3B. Se distribuye como un unico fichero de pesos en formato Basalt (22,3 GB) pensado para ejecutarse en una GPU Blackwell con 96 GB de VRAM, como la NVIDIA RTX PRO 6000 Server Edition. El modelo sigue la arquitectura Qwen4-35B-A3B, con mezcla de expertos (MoE) y una tabla de embeddings n-gram por capa, y conserva la ventana de contexto nativa de 1.048.576 tokens.

El pack aplica cuantizacion EXL3 a 4,0 bits por peso en todos los expertos enrutados, mantiene las proyecciones densas en Q8_0 y toma la cabeza (INT8), las hiperconexiones (FP8), el borrador especulativo DFlash2 y la torre de vision de un pack NVFP4 del mismo modelo. La tabla n-gram de 41 GB no va incluida: se sirve de forma externa mediante el servicio service-ple. El objetivo declarado del autor es un agente local de administracion de sistemas Linux (opencode con tool calling) en castellano para un departamento de TI universitario.

Su relevancia es doble: demuestra que un MoE de 35B con vision y contexto de un millon de tokens puede servirse en una sola tarjeta profesional, y publica mediciones concretas de calidad de cuantizacion (KLD 0,0512 frente al BF16) y de rendimiento (hasta 936 tok/s agregados en decodificacion con 8 peticiones). Es un artefacto experimental, no una release oficial de ukisai, Qwen ni RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla de embeddings n-gram por capa, torre de vision y borrador especulativo DFlash2 (MTP) |
| Parametros totales | 35B (aproximado por el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (probado con agujas hasta 965k) |
| Tipos de cuantizacion | EXL3 4,0 bpw en expertos enrutados; Q8_0 en proyecciones densas; INT8 en cabeza; FP8 en hiperconexiones |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Basalt (fichero unico `.basalt`); no incluye GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos de la familia Qwen4-35B-A3B, con 35B parametros totales y aproximadamente 3B activos por token. Una particularidad arquitectonica es la incorporacion de una tabla de embeddings n-gram por capa (denominada PLE en la model card), de 41 GB, que actua como memoria asociativa externa y que en este pack se sirve fuera del fichero de pesos a traves de service-ple. El modelo incorpora ademas una torre de vision para entrada image-text-to-text y un borrador de decodificacion especulativa DFlash2 con MTP (multi-token prediction) de 8 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card solo indica que la calibracion de la cuantizacion se realizo con trazas reales de conversaciones de administracion de sistemas y agentes en castellano, y que la evaluacion de calidad se hizo con 417 conversaciones retenidas del conjunto BF16, forzadas con teacher forcing a traves de Basalt con top-256.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con modo de razonamiento medido en 18/18 pruebas y una mediana de 113,5 tokens de pensamiento (etiquetas think).
- Tool calling y function calling: supera 30/30 en la bateria con la peticion real de opencode.
- Capacidades de agente para administracion de sistemas Linux, con soporte de sesiones multiples y contexto largo.
- Vision image-text-to-text mediante torre de vision integrada (13/15 en la bateria de vision del autor).
- Contexto largo nativo de 1.048.576 tokens, con recuperacion de informacion verificada hasta 965k.
- Decodificacion especulativa DFlash2 (MTP 8) para acelerar la generacion.
- Multilinguee en espanol e ingles, con calibracion orientada al castellano.
- Generacion de codigo y respuestas largas (hasta 12.113 tokens en las pruebas de humo, sin fugas de CJK).

## Casos de uso
- Agente de administracion de sistemas Linux: el modelo se integra en opencode con tool calling para ejecutar comandos, leer ficheros de configuracion y diagnosticar incidencias, aprovechando la ventana de 1M tokens para mantener el historial completo de una sesion de trabajo.
- Atencion al usuario tecnico en castellano: gestiona conversaciones multi-turno con contexto largo y puede consultar documentacion interna extensa sin truncar, gracias a la recuperacion verificada hasta 965k tokens.
- Analisis de imagenes de terminal o capturas de pantalla: la torre de vision permite interpretar capturas de errores, salidas de consola o diagramas de red y proponer acciones correctivas.
- Generacion y revision de scripts de automatizacion: con tool calling puede encadenar la escritura de un script, su ejecucion en un entorno controlado y la correccion de errores a partir de la salida.
- Procesamiento de documentacion tecnica extensa: resumen y extraccion de informacion de manuales, runbooks o registros de incidencias de cientos de miles de tokens en una sola pasada.
- Despliegue local en infraestructura universitaria: al caber en una unica GPU de 96 GB con unos 23,3 GiB en regimen estable, permite ofrecer un asistente interno sin depender de APIs externas.
- Evaluacion de cuantizaciones en produccion: sirve como referencia para comparar EXL3 4 bpw frente a NVFP4 o BF16 en tareas de agente reales, con metricas de KLD y throughput publicadas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD medio frente a BF16 (417 conversaciones, top-256) | 0,051236 ± 0,002737 |
| KLD mediana / p90 / p95 / p99 | 0,000350 / 0,116866 / 0,254551 / 0,840613 |
| Mismo token superior que BF16 | 94,57 % |
| Ratio de perplejidad frente a BF16 | 1,028x |
| Agujas 64k / 128k / 256k / 512k / 965k | 8/8 en cada nivel |
| Decodificacion de 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 380 / 583 / 761 / 936 tok/s agregados |
| Bateria de herramientas (peticion real de opencode) | 30/30 |
| Bateria de razonamiento | 18/18, 0 respuestas truncadas |
| Bateria de vision | 13/15 |
| 8 sesiones de 30k tokens | 8/8, 11.620 tok/s agregados de prefill |
| Pruebas de humo (4 respuestas largas) | Correctas, hasta 12.113 tokens, sin fugas de CJK |

Para referencia, en el mismo conjunto el autor midio 0,0733 para sus packs ThinkingCap NVFP4 y 0,0580 para EXL3 4 bpw.

## Requisitos de hardware
- VRAM estimada: unos 23,3 GiB en regimen estable (pack, pool de KV y activaciones) sobre una tarjeta de 96 GB; el fichero de pesos ocupa 22,3 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB. El pack esta limitado a Blackwell y requiere Basalt 0.7.3 con el parche incluido.
- No cabe en GPU de consumo: la configuracion probada exige 96 GB y el contexto nativo de 1M tokens; no se han publicado mediciones para RTX 4090 u otras tarjetas de 24 GB.
- Opciones de despliegue: Basalt 0.7.3 (Blackwell) con el parche `basalt-073-ple.diff` y service-ple como proxy local para la tabla n-gram externa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 380 tok/s con 1 peticion y 936 tok/s agregados con 8 peticiones en decodificacion de 8.192 tokens; 11.620 tok/s agregados de prefill con 8 sesiones de 30k.
- Configuracion de servicio: KV en int8, 1.048.576 tokens por sesion, 8 sesiones, MTP 8 via DFlash2, vision dinamica y expertos residentes en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB | 35B totales, ~3B activos | 1.048.576 | Apache-2.0 | Hugging Face (pack de comunidad) | KLD 0,0512; requiere GPU Blackwell de 96 GB y service-ple |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 1.048.576 | Apache-2.0 | Hugging Face | Referencia de calidad; mayor huella de VRAM |
| Packs ThinkingCap NVFP4 del mismo autor | 35B totales, ~3B activos | no disponible | Apache-2.0 | Hugging Face | KLD 0,0733 en el mismo conjunto de evaluacion |
| Packs ThinkingCap EXL3 4 bpw del mismo autor | 35B totales, ~3B activos | no disponible | Apache-2.0 | Hugging Face | KLD 0,0580 en el mismo conjunto de evaluacion |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Es un pack experimental y no oficial: no es una release de ukisai, Qwen ni RadixArk, y el autor lo etiqueta explicitamente como EXPERIMENTAL.
- Requiere una GPU Blackwell de 96 GB y Basalt 0.7.3 con un parche concreto; no funciona con motores de inferencia habituales como vLLM, llama.cpp u Ollama.
- La tabla n-gram de 41 GB no esta incluida en el repositorio y debe servirse mediante service-ple; sin ese servicio el modelo no opera en la configuracion descrita.
- La calibracion y la evaluacion se centran en administracion de sistemas y agentes en castellano; los numeros pueden no trasladarse a otros dominios o idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de administracion de sistemas donde una accion incorrecta puede tener consecuencias reales; se recomienda supervision humana en produccion.
- La bateria de vision obtuvo 13/15, por lo que hay margen de error en tareas visuales.
- Solo se declaran espanol e ingles como idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un artefacto de comunidad conviene verificar la procedencia y los checksums (`SHA256SUMS`) antes de desplegarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validacion externa practicamente nula.

## Enlaces
- [Hugging Face: JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB](https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Basalt (motor de inferencia)](https://github.com/jesdga95/basalt)
- [service-ple (servicio de tabla n-gram)](https://github.com/jramirez-uab/service-ple)
