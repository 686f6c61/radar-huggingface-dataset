# kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Hungarian-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y añade dos expertos nativos de húngaro (magyar) a los 254 expertos congelados del núcleo original, resultando en 256 expertos por capa a lo largo de 40 capas. El objetivo declarado es ofrecer un modelo "soberano" para húngaro, finés e inglés orientado a automatización industrial, programación de PLC/CNC y desarrollo de sistemas.

El modelo se posiciona como un coder industrial de pila completa: cubre IEC 61131-3 (Structured Text de Beckhoff TwinCAT 3 y SCL de Siemens TIA Portal), G-code de CNC para Fanuc, Sinumerik 840D y Heidenhain, protocolos de campo (OPC UA, Modbus, EtherCAT, PROFINET, CANopen) y estándares de seguridad funcional (ISO 13849-1, IEC 62061). Además conserva las capacidades multimodales del modelo base, incluyendo un codificador de visión ViT de 27 capas y un motor de tool calling con AST.

Con 35.951.822.704 parámetros totales y 3B activos por token, el modelo está diseñado para inferencia eficiente con activación Top-8. Se distribuye bajo licencia Apache 2.0 en formato BF16 safetensors, con variantes cuantizadas oficiales (NVFP4, W4A16-AWQ y GGUF) para GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, activación Top-8 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (maestro), NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good + mmproj) |
| Idiomas soportados | Inglés (en), húngaro (hu), finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, AWQ, NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos por capa. La innovación principal de la versión v3.2 es la adición de dos expertos nativos de húngaro (índices #254 y #255) a los 254 expertos congelados del núcleo Sceptic (#0..#253), que se coactivan en cada paso de token junto con la selección Top-8. Según la model card, los 254 expertos originales permanecen congelados al 100 %, preservando las capacidades del modelo base en razonamiento científico, código competitivo, tool calling agéntico y PLC/CNC.

El modelo base Kataguru-Sceptic-35B-A3B-v3.1 reporta una media de 70,26 % en un conjunto de 15 benchmarks, con GPQA Diamond de 70,20 %, LiveCodeBench v6 de 39,43 % y BFCL V4 AST de 83,67 %. El modelo incorpora un codificador de visión ViT de 27 capas y un motor de tool calling basado en AST con etiquetas tool_call. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO para el ajuste de la variante húngara. El modelo se describe como "uncensored".

## Capacidades

- Generación de texto y razonamiento científico (GPQA Diamond 70,20 % en el modelo base).
- Programación industrial: IEC 61131-3 Structured Text (Beckhoff TwinCAT 3), Siemens SCL/S7-1500, G-code de CNC (Fanuc, Sinumerik 840D, Heidenhain).
- Programación de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con cadenas AST multi-paso (BFCL V4 AST 83,67 % en el modelo base).
- Capacidades agénticas y razonamiento multi-paso.
- Visión multimodal: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error HMI y gráficas de ingeniería mediante codificador ViT de 27 capas.
- Multilingüe en inglés, húngaro y finés.
- Diagnóstico de protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Conocimiento de seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), STO, enclavamientos de parada de emergencia.
- Traducción y soporte RAG.

## Casos de uso

- Programación de PLC en producción: el modelo genera y audita código Structured Text para Beckhoff TwinCAT 3 y SCL para Siemens TIA Portal, incluyendo máquinas de estado deterministas, control de movimiento (MC_MoveAbsolute, MC_Power) y control PID, aprovechando su rendimiento declarado del 96,67 % en PLC/CNC.
- Auditoría de G-code de CNC: revisión de trayectorias de herramienta, compensación de radio (G41/G42), offsets de trabajo (G54–G59) y ciclos fijos para detectar colisiones y verificar cargas de husillo en Fanuc, Sinumerik 840D y Heidenhain.
- Diagnóstico de redes industriales: interpretación de trazas de OPC UA, Modbus, EtherCAT y PROFINET para localizar fallos de comunicación en entornos SCADA/MES, con soporte de SQL Server y WCF.
- Asistencia en seguridad funcional: generación de documentación y verificación de enclavamientos conforme a ISO 13849-1 e IEC 62061, incluyendo STO y watchdogs de doble canal.
- Desarrollo de sistemas embebidos: escritura de código en Rust, C++20 y C para RTOS con énfasis en seguridad de memoria y concurrencia, adecuado para firmware industrial.
- Análisis de esquemas técnicos: uso del codificador de visión para leer diagramas P&ID, esquemas de cableado y pantallas de error HMI, y convertirlos en diagnósticos o código de corrección.
- Agentes de automatización con tool calling: construcción de pipelines agénticos que encadenan llamadas a herramientas (BFCL V4 AST 83,67 %) para tareas de ingeniería multi-paso.
- Atención técnica en húngaro y finés: soporte a operadores e ingenieros en su idioma nativo para consultas sobre automatización industrial, gracias a los dos expertos nativos de húngaro.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Kataguru-Sceptic-35B-A3B-v3.1, no a la variante húngara v3.2 de forma aislada.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks específicos de la variante húngara v3.2 en la información disponible.

## Requisitos de hardware

- Pesos BF16 completos: aproximadamente 67,5 GB, requieren GPU con 80 GB (A100, H100) o múltiples GPUs.
- NVFP4: aproximadamente 20,9 GiB, cabe en una GPU única de 24 GB (serie RTX 4090, RTX 5090 o Blackwell).
- W4A16-AWQ: aproximadamente 19,5 GiB, cabe en una GPU única de 24 GB.
- GGUF APEX-Trio: variantes APEX-Small, APEX-Medium y APEX-Good con mmproj, preparadas para GPU de 16 GB.
- Opciones de despliegue: transformers (librería nativa), vLLM (variante AWQ), llama.cpp/Ollama (GGUF), y variante NVFP4 para GPUs Blackwell.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Hungarian-v3.2 | 35,95B | 3B | no disponible | Apache 2.0 | MoE 256 expertos, multimodal, foco industrial |
| Kataguru-Sceptic-35B-A3B-v3.1 | no disponible | 3B | no disponible | Apache 2.0 | Modelo base, 254 expertos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo se declara "uncensored", lo que puede implicar menor filtrado de contenido sensible.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir código o diagnósticos incorrectos, especialmente en dominios de seguridad funcional donde los errores tienen consecuencias físicas.
- Limitaciones de contexto: la longitud de contexto no se especifica en la información disponible.
- Limitaciones de idioma: solo se declaran inglés, húngaro y finés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los expertos congelados pueden estar sujetos a las condiciones de su licencia original, que no se detalla.
- Caveat para producción: los benchmarks reportados corresponden al modelo base v3.1, no a la variante húngara v3.2; conviene validar el rendimiento real en húngaro antes de desplegar.
- El modelo no debe usarse como sustituto de la verificación humana en código de seguridad funcional (SIL/PLe).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
