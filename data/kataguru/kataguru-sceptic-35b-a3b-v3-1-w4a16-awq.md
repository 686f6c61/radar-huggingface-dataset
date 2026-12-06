# kataguru/Kataguru-Sceptic-35B-A3B-v3.1-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-v3.1-W4A16-AWQ es la version cuantizada a INT4 (W4A16 con AWQ) del modelo multimodal insignia de Datasein Oy (Finlandia), un Mixture-of-Experts de 35.693.705.072 parametros totales con aproximadamente 3.000 millones de parametros activos por token. Esta construido sobre la arquitectura Qwen3.5-35B-A3B, con 254 expertos enrutados por capa, top_k=8 y 40 capas, y anade dos slots reservados (expertos #254 y #255) para especializacion modular empresarial. La version cuantizada reduce el peso del maestro BF16 (67,0 GB) a unos 25,1 GB, lo que la hace desplegable en vLLM sobre GPUs de gama alta de consumo o profesionales.

El modelo esta disenado para ingenieria industrial y programacion de sistemas: cubre IEC 61131-3 (Structured Text de Beckhoff TwinCAT 3 y SCL de Siemens TIA Portal), G-code CNC (Fanuc, Sinumerik 840D, Heidenhain), protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET) y seguridad funcional (ISO 13849-1 PLe, IEC 61508 SIL 3), ademas de C++20, Rust, C embebido, Python 3.12 y C#/.NET. Es bilingue nativo ingles-finlandes, soporta vision (ViT de 27 capas) y tool calling determinista con AST.

Su relevancia actual radica en que combina un MoE de 35B con cuantizacion INT4 W4A16 compatible con vLLM, un contexto de vision para leer esquematicos electricos y diagramas P&ID, y un conjunto de benchmarks verificados (media de 70,26 % en 15 pruebas) que superan a su predecesor v2.8.1 en razonamiento STEM y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-35B-A3B), 40 capas, 254 expertos enrutados + 2 slots reservados, top_k=8 |
| Parametros totales | 35.693.705.072 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 AWQ INT4 (compressed-tensors); tambien existe NVFP4 y GGUF en la familia |
| Idiomas soportados | Ingles (en), finlandes (fi) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (quantizado AWQ W4A16) |
| Tamano del repositorio | 26,0 GB (pesos cuantizados ~25,1 GB) |
| Modalidad | Image-text-to-text (vision-language) |
| Libreria | Transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts multimodal construido sobre Qwen3.5-35B-A3B: 40 capas, 254 expertos enrutados con top_k=8 y dos slots de experto reservados (#254 y #255) para especializacion modular. Incorpora un encoder de vision ViT de 27 capas para entrada de imagenes (esquematicos electricos, diagramas P&ID, pantallas HMI). El ajuste de Datasein se realizo en dos ciclos: el ciclo 1 aplico entrenamiento en subespacio ortonormal con proteccion de subespacio ortogonal de cuatro niveles sobre datos cognitivos, finlandeses, STEM de posgrado, medicina clinica y patentes EPO/PRH; el ciclo 2 uso la estrategia "weakest_link_oplora" con Cross-Mixture 64/36 Pohjantähti Anchor Shield y poda de checkpoints via Live Checkpoint Epistemic Oracle (descarte de muestras con NLL < 0,35) sobre algoritmos competitivos verificados PASSED_EXEC, SWE multi-turno, tool calling BFCL e ingenieria PLC/CNC industrial.

El resultado es un modelo afinado para disciplina epistemica (el autor lo describe como "zero-sycophancy") y sin censura ("uncensored"), con soporte nativo de tool calling mediante AST determinista. La cuantizacion W4A16 AWQ reduce los pesos a INT4 manteniendo activaciones en FP16, con el objetivo de maximizar compatibilidad con vLLM en hardware sin soporte nativo de FP4.

## Capacidades

- Generacion de texto bilingue ingles-finlandes con inflexion finlandesa verificada por Kotus y prosa tecnica de ingenieria.
- Razonamiento STEM de nivel doctoral (GPQA Diamond 70,20 %) y matematicas.
- Programacion industrial: IEC 61131-3 (Structured Text de TwinCAT 3, SCL de Siemens S7-1500), maquinas de estado PackML, control de movimiento (MC_MoveAbsolute, NC 0x4225), bucles PID, relojes distribuidos EtherCAT (0x1005:01), ADS (0x745) y diagnostico PROFINET.
- G-code CNC multi-eje: Fanuc, Siemens Sinumerik 840D, Heidenhain; compensacion de radio de herramienta G41/G42, velocidad superficial constante G50/G96, offsets G54-G59 y auditoria de colisiones.
- Protocolos industriales y seguridad funcional: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, ISO 13849-1 PLe (sincronismo two-hand 500 ms y EDM), IEC 62061/IEC 61508 SIL 3 y STO.
- Programacion de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Linux/Bash.
- Tool calling y function calling determinista con AST (BFCL V4 83,67 %, Non-Live AST 88,44 %, deteccion de irrelevancia 80,26 %).
- Razonamiento agéntico multi-paso y soporte de RAG.
- Vision: lectura de esquemas electricos, diagramas P&ID y pantallas HMI mediante ViT de 27 capas.
- Razonamiento clinico (MedQA 85,39 %).
- Modo sin censura ("uncensored") y disciplina epistemica anti-sicofancia.

## Casos de uso

- Programacion de PLC en produccion: generar y revisar codigo Structured Text para TwinCAT 3 o SCL para TIA Portal, incluyendo maquinas de estado PackML y bucles PID, aprovechando el benchmark verificado de 96,67 % en PLC/CNC para reducir el tiempo de puesta en marcha.
- Auditoria de G-code CNC: analizar programas de mecanizado Fanuc o Sinumerik 840D para verificar compensaciones G41/G42, offsets G54-G59 y detectar colisiones antes de enviar el programa a maquina.
- Ingenieria de sistemas embebidos: generar codigo C para RTOS y Rust para componentes de tiempo real, con soporte de tool calling para integrarse en pipelines de CI/CD con pruebas automatizadas.
- Asistencia en integracion de fieldbuses: diagnosticar configuraciones EtherCAT, PROFINET u OPC UA y proponer correcciones a partir de capturas de pantalla de herramientas de configuracion gracias a la entrada de vision.
- Revision de seguridad funcional: comprobar el cumplimiento de ISO 13849-1 PLe e IEC 61508 SIL 3 en logica de seguridad, incluyendo sincronismo two-hand y EDM, como apoyo documental antes de la certificacion.
- Agente de soporte tecnico industrial: gestionar conversaciones multi-turno con tool calling para consultar manuales, bases de datos de componentes y estado de PLCs, con deteccion de irrelevancia para descartar consultas fuera de dominio.
- Analisis de documentacion tecnica multimodal: extraer informacion de diagramas P&ID y esquematicos electricos escaneados para generar listas de materiales o documentacion de mantenimiento.
- Despliegue en infraestructura con vLLM: servir el modelo cuantizado en INT4 en una unica GPU profesional para equipos de ingenieria con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

| Benchmark | v3.1 (este modelo) | v2.8.1 (predecesor) | Delta |
|---|---|---|---|
| Media 15 benchmarks | 70,26 % | 69,24 % | +1,02 pp |
| GPQA Diamond | 70,20 % | 57,58 % | +12,62 pp |
| LiveCodeBench v6 (Pass@1) | 39,43 % | 32,00 % | +7,43 pp |
| LiveCodeBench v6 (Easy) | 90,70 % | No disponible | No disponible |
| BFCL V4 Single-Turn AST | 83,67 % | 82,33 % | +1,34 pp |
| BFCL V4 Non-Live AST | 88,44 % | No disponible | No disponible |
| BFCL V4 Irrelevance | 80,26 % | 46,87 % | +33,39 pp |
| MedQA | 85,39 % | 85,39 % | 0 pp |
| PLC/CNC industrial | 96,67 % | +3,22 pp | No disponible |

Los datos de benchmarks corresponden a la version completa v3.1; la model card no indica si se reejecutaron sobre la variante cuantizada W4A16 AWQ.

## Requisitos de hardware

- VRAM estimada: unos 25,1 GB solo para pesos en INT4 W4A16; con cache KV y overhead de vLLM, prever 30-40 GB segun longitud de contexto y lote.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) queda justa y puede requerir offload o reduccion de contexto.
- Cabe en consumer GPU de 24 GB solo con margen limitado; para uso comodo se recomienda 32 GB o mas (RTX 5090, RTX 6000 Ada).
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors W4A16), Transformers; la familia incluye variantes GGUF para llama.cpp/Ollama y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-v3.1-W4A16-AWQ | 35,7B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors AWQ INT4 | Especializado en automatizacion industrial y sistemas |
| Kataguru-Sceptic-35B-A3B-v3.1 (BF16) | 35,7B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors BF16 (67 GB) | Maestro sin cuantizar, mayor calidad potencial |
| Kataguru-Sceptic-35B-A3B-v3.1-NVFP4 | 35,7B totales / ~3B activos | No disponible | Apache-2.0 | NVFP4 (24,1 GB) | Optimizado para GPUs Blackwell |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Modelo base sin el ajuste de Datasein |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y finlandes de forma declarada; el rendimiento en castellano no esta verificado.
- La model card no documenta sesgos conocidos; al ser un ajuste "uncensored", puede generar contenido sin los filtros habituales, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en referencias normativas (IEC, ISO) y numeros de registro de PLC; validar siempre contra la documentacion oficial.
- Los benchmarks publicados corresponden al maestro BF16; la cuantizacion W4A16 puede degradar ligeramente la precision, especialmente en tareas de codigo y matematicas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar cargas de trabajo con documentos largos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B antes de uso comercial.
- El modelo tiene solo 75 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validacion independiente de la comunidad.
- La especializacion industrial (PLC/CNC 96,67 %) procede de benchmarks del propio autor; no hay verificacion externa publicada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-W4A16-AWQ
- Modelo base BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-NVFP4
- Variante GGUF APEX-Trio: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-GGUF
- Release anterior v2.8.1 NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v2.8.1-NVFP4
- Perfil del autor: https://huggingface.co/kataguru
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
