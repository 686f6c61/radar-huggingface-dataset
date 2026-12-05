# kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ es una cuantizacion INT4 (W4A16, formato AWQ) del modelo multimodal de mezcla de expertos Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la direccion de Jari Katajisto. El modelo esta especializado en programacion industrial (PLC/CNC, IEC 61131-3, G-code) y en ingenieria de software de sistemas, con soporte nativo de lituano, fines y ingles, y conserva el codificador de vision de 27 capas del modelo base.

La arquitectura es un transformer MoE de tipo qwen3_5_moe con 40 capas y 256 expertos por capa (254 expertos congelados del nucleo Sceptic mas 2 expertos nativos de lituano), de los cuales se activan los 8 mejores por token. El modelo totaliza 35.951.822.704 parametros con aproximadamente 3.000 millones activos por token, lo que permite inferencia eficiente en una unica GPU de 24 GB gracias a la cuantizacion INT4 de pesos con activaciones en FP16.

Su relevancia radica en tres factores: es una de las pocas propuestas orientadas a automatizacion industrial con evaluacion declarada en PLC/CNC (96,67 %), combina capacidades multimodales (lectura de esquemas electricos y diagramas P&ID) con un motor agentico de tool calling, y se distribuye con licencia Apache 2.0, lo que facilita su adopcion comercial. El repositorio ocupa 47,1 GB e incluye pesos en safetensors compatibles con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, top-8 activos |
| Parametros totales | 35.951.822.704 (aprox. 35,95 B) |
| Parametros activos | Aprox. 3 B por token (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 AWQ INT4 (Marlin, compressed-tensors); el suite incluye BF16, NVFP4 y GGUF |
| Idiomas soportados | Ingles (en), lituano (lt), fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors, AWQ W4A16) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos construida sobre el foundation Kataguru Sceptic 35B-A3B v3.1. La capa MoE contiene 256 expertos: los expertos #0 a #253 son el nucleo congelado heredado del modelo base y los expertos #254 y #255 son expertos nativos de lituano anadidos en la version v3.2. En cada paso de token se activan los 8 expertos de mayor puntuacion, de modo que los expertos lituanos coactivan junto con el nucleo en cada inferencia. Esta estrategia de expansion de expertos permite incorporar un idioma nuevo sin degradar las capacidades originales del modelo base.

El modelo base declara un rendimiento medio de 70,26 % en un conjunto de 15 benchmarks, con 70,20 % en GPQA Diamond, 39,43 % en LiveCodeBench v6 y 83,67 % en BFCL V4 AST. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion W4A16 aplica pesos INT4 con activaciones FP16 y kernels Marlin para acelerar la inferencia en vLLM. El modelo integra un codificador de vision ViT de 27 capas que aporta la capacidad image-text-to-text.

## Capacidades

- Generacion de texto, razonamiento cientifico y matematico (GPQA Diamond 70,20 %).
- Programacion industrial: IEC 61131-3 Structured Text para Beckhoff TwinCAT 3 y Siemens TIA Portal SCL/S7-1500, con bloques de funcion, bloques de datos de instancia, control PID y diagnostico PROFINET.
- Generacion y auditoria de G-code para Fanuc, Siemens Sinumerik 840D y Heidenhain, incluyendo compensacion de radio de herramienta, offsets de trabajo y ciclos fijos.
- Diagnostico de protocolos industriales: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET y CANopen.
- Conocimiento de normas de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 e IEC 61508 (SIL 1-3), Safe Torque Off.
- Programacion de sistemas en C++20, Rust, C embebido, Python 3.12, C#/.NET, SQL y Bash.
- Tool calling y function calling con cadenas de herramientas en formato AST (BFCL V4 AST 83,67 %).
- Razonamiento agentico multi-paso y soporte para RAG.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas de error de HMI y graficos de ingenieria.
- Traduccion y generacion multilingue en ingles, lituano y fines.
- Modo de multiples roles conmutables por peticion sin reinicio del servidor.

## Casos de uso

- Desarrollo de logica de control PLC: generacion de maquinas de estado deterministas en Structured Text para TwinCAT 3 con bloques CASE y funciones de movimiento (MC_MoveAbsolute, MC_Power, MC_GearIn), apropiado por su evaluacion declarada del 96,67 % en PLC/CNC.
- Migracion y auditoria de codigo Siemens: conversion de bloques de funciones y bloques de datos entre proyectos SCL y revision de la logica PID_Compact en TIA Portal.
- Generacion de G-code para mecanizado multi-eje: produccion de programas para torno y fresadora con compensacion G41/G42, offsets G54-G59 y ciclos fijos, con verificacion de carga de husillo y avance.
- Diagnostico de redes industriales: analisis de trazas de OPC UA, Modbus TCP/RTU y PROFINET para localizar fallos de comunicacion en lineas de produccion.
- Asistencia en seguridad funcional: revision de interlocks de parada de emergencia de doble canal y calculo de niveles PLa-PLe segun ISO 13849-1.
- Lectura de esquemas y diagramas de ingenieria: interpretacion de diagramas P&ID y esquemas de cableado mediante el codificador de vision para responder consultas tecnicas sobre instalaciones.
- Agente de soporte tecnico en lituano: atencion a operarios lituanos con contexto de automatizacion industrial, traduciendo documentacion tecnica entre lituano, fines e ingles.
- Desarrollo de software de sistemas embebidos: generacion de codigo Rust o C para RTOS con enfasis en concurrencia y seguridad de memoria.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden al modelo base (v3.1) y a la variante v3.2, no a una evaluacion independiente de esta cuantizacion.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks especificos para la version cuantizada W4A16-AWQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,3-19,5 GiB en W4A16 AWQ, disenado para una unica GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX A6000 (48 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas; la variante GGUF APEX esta pensada para GPU de 16 GB.
- Opciones de despliegue: vLLM (soporte nativo W4A16 con kernels Marlin), llama.cpp/Ollama mediante la variante GGUF, y transformers con compressed-tensors.
- Throughput y latencia: no disponible en la informacion proporcionada; al activar solo unos 3 B de parametros por token, se espera una latencia inferior a la de un modelo denso de 35 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ | 35,95 B totales / ~3 B activos | No disponible | Apache 2.0 | Industrial (PLC/CNC) y sistemas, multimodal, lituano/fines/ingles |
| Qwen3-MoE (familia base) | Variable (p. ej. 30B-A3B) | No disponible | Apache 2.0 | Proposito general, multilingue |
| Mixtral 8x7B | 46,7 B totales / ~12,9 B activos | 32K | Apache 2.0 | Proposito general |
| DeepSeek-Coder-V2-Lite | 15,7 B totales / ~2,4 B activos | 128K | DeepSeek License | Codigo general |

La comparativa con modelos de la misma categoria industrial no esta disponible, ya que no se conocen alternativas publicas con evaluacion PLC/CNC equivalente.

## Limitaciones y advertencias

- Los benchmarks declarados proceden del autor y no han sido verificados de forma independiente; deben tomarse como orientativos.
- No se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- El soporte idiomatico se limita a ingles, lituano y fines; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion en codigo de seguridad funcional: cualquier salida relativa a ISO 13849-1 o IEC 61508 debe ser revisada por un ingeniero certificado antes de su uso en produccion.
- La cuantizacion INT4 puede degradar ligeramente la precision respecto al modelo BF16, especialmente en tareas de razonamiento y generacion de codigo complejo.
- El modelo se declara "uncensored"; conviene aplicar filtros y politicas de uso en despliegues publicos.
- Aunque la licencia es Apache 2.0, el uso en entornos industriales criticos exige validacion propia y no esta cubierto por el autor.
- El numero de descargas (165) y de likes (0) es bajo, por lo que la comunidad de validacion es reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 maestros: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
