# L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block

## Resumen
OpenMed-Medical-27B-Preview-03-FP8-Block es una version cuantizada en FP8 del checkpoint Preview 03 de OpenMed, un fine-tune medico de Qwen3.8-27B (arquitectura hibrida con capas gated DeltaNet y de atencion) que integra torre de vision. La conversion la ha realizado L3Digital de forma independiente, sin recalibracion ni datos de ajuste, reduciendo el peso en disco de 55,6 GB (FP16) a 30,9 GB en 18 shards de safetensors en formato compressed-tensors, con pesos FP8 e4m3 en bloques 128x128 y un unico factor de escala por bloque.

El modelo conserva la longitud de contexto nativa de 262.144 tokens y se ha probado exclusivamente con SGLang 0.5.24.dev1 sobre una RTX PRO 6000 Blackwell de 96 GB, con un consumo de 28,5 GB de pesos en GPU tras la carga. Es un preview experimental de investigacion, no una herramienta clinica, y la validacion realizada se limita a comprobaciones de puesta en marcha sin ejecucion de benchmarks.

Su relevancia practica reside en ofrecer un checkpoint medico de 27B con ventana de contexto de 262K y huella reducida un 45 % respecto al original, permitiendo despliegue en GPUs de 32-48 GB o con paralelizacion en hardware menos capaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas gated DeltaNet y de atencion, capa de multi-token prediction y torre de vision |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (longitud nativa) |
| Tipos de cuantizacion | FP8 e4m3 en bloques 128x128 (pesos) y dinamica en grupos de 128 valores por token (activaciones); tensores de vision y otros 792 tensores en 16 bits |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 18 shards, 30.866.862.744 bytes (28,7 GiB); `SHA256SUMS` incluido |

## Arquitectura y entrenamiento
El modelo parte de OpenMed-Medical-27B-Preview-03, un fine-tune medico experimental de Qwen3.8-27B del equipo Qwen. La arquitectura combina capas gated DeltaNet con capas de atencion convencionales, e incluye una capa de multi-token prediction y una torre de vision. Sobre el checkpoint original, esta version cuantiza 407 tensores: proyecciones de atencion, proyecciones de gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), proyecciones MLP y las proyecciones de atencion y MLP de la capa de multi-token prediction. Los 792 tensores restantes, incluida la torre de vision, se mantienen en 16 bits byte a byte.

La conversion se realizo con llm-compressor 0.15.0 mediante `model_free_ptq`, esquema `FP8_BLOCK`, y se guardo en compressed-tensors 0.20.1. Se ejecuto en CPU sin datos de calibracion: las activaciones se cuantizan dinamicamente en tiempo de ejecucion en grupos de 128 valores por token. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni etapas de RLHF o DPO del modelo base, ni sobre el drafter opcional DFlash 2 que el modelo puede usar para decodificacion especulativa (no esta incluido en el repositorio).

## Capacidades
- Generacion de texto y conversacion en ingles, con salida de razonamiento opcional mediante etiquetas think; segun la model card, activar el thinking hace que el modelo suela omitir el razonamiento.
- Capacidad de vision presente en el checkpoint (torre de vision incluida), aunque se indica desactivada y no probada.
- Tool calling / function calling: se ha verificado una llamada a funcion con formato correcto.
- Procesado de contexto largo de hasta 262.144 tokens (entrada maxima probada: 257.898 tokens).
- Soporte de decodificacion especulativa con el drafter DFlash 2 opcional (no incluido en el repositorio).
- Dominio medico adquirido mediante fine-tuning del modelo base sobre datos medicos (composicion no disponible).

## Casos de uso
- Sintesis de historiales clinicos largos: el proximo proceso completo de un expediente de varios pacientes o de un mismo paciente con decenas de informes gracias a la ventana de 262.144 tokens, sin truncar ni fragmentar manualmente.
- Asistencia sobre literatura medica extensa: analisis y pregunta-respuesta sobre articulos, guias clinicas o protocolos de miles de paginas en una sola pasada de contexto.
- Extraccion estructurada de informes: convertido salida de notas de alta o informes de laboratorio en campos JSON mediante tool calling para integrarlos en pipelines ETL de sistemas hospitalarios o registros de investigacion.
- Regresion y soporte en entornos medicos: gestion de conversaciones multi-turno con historial amplio (antecedentes, tratamientos previos) manteniendo coherencia dentro de la ventana de contexto.
- Soporte en investigacion preclinica: codigos y scripts de analisis de datos medicos o bioinformaticos, con capacidad para razonar sobre ficheros de configuracion extensos.
- Evaluacion en condiciones reales de despliegue: es un checkpoint de 27B con FP8 y qwen3.5 de 27,8B; al caber en una RTX PRO 6000, sirve como banco de pruebas para medir calidad frente al modelo base en tareas medicas.
- Despliegue en GPU de gama profesional: al ocupar 28,5 GB de pesos, puede ejecutarse en GPUs de 32-48 GB con cuantizacion activada o sharding, para prototipos de asistencia clinica interna.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la validacion se limito a comprobaciones de la puesta en marcha ("Setup checks only, no benchmarks run").

## Requisitos de hardware
- VRAM estimada: 28,5 GB de pesos en GPU tras la carga con longitud de contexto de 262.144 tokens; la memoria adicional para KV cache y activaciones no se ha medido. La RAM del host no se midio.
- GPU probada: RTX PRO 6000 Blackwell (96 GB), unica configuracion validada.
- GPU recomendadas: al menos 32 GB de VRAM sin paralelizar con contexto corto; 40-48 GB o mas para contexto largo. Cabe en una RTX 4090 (24 GB) solo con contexto reducido y tecnicas de offload o paralelismo por tensor, configuracion no probada ni soportada oficialmente.
- Motor de inferencia: SGLang 0.5.24.dev1 (unico motor probado). Otros motores (vLLM, llama.cpp, Ollama, TGI) no han sido probados y el formato compressed-tensors limita su compatibilidad.
- Decodificacion especulativa: soporta el drafter DFlash 2 opcional, no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | 27,8B | 262.144 | Apache-2.0 | compressed-tensors FP8 | Conversion de L3Digital, probada en SGLang |
| OpenMed/OpenMed-Medical-27B-Preview-03 | 27,8B | 262.144 | Apache-2.0 | safetensors FP16 | Modelo base de esta conversion, 55,6 GB |
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | No disponible | No disponible | Apache-2.0 | compressed-tensors FP8 | Conversion equivalente de Preview 02, el preview que OpenMed sugiere como punto de partida |
| Qwen3.8-27B | 27B | No disponible | Apache-2.0 | safetensors | Modelo original de Qwen en el que se basa el fine-tune |

## Limitaciones y advertencias
- Es un preview experimental de investigacion y no una herramienta clinica; no debe usarse por si solo para decisiones medicas.
- Validacion minima: solo comprobaciones de puesta en marcha, sin benchmarks de calidad ni evaluaciones comparativas frente al checkpoint FP16.
- El modo thinking tiende a omitir el razonamiento segun la model card; en las pruebas se desactivo por ese motivo.
- La capacidad de vision, aunque presente en los pesos, no se ha probado.
- La cuantizacion FP8 sin calibracion (model_free_ptq) puede degradar la precision de forma no medida; los tensores de vision y otros 792 tensores se conservan en 16 bits.
- Solo ingles; no hay soporte multilingue declarado.
- Compatibilidad operativa limitada: unicamente SGLang 0.5.24.dev1 sobre RTX PRO 6000 Blackwell esta probado; el resto de configuraciones es no soportada.
- Conversion no oficial: ni OpenMed ni el equipo Qwen la revisaron ni la avalan.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones de calidad y la ausencia de validacion reglamentaria restringen su uso en entornos sanitarios regulados.
- Riesgo de alucinacion en dominio medico no cuantificado en esta version.

## Enlaces
- Hugging Face: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Organizacion OpenMed: https://huggingface.co/OpenMed
- Organizacion L3Digital: https://huggingface.co/L3Digital
- Coleccion FP8 Model Releases: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Conversion equivalente de Preview 02: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
