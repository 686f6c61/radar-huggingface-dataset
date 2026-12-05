# kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ es una cuantizacion INT4 (W4A16, AWQ) del modelo Kataguru-Sceptic-35B-A3B-Welsh-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la direccion tecnica de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) de 35.951.822.704 parametros totales con aproximadamente 3.000 millones de parametros activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1. Su proposito es actuar como un coder industrial y de sistemas de proposito general con capacidad multimodal (image-text-to-text) y soporte nativo del idioma gales (Cymraeg).

La innovacion central es la adicion de dos expertos nativos de gales (expertos #254 y #255) a los 254 expertos congelados del nucleo Sceptic, alcanzando 256 expertos por capa en 40 capas. El modelo conserva las capacidades del nucleo original (razonamiento cientifico, codigo competitivo, tool calling agentico y programacion de PLC/CNC) mientras anade cobertura linguistica del gales. Esta variante AWQ reduce el peso a aproximadamente 19,5 GiB, lo que permite ejecucion en una unica GPU de 24 GB.

La relevancia actual radica en su enfoque sectorial: programacion de automatizacion industrial (IEC 61131-3, TwinCAT, SCL, G-code), protocolos de campo (OPC UA, EtherCAT, PROFINET) y seguridad funcional (ISO 13849-1, IEC 61508), combinado con vision para lectura de esquemas electricos y diagramas P&ID. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, tipo qwen3_5_moe; 40 capas; 256 expertos por capa; encoder de vision ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ (INT4 pesos, activaciones en 16 bits); compatible con Marlin y compressed-tensors; existen variantes BF16 y NVFP4 en la suite del autor |
| Idiomas soportados | Ingles (en), gales (cy), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / AWQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas y 256 expertos por capa. Los expertos del 0 al 253 corresponden al nucleo Sceptic congelado de la version 3.1, mientras que los expertos 254 y 255 son expertos nativos de gales anadidos en la version 3.2. En cada paso de token se activan los Top-8 expertos, de modo que los expertos de gales coactivan junto al nucleo congelado, preservando las capacidades originales sin riesgo declarado de olvido catastrofico. El modelo incorpora un encoder de vision ViT de 27 capas que habilita la entrada multimodal de imagenes (diagramas P&ID, esquemas electricos, pantallas HMI).

La model card indica que el nucleo base fue entrenado con tecnicas que incluyen RLHF o preferencias (no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento, por lo que estos datos no estan disponibles). La innovacion destacable es el diseno de "expertos congelados mas expertos nuevos": se anaden capacidades linguisticas sin reentrenar el nucleo, manteniendo los benchmarks del modelo base (media de 15 benchmarks del 70,26 %, GPQA Diamond 70,20 %, LiveCodeBench v6 39,43 %, BFCL V4 AST 83,67 %, PLC/CNC 96,67 %). Esta variante concreta es una cuantizacion AWQ W4A16 del modelo v3.2 en BF16, optimizada para vLLM.

## Capacidades

- Generacion de texto, razonamiento cientifico y matematico de nivel STEM (GPQA Diamond 70,20 %).
- Programacion de codigo competitivo y de sistemas (LiveCodeBench v6 39,43 %, subconjunto Easy 90,70 %).
- Programacion de automatizacion industrial: IEC 61131-3 (Structured Text), Beckhoff TwinCAT 3, Siemens SCL/S7-1500, G-code Fanuc/Sinumerik/Heidenhain (96,67 % en benchmark PLC/CNC declarado).
- Diagnostico de protocolos industriales y fieldbuses: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa-PLe), IEC 62061, IEC 61508 (SIL 1-3), STO, interlocks de parada de emergencia.
- Programacion en C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con motor agentico de AST (BFCL V4 AST 83,67 %), cadenas multi-paso.
- Vision multimodal: lectura de diagramas P&ID, esquemas de cableado, pantallas de error HMI y graficos de ingenieria mediante encoder ViT de 27 capas.
- Capacidades multilingues en ingles, gales y finlandes.
- Modelo declarado como "uncensored" y con multiples modos de operacion conmutables por peticion sin reinicio del servidor.

## Casos de uso

- Generacion y auditoria de codigo PLC: el modelo puede producir y revisar logica Structured Text para TwinCAT 3 o SCL de Siemens, incluyendo maquinas de estado deterministas con CASE y bloques de control de movimiento (MC_MoveAbsolute, MC_Power), aprovechando su especializacion en IEC 61131-3.
- Programacion CNC y post-procesadores: generacion de G-code multi-eje con compensacion de radio de herramienta (G41/G42), offsets de trabajo (G54-G59) y ciclos fijos (G71/G76/G81-G89), con verificacion de cargas de husillo y avance.
- Lectura de esquemas y diagramas de ingenieria: gracias al encoder ViT, puede interpretar diagramas P&ID, esquemas electricos y pantallas HMI para extraer informacion o diagnosticar fallos a partir de imagenes.
- Diagnostico de redes industriales y SCADA/MES: analisis de trazas de OPC UA, EtherCAT, PROFINET o Modbus y de telemetria de produccion para localizar causas raiz en entornos de planta.
- Agentes de automatizacion con tool calling: integracion en pipelines agenticos que encadenan llamadas a herramientas (consultas a bases de datos, APIs de mantenimiento) con el motor AST del modelo, adecuado por su bajo porcentaje de errores de sintaxis declarado.
- Desarrollo de software de sistemas y embebido: generacion de codigo en Rust, C++20 o C para RTOS con enfasis en concurrencia y seguridad de memoria, util en equipos de firmware industrial.
- Documentacion tecnica y traduccion en gales: redaccion de manuales y especificaciones tecnicas en gales, finlandes o ingles para cumplir requisitos regulatorios o de mercado local.
- Despliegue en una unica GPU de 24 GB: su cuantizacion W4A16 permite servir el modelo en estaciones de trabajo con una RTX 4090 o similar, lo que facilita prototipos y despliegues de borde en entornos industriales.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y corresponden al modelo base v3.1, que el autor declara preservado en el v3.2. No se aportan resultados especificos de la variante AWQ.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks especificos de esta cuantizacion AWQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,5 GiB en W4A16 (el repositorio ocupa 20,9 GB), lo que deja margen limitado para cache KV en una GPU de 24 GB.
- GPU recomendadas: una unica GPU de 24 GB (RTX 4090, L4, A10G) es suficiente para los pesos; para contextos largos o concurrencia alta se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o tarjetas con 24 GB o mas; en GPU de 16 GB se recomienda la variante GGUF APEX del autor.
- Opciones de despliegue: vLLM (objetivo principal, con soporte Marlin y compressed-tensors); tambien transformers; para GGUF existe la suite APEX-Trio con mmproj.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ | 35,9B totales / ~3B activos | no disponible | Coder industrial y de sistemas, multimodal, gales | Apache 2.0 | Hugging Face (esta variante) |
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2 (BF16) | 35,9B totales / ~3B activos | no disponible | Igual, sin cuantizar | Apache 2.0 | Hugging Face |
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4 | 35,9B totales / ~3B activos | no disponible | Igual, cuantizacion NVFP4 para Blackwell | Apache 2.0 | Hugging Face |
| Kataguru-Sceptic-35B-A3B-v3.1 (base) | 35,9B totales / ~3B activos | no disponible | Nucleo sin expertos de gales | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios tecnicos regulados (seguridad funcional, normativa industrial); requiere validacion humana.
- El modelo se declara "uncensored", lo que implica menor filtrado de contenido y mayor responsabilidad del desplegador.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con documentos largos.
- La cobertura linguistica se limita a ingles, gales y finlandes; el rendimiento en castellano no esta verificado.
- La cuantizacion AWQ puede degradar ligeramente la precision respecto al BF16, aunque no se aportan metricas de la perdida.
- Con aproximadamente 19,5 GiB de pesos en una GPU de 24 GB, el espacio para cache KV es reducido; contextos largos o alta concurrencia pueden requerir hardware mayor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base y de los datasets subyacentes antes de uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ
- Modelo base v3.1: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 v3.2: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
