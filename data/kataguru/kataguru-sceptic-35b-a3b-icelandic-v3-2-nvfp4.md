# kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4 es una cuantización en formato NVFP4 (FP4 nativo para arquitecturas Blackwell) del modelo Kataguru-Sceptic-35B-A3B-Icelandic-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la dirección técnica de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) de 35.951.822.704 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1 y ampliado con dos expertos nativos de islandés. Su propósito es doble: por un lado, servir como coder industrial especializado en automatización (PLC, CNC, protocolos de campo) y, por otro, actuar como un modelo multimodal y agéntico de propósito general que conserva razonamiento STEM, visión y tool calling.

La relevancia de esta variante concreta reside en su empaquetado: gracias a la cuantización NVFP4 mediante compressed-tensors, el modelo completo ocupa aproximadamente 20,9 GiB, lo que permite ejecutarlo en una única GPU de 24 GB de memoria (por ejemplo, una RTX 4090 o una RTX 5090), algo impensable con los pesos BF16 maestros (~67,5 GB). Está pensado para arquitecturas NVIDIA Blackwell, que disponen de soporte hardware nativo para FP4.

El modelo declara soporte para inglés, islandés y finés, licencia Apache 2.0 y una arquitectura `qwen3_5_moe` con 40 capas MoE, 256 expertos por capa (254 congelados del núcleo Sceptic más 2 expertos islandeses) y activación Top-8 por token. Incluye además un codificador de visión ViT de 27 capas, lo que lo convierte en un modelo image-text-to-text con capacidades multimodales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe`, 40 capas, 256 expertos por capa, activación Top-8, más codificador de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B por token (modelo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) mediante compressed-tensors; existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | Inglés (en), islandés (is), finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización NVFP4) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 40 capas y 256 expertos por capa. De ellos, 254 son expertos congelados heredados del núcleo Kataguru-Sceptic-35B-A3B-v3.1 y los 2 restantes son expertos nativos de islandés añadidos en esta versión. En cada paso de token se activan los 8 expertos más relevantes (Top-8), de modo que los expertos islandeses coactivan junto con los del núcleo congelado, preservando las capacidades originales mientras se incorpora competencia lingüística en islandés. El modelo base v3.1 declara un rendimiento medio de 70,26 % en una batería de 15 benchmarks, lo que sugiere un entrenamiento orientado a razonamiento científico, código competitivo y tool calling.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un motor agéntico basado en AST para tool calling, un modo de visión multimodal y un "sistema operativo multi-modo" que permite cambiar de rol por petición sin reiniciar el servidor. La cuantización NVFP4 se aplica sobre los pesos del modelo v3.2 mediante compressed-tensors, orientada a GPUs Blackwell con soporte nativo de FP4.

## Capacidades

- Generación de texto y razonamiento científico y matemático de nivel graduado (STEM), con resultados declarados de 70,20 % en GPQA Diamond.
- Programación industrial: PLC en IEC 61131-3 (Beckhoff TwinCAT 3 Structured Text, Siemens TIA Portal SCL/S7-1500), con máquinas de estado deterministas, control de movimiento y diagnóstico de buses de campo.
- Programación CNC: G-code multi-eje para Fanuc, Siemens Sinumerik 840D y Heidenhain, con compensación de radio de herramienta, offsets de trabajo y ciclos fijos.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Protocolos industriales y diagnóstico SCADA/MES: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), Safe Torque Off, enclavamientos de parada de emergencia.
- Tool calling y function calling con cadenas de llamadas en formato AST (BFCL V4 AST: 83,67 %).
- Capacidades agénticas multi-paso y soporte para RAG.
- Visión multimodal: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error de HMI y gráficos de ingeniería mediante el codificador ViT de 27 capas.
- Multilingüe en inglés, islandés y finés, con especial énfasis en islandés para documentación técnica y código industrial.
- Traducción técnica.
- Modo multi-rol conmutables por petición sin reinicio del servidor.

## Casos de uso

- Generación y auditoría de código PLC en producción: el modelo puede escribir y revisar programas en Structured Text para TwinCAT 3 o SCL para S7-1500, incluyendo bloques de función, bloques de datos de instancia y control PID, lo que encaja en flujos de ingeniería de automatización donde se requiere coherencia con IEC 61131-3.
- Programación CNC y post-procesadores: generación de G-code multi-eje con compensación de radio y offsets de trabajo, y verificación de trayectorias sin colisión para máquinas Fanuc, Sinumerik o Heidenhain.
- Diagnóstico de buses de campo y SCADA: el modelo puede interpretar trazas de OPC UA, Modbus, EtherCAT o PROFINET y proponer hipótesis de fallo en sistemas de producción, apoyándose en su conocimiento de protocolos y de telemetría MES.
- Revisión de seguridad funcional: auditoría de enclavamientos y cálculos de nivel de prestaciones (PL) o SIL conforme a ISO 13849-1 e IEC 62061, útil en la validación de máquinas antes de su puesta en marcha.
- Asistente de ingeniería multimodal: a partir de una captura de pantalla de error de HMI o de un esquema eléctrico, el modelo puede describir el fallo, localizar el componente implicado y proponer pasos de resolución, gracias a su codificador de visión.
- Agente de soporte técnico multi-turno con tool calling: integrado en un pipeline agéntico, puede encadenar consultas a bases de datos de repuestos, manuales y sistemas de tickets mediante function calling, manteniendo contexto a lo largo de la conversación.
- Desarrollo de software de sistemas y embebido: generación de código en Rust o C++20 para controladores y utilidades de red, con énfasis en seguridad de memoria y concurrencia.
- Documentación técnica multilingüe: traducción y redacción de manuales de automatización en islandés y finés, un nicho con pocos modelos disponibles que cubran estos idiomas junto con dominio técnico.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo base v3.1 y a la versión v3.2, no a una evaluación independiente de esta cuantización NVFP4 concreta.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks (v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados específicos de la variante NVFP4 ni comparaciones directas con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,9 GiB en NVFP4, según la model card; el repositorio ocupa 48,0 GB, por lo que conviene disponer de margen adicional para caché y contexto.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo de FP4 (por ejemplo, RTX 5090, B200, RTX PRO Blackwell). El formato NVFP4 está optimizado para esta generación.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más con arquitectura Blackwell; en generaciones anteriores (Ada, Ampere) el soporte de FP4 no es nativo y el rendimiento puede degradarse o requerir conversión.
- Opciones de despliegue: transformers con compressed-tensors; la model card menciona compatibilidad con endpoints. Existen variantes alternativas del mismo modelo para otros stacks: W4A16-AWQ para vLLM y GGUF (con `mmproj`) para llama.cpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4 | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantización FP4 para Blackwell, multimodal, enfoque industrial |
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2 (BF16) | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Pesos maestros ~67,5 GB, requiere más VRAM |
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | ~19,5 GiB, compatible con vLLM en GPUs no Blackwell |
| Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-GGUF | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Variantes APEX para 16 GB de VRAM, con `mmproj` para visión |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados proceden del autor del modelo y no de una evaluación independiente; deben interpretarse con cautela.
- La cuantización NVFP4 introduce pérdida de precisión respecto a los pesos BF16; no se han publicado evaluaciones del impacto de esta cuantización en tareas concretas.
- El soporte de FP4 es específico de hardware Blackwell; en GPUs anteriores el modelo puede no funcionar o hacerlo con bajo rendimiento.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- El soporte lingüístico se limita a inglés, islandés y finés; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contextos de seguridad funcional y automatización industrial, donde las salidas deben ser revisadas por ingenieros cualificados.
- La model card incluye la etiqueta "uncensored", lo que puede implicar una menor alineación de seguridad; conviene evaluar el comportamiento antes de exponerlo a usuarios finales.
- Aunque la licencia es Apache 2.0, el uso en entornos de seguridad certificada (SIL/PL) requiere validación humana y no puede basarse únicamente en las salidas del modelo.
- El repositorio ocupa 48,0 GB, muy por encima del tamaño de los pesos cuantizados, lo que puede afectar a la descarga y al almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-NVFP4
- Pesos BF16 maestros: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Icelandic-v3.2-GGUF
- Modelo base v3.1: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
