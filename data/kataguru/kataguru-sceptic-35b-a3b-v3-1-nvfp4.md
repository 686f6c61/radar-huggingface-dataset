# kataguru/Kataguru-Sceptic-35B-A3B-v3.1-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-v3.1-NVFP4 es un modelo multimodal de tipo Mixture-of-Experts desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-35B-A3B, orientado a programación industrial (PLC, CNC, G-code, IEC 61131-3), ingeniería de sistemas, razonamiento STEM y tool calling agéntico, con capacidades de visión para interpretar esquemas eléctricos, diagramas P&ID y pantallas HMI. El modelo se distribuye cuantizado en NVFP4 para GPUs NVIDIA Blackwell (sm_120), con un peso total de aproximadamente 24,1 GB en seis shards.

El modelo cuenta con 35.693.705.072 parámetros totales y unos 3B parámetros activos por token, con 254 expertos enrutados activos por capa y dos slots reservados (#254 y #255) para especialización modular empresarial. Mantiene la ventana de contexto nativa de 262.144 tokens del modelo base y conserva el codificador visual de 27 capas y la cabeza especulativa MTP de la capa 40. Su relevancia actual radica en la combinación poco habitual de razonamiento multimodal, codificación industrial verificable y despliegue eficiente en FP4 sobre hardware Blackwell.

La licencia es Apache 2.0 y el modelo está pensado para inglés y finés nativos, con soporte de etiquetas think para modo de razonamiento. Su enfoque declarado de "cero sicofancia" y disciplina epistémica lo posiciona para entornos de ingeniería donde la verificación y la detección de irrelevancia en tool calling son críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.5 MoE), 40 capas, top_k=8, 254 expertos enrutados + 2 slots reservados, ViT de 27 capas para visión |
| Parametros totales | 35.693.705.072 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (FP4 Blackwell, compressed-tensors), atención en BF16, FP8 KV cache soportada |
| Idiomas soportados | Inglés (en), finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 6 shards, ~24,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, una arquitectura MoE de 40 capas con 254 expertos enrutados y top_k=8, a la que se añaden dos slots de experto reservados (#254 y #255) para especialización modular. Conserva el codificador visual de 27 capas (333 tensores en `model.visual.*`) y la cabeza especulativa MTP de la capa 40 (779 tensores en `mtp.*`), lo que habilita decodificación especulativa. La cuantización NVFP4 usa BF16 para la atención y una escala global compartida (`weight_global_scale`) para `w13` (gate_proj + up_proj) en los 10.160 expertos enrutados, sin desajustes de escala declarados.

El ajuste v3.1 se realizó en dos ciclos de entrenamiento con subespacios ortonormales: el ciclo 1 (`qr_frozen_a` con protección de subespacio ortogonal de 4 niveles frente a v2.8.1) sobre datos cognitivos, finlandeses, STEM de posgrado, medicina clínica y patentes EPO/PRH; el ciclo 2 (`weakest_link_oplora` con Cross-Mixture 64/36 Pohjantähti Anchor Shield y poda de muestras con NLL < 0,35 mediante Live Checkpoint Epistemic Oracle) sobre algoritmos competitivos verificados con PASSED_EXEC, SWE multi-turno, tool calling BFCL e ingeniería PLC/CNC industrial. No se especifica el número exacto de tokens de entrenamiento ni si hubo RLHF/DPO explícito.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de razonamiento mediante etiquetas think.
- Programación industrial: IEC 61131-3 (Beckhoff TwinCAT 3 Structured Text, Siemens TIA Portal SCL/S7-1500), máquinas de estado PackML, control de movimiento (MC_MoveAbsolute, NC 0x4225), lazos PID, EtherCAT distributed clocks, ADS y diagnóstico PROFINET.
- CNC y cinemática multi-eje: G-code Fanuc, Siemens Sinumerik 840D y Heidenhain (G41/G42, G50/G96, G71/G03, G54–G59), verificación de avances y auditoría de colisiones.
- Protocolos industriales y seguridad funcional: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, ISO 13849-1 (PLe, sincronismo two-hand 500 ms, EDM) e IEC 62061/IEC 61508 (SIL 3/STO).
- Programación de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Linux/Bash.
- Tool calling y function calling nativo con AST determinista (etiquetas tool_call), orientado a agentes y razonamiento multi-paso.
- Visión multimodal: lectura de esquemas eléctricos, diagramas P&ID y pantallas HMI mediante ViT de 27 capas.
- Razonamiento STEM de nivel doctoral y medicina clínica.
- Capacidades multilingües nativas en inglés y finés, con inflexión finlandesa verificada por Kotus.
- Modo "uncensored" y disciplina epistémica declarada de cero sicofancia.

## Casos de uso

- Programación de PLC en producción: generación y revisión de código Structured Text para TwinCAT 3 y SCL para TIA Portal, incluyendo máquinas de estado PackML y lazos PID, aprovechando su benchmark PLC/CNC verificado del 96,67 %.
- Auditoría de G-code CNC: revisión de programas de mecanizado Fanuc/Sinumerik/Heidenhain para detectar colisiones, compensaciones de radio incorrectas o parámetros de avance inconsistentes antes de enviarlos a máquina.
- Asistencia en seguridad funcional: validación de lógica de parada segura (STO), sincronismos two-hand y circuitos EDM conforme a ISO 13849-1 PLe e IEC 62061 SIL 3.
- Integración de agentes de automatización: uso de tool calling AST determinista para orquestar consultas OPC UA, Modbus o PROFINET dentro de pipelines agénticos, con detección de irrelevancia del 80,26 % en BFCL V4.
- Interpretación de documentación técnica visual: lectura de esquemas eléctricos, P&ID y capturas HMI para responder preguntas de mantenimiento o generar documentación, gracias a su codificador visual de 27 capas.
- Ingeniería de software de sistemas: generación de código Rust, C++20 y C embebido con contexto de 262.144 tokens, adecuado para refactorizaciones sobre bases de código extensas.
- Soporte técnico bilingüe inglés-finés: atención a operadores finlandeses con prosa técnica nativa y contexto largo para manuales y procedimientos.
- Razonamiento STEM y médico asistido: apoyo en cálculo de ingeniería, análisis de patentes y consultas clínicas con las debidas salvaguardas.

## Benchmarks y rendimiento

| Benchmark | v3.1 | v2.8.1 | Delta |
|---|---|---|---|
| Media de 15 benchmarks | 70,26 % | 69,24 % | +1,02 pp |
| GPQA Diamond | 70,20 % | 57,58 % | +12,62 pp |
| LiveCodeBench v6 (Pass@1) | 39,43 % | 32,00 % | +7,43 pp |
| LiveCodeBench v6 (Easy) | 90,70 % | no disponible | no disponible |
| BFCL V4 Single-Turn AST | 83,67 % | 82,33 % | +1,34 pp |
| BFCL V4 Non-Live AST | 88,44 % | no disponible | no disponible |
| BFCL V4 Irrelevance | 80,26 % | 46,87 % | +33,39 pp |
| Industrial Automation (PLC/CNC) | 96,67 % | +3,22 pp vs v2.8.1 | no disponible |
| MedQA | 85,39 % | 85,39 % | 0 pp |

## Requisitos de hardware

- VRAM estimada: ~14,5 GB por GPU con TP=2 en 2x RTX 5090 32GB, contexto de 262.144 tokens y FP8 KV cache; el checkpoint completo ocupa ~24,1 GB.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5090, B200, GB200) por el soporte nativo NVFP4; no es compatible con arquitecturas anteriores sin conversión.
- Cabe en consumer GPU: sí, en 2x RTX 5090 32GB con tensor parallelism; en una sola RTX 5090 32GB probablemente requiere reducir contexto o KV cache.
- Opciones de despliegue: vLLM (soporte compressed-tensors NVFP4), transformers; llama.cpp/Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-v3.1-NVFP4 | 35,7B (3B activos) | 262.144 | Apache 2.0 | Especializado en PLC/CNC, multimodal, NVFP4 |
| Qwen/Qwen3.5-35B-A3B (base) | 35B (3B activos) | 262.144 | Apache 2.0 | Modelo base generalista, sin especialización industrial |
| Kataguru-Sceptic-35B-A3B-v2.8.1-NVFP4 | 35B (3B activos) | 262.144 | Apache 2.0 | Versión previa, media 69,24 % vs 70,26 % |

## Limitaciones y advertencias

- Idiomas limitados a inglés y finés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los LLM; en dominios de seguridad funcional (SIL 3, PLe) la salida debe validarse por ingenieros certificados antes de su uso.
- El modo "uncensored" puede producir contenido sin filtros; requiere moderación en despliegues de cara al público.
- Requiere hardware Blackwell sm_120 para NVFP4; no ejecutable directamente en GPUs Ampere o Ada sin reconversión de pesos.
- Los benchmarks son autoinformados por el autor; no se ha verificado de forma independiente.
- La especialización industrial puede degradar el rendimiento generalista frente al modelo base Qwen3.5 en tareas ajenas al dominio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5.
- El tamaño del repo (25,5 GB) y el contexto largo implican requisitos de memoria considerables en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-NVFP4
- Versión previa: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v2.8.1-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Perfil del autor: https://huggingface.co/kataguru
