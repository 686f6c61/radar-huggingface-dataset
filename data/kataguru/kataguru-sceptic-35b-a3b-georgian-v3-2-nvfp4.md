# kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4 es una cuantización en formato NVFP4 (FP4 nativo de Blackwell con escalado por bloques) del modelo Kataguru-Sceptic-35B-A3B-Georgian-v3.2, desarrollado por Datasein Oy (Finlandia) bajo la dirección técnica de Jari Katajisto. Se trata de un modelo de lenguaje multimodal de tipo Mixture-of-Experts construido sobre la arquitectura Qwen3.5-MoE, con 35.951.822.704 parámetros totales y aproximadamente 3B de parámetros activos por token, diseñado específicamente para programación industrial (PLC/CNC), ingeniería de sistemas y razonamiento STEM, con soporte nativo del georgiano (ქართული ენა), finés e inglés.

El modelo parte del checkpoint v3.1 y añade dos expertos nativos de georgiano (#254 y #255) a los 254 expertos congelados del núcleo original, manteniendo intactas las capacidades de razonamiento científico, código competitivo, tool calling agéntico y visión multimodal del modelo base. La variante NVFP4 reduce el peso del repositorio a 22,4 GB, lo que permite su despliegue en una única GPU de 24 GB con soporte nativo para hardware Blackwell, sin necesidad de recurrir a cuantizaciones AWQ o GGUF.

La relevancia de esta ficha radica en su nicho: no es un modelo generalista, sino una herramienta verticalizada para automatización industrial que combina generación de código IEC 61131-3, G-code CNC, diagnóstico de protocolos de campo (OPC UA, EtherCAT, PROFINET) y análisis de esquemas eléctricos mediante su codificador visual ViT de 27 capas. La licencia Apache 2.0 facilita su integración comercial en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.5-MoE), 40 capas, 256 expertos por capa |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 nativo Blackwell, compressed-tensors); existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | Inglés (en), georgiano (ka), finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas con 256 expertos por capa, de los cuales se activan los 8 mejores por token (Top-8). La innovación arquitectónica de la versión v3.2 consiste en preservar los 254 expertos originales del núcleo Sceptic completamente congelados y añadir dos expertos nativos de georgiano (#254 y #255) que coactivan en cada paso de token. De este modo, el modelo conserva el 100 % de las capacidades del modelo base (razonamiento científico, código, tool calling, visión) mientras incorpora competencia lingüística nativa en georgiano sin degradar el rendimiento original.

El modelo base v3.1 reporta un entrenamiento orientado a razonamiento STEM, código competitivo e industrial, y agentes con tool calling, aunque la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se especifica si hubo fases de RLHF o DPO. La variante NVFP4 es una cuantización post-entrenamiento realizada con compressed-tensors sobre los pesos BF16 del maestro (~67,5 GB), orientada a hardware Blackwell con FP4 nativo y escalado por bloques. El modelo incorpora un codificador visual ViT de 27 capas para entrada image-text-to-text.

## Capacidades

- Generación de código industrial IEC 61131-3: Structured Text para Beckhoff TwinCAT 3 (máquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnóstico ADS) y SCL para Siemens TIA Portal / S7-1500 (bloques FB/FC, DB de instancia, PID_Compact, diagnóstico PROFINET IO).
- Generación y auditoría de G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta G41/G42, offsets de trabajo G54–G59, ciclos fijos G71/G76/G81–G89, verificación de carga de husillo y avance, y auditoría de trayectorias sin colisión.
- Diagnóstico de protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, y telemetría SQL Server / WCF.
- Conocimiento de seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa–PLe), IEC 62061 / IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO), enclavamientos de parada de emergencia de doble canal y watchdogs.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con énfasis en concurrencia, seguridad de memoria y hardening de kernel y red.
- Tool calling y function calling con cadenas AST de etiquetas tool_call, orientado a agentes multi-paso (BFCL V4 AST reportado en 83,67 %).
- Capacidades multimodales de visión: lectura de diagramas P&ID, esquemas eléctricos de cableado, pantallas de error HMI y gráficos de ingeniería mediante el codificador ViT de 27 capas.
- Razonamiento STEM y matemáticas de nivel graduado (GPQA Diamond reportado en 70,20 %).
- Capacidades multilingües nativas en inglés, georgiano y finés, incluyendo traducción.
- Modo multi-rol conmutables por petición sin reinicio de servidor (6-en-1 según la model card).
- Modelo marcado como "uncensored" por el autor.

## Casos de uso

- Programación de autómatas PLC en producción: el modelo genera y revisa código Structured Text para TwinCAT 3 y SCL para TIA Portal, incluyendo máquinas de estado deterministas y bloques de control PID, lo que permite acelerar el desarrollo de lógica de control en líneas de fabricación y reducir errores de sintaxis en IEC 61131-3.
- Post-procesado y auditoría de G-code CNC: dado un programa de mecanizado para Sinumerik o Fanuc, el modelo verifica compensaciones de radio, offsets de trabajo y ciclos fijos, y detecta posibles colisiones o cargas de husillo fuera de rango antes de enviar el programa a máquina.
- Diagnóstico de redes industriales y SCADA: con acceso a trazas de OPC UA, Modbus TCP o PROFINET, el modelo interpreta errores de comunicación, propone ajustes de configuración y ayuda a depurar telemetría en sistemas MES/SCADA.
- Análisis de esquemas eléctricos y P&ID: gracias al codificador visual, el modelo puede leer diagramas de instrumentación, pantallas de error de HMI y esquemas de cableado para responder consultas de mantenimiento o generar documentación técnica asociada.
- Asistencia a ingenieros de seguridad funcional: el modelo razona sobre ISO 13849-1 e IEC 62061, propone arquitecturas de parada de emergencia de doble canal y verifica el cumplimiento de niveles PL/SIL en diseños de máquinas.
- Desarrollo de sistemas embebidos y software de sistemas: generación de código Rust, C++20 o C para RTOS con énfasis en seguridad de memoria y concurrencia, adecuado para firmware de controladores industriales y utilidades de red.
- Agentes de automatización de ingeniería: integrado en pipelines con tool calling, el modelo puede orquestar consultas a repositorios de código, bases de datos de planta o APIs de diagnóstico en flujos multi-paso.
- Traducción técnica inglés–georgiano–finés: útil para documentación de máquinas, manuales de operación y formación de personal técnico en Georgia y Finlandia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo base v3.1 / v3.2 (no específicamente a la cuantización NVFP4, que puede presentar degradación menor):

| Benchmark | Resultado reportado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST (tool calling) | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la información disponible resultados comparativos de la variante NVFP4 frente a BF16 ni frente a otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7–20,9 GiB en NVFP4, lo que permite ejecución en una única GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) para aprovechar el FP4 nativo; en GPUs Hopper o Ampere la cuantización NVFP4 no es nativa y requeriría conversión o uso de otra variante (W4A16-AWQ o GGUF).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y previsiblemente en RTX 5080 (16 GB) solo con la variante GGUF APEX-Small; la NVFP4 requiere 24 GB.
- Opciones de despliegue: transformers con compressed-tensors para NVFP4; vLLM con la variante W4A16-AWQ; llama.cpp/Ollama con la variante GGUF APEX-Trio (APEX-Small, APEX-Medium, APEX-Good más mmproj).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4 | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | NVFP4, 24 GB GPU | Especializado en PLC/CNC y georgiano |
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2 (BF16) | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | BF16, ~67,5 GB | Maestro sin cuantizar, misma funcionalidad |
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | AWQ, ~19,5 GB | Alternativa universal a NVFP4 para GPUs no Blackwell |
| Kataguru-Sceptic-35B-A3B-Georgian-v3.2-GGUF | 35,95B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, 16 GB GPU | Variante para llama.cpp/Ollama con mmproj |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores (por ejemplo, Qwen3.5-MoE original u otros modelos industriales) en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir degradación de precisión respecto al maestro BF16, especialmente en tareas de razonamiento matemático y generación de código; no se han publicado evaluaciones específicas de esta variante.
- El soporte de FP4 nativo está ligado a hardware Blackwell; en GPUs anteriores el rendimiento y la compatibilidad pueden verse comprometidos.
- Riesgo de alucinación inherente a los modelos de lenguaje, particularmente crítico en contextos de seguridad funcional (ISO 13849-1, IEC 62061) y en la generación de G-code o lógica PLC: cualquier salida debe ser revisada por un ingeniero cualificado antes de su uso en producción.
- Sesgos conocidos: no documentados en la información disponible; el modelo está marcado como "uncensored", lo que puede implicar una menor alineación en temas sensibles.
- Limitaciones de idioma: solo se declaran inglés, georgiano y finés; el rendimiento en castellano u otros idiomas no está verificado.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar su uso en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las obligaciones de atribución y las posibles restricciones derivadas de los datos de entrenamiento del modelo base, no detalladas en la model card.
- El modelo tiene un nicho muy específico (automatización industrial y georgiano); su rendimiento en tareas generalistas puede ser inferior al de modelos de propósito general del mismo tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Georgian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
