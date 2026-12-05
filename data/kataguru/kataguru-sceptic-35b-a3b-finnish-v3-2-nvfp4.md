# kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4 es la versión cuantizada en NVFP4 del modelo Kataguru-Sceptic-35B-A3B-Finnish-v3.2, publicado por Datasein Oy (Finlandia) bajo la dirección de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) multimodal de 35.951.822.704 parámetros totales con 3B de parámetros activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1, al que se le añaden dos expertos nativos de finlandés sobre un núcleo congelado de 254 expertos. El resultado es un modelo especializado en programación industrial (PLC/CNC), sistemas embebidos y razonamiento STEM, con capacidad de visión y tool calling.

La relevancia de esta variante concreta reside en su formato de cuantización NVFP4, nativo para arquitecturas Blackwell, que reduce el peso a aproximadamente 20,7 GiB y permite ejecutar el modelo completo en una única GPU de 24 GB. Esto lo convierte en una opción práctica para despliegues en estaciones de trabajo con GPUs de consumo profesional, sin renunciar a las capacidades del modelo original. La licencia Apache 2.0 facilita su adopción comercial.

El modelo está diseñado para entornos industriales y de ingeniería donde se requiere generar, auditar y depurar código de autómatas y control numérico en finlandés o inglés, además de tareas de ingeniería de software de sistemas en C++, Rust, Python y C#. Su pipeline es image-text-to-text, lo que refleja la inclusión de un codificador visual ViT de 27 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, tipo qwen3_5_moe, con codificador visual ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (esta variante); el modelo base ofrece BF16, W4A16-AWQ y GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | en, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 40 capas MoE, cada una con 256 expertos (254 expertos congelados del núcleo Sceptic, identificados como #0 a #253, más 2 expertos nativos de finlandés, #254 y #255). En cada paso de token se activan los 8 expertos principales (Top-8), lo que da lugar a 3B de parámetros activos sobre un total de aproximadamente 36B. Los 254 expertos del núcleo permanecen congelados durante el ajuste fino, preservando las capacidades originales de razonamiento científico, código competitivo, tool calling agéntico y programación industrial PLC/CNC. El modelo base Kataguru-Sceptic-35B-A3B-v3.1 reporta una media de 70,26 % en 15 benchmarks, GPQA Diamond de 70,20 %, LiveCodeBench v6 de 39,43 %, BFCL V4 AST de 83,67 % e Industrial PLC/CNC de 96,67 %.

La variante NVFP4 se ha cuantizado con la librería compressed-tensors en formato de 4 bits de punto flotante nativo para Blackwell, reduciendo el peso a aproximadamente 20,7 GiB. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en la model card proporcionada. La model card menciona un codificador visual ViT de 27 capas y un motor agéntico basado en AST para tool calling con cero errores de sintaxis reportados.

## Capacidades

- Generación de código industrial PLC/CNC: IEC 61131-3, Beckhoff TwinCAT 3 Structured Text, Siemens TIA Portal SCL/S7-1500, G-code Fanuc/Sinumerik/Heidenhain.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Razonamiento STEM y matemáticas: GPQA Diamond 70,20 % reportado en el modelo base.
- Tool calling y function calling con motor agéntico AST (BFCL V4 AST 83,67 %).
- Capacidades multimodales de visión: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error HMI y gráficos de ingeniería mediante ViT de 27 capas.
- Soporte multilingüe en inglés y finlandés, con generación de código y documentación técnica en ambos idiomas.
- Modo multi-step reasoning y flujos agénticos con cadenas de tool calls.
- Capacidad de traducción y asistencia RAG según las etiquetas del modelo.
- Modo "uncensored" declarado en las etiquetas del autor.

## Casos de uso

- Generación y auditoría de código PLC en TwinCAT 3: el modelo puede producir máquinas de estado deterministas con CASE, control de movimiento (MC_MoveAbsolute, MC_Power, MC_GearIn) y diagnósticos ADS, adecuado por su benchmark verificado del 96,67 % en PLC/CNC.
- Programación de bloques de función en Siemens TIA Portal: generación de FB/FC, bloques de datos de instancia, control PID_Compact y diagnósticos PROFINET IO, útil para ingenieros de automatización que trabajan en SCL.
- Post-procesado y verificación de G-code: auditoría de trayectorias sin colisión, compensación de radio de herramienta G41/G42, offsets G54–G59 y ciclos fijos, aplicable en talleres con máquinas Fanuc, Sinumerik o Heidenhain.
- Diagnóstico de protocolos industriales: interpretación y resolución de problemas en OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET y CANopen, integrable en herramientas de soporte técnico de planta.
- Desarrollo de software de sistemas en Rust y C++: generación de código concurrente y con seguridad de memoria para entornos embebidos y de red, respaldado por LiveCodeBench v6 (39,43 %) y Easy (90,70 %).
- Asistencia en cumplimiento de seguridad funcional: revisión de lógica de parada de emergencia, STO e interlocks de doble canal según ISO 13849-1 (PLa–PLe) e IEC 62061/IEC 61508 (SIL 1–SIL 3).
- Análisis de esquemas y diagramas de ingeniería: lectura de P&ID, esquemas eléctricos y pantallas HMI mediante el codificador visual para extraer información y generar documentación técnica.
- Agente de soporte técnico multi-turno en finlandés: atención a operarios de planta con contexto industrial, usando tool calling para consultar telemetría o bases de datos de producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Kataguru-Sceptic-35B-A3B-v3.1, no a esta variante cuantizada NVFP4 de forma específica. Se presentan a continuación tal como los reporta el autor.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks específicos para la variante NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GiB en NVFP4, lo que permite ejecución en una única GPU de 24 GB.
- GPU recomendadas: GPUs NVIDIA Blackwell (por ejemplo, RTX 5090 o B200) para aprovechar el formato NVFP4 nativo; también compatible con GPUs de 24 GB o más que soporten compressed-tensors.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con soporte NVFP4; el modelo base también ofrece variantes AWQ (19,5 GiB) y GGUF para 16 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM para la variante AWQ, llama.cpp/Ollama para GGUF; para NVFP4 se requiere soporte de compressed-tensors y hardware Blackwell.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4 | 35,95B | 3B | no disponible | Apache 2.0 | NVFP4 |
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2 (BF16) | ~35,95B | 3B | no disponible | Apache 2.0 | BF16 |
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ | ~35,95B | 3B | no disponible | Apache 2.0 | AWQ |
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF | ~35,95B | 3B | no disponible | Apache 2.0 | GGUF |

Las alternativas comparables dentro de la misma familia son las distintas variantes de cuantización del mismo modelo base. No se dispone de información sobre modelos de otros autores con características equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir degradación en la precisión respecto al modelo BF16 original; no se han publicado métricas de la pérdida de rendimiento en esta variante.
- Requiere hardware Blackwell para aprovechar el formato NVFP4 nativo; en GPUs anteriores puede no ser ejecutable o requerir conversión.
- El modelo está especializado en finlandés e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios técnicos regulados como seguridad funcional; requiere validación humana en producción.
- La etiqueta "uncensored" indica que el modelo puede no aplicar filtros de contenido, lo que exige controles adicionales en despliegues públicos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para aplicaciones críticas de seguridad.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de despliegues con documentos largos.
- El modelo base tiene solo 3B de parámetros activos, lo que puede limitar el rendimiento en tareas de razonamiento complejo frente a modelos densos de mayor tamaño activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2
- Variante AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
