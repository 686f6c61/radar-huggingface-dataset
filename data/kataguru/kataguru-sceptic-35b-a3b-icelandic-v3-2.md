# kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Icelandic-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base kataguru/Kataguru-Sceptic-35B-A3B-v3.1 mediante la adicion de dos expertos nativos de islandes a los 254 expertos congelados del nucleo original, alcanzando 256 expertos por capa en 40 capas. El modelo esta disenado como un "coder industrial" soberano capaz de escribir, auditar y depurar codigo PLC/CNC, sistemas embebidos y software de sistemas en islandes, fines e ingles.

La propuesta diferencial es la preservacion integra del nucleo Sceptic (razonamiento cientifico, codigo competitivo, tool calling agentico y vision multimodal) junto con la incorporacion de capacidades nativas de islandes, sin necesidad de reiniciar servidores ni cambiar de modelo segun la tarea. El modelo declara un rendimiento del 96,67 % en benchmarks de PLC/CNC industrial y un 83,67 % en BFCL V4 AST para tool calling.

Con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, el modelo se distribuye en pesos BF16 completos (unos 67,5 GB) y cuenta con variantes cuantizadas NVFP4, W4A16-AWQ y GGUF. La licencia es Apache 2.0, lo que facilita su adopcion comercial, y el pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en qwen3_5_moe, 40 capas, 256 expertos por capa |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | Ingles (en), islandes (is), fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (variantes cuantizadas) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 40 capas y 256 expertos por capa. De ellos, 254 expertos (numerados #0 a #253) permanecen congelados y provienen del modelo base Kataguru-Sceptic-35B-A3B-v3.1, mientras que dos expertos adicionales (#254 y #255) se anaden especificamente para el islandes. En cada paso de token se activan los Top-8 expertos, de modo que los expertos congelados del nucleo coactivan junto con los nuevos expertos islandeses, preservando las capacidades originales sin degradacion. Los parametros activos por token se situan en torno a 3B.

El modelo integra un codificador de vision ViT de 27 capas que habilita el procesamiento de diagramas P&ID, esquemas electricos, pantallas de error HMI y graficos de ingenieria. Dispone tambien de un motor agentico basado en AST para tool calling con formato tool_call. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. El modelo base declara resultados como GPQA Diamond 70,20 %, LiveCodeBench v6 39,43 %, BFCL V4 AST 83,67 % y una media de 70,26 % en 15 benchmarks, que el modelo derivado afirma preservar al 100 % en el nucleo congelado.

## Capacidades

- Generacion de texto, razonamiento cientifico y matematicas de nivel STEM (GPQA Diamond 70,20 % en el modelo base).
- Codigo competitivo y de produccion en C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Programacion PLC segun IEC 61131-3: Beckhoff TwinCAT 3 Structured Text (maquinas de estado CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, EtherCAT distributed clocks, diagnostico ADS) y Siemens TIA Portal SCL/S7-1500 (bloques FB/FC, DB de instancia, PID_Compact, PROFINET IO).
- Generacion y auditoria de G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensacion de radio de herramienta G41/G42, offsets G54-G59, ciclos G71/G76/G81-G89, verificacion de carga de husillo y trayectorias sin colision.
- Diagnostico de protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, ademas de telemetria SQL Server y WCF.
- Conocimiento de normas de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), Safe Torque Off, enclavamientos de paro de emergencia de doble canal y watchdogs.
- Tool calling y function calling con motor agentico AST (BFCL V4 AST 83,67 %, cero errores de sintaxis declarados).
- Razonamiento multi-paso y soporte para agentes y RAG.
- Capacidades multimodales de vision: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria mediante codificador ViT de 27 capas.
- Traduccion y generacion nativa en islandes y fines, ademas de ingles.
- Modo multiuso 6-en-1 con cambio dinamico de rol por peticion sin reinicio de servidor.
- Modelo declarado como "uncensored" (sin filtros de rechazo), lo que requiere supervision en produccion.

## Casos de uso

- Automatizacion industrial con PLC: generacion y revision de codigo Structured Text para Beckhoff TwinCAT 3 y Siemens SCL, incluyendo maquinas de estado deterministas y bloques de control PID. El modelo declara un 96,67 % en benchmarks PLC/CNC, lo que lo hace adecuado para asistencia en ingenieria de control.
- Programacion CNC y post-procesadores: generacion de G-code multi-eje para torno y fresado en Fanuc, Sinumerik 840D y Heidenhain, con auditoria de trayectorias y verificacion de colisiones. Util para talleres y fabricantes que necesitan validar programas antes de ejecutarlos en maquina.
- Diagnostico de redes industriales y SCADA/MES: interpretacion de trazas OPC UA, Modbus, EtherCAT y PROFINET para localizar fallos de comunicacion en planta, apoyandose en el conocimiento de protocolos y en la lectura de pantallas HMI mediante vision.
- Auditoria de seguridad funcional: revision de logica de paro de emergencia, enclavamientos de doble canal y cumplimiento de ISO 13849-1 e IEC 61508, generando documentacion tecnica de apoyo para certificaciones.
- Desarrollo de software de sistemas y embebido: generacion de codigo Rust, C++20 y C para RTOS con enfasis en seguridad de memoria y concurrencia, integrable en pipelines de CI/CD mediante tool calling.
- Agentes de ingenieria con RAG: construccion de asistentes que consultan documentacion tecnica, esquemas y manuales de fabricante, y ejecutan cadenas de tool_call para recuperar datos de sensores o bases de datos de produccion.
- Localizacion al islandes y fines: traduccion tecnica y generacion de documentacion de ingenieria en islandes nativo, gracias a los dos expertos dedicados, sin perder capacidades del nucleo.
- Atencion al cliente tecnica multi-turno: gestion de conversaciones con contexto largo sobre incidencias de maquinaria, combinando vision de pantallas de error y conocimiento de protocolos industriales.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Kataguru-Sceptic-35B-A3B-v3.1, que el modelo derivado afirma preservar al 100 % en el nucleo congelado. No se han publicado resultados especificos del modelo Icelandic v3.2 en la informacion disponible.

| Benchmark | Resultado (modelo base v3.1) |
|---|---|
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |
| Media de 15 benchmarks | 70,26 % |

## Requisitos de hardware

- Pesos BF16 completos: aproximadamente 67,5 GB, requieren al menos 80 GB de VRAM para inferencia comoda (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- Variante NVFP4: aproximadamente 20,9 GiB, cabe en una unica GPU de 24 GB (RTX 4090, RTX 3090, L4, A10G) con soporte nativo Blackwell para maximo rendimiento.
- Variante W4A16-AWQ: aproximadamente 19,5 GiB, compatible con vLLM en GPU de 24 GB.
- Variante GGUF APEX-Trio (APEX-Small, APEX-Medium, APEX-Good) con mmproj: disenada para GPU de 16 GB.
- Opciones de despliegue: transformers para BF16, vLLM para W4A16-AWQ, llama.cpp/Ollama para GGUF, y soporte NVFP4 en hardware Blackwell. El modelo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks directos de modelos comparables en la informacion proporcionada. Se ofrece una comparacion estructural con alternativas de la misma categoria (MoE de aproximadamente 30-40B parametros totales con pocos parametros activos):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2 | 35,95B | ~3B | no disponible | Apache 2.0 | Coder industrial, islandes, multimodal |
| Qwen3-30B-A3B (referencia de familia) | ~30B | ~3B | no disponible | Apache 2.0 | Proposito general, multilingue |
| Mixtral 8x7B (referencia MoE) | ~46,7B | ~12,9B | no disponible | Apache 2.0 | Proposito general |

La comparacion de rendimiento cuantitativo entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se declara "uncensored", es decir, sin filtros de rechazo, lo que implica riesgo de generar contenido inapropiado o peligroso y exige supervision y capas de moderacion en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en codigo PLC/CNC y en logica de seguridad funcional, donde un error puede tener consecuencias fisicas. Toda salida debe ser revisada por un ingeniero cualificado.
- El soporte nativo de idiomas se limita a ingles, islandes y fines; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar cargas con documentos extensos.
- No se detallan los datos de entrenamiento, la composicion del dataset ni los procesos de alineacion, lo que limita la evaluacion de sesgos y la trazabilidad.
- El modelo base es una finetune de un modelo propio del mismo autor, sin publicacion de detalles sobre el corpus original; la verificacion independiente de los benchmarks declarados no esta disponible.
- Los benchmarks reportados (96,67 % PLC/CNC, 83,67 % BFCL V4) provienen del autor y no se han contrastado de forma independiente.
- El uso en sistemas de seguridad certificados (SIL, PLe) requiere validacion formal externa; el modelo es una herramienta de asistencia, no un componente certificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del codigo generado para maquinaria real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
