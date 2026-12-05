# kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4

## Resumen
Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4 es la variante cuantizada en NVFP4 (FP4 nativo para Blackwell) de un modelo de mezcla de expertos (MoE) de 35 951 822 704 parametros totales y unos 3 000 millones de parametros activos por token, desarrollado por Datasein Oy (Finlandia) bajo la direccion de Jari Katajisto. El modelo parte del checkpoint Kataguru-Sceptic-35B-A3B-v3.1 y anade dos expertos nativos de lengua letona sobre los 254 expertos congelados del nucleo original, dando 256 expertos por capa en 40 capas. Esta orientado a programacion industrial (PLC/CNC, IEC 61131-3, G-code), ingenieria de sistemas (Rust, C++20, C embebido, Python) y razonamiento STEM, con vision multimodal y tool calling agentico.

La relevancia de esta publicacion concreta es el formato de pesos: NVFP4 comprimido con compressed-tensors, que reduce el repositorio a 48 GB y permite ejecutar un MoE de casi 36 000 millones de parametros en una unica GPU de 24 GB (el autor cifra el peso en aproximadamente 20,7 GiB). Es, por tanto, una ficha de interes para quien quiera desplegar un modelo especializado en automatizacion industrial en hardware de consumo de gama alta o en una sola GPU de centro de datos pequena.

La licencia es Apache 2.0 y los idiomas declarados son ingles, leton y finlandes. El pipeline declarado es image-text-to-text, lo que confirma el caracter multimodal del modelo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe), 40 capas, 256 expertos por capa (254 congelados + 2 nativos letones), Top-8 por token |
| Parametros totales | 35 951 822 704 |
| Parametros activos | Aproximadamente 3 000 millones por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 nativo Blackwell) con compressed-tensors; la suite del autor incluye ademas BF16, W4A16-AWQ y GGUF |
| Idiomas soportados | Ingles (en), leton (lv), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa. La innovacion declarada por el autor es la estrategia "254 + 2": los expertos #0 a #253 del modelo base v3.1 se mantienen congelados y solo se anaden dos expertos nativos de leton (#254 y #255), que coactivan en cada paso Top-8 junto al nucleo. El objetivo es preservar intactas las capacidades del modelo base (razonamiento cientifico, codigo competitivo, tool calling, PLC/CNC) mientras se incorpora competencia en leton y finlandes. El modelo activa unos 3000 millones de parametros por token, lo que explica que un MoE de 36 000 millones pueda ejecutarse con requisitos de computo moderados.

Segun la model card, el nucleo Sceptic conserva un codificador de vision ViT de 27 capas, un motor agentico de tool calling basado en AST y un nucleo STEM de posgrado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para esta version letona. La cuantizacion NVFP4 se aplica sobre el checkpoint v3.1 mediante compressed-tensors, con destino a hardware Blackwell.

## Capacidades
- Generacion de texto y razonamiento STEM de nivel de posgrado, con enfasis en matematicas y ciencia.
- Programacion industrial: IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3 y SCL para Siemens S7-1500), G-code de Fanuc, Sinumerik 840D y Heidenhain, compensacion de radio de herramienta, offsets de trabajo y ciclos fijos.
- Ingenieria de sistemas y software embebido: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET y CANopen, ademas de diagnostico SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), Safe Torque Off y enclavamientos de parada de emergencia.
- Tool calling y function calling con cadenas de llamadas en formato AST; el autor declara cero errores de sintaxis en BFCL V4.
- Razonamiento agentico multi-paso y soporte de flujos RAG.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas de error de HMI y graficos de ingenieria mediante el codificador ViT de 27 capas.
- Multilingue en ingles, leton y finlandes, con traduccion entre ellos.
- Modo "uncensored" declarado por el autor, sin filtros adicionales documentados.

## Casos de uso
- Programacion de PLC en produccion: generar y revisar bloques de Structured Text para TwinCAT 3 o SCL para S7-1500, incluyendo maquinas de estados con CASE y bloques de control de movimiento (MC_MoveAbsolute, MC_Power, MC_GearIn), reduciendo el tiempo de desarrollo de logica de automatizacion.
- Auditoria de G-code en mecanizado: revisar programas de fresado y torneado multi-eje, verificar compensaciones G41/G42, offsets G54-G59 y ciclos fijos, y detectar trayectorias con riesgo de colision antes de enviarlas a maquina.
- Diagnostico de planta y SCADA: interpretar capturas de pantalla de errores de HMI y telemetria de OPC UA, Modbus o PROFINET para proponer causas raiz y acciones correctivas en un flujo agentico con tool calling.
- Revision de seguridad funcional: comprobar que la logica de parada de emergencia, STO y enclavamientos cumple los requisitos de ISO 13849-1 o IEC 62061 antes de la validacion formal.
- Desarrollo de software de sistemas: generar y refactorizar codigo Rust, C++20 o C embebido con foco en concurrencia y seguridad de memoria, integrable en pipelines de CI/CD mediante function calling.
- Atencion tecnica multilingue en Finlandia y Letonia: asistente en finlandes o leton para operarios de planta que consultan manuales, alarmas y procedimientos, aprovechando el soporte nativo de ambos idiomas.
- Extraccion de informacion de esquemas: procesar diagramas P&ID y esquemas electricos escaneados para generar listados de instrumentos o tablas de senales, gracias al pipeline image-text-to-text.

## Benchmarks y rendimiento
Los datos siguientes proceden de la model card del autor y corresponden al modelo base v3.1, que el autor declara preservado al 100 % en esta version.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| PLC/CNC industrial | 96,67 % |

No se han publicado en la informacion disponible resultados especificos de la variante NVFP4 ni comparaciones con modelos de referencia en la misma tabla.

## Requisitos de hardware
- VRAM estimada: aproximadamente 20,7 GiB de pesos en NVFP4, segun el autor; con cache KV y overhead de ejecucion conviene reservar 22-24 GB.
- GPU recomendadas: cualquier GPU Blackwell con soporte NVFP4, como RTX 5090 (32 GB) o B200; el autor indica que cabe en una unica GPU de 24 GB.
- GPU de generaciones anteriores (Ampere, Ada) no ejecutan NVFP4 de forma nativa; para ellas el autor publica las variantes W4A16-AWQ (aproximadamente 19,5 GiB) y GGUF (16 GB).
- Cabe en GPU de consumo: si, en RTX 5090 y en tarjetas de 24 GB con soporte FP4; en el resto de consumer se recomienda la variante GGUF o AWQ.
- Opciones de despliegue: transformers con compressed-tensors para NVFP4; vLLM para la variante AWQ; llama.cpp u Ollama para los GGUF con mmproj para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4 | 35,95 B | ~3 B | no disponible | Apache 2.0 | Especializado en PLC/CNC y sistemas; vision; NVFP4 para Blackwell |
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2 (BF16) | 35,95 B | ~3 B | no disponible | Apache 2.0 | Mismo modelo sin cuantizar, aproximadamente 67,5 GB |
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ | 35,95 B | ~3 B | no disponible | Apache 2.0 | Cuantizacion AWQ, aproximadamente 19,5 GiB, compatible con vLLM |
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2-GGUF | 35,95 B | ~3 B | no disponible | Apache 2.0 | Variantes APEX y mmproj para 16 GB de VRAM |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores de tamano o tarea equivalentes.

## Limitaciones y advertencias
- Sesgos: no documentados por el autor; el entrenamiento esta centrado en dominios tecnicos y en tres idiomas, lo que puede degradar el rendimiento fuera de ellos.
- Alucinacion: riesgo relevante en codigo de seguridad funcional y en normativa industrial; toda salida debe validarse por un ingeniero cualificado antes de su uso en produccion.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar tareas de documento largo con garantias.
- Idioma: solo se declaran ingles, leton y finlandes; el castellano no figura como idioma soportado y su calidad no esta verificada.
- Licencia: Apache 2.0 permite uso comercial, pero el caracter "uncensored" declarado implica que el autor no ha aplicado filtros de seguridad, lo que traslada al desplegador la responsabilidad del filtrado.
- Hardware: NVFP4 requiere GPU Blackwell; en otras arquitecturas hay que recurrir a las variantes AWQ o GGUF, con posibles diferencias de calidad.
- Madurez: el repositorio tiene 164 descargas y 0 likes en el momento de la consulta, y los benchmarks publicados corresponden al modelo base, no a esta cuantizacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 completos: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
