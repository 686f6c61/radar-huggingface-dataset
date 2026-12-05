# kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Georgian-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y anade dos expertos nativos para el idioma georgiano (ქართული ენა) a los 254 expertos del nucleo congelado, alcanzando 256 expertos por capa en sus 40 capas. Su proposito es actuar como un coder industrial y de sistemas soberano en georgiano, finlandes e ingles, cubriendo automatizacion industrial (PLC/CNC), programacion de sistemas y razonamiento STEM.

El modelo combina generacion de texto, razonamiento, codigo, matematicas y vision en un unico artefacto, con un encoder visual ViT de 27 capas y un motor de agentes basado en tool calling con AST. La arquitectura declarada es `qwen3_5_moe`, con pesos en bfloat16 y un total de 35.951.822.704 parametros (aproximadamente 3B activos por token, segun la model card). El repositorio ocupa 71,9 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en la especializacion vertical: frente a fine-tunes genericos, preserva las capacidades del nucleo (razonamiento cientifico, coding competitivo, tool calling agentico) e incorpora competencias verificadas en IEC 61131-3, G-code CNC, protocolos industriales (OPC UA, EtherCAT, PROFINET) y estandares de seguridad funcional, todo ello con soporte nativo de georgiano y finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), 40 capas, 256 expertos por capa (254 nucleo congelado + 2 nativos georgianos) |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | ~3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (master), NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good + mmproj) |
| Idiomas soportados | Ingles (en), georgiano (ka), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y AWQ en repositorios derivados |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas y 256 expertos por capa. Los expertos `#0..#253` provienen del modelo base Kataguru-Sceptic-35B-A3B-v3.1 y permanecen congelados, mientras que los expertos `#254` y `#255` son nativos para georgiano. En cada paso de token se activan los 254 expertos del nucleo junto con los 2 expertos georgianos bajo un esquema Top-8, de modo que el modelo conserva las capacidades del nucleo al tiempo que incorpora el idioma nuevo. El modelo incluye un encoder visual ViT de 27 capas para entrada image-text-to-text y un motor de tool calling basado en AST.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se menciona que el modelo deriva del v3.1 y que este ultimo reporta un promedio de 70,26 % en 15 benchmarks, ademas de resultados especificos en GPQA Diamond, LiveCodeBench v6, BFCL V4 e industrial PLC/CNC. La innovacion destacable es la preservacion del "sistema operativo multi-modo" del modelo base (vision, agentes, STEM y coding industrial) dentro de un unico artefacto, con cambio de rol dinamico por peticion sin reinicio del servidor.

## Capacidades

- Generacion de texto y razonamiento cientifico (STEM), con soporte declarado de matematicas y reasoning.
- Programacion industrial: IEC 61131-3 (Structured Text), Beckhoff TwinCAT 3, Siemens TIA Portal (SCL/S7-1500), G-code CNC (Fanuc, Sinumerik 840D, Heidenhain).
- Programacion de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con cadenas AST multi-paso (BFCL V4 AST reportado en 83,67 %).
- Capacidades agenticas y multi-step reasoning.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria mediante encoder ViT de 27 capas.
- Capacidades multilingues en ingles, georgiano y finlandes.
- Protocolos industriales: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), STO, interlocks de parada de emergencia.
- Modo "uncensored" declarado en las etiquetas del modelo.

## Casos de uso

- Programacion de PLC en produccion: generacion y auditoria de bloques Structured Text para TwinCAT 3 o SCL de Siemens, incluyendo maquinas de estado deterministas y control de movimiento, aprovechando la especializacion verificada en IEC 61131-3.
- Post-procesado y verificacion de G-code CNC: generacion de trayectorias multi-eje con compensacion de radio de herramienta y ciclos fijos, y auditoria de colisiones y cargas de husillo en entornos Fanuc, Sinumerik o Heidenhain.
- Diagnostico de protocolos industriales: interpretacion de trazas OPC UA, Modbus, EtherCAT o PROFINET y propuesta de correcciones en configuraciones de fieldbus y SCADA/MES.
- Analisis de esquemas y pantallas: uso del encoder visual para leer diagramas P&ID, esquemas de cableado o pantallas de error HMI y traducirlos a acciones de diagnostico o codigo.
- Asistencia bilingue georgiano-finlandes-ingles: redaccion de documentacion tecnica, traduccion de manuales de automatizacion y atencion tecnica en georgiano para plantas industriales.
- Desarrollo de sistemas embebidos y backend: generacion de codigo Rust, C++20 o C para RTOS, con enfasis en concurrencia, seguridad de memoria y hardening de red.
- Agentes de automatizacion con tool calling: construccion de pipelines agenticos que encadenan llamadas a herramientas (lectura de sensores, consultas SQL, acciones sobre PLC) mediante cadenas AST.
- Cumplimiento de seguridad funcional: revision de logica de parada de emergencia y calculo de niveles PL/SIL conforme a ISO 13849-1 e IEC 62061.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo base v3.1, que el autor declara preservado en el v3.2.

| Benchmark | Resultado reportado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la informacion disponible resultados especificos del v3.2 en georgiano ni comparaciones directas con otros modelos.

## Requisitos de hardware

- Pesos BF16 completos: ~67,5 GB en disco; inferencia requiere aproximadamente 70-80 GB de VRAM o descarga a CPU.
- NVFP4 (Blackwell nativo): ~20,9 GiB, apto para una unica GPU de 24 GB.
- W4A16-AWQ (vLLM): ~19,5 GiB, apto para una unica GPU de 24 GB.
- GGUF APEX-Trio: variantes para GPU de 16 GB (con `mmproj` para vision).
- GPU recomendadas: H100 o A100 80 GB para BF16; RTX 4090/5090 (24 GB) para NVFP4 o AWQ; GPUs de 16 GB para GGUF.
- Cabe en GPU de consumo con cuantizacion (RTX 4090, RTX 5090, RTX 4080 para GGUF).
- Opciones de despliegue: transformers, vLLM (AWQ), llama.cpp/Ollama (GGUF), TensorRT-LLM (NVFP4 en Blackwell).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2 | ~35,95B totales / ~3B activos | no disponible | Apache 2.0 | MoE multimodal, coder industrial, georgiano/finlandes/ingles |
| Qwen3 MoE (familia) | ~30B totales / ~3B activos | no disponible | Apache 2.0 | MoE generalista multilingue |
| Mixtral 8x7B | ~46,7B totales / ~12,9B activos | 32k | Apache 2.0 | MoE generalista |
| DeepSeek-Coder-V2-Lite | ~15,7B totales / ~2,4B activos | 128k | DeepSeek License | MoE de codigo |

La comparativa es orientativa: no se dispone de resultados de benchmarks cruzados en la informacion proporcionada. El modelo se distingue por su especializacion industrial y su soporte nativo de georgiano, capacidades que no ofrecen las alternativas generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo se declara "uncensored", lo que puede aumentar la generacion de contenido no filtrado.
- Riesgo de alucinacion: no cuantificado; en dominios de seguridad funcional (PL/SIL) cualquier salida debe validarse por ingenieros certificados.
- Contexto: la longitud de contexto no se especifica, lo que dificulta planificar cargas con documentos largos.
- Cobertura idiomatica: solo se declaran ingles, georgiano y finlandes; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para seguridad funcional o maquinaria real.
- El modelo base v3.1 es la referencia de los benchmarks reportados; el rendimiento del v3.2 en georgiano no se ha verificado de forma independiente.
- Numero de descargas bajo (140) y ausencia de likes sugieren adopcion limitada y poca validacion externa.
- El repositorio es grande (71,9 GB) y el despliegue en BF16 exige hardware de gama alta.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2
- NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4
- W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ
- GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
