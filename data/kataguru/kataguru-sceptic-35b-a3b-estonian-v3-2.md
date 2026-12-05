# kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Estonian-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y añade dos expertos nativos de estonio a los 254 expertos congelados del núcleo original, dando un total de 256 expertos por capa en 40 capas. El objetivo declarado es ofrecer un modelo "soberano" para estonio, finés e inglés orientado a automatización industrial (PLC, CNC, protocolos de campo) y a ingeniería de software de sistemas.

El modelo resuelve un nicho concreto: generación y auditoría de código de automatización industrial (IEC 61131-3, TwinCAT, SCL de Siemens, G-code de Fanuc/Sinumerik/Heidenhain), diagnóstico de protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET, CANopen) y programación de sistemas en C++20, Rust, C embebido y Python. Además conserva las capacidades multimodales (visión con codificador ViT de 27 capas) y de tool calling del modelo base.

Con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, el modelo se distribuye en pesos BF16 (unos 67,5 GB) con variantes cuantizadas NVFP4, W4A16-AWQ y GGUF. La licencia es Apache 2.0. Es relevante para equipos que necesitan un modelo capaz de operar en estonio o finés en entornos de ingeniería industrial, con soporte de visión técnica y cadenas de herramientas agénticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa (254 congelados + 2 nativos de estonio), Top-8 por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (~20,9 GiB), W4A16-AWQ (~19,5 GiB), GGUF (APEX-Small, APEX-Medium, APEX-Good + mmproj) |
| Idiomas soportados | Ingles (en), estonio (et), fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), NVFP4, AWQ, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos por capa. Los expertos #0 a #253 corresponden al núcleo congelado del modelo Kataguru-Sceptic-35B-A3B-v3.1 y los expertos #254 y #255 son expertos nativos de estonio añadidos en esta versión. En cada paso de token se activan los 8 expertos mejor puntuados (Top-8), de modo que los expertos de estonio coactivan junto con los del núcleo congelado. Esta estrategia de congelación del núcleo busca preservar íntegras las capacidades del modelo base (razonamiento científico, código competitivo, tool calling e industrial) mientras se incorpora competencia lingüística en estonio.

El modelo incorpora un codificador de visión ViT de 27 capas que le permite procesar diagramas P&ID, esquemas eléctricos, pantallas de error de HMI y gráficas de ingeniería. Dispone de un motor agéntico basado en tool calling con formato AST y etiquetas tool_call, con cero errores de sintaxis reportados por el autor. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento científico y matemático de nivel STEM (el autor reporta GPQA Diamond 70,20 %).
- Programación industrial: IEC 61131-3 en Structured Text para Beckhoff TwinCAT 3 (máquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnóstico ADS) y SCL de Siemens TIA Portal (bloques FB/FC, DB de instancia, PID_Compact, diagnóstico PROFINET).
- G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta G41/G42, offsets G54–G59, ciclos fijos G71/G76/G81–G89 y auditoría de trayectorias sin colisiones.
- Diagnóstico de protocolos industriales y buses de campo: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y telemetría SQL Server/WCF.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061 / IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO) e interlocks de parada de emergencia de doble canal.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con cadenas de herramientas multi-paso en formato AST (el autor reporta BFCL V4 AST 83,67 %).
- Capacidades multimodales de visión: lectura de diagramas P&ID, esquemas de cableado, pantallas de error de HMI y gráficas de ingeniería.
- Multilingüe en inglés, estonio y finés, con especial énfasis en estonio para documentación técnica e industrial.
- Modo "uncensored" declarado por el autor, con etiquetas think para razonamiento.

## Casos de uso

- Generación de código PLC en producción: el modelo puede redactar bloques de Structured Text para TwinCAT 3 o SCL para S7-1500 a partir de una descripción funcional, incluyendo máquinas de estado y control PID, lo que acelera el desarrollo de lógica de automatización en entornos industriales.
- Auditoría de G-code CNC: dado un programa de mecanizado, el modelo revisa compensaciones de herramienta, offsets de trabajo y ciclos fijos para detectar colisiones o parámetros inconsistentes antes de enviar el programa a máquina.
- Diagnóstico de redes industriales: con la entrada de trazas o descripciones de errores de OPC UA, Modbus o PROFINET, el modelo propone causas raíz y pasos de resolución, adecuado para soporte técnico de planta.
- Asistente de ingeniería multilingüe: equipos fineses y estonios pueden consultar documentación técnica y generar código o informes en su idioma nativo, reduciendo la dependencia del inglés en operaciones de planta.
- Análisis de esquemas eléctricos y P&ID: gracias al codificador ViT de 27 capas, el modelo puede interpretar imágenes de diagramas y pantallas de HMI para responder preguntas sobre conexiones, señales o alarmas.
- Agente de mantenimiento con tool calling: integrado en un pipeline agéntico, el modelo puede encadenar consultas a bases de datos de telemetría, APIs de SCADA y repositorios de código para resolver incidencias multi-paso.
- Desarrollo de software de sistemas embebidos: generación y revisión de código en Rust, C++20 o C para RTOS, con énfasis en concurrencia, seguridad de memoria y hardening de red.
- Traducción técnica especializada: traducción de documentación de automatización y seguridad funcional entre inglés, finés y estonio con terminología industrial correcta.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- Pesos BF16 completos: unos 67,5 GB, requieren al menos 80 GB de VRAM para inferencia cómoda (A100 80GB, H100 80GB) o despliegue multi-GPU.
- NVFP4 (~20,9 GiB): cabe en una única GPU de 24 GB con soporte nativo Blackwell.
- W4A16-AWQ (~19,5 GiB): cabe en una única GPU de 24 GB (RTX 4090, L4, A10G) mediante vLLM.
- GGUF APEX-Trio con mmproj: pensado para GPUs de 16 GB mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers, vLLM (variante AWQ), llama.cpp/Ollama (GGUF) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos alternativos en la información proporcionada. El modelo pertenece a la categoría de MoE de ~35B totales con ~3B activos, multimodal y orientado a código industrial, pero no se han facilitado resultados de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune sobre un modelo base con datos no especificados, pueden persistir sesgos del corpus original.
- Riesgo de alucinación: como todo modelo generativo, puede producir código PLC o G-code sintácticamente plausible pero incorrecto; en automatización industrial esto puede tener consecuencias físicas, por lo que se requiere revisión humana antes de desplegar en máquina.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a inglés, estonio y finés, sin garantías para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el uso del modelo en entornos de seguridad funcional.
- La model card usa terminología de marketing ("soberano", "uncensored", "master weights") y resultados de benchmarks autodeclarados sin verificación independiente; conviene tratarlos con cautela.
- El modelo depende de la variante de cuantización elegida: NVFP4 requiere hardware Blackwell, y las versiones GGUF pueden degradar ligeramente la calidad frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Estonian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
