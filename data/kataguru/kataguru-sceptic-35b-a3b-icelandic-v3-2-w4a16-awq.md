# kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ es la variante cuantizada en INT4 (W4A16 con AWQ y kernels Marlin, empaquetada con compressed-tensors) del modelo Kataguru-Sceptic-35B-A3B-Icelandic-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la direccion de arquitectura de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) construido sobre el transformer Qwen3.5-MoE, con 35.951.822.704 parametros totales, 3B parametros activos por token y 256 expertos por capa en 40 capas: 254 expertos congelados heredados del modelo base Kataguru-Sceptic-35B-A3B-v3.1 mas 2 expertos nuevos especializados en islandes.

El modelo resuelve un nicho muy concreto: la programacion industrial (PLC/CNC) y el desarrollo de sistemas en islandes, fines y ingles, combinando esa especializacion con capacidades generales de razonamiento cientifico, codigo competitivo, tool calling y vision multimodal. Su interes practico inmediato esta en que la cuantizacion W4A16-AWQ reduce el peso a unos 19,3-19,5 GiB, lo que permite desplegarlo en una unica GPU de 24 GB, algo inviable con los pesos maestros en BF16 (~67,5 GB).

La relevancia actual reside en dos factores: por un lado, la apuesta por "soberania linguistica" para una lengua de bajos recursos como el islandes sin sacrificar el nucleo de capacidades tecnicas del modelo original; por otro, la preservacion de la vision multimodal y el motor de agentes basado en AST de tool calls dentro de una sola instancia, lo que evita mantener varios modelos especializados en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer Qwen3.5-MoE, 40 capas, 256 expertos por capa, Top-8 |
| Parametros totales | 35.951.822.704 (35,95B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 con AWQ, kernels Marlin, formato compressed-tensors; existen variantes NVFP4 y GGUF del mismo modelo |
| Idiomas soportados | Ingles (en), islandes (is), fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 256 expertos por capa repartidos en 40 capas. Los expertos #0 a #253 corresponden al nucleo congelado del modelo base Kataguru-Sceptic-35B-A3B-v3.1 y los expertos #254 y #255 son expertos nativos anadidos para el islandes. En cada paso de token se activan los 8 expertos mas relevantes (Top-8), de modo que los expertos islandeses coactivan junto a los del nucleo congelado y el modelo conserva las capacidades originales mientras incorpora la nueva lengua. El modelo incluye ademas un codificador de vision ViT de 27 capas para entrada image-text-to-text.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card si menciona un modo de operacion multimodo (6 en 1) que permite cambiar de rol por peticion sin reiniciar el servidor, y un motor de agentes con tool calls en formato AST. La cuantizacion W4A16-AWQ aplica cuantizacion de pesos a 4 bits con activaciones en 16 bits, usando kernels Marlin para acelerar la inferencia en vLLM.

## Capacidades

- Programacion de automatas IEC 61131-3: texto estructurado (ST) para Beckhoff TwinCAT 3 (maquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnostico ADS) y Siemens TIA Portal SCL/S7-1500 (bloques FB/FC, DB de instancia, PID_Compact, diagnostico PROFINET).
- Codigo G y postprocesadores CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensacion de radio de herramienta G41/G42, offsets G54-G59, ciclos fijos G71/G76/G81-G89, verificacion de carga de husillo y auditoria de trayectorias sin colision.
- Protocolos industriales y diagnostico SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y telemetria SQL Server/WCF.
- Seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO), enclavamientos de paro de emergencia de doble canal y watchdogs.
- Ingenieria de software de sistemas y embebido: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con enfasis en concurrencia, memoria segura y hardening de red.
- Tool calling y function calling con cadenas de herramientas en formato AST; la model card declara 0 errores de sintaxis y un resultado BFCL V4 AST de 83,67 %.
- Razonamiento agéntico multi-paso y soporte de RAG.
- Vision multimodal: lectura de diagramas P&ID, esquematicos electricos, pantallas de error de HMI y graficos de ingenieria mediante el codificador ViT de 27 capas.
- Capacidades STEM y matematicas (GPQA Diamond 70,20 % declarado) y codigo competitivo (LiveCodeBench v6 39,43 %).
- Multilingue en ingles, islandes y fines, con traduccion entre ellos.
- Modo "uncensored" segun las etiquetas del autor (sin filtrado declarado).

## Casos de uso

- Generacion y auditoria de logica PLC en produccion: el modelo escribe y revisa bloques de texto estructurado para TwinCAT 3 y S7-1500, detectando condiciones de carrera, estados no alcanzables y enclavamientos ausentes en maquinas de estado CASE; su resultado declarado del 96,67 % en el benchmark PLC/CNC lo hace adecuado para revision previa a la puesta en marcha.
- Postprocesado y validacion de G-code: dado un programa de mecanizado Fanuc o Sinumerik, el modelo puede verificar compensaciones G41/G42, offsets de pieza y ciclos fijos, y senalar colisiones o cargas de husillo fuera de rango antes de enviar el programa a maquina.
- Diagnostico de redes industriales y SCADA: interpretando capturas o descripciones de trafico OPC UA, Modbus TCP o PROFINET, el modelo ayuda a localizar fallos de comunicacion y a redactar procedimientos de troubleshooting para tecnicos de planta.
- Asistente de ingenieria en islandes: empresas islandesas pueden mantener conversaciones tecnicas multi-turno en su lengua (documentacion de seguridad funcional, procedimientos de mantenimiento, traduccion de manuales) sin depender de un modelo separado para el islandes.
- Agente de automatizacion con tool calling: integrado en un pipeline de CI/CD o en un orquestador de agentes, el modelo encadena llamadas a herramientas (consulta de repositorios, ejecucion de tests, lectura de esquematicos) gracias a su soporte de cadenas AST y a los 3B parametros activos, que reducen el coste por token frente a un modelo denso de 35B.
- Lectura de esquematicos y pantallas HMI: con su codificador de vision, el modelo puede extraer informacion de diagramas P&ID o de capturas de errores de HMI y convertirla en texto estructurado o en pasos de resolucion.
- Generacion de codigo de sistemas en Rust, C++ o Python para entornos embebidos e industriales, con enfasis en concurrencia y memoria segura.
- Despliegue en una sola GPU de 24 GB: al ocupar unos 19,3-19,5 GiB en W4A16-AWQ, encaja en estaciones de trabajo con RTX 4090 o A10G para prototipos y entornos de planta con recursos limitados.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y corresponden al modelo base Kataguru-Sceptic-35B-A3B-v3.1 y a la variante islandesa v3.2; no se aportan resultados especificos de la version cuantizada W4A16-AWQ.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ni comparaciones numericas con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,3-19,5 GiB con W4A16-AWQ, segun el autor; la variante NVFP4 ocupa unos 20,9 GiB y los pesos BF16 maestros unos 67,5 GB.
- GPU recomendadas: una sola GPU de 24 GB es suficiente para la variante AWQ (RTX 4090, A10G, L4 de 24 GB, RTX A6000 con margen amplio). Para mayor throughput o contexto largo, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas de 24 GB en general; no cabe en GPUs de 16 GB en esta variante (para ello el autor publica la variante GGUF APEX-Trio con mmproj).
- Opciones de despliegue: vLLM es el destino principal (kernels Marlin, compressed-tensors); tambien transformers. Para CPU o GPUs pequenas, la variante GGUF permite llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 3B parametros activos, el coste por token es sustancialmente menor que el de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ | 35,95B | 3B | no disponible | Apache 2.0 | Especializado en PLC/CNC, sistemas y islandes; vision y tool calling AST; INT4 para 24 GB |
| Kataguru-Sceptic-35B-A3B-v3.1 (modelo base) | 35B | 3B | no disponible | no disponible | Nucleo congelado sin expertos islandeses; mismas capacidades tecnicas generales |
| Qwen3.5-MoE (familia en la que se basa la arquitectura) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia; no se dispone de cifras comparativas en la informacion |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria (modelos MoE de ~35B con especializacion industrial o lenguas nordicas).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con foco en ingles, islandes y fines, el rendimiento en castellano u otras lenguas no esta garantizado.
- Riesgo de alucinacion: como cualquier LLM, puede generar APIs de PLC, instrucciones G-code o referencias normativas plausibles pero incorrectas; en codigo industrial y seguridad funcional es imprescindible la validacion por un ingeniero cualificado.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue declarado se limita a en, is y fi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual", sin garantias; el autor no ofrece indemnizacion por danos derivados de codigo generado para maquinaria.
- La etiqueta "uncensored" implica que el modelo puede no rechazar peticiones que otros modelos filtrarian; en despliegues de produccion conviene anadir capas de moderacion propias.
- Los benchmarks citados son declaraciones del autor y no se han verificado de forma independiente; ademas, no se aportan resultados especificos de la version cuantizada, que puede degradarse respecto a BF16.
- El ecosistema del modelo es muy reciente y con pocas descargas (170 en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- La cuantizacion W4A16 puede afectar a tareas sensibles a la precision numerica, como calculos de seguridad funcional o verificacion de trayectorias CNC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16 v3.2: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4
- Variante GGUF APEX-Trio: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
