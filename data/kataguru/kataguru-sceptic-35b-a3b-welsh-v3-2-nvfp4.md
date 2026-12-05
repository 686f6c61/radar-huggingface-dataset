# kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4 es la variante cuantizada en NVFP4 de un modelo de lenguaje multimodal de tipo Mixture-of-Experts desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto principal. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y añade dos expertos nativos de galés (Cymraeg), manteniendo congelados los 254 expertos originales del núcleo. El resultado es un modelo que combina razonamiento científico, programación competitiva, tool calling agéntico y codificación industrial (PLC/CNC) con capacidad de operar en galés, finés e inglés.

La relevancia del modelo radica en dos factores. Por un lado, su enfoque vertical hacia la automatización industrial: cubre IEC 61131-3, TwinCAT 3, Siemens SCL, G-code para Fanuc/Sinumerik/Heidenhain, protocolos OPC UA, EtherCAT y PROFINET, y normativa de seguridad funcional ISO 13849-1 e IEC 62061. Por otro, su empaquetado NVFP4 (formato FP4 de NVIDIA para arquitectura Blackwell) que reduce el peso a unos 20,7 GiB, permitiendo su despliegue en una única GPU de 24 GB.

El modelo tiene 35.951.822.704 parámetros totales y 3B activos por token, con 40 capas MoE de 256 expertos cada una. La ventana de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tipo qwen3_5_moe, con encoder de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 nativo Blackwell); existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | en, cy (galés), fi (finés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas, cada una con 256 expertos: 254 expertos congelados heredados del modelo base Sceptic 35B-A3B v3.1 y 2 expertos nativos de galés (índices #254 y #255). En cada paso de token se activan los Top-8 expertos, de modo que los expertos galeses coactivan junto con los del núcleo congelado. Esta estrategia busca preservar las capacidades originales (razonamiento científico, código, tool calling, codificación industrial) sin olvido catastrófico, al tiempo que se añade competencia en galés.

El modelo incorpora un encoder de visión ViT de 27 capas para entrada image-text-to-text, lo que habilita la lectura de esquemas eléctricos, diagramas P&ID, pantallas HMI y gráficos de ingeniería. Dispone de un motor agéntico basado en AST de tool calling con etiquetas tool_call. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización NVFP4 se realiza con la librería compressed-tensors y está orientada a GPUs Blackwell.

## Capacidades

- Generación de texto, razonamiento científico y matemáticas (GPQA Diamond 70,20 % según el autor).
- Programación competitiva y de propósito general (LiveCodeBench v6 39,43 %, Easy 90,70 %).
- Codificación industrial: PLC en IEC 61131-3 (TwinCAT 3 Structured Text, Siemens SCL/S7-1500), G-code CNC multi-eje (Fanuc, Sinumerik 840D, Heidenhain), cinemática de coordenadas y post-procesadores.
- Diagnóstico de protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), STO, enclavamientos de parada de emergencia.
- Programación de sistemas y embebidos: C++20, Rust, C (RTOS), Python 3.12, C#/.NET, SQL, Bash/Linux.
- Tool calling y function calling con AST determinista (BFCL V4 AST 83,67 %, 0 errores de sintaxis según el autor).
- Razonamiento agéntico multi-paso y soporte de RAG.
- Capacidades multimodales de visión: lectura de esquemas eléctricos, P&ID, pantallas HMI y gráficos.
- Multilingüe en inglés, galés y finés, incluyendo traducción.
- Modo multiuso (6 en 1) con cambio de rol dinámico sin reinicio del servidor.
- Modelo marcado como "uncensored" por el autor.

## Casos de uso

- Programación de autómatas PLC en producción: generación y auditoría de bloques Structured Text para TwinCAT 3 y SCL para S7-1500, incluyendo máquinas de estado CASE, control de movimiento (MC_MoveAbsolute, MC_Power, MC_GearIn) y lazos PID.
- Generación y verificación de G-code CNC: creación de programas multi-eje con compensación de radio de herramienta (G41/G42), offsets de trabajo (G54–G59) y ciclos fijos, con auditoría de trayectorias libre de colisiones.
- Diagnóstico de redes industriales: interpretación de trazas OPC UA, EtherCAT o PROFINET y propuesta de resolución de fallos en telemetría de producción.
- Cumplimiento de seguridad funcional: revisión de lógica de enclavamientos, cálculo de categorías ISO 13849-1 y verificación de niveles SIL en código de seguridad.
- Asistencia a ingenieros galeses o fineses: atención técnica en su idioma nativo sobre automatización y software, gracias a los expertos nativos de galés y al soporte de finés.
- Lectura de documentación técnica visual: interpretación de esquemas eléctricos, diagramas P&ID y pantallas de error HMI mediante el encoder de visión para guiar la depuración.
- Agentes de soporte con tool calling: construcción de asistentes que encadenan llamadas a herramientas (consultas a bases de datos, APIs de SCADA) con salida AST estructurada.
- Desarrollo de software de sistemas embebidos: generación de código Rust, C++20 o C para RTOS con énfasis en concurrencia y seguridad de memoria.
- Traducción técnica inglés-galés-finés de documentación industrial y manuales de máquinas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la información disponible resultados comparativos con otros modelos ni desglose por benchmark más allá de los indicados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,7 GiB en NVFP4, lo que permite ejecución en una única GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50, B100/B200) por el soporte nativo de NVFP4; en GPUs sin soporte FP4 nativo el rendimiento puede degradarse.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (por ejemplo RTX 4090/5090) con la variante NVFP4; para GPUs sin soporte NVFP4 conviene usar las variantes W4A16-AWQ (~19,5 GiB) o GGUF (16 GB).
- Opciones de despliegue: transformers con compressed-tensors para NVFP4; vLLM para la variante W4A16-AWQ; llama.cpp/Ollama para los GGUF APEX con mmproj; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4 | 35,95B | 3B | no disponible | Apache 2.0 | Multimodal, vertical industrial, NVFP4 |
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2 (BF16) | 35,95B | 3B | no disponible | Apache 2.0 | Mismo modelo en precisión completa (~67,5 GB) |
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ | 35,95B | 3B | no disponible | Apache 2.0 | Cuantización AWQ (~19,5 GiB) |
| Kataguru-Sceptic-35B-A3B-v3.1 (base) | 35,95B | 3B | no disponible | Apache 2.0 | Sin expertos de galés |

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de terceros para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del autor y no han sido verificados de forma independiente.
- La longitud de contexto no está especificada, lo que dificulta planificar cargas con documentos largos.
- El soporte lingüístico se limita a inglés, galés y finés; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 puede introducir pérdida de precisión respecto a los pesos BF16, especialmente en tareas de razonamiento fino y generación de código.
- El modelo se etiqueta como "uncensored", lo que implica menor alineación de seguridad y mayor riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominios técnicos regulados (seguridad funcional, normativa industrial) donde las salidas deben validarse por ingenieros cualificados.
- El despliegue NVFP4 requiere hardware Blackwell; en otras GPUs es necesario recurrir a las variantes AWQ o GGUF.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datos de entrenamiento del modelo base antes de un uso comercial crítico.
- El modelo base tiene un volumen de descargas reducido (141 en el momento de la consulta) y sin likes, lo que limita la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
