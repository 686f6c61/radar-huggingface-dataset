# kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ es la versión cuantizada en INT4 (W4A16, AWQ) del modelo multimodal y MoE Kataguru-Sceptic-35B-A3B-Georgian-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la dirección técnica de Jari Katajisto. El modelo parte del checkpoint base Kataguru-Sceptic-35B-A3B-v3.1 y añade especialización en georgiano (ქართული ენა) sobre una arquitectura de mezcla de expertos con 256 expertos por capa (254 congelados del núcleo Sceptic más 2 expertos nativos de georgiano) repartidos en 40 capas.

El problema que aborda es la ausencia de modelos abiertos con competencia real en georgiano para tareas de ingeniería industrial: programación de PLC (IEC 61131-3, TwinCAT 3, Siemens SCL), generación y auditoría de G-code CNC, diagnóstico de protocolos de campo (OPC UA, Modbus, EtherCAT, PROFINET) y software de sistemas (Rust, C++20, C embebido, Python). Según la model card, el modelo alcanza un 96,67 % en su benchmark propio de PLC/CNC y un 83,67 % en BFCL V4 AST de tool calling.

La relevancia de esta variante concreta es práctica: con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, la cuantización AWQ W4A16 reduce el peso a unos 19,5 GiB, lo que permite desplegarlo en una única GPU de 24 GB (RTX 4090, L4, A10G) mediante vLLM con kernels Marlin, sin renunciar al codificador visual de 27 capas ni al motor de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo qwen3_5_moe, 40 capas, 256 expertos por capa (254 congelados + 2 nativos de georgiano), Top-8 por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ INT4 (esta version); BF16 completo, NVFP4 y GGUF (APEX-Small/Medium/Good + mmproj) en otras variantes del suite |
| Idiomas soportados | Ingles (en), georgiano (ka), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (AWQ W4A16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa. La innovacion estructural es la composicion 254 + 2: los 254 expertos del nucleo Sceptic (identificados #0 a #253) permanecen congelados y se coactivan en cada paso Top-8 junto a los 2 expertos nativos de georgiano (#254 y #255). De este modo, la especializacion linguistica no degrada las capacidades previas de razonamiento cientifico, codigo competitivo y tool calling, sino que se superpone a ellas. Incorpora ademas un codificador visual ViT de 27 capas para entrada de imagenes (esquemas electricos, diagramas P&ID, pantallas HMI).

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO en la fase de alineamiento; esos datos figuran como no disponibles. Si se documenta la existencia de un motor de agente basado en AST de tool call, con cero errores de sintaxis reportados en las pruebas del autor, y un sistema operativo multi-modo (6 en 1) que permite cambiar de rol por peticion sin reiniciar el servidor. Esta variante concreta aplica cuantizacion AWQ W4A16 sobre los pesos del modelo v3.2 en BF16.

## Capacidades

- Generacion de texto y razonamiento cientifico de posgrado (STEM, matematicas, GPQA).
- Codigo competitivo y de produccion en Rust, C++20, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash.
- Programacion industrial IEC 61131-3: TwinCAT 3 Structured Text (maquinas de estado con CASE, MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnostico ADS) y Siemens TIA Portal SCL/S7-1500 (FB/FC, DB de instancia, PID_Compact, diagnostico PROFINET).
- G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensacion de radio G41/G42, offsets G54-G59, ciclos fijos G71/G76/G81-G89, auditoria de trayectorias sin colision.
- Diagnostico de protocolos industriales: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Normativa de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-3), STO, enclavamientos de parada de emergencia.
- Tool calling y function calling con cadenas AST multi-paso (modo agente).
- Capacidades multimodales: lectura de diagramas P&ID, esquematicos de cableado, pantallas de error HMI y graficas de ingenieria.
- Traduccion entre ingles, georgiano y finlandes.
- Modo multi-rol (6 en 1) conmutables por peticion, sin reinicio de servidor.
- Modelo declarado como "uncensored" por el autor.

## Casos de uso

- Programacion de PLC en produccion: generar y revisar bloques Structured Text para TwinCAT 3 o SCL de Siemens a partir de una descripcion funcional en georgiano, aprovechando el conocimiento de la norma IEC 61131-3 y de las librerias de movimiento de Beckhoff y Siemens.
- Auditoria de G-code CNC: cargar un programa de mecanizado y pedir al modelo que verifique compensaciones de radio, offsets de pieza y posibles colisiones en mecanizado multieje, usando su capacidad de razonamiento sobre cinematica.
- Diagnostico de red industrial: interpretar trazas de OPC UA, Modbus TCP o PROFINET y proponer causas raiz y pasos de resolucion, integrado en un asistente de mantenimiento para planta.
- Ingenieria de seguridad funcional: redactar y revisar especificaciones de enclavamientos de parada de emergencia y calculos de categoria ISO 13849-1 / SIL IEC 62061, con trazabilidad de requisitos.
- Asistente de documentacion tecnica multilingue: traducir manuales y procedimientos de ingles o finlandes a georgiano (y viceversa) manteniendo terminologia industrial precisa, para plantas con equipos de trabajo locales.
- Agente de soporte con vision: recibir una foto de una pantalla de error HMI o de un esquema electrico y devolver un diagnostico con llamadas a herramientas internas (consulta de historicos, ordenes de trabajo) mediante tool calling AST.
- Desarrollo de software de sistemas embebidos: generar y revisar codigo Rust o C para controladores RTOS con foco en seguridad de memoria y concurrencia, como parte de un pipeline de CI/CD con revision automatizada.
- Generacion de codigo asistida en IDE para equipos de automatizacion que trabajan en georgiano, con contexto de proyecto y validacion posterior en simulador.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo base v3.1/v3.2 y se presentan como referencia; no se especifica si esta variante cuantizada AWQ mantiene exactamente los mismos valores.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST (tool calling) | 83,67 % |
| Industrial PLC/CNC (benchmark propio) | 96,67 % |

No se han publicado resultados de benchmarks especificos para la version W4A16-AWQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,5 GiB de pesos en W4A16, mas overhead de KV cache y activaciones; encaja en una GPU de 24 GB con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), L4 (24 GB), A10G (24 GB), RTX A6000 (48 GB) para contextos largos; A100/H100 para despliegues multi-usuario.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas; el suite GGUF del autor esta pensado para GPUs de 16 GB.
- Opciones de despliegue: vLLM (soporte nativo AWQ con kernels Marlin), transformers; para la variante GGUF, llama.cpp/Ollama; NVFP4 disponible para Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ | 35,95B | ~3B | no disponible | Apache 2.0 | MoE multimodal, especializado en georgiano e ingenieria industrial |
| Qwen3-30B-A3B | ~30B | ~3B | no disponible | Apache 2.0 | MoE generalista, sin especializacion industrial ni georgiano |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32k | Apache 2.0 | MoE generalista, sin vision ni tool calling nativo |
| Gemma 3 27B | 27B | denso | 128k | Gemma license | Multimodal, licencia no Apache |

La comparativa es aproximada: no se dispone de resultados de benchmarks cruzados entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se declara "uncensored": puede generar contenido sin los filtros habituales, lo que exige moderacion adicional en produccion.
- Riesgo de alucinacion en codigo industrial y normativa de seguridad: las salidas de PLC, G-code y calculos SIL/PLe deben validarse siempre por ingenieros cualificados antes de su uso en planta.
- Cobertura linguistica limitada a ingles, georgiano y finlandes; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible; conviene verificarla antes de disenar flujos con documentos largos.
- Los benchmarks PLC/CNC y el de tool calling son internos del autor y no han sido replicados de forma independiente.
- La cuantizacion W4A16 puede degradar ligeramente tareas sensibles a precision numerica (matematicas, generacion de codigo extenso); no hay evaluacion publicada de esta variante.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el codigo generado para sistemas de seguridad recae en el integrador.
- El ecosistema del modelo es pequeno (134 descargas, 0 likes en el momento de la ficha), con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 completos: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del modelo: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
