# kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4 es una cuantizacion NVFP4 (FP4 nativo para Blackwell) del modelo Kataguru-Sceptic-35B-A3B-Turkish-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la direccion de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) multimodal con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token, construido sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y especializado en turco, con soporte adicional de ingles y finlandes.

El modelo esta orientado a programacion industrial (PLC/CNC, IEC 61131-3, G-code), ingenieria de sistemas (Rust, C++, Python, C#), protocolos industriales (OPC UA, EtherCAT, PROFINET, Modbus) y seguridad funcional (ISO 13849-1, IEC 62061). Incorpora ademas un encoder de vision ViT de 27 capas para interpretar esquemas electricos, diagramas P&ID y pantallas HMI, y un motor agentico de tool calling con evaluacion BFCL V4.

La relevancia de esta variante concreta es su empaquetado en NVFP4 (formato de 4 bits nativo de las GPU Blackwell) con un peso de repositorio de 22,4 GB, lo que permite ejecutar un modelo de casi 36.000 millones de parametros en una unica GPU de 24 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, tipo qwen3_5_moe, 40 capas, 256 expertos por capa |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (Top-8 por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 nativo Blackwell, compressed-tensors); tambien existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | Ingles (en), turco (tr), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas y 256 expertos por capa. De ellos, 254 expertos (#0 a #253) provienen congelados del nucleo Sceptic 35B-A3B v3.1 y 2 expertos (#254 y #255) son especificos de turco, anadidos en el ajuste v3.2. En cada paso de token se activan los 8 expertos de mayor puntuacion (Top-8), lo que combina el conocimiento del nucleo original con la especializacion linguistica turca. Los parametros activos rondan los 3.000 millones, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total.

El modelo base v3.1 aporta el razonamiento cientifico, la programacion competitiva, el tool calling y las capacidades industriales PLC/CNC. La variante v3.2 anade los dos expertos turcos y conserva el encoder de vision ViT de 27 capas y el motor agentico de tool calling. Esta version NVFP4 es una cuantizacion del modelo v3.2 en formato FP4 nativo de Blackwell mediante compressed-tensors; la model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

## Capacidades

- Programacion de PLC en IEC 61131-3: Structured Text para Beckhoff TwinCAT 3 (maquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnostico ADS) y SCL de Siemens TIA Portal (bloques FB/FC, DB de instancia, PID_Compact, diagnostico PROFINET).
- Generacion y auditoria de G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensacion de radio de herramienta G41/G42, offsets G54-G59, ciclos fijos G71/G76/G81-G89, verificacion de carga de husillo y avance, y comprobacion de trayectorias sin colision.
- Diagnostico de protocolos industriales y buses de campo: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, y telemetria SQL Server/WCF.
- Seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO), enclavamientos de paro de emergencia de doble canal y watchdogs.
- Ingenieria de software de sistemas y embebido: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con enfasis en concurrencia y seguridad de memoria.
- Tool calling y function calling con cadenas AST de etiquetas tool_call; el modelo declara cero errores de sintaxis en este formato y una puntuacion BFCL V4 AST del 83,67 %.
- Razonamiento agentico multi-paso.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas de error HMI y graficos de ingenieria mediante el encoder ViT de 27 capas.
- Capacidades multilingues en turco, ingles y finlandes, con especializacion nativa en turco.
- Razonamiento STEM y matematicas (GPQA Diamond 70,20 %), con modo "uncensored" segun las etiquetas del autor.
- Traduccion y generacion de codigo en contexto RAG.

## Casos de uso

- Generacion de programas PLC en produccion: el modelo escribe Structured Text para TwinCAT 3 y SCL para S7-1500 a partir de una descripcion funcional, lo que acelera el desarrollo de logica de control y reduce errores de sintaxis en entornos industriales.
- Auditoria de G-code CNC: revision de programas de mecanizado multi-eje para detectar colisiones, offsets incorrectos o cargas de husillo fuera de rango antes de enviarlos a maquina.
- Asistencia tecnica en turco para planta: atencion a operarios y tecnicos de habla turca sobre diagnostico de fallos en EtherCAT, PROFINET u OPC UA, aprovechando la especializacion linguistica del modelo.
- Analisis de esquemas electricos y P&ID: carga de imagenes de diagramas o pantallas HMI para extraer informacion, identificar componentes y proponer pasos de resolucion de incidencias.
- Agente de automatizacion de ingenieria: cadenas de tool calling para consultar bases de datos de produccion, lanzar diagnosticos y generar informes tecnicos de forma autonoma.
- Desarrollo de software de sistemas embebidos: generacion y revision de codigo en Rust, C++20 y C para RTOS, con enfasis en concurrencia y seguridad de memoria.
- Traduccion tecnica tr/en/fi: localizacion de documentacion de automatizacion, manuales de seguridad funcional y comentarios de codigo entre los tres idiomas soportados.
- Despliegue en una unica GPU de 24 GB: al ocupar unos 20,7 GiB en NVFP4, permite servir el modelo en estaciones de trabajo con GPU Blackwell consumer para prototipado y entornos de planta.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base v3.1 y al ajuste v3.2, no a esta cuantizacion NVFP4 concreta. La model card no publica mediciones especificas de la version NVFP4.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks (v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| PLC/CNC industrial | 96,67 % |

No se han publicado resultados de benchmarks especificos de la variante NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,7 GiB para los pesos en NVFP4, mas overhead de contexto y activaciones; el autor indica que cabe en una unica GPU de 24 GB.
- GPU recomendadas: exclusivamente GPU Blackwell con soporte de FP4 nativo (por ejemplo, RTX 50xx consumer o datacenter Blackwell). Las GPU Ampere, Ada u Hopper no ejecutan NVFP4 de forma nativa y requeririan otra variante del modelo.
- Cabe en GPU consumer Blackwell de 24 GB; en generaciones anteriores no es la variante adecuada (usar W4A16-AWQ o GGUF).
- Opciones de despliegue: transformers con compressed-tensors; el autor menciona compatibilidad con endpoints. Para otras variantes del mismo modelo existen vLLM (W4A16-AWQ) y llama.cpp/Ollama (GGUF APEX-Trio con mmproj).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4 | 35,95 B | ~3 B | no disponible | Apache 2.0 | NVFP4, solo Blackwell, especializado en turco e industria |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2 (BF16) | 35,95 B | ~3 B | no disponible | Apache 2.0 | Misma capacidad, ~67,5 GB, requiere mas VRAM |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ | 35,95 B | ~3 B | no disponible | Apache 2.0 | ~19,5 GiB, compatible con vLLM en GPU no Blackwell |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-GGUF | 35,95 B | ~3 B | no disponible | Apache 2.0 | Variantes APEX para 16 GB de VRAM, llama.cpp/Ollama |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar la precision respecto al modelo BF16; no se han publicado mediciones del impacto en benchmarks para esta variante.
- Dependencia de hardware Blackwell: no es ejecutable de forma nativa en GPU Ampere, Ada u Hopper.
- La model card no especifica la longitud de contexto nativa, lo que limita la planificacion de despliegues con ventanas largas.
- Cobertura linguistica reducida a turco, ingles y finlandes; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en codigo industrial y de seguridad funcional: las salidas PLC/CNC y de seguridad (SIL, PLe) deben validarse siempre por un ingeniero cualificado antes de su uso en maquinaria real.
- El modelo se declara "uncensored", lo que implica menor filtrado de contenido y mayor necesidad de moderacion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla condiciones adicionales ni garantias.
- El numero de descargas (146) y de likes (0) es bajo, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4
- Modelo base v3.1: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 v3.2: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
