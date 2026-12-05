# kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) publicado por Datasein Oy (Finlandia), empresa fundada y dirigida por Jari Katajisto. Se trata de la cuantización AWQ W4A16 (INT4 con activaciones en 16 bits) del modelo Kataguru-Sceptic-35B-A3B-Turkish-v3.2, que a su vez se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1. El modelo está orientado a programación industrial (PLC/CNC), sistemas embebidos y automatización, con un enfoque especial en el idioma turco.

La arquitectura es un transformer MoE de 40 capas con 256 expertos por capa (254 expertos del núcleo congelado más 2 expertos nativos en turco), con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token. El modelo incorpora un codificador de visión ViT de 27 capas para entrada de imagen y texto, y soporta tool calling mediante AST. La cuantización W4A16-AWQ reduce el peso a aproximadamente 19,3 GiB, lo que permite su despliegue en una única GPU de 24 GB.

El modelo es relevante para desarrolladores que necesitan un asistente especializado en código de automatización industrial (IEC 61131-3, G-code, TwinCAT, Siemens SCL) y programación de sistemas (Rust, C++, Python) en turco, finlandés o inglés, con capacidades multimodales y de agentes, y con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, con codificador de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token (Top-8) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | W4A16-AWQ (INT4 pesos, INT16 activaciones), Marlin, compressed-tensors; también disponible NVFP4 y GGUF en otros repositorios |
| Idiomas soportados | Inglés (en), turco (tr), finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (AWQ W4A16); GGUF y NVFP4 en repositorios separados |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos por capa. La innovación principal es la arquitectura "254 + 2": los expertos #0 a #253 son el núcleo congelado heredado de Kataguru-Sceptic-35B-A3B-v3.1, mientras que los expertos #254 y #255 son expertos nativos en turco añadidos en la versión v3.2. En cada paso de token, los 254 expertos del núcleo se coactivan junto con los 2 expertos turcos en la selección Top-8. Esta configuración busca preservar las capacidades originales del modelo base (razonamiento científico, código competitivo, tool calling, PLC/CNC) mientras se añade competencia específica en turco.

El modelo base v3.1 del que deriva incluye un codificador de visión ViT de 27 capas para procesamiento de imágenes (diagramas P&ID, esquemas eléctricos, pantallas HMI) y un motor de agentes basado en AST para tool calling. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización W4A16-AWQ se aplica sobre los pesos BF16 del modelo v3.2 completo.

## Capacidades

- Generación de texto y razonamiento en inglés, turco y finlandés.
- Programación industrial: IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3 y Siemens TIA Portal SCL/S7-1500), con soporte de máquinas de estados, control de movimiento (MC_MoveAbsolute, MC_Power, MC_GearIn), PID y diagnósticos EtherCAT/PROFINET.
- G-code CNC: Fanuc, Siemens Sinumerik 840D y Heidenhain, incluyendo compensación de radio de herramienta (G41/G42), offsets de trabajo (G54–G59) y ciclos fijos (G71/G76/G81–G89).
- Protocolos industriales: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y diagnóstico SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO) e interlocks de parada de emergencia.
- Programación de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling mediante cadenas AST de múltiples pasos (etiquetas tool_call).
- Capacidades de agente multi-paso y RAG.
- Multimodal: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error HMI y gráficas de ingeniería mediante el codificador ViT.
- Modo "uncensored" declarado por el autor.
- Capacidades STEM, matemáticas y razonamiento científico.

## Casos de uso

- Generación de código PLC en producción: el modelo puede escribir y revisar bloques de Structured Text para TwinCAT 3 y SCL de Siemens, incluyendo máquinas de estados deterministas y lógica de control de movimiento, lo que lo hace adecuado para equipos de automatización que trabajan en turco.
- Auditoría de G-code CNC: permite revisar programas de mecanizado multi-eje, verificar compensaciones de herramienta y detectar colisiones en trayectorias antes de enviarlas a máquina.
- Diagnóstico de redes industriales: con soporte de OPC UA, Modbus, EtherCAT y PROFINET, puede analizar trazas y ayudar a resolver problemas de comunicación en planta.
- Asistente de seguridad funcional: ayuda a redactar y revisar lógica de parada de emergencia, STO e interlocks conforme a ISO 13849-1 e IEC 62061.
- Programación de sistemas embebidos: generación de código en Rust, C++20 y C para RTOS, con énfasis en concurrencia y seguridad de memoria.
- Análisis multimodal de documentación técnica: el codificador ViT permite interpretar diagramas P&ID, esquemas eléctricos y pantallas HMI para extraer información o generar documentación.
- Agentes de automatización con tool calling: integración en pipelines que requieren cadenas de llamadas a herramientas (AST) para consultar bases de datos, ejecutar comandos o recuperar documentación técnica (RAG).
- Traducción técnica entre turco, finlandés e inglés en contextos de ingeniería industrial.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo base v3.1/v3.2, no específicamente a esta cuantización AWQ:

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la información disponible resultados de benchmarks específicos para la versión cuantizada W4A16-AWQ.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,3 GiB para los pesos en W4A16-AWQ, más overhead de contexto y activaciones; cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB), L40S (48 GB).
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como RTX 4090 o RTX 3090.
- Opciones de despliegue: vLLM (soporte nativo AWQ/Marlin), transformers; para otras cuantizaciones existen GGUF (llama.cpp/Ollama) y NVFP4 en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ | 35,95B totales, ~3B activos | No disponible | Apache 2.0 | Especializado en PLC/CNC y turco, multimodal |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2 (BF16) | 35,95B totales, ~3B activos | No disponible | Apache 2.0 | Misma arquitectura, pesos completos (~67,5 GB) |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4 | 35,95B totales, ~3B activos | No disponible | Apache 2.0 | Cuantización NVFP4 (~20,9 GiB) para Blackwell |
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2-GGUF | 35,95B totales, ~3B activos | No disponible | Apache 2.0 | Variantes APEX para llama.cpp |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios técnicos especializados; se recomienda validación humana en código de seguridad funcional y PLC/CNC.
- La longitud de contexto no está especificada en la información disponible, lo que limita la planificación de despliegues con documentos largos.
- El modelo está optimizado para turco, finlandés e inglés; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor declara el modelo como "uncensored", lo que puede implicar menor filtrado de contenido; conviene evaluar su comportamiento antes de exponerlo a usuarios finales.
- La cuantización W4A16 puede degradar ligeramente la precisión respecto a los pesos BF16; no se han publicado métricas de esa degradación.
- La información sobre datos de entrenamiento, composición del dataset y técnicas de alineación no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 completos: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2
- Versión NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4
- Versión GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
