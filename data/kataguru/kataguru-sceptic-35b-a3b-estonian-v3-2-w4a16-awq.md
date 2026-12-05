# kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Estonian-v3.2-W4A16-AWQ es la variante cuantizada en INT4 (W4A16, formato AWQ con kernels Marlin) del modelo Kataguru-Sceptic-35B-A3B-Estonian-v3.2, publicado por Datasein Oy (Finlandia), empresa liderada por Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) de 35.951.822.704 parámetros totales con 3B parámetros activos por token, construido sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y especializado en programación industrial (PLC/CNC), sistemas embebidos y software de sistemas, con capacidades multimodales de visión y soporte nativo de estonio y finés además del inglés.

El modelo amplía la arquitectura del modelo base incorporando dos expertos nativos de estonio (expertos #254 y #255) sobre los 254 expertos congelados del núcleo original, alcanzando 256 expertos por capa MoE en 40 capas. La especialización declarada por el autor abarca IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3 y Siemens SCL/S7-1500), G-code CNC (Fanuc, Sinumerik 840D, Heidenhain), protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET, CANopen) y estándares de seguridad funcional (ISO 13849-1, IEC 62061/IEC 61508).

La relevancia de esta variante concreta reside en su empaquetado: al aplicar cuantización W4A16-AWQ el peso del modelo baja a aproximadamente 19,3-19,5 GiB, lo que permite desplegarlo en una única GPU de 24 GB de VRAM mediante vLLM. Está pensado para entornos de automatización industrial y desarrollo de sistemas donde el despliegue local y la soberanía del dato son requisitos, y donde el idioma de trabajo puede ser el estonio o el finés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con encoder de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ INT4 (esta variante); NVFP4 y GGUF en otras variantes del suite; BF16 en los pesos maestros |
| Idiomas soportados | en, et, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, AWQ, Marlin) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 256 expertos por capa en 40 capas. De ellos, 254 provienen del núcleo congelado del modelo base Kataguru-Sceptic-35B-A3B-v3.1 y 2 son expertos nativos de estonio añadidos en la versión v3.2. En cada paso de token se activan los 8 expertos principales (Top-8), lo que da lugar a unos 3B parámetros activos sobre un total cercano a 36B. La arquitectura declarada es qwen3_5_moe, lo que sugiere una base derivada de la familia Qwen 3.5 MoE, aunque el autor no detalla en la información disponible los pormenores del preentrenamiento original.

El modelo incorpora un encoder de visión de 27 capas que habilita el pipeline image-text-to-text, es decir, entrada de imágenes junto con texto. La especialización en dominio se logra mediante la preservación de los 254 expertos congelados del núcleo, que conservan las capacidades de razonamiento científico, código competitivo y tool calling del modelo base, mientras que los dos expertos adicionales aportan la competencia lingüística en estonio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta variante concreta es una cuantización AWQ W4A16 del modelo v3.2 completo, orientada a inferencia eficiente en vLLM.

## Capacidades

- Generación de texto y razonamiento científico y matemático (el autor cita GPQA Diamond 70,20 % en el modelo base).
- Programación industrial: IEC 61131-3 Structured Text para Beckhoff TwinCAT 3 (máquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, EtherCAT distributed clocks, diagnóstico ADS) y Siemens TIA Portal SCL/S7-1500 (bloques FB/FC, DB de instancia, PID_Compact, diagnóstico PROFINET).
- G-code CNC y post-procesadores: Fanuc, Siemens Sinumerik 840D y Heidenhain, con compensación de radio de herramienta G41/G42, offsets G54-G59, ciclos fijos G71/G76/G81-G89 y auditoría de trayectorias sin colisión.
- Protocolos industriales y SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y diagnóstico de telemetría SQL Server/WCF.
- Seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO), enclavamientos de parada de emergencia de doble canal y watchdogs.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con concurrencia y arquitectura de memoria segura.
- Tool calling y function calling con cadenas AST de tool_call en varios pasos (el autor cita BFCL V4 AST 83,67 % y 0 errores de sintaxis).
- Capacidades agénticas y RAG de múltiples pasos.
- Visión multimodal: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error de HMI y gráficas de ingeniería mediante el encoder ViT de 27 capas.
- Multilingüe en inglés, estonio y finés, con especial énfasis en estonio para código industrial.
- Modo "uncensored" declarado por el autor (sin filtros de contenido adicionales según la model card).
- Modos múltiples (6 en 1) con conmutación dinámica de rol por petición sin reinicio del servidor.

## Casos de uso

- Generación y auditoría de código PLC en estonio: el modelo puede producir y revisar programas Structured Text para Beckhoff TwinCAT 3 y Siemens SCL directamente en estonio, lo que resulta adecuado para plantas industriales en Estonia y Finlandia donde el equipo de automatización trabaja en lengua local y necesita documentación y código en el mismo idioma.
- Programación CNC y verificación de trayectorias: dado un esquema de pieza o una descripción textual, el modelo genera G-code para Fanuc, Sinumerik o Heidenhain con compensación de herramienta y ciclos fijos, y puede auditar trayectorias existentes en busca de colisiones o cargas de husillo fuera de rango.
- Diagnóstico de protocolos industriales: interpretación de capturas y logs de OPC UA, Modbus, EtherCAT o PROFINET para localizar fallos de comunicación en una célula de fabricación, aprovechando su conocimiento de las especificaciones de cada protocolo.
- Asistencia en seguridad funcional: revisión de enclavamientos de parada de emergencia y verificación de que un diseño cumple los requisitos de ISO 13849-1 o IEC 62061, con generación de la documentación de justificación asociada.
- Lectura de esquemas y pantallas de HMI: gracias al encoder de visión, el modelo puede recibir una foto de un esquema eléctrico, un P&ID o una pantalla de error de una HMI y extraer la información relevante o proponer la causa del fallo.
- Desarrollo de software de sistemas embebidos: generación de código en Rust, C++20 o C para RTOS con énfasis en seguridad de memoria y concurrencia, integrable en pipelines de revisión de código.
- Agente de soporte técnico multi-paso: con tool calling AST, el modelo puede encadenar consultas a una base de datos de repuestos, a un sistema MES y a la documentación técnica para resolver una incidencia de producción de forma autónoma.
- Traducción técnica entre inglés, finés y estonio en contextos de ingeniería, preservando terminología específica de automatización industrial.

## Benchmarks y rendimiento

Los datos de benchmarks citados por el autor corresponden al modelo base Kataguru-Sceptic-35B-A3B-v3.1 y al modelo v3.2, no necesariamente a esta variante cuantizada. Se presentan como referencia:

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| PLC/CNC industrial | 96,67 % |

No se han publicado en la información disponible resultados de benchmarks específicos para la variante W4A16-AWQ que permitan cuantificar la degradación introducida por la cuantización INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,3-19,5 GiB en W4A16-AWQ, según el autor, lo que deja margen para caché KV en una GPU de 24 GB.
- GPU recomendadas: una única GPU de 24 GB (RTX 4090, RTX 3090, A10G, L4, A5000) es suficiente según el autor; también válida en A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 de 24 GB.
- Opciones de despliegue: vLLM es el motor objetivo declarado (kernels AWQ/Marlin, compressed-tensors); el suite incluye variantes GGUF para llama.cpp/Ollama y NVFP4 para Blackwell.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Estonian-v3.2-W4A16-AWQ | 35,95B / 3B | no disponible | Apache 2.0 | Hugging Face |
| Kataguru-Sceptic-35B-A3B-Estonian-v3.2 (BF16) | 35,95B / 3B | no disponible | Apache 2.0 | Hugging Face |
| Kataguru-Sceptic-35B-A3B-Estonian-v3.2-NVFP4 | 35,95B / 3B | no disponible | Apache 2.0 | Hugging Face |
| Kataguru-Sceptic-35B-A3B-Estonian-v3.2-GGUF | 35,95B / 3B | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de contexto de modelos competidores de otros fabricantes para una comparación cuantitativa directa.

## Limitaciones y advertencias

- La cuantización W4A16 puede degradar la precisión en tareas de razonamiento fino y generación de código respecto a los pesos BF16; no se han publicado evaluaciones de esta degradación.
- El autor declara el modelo como "uncensored", lo que implica ausencia de filtros de contenido y requiere controles adicionales en producción.
- Riesgo de alucinación en referencias normativas (ISO, IEC) y en detalles de protocolos industriales; conviene validar cualquier salida técnica contra la documentación oficial.
- El soporte lingüístico se limita a inglés, estonio y finés; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar cargas con documentos largos.
- El modelo está especializado en dominios muy concretos (automatización industrial, sistemas); su rendimiento en tareas generales puede ser inferior al de modelos de propósito general del mismo tamaño.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial crítico.
- Los benchmarks citados provienen de la model card del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
