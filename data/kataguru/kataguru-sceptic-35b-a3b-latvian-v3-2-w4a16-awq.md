# kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ es una cuantización INT4 (W4A16, AWQ) del modelo Kataguru-Sceptic-35B-A3B-Latvian-v3.2, publicado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un Mixture-of-Experts multimodal (image-text-to-text) construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1, al que se le han añadido dos expertos nativos de letón sobre un núcleo congelado de 254 expertos. El resultado es un modelo especializado en programación industrial (PLC/CNC), sistemas embebidos y razonamiento STEM, con capacidad de operar en letón, finés e inglés.

La relevancia del modelo reside en su doble enfoque: por un lado, cubre nichos poco atendidos por los grandes laboratorios, como IEC 61131-3 (Structured Text para TwinCAT 3 y SCL de Siemens), G-code de mecanizado multieje, protocolos industriales (OPC UA, EtherCAT, PROFINET, Modbus) y estándares de seguridad funcional (ISO 13849-1, IEC 62061); por otro, conserva un codificador de visión ViT de 27 capas, un motor de tool calling con AST y capacidades de razonamiento científico y código competitivo. La cuantización AWQ en INT4 reduce el peso a unos 19,5 GiB, lo que permite desplegarlo en una única GPU de 24 GB.

La licencia Apache 2.0 facilita su uso comercial, aunque conviene contrastar las afirmaciones de rendimiento de la model card, ya que no se acompañan de artefactos de evaluación verificables en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, 256 expertos por capa (254 congelados + 2 nativos de letón), top-8 por token |
| Parametros totales | 35.951.822.704 (~35,95 B) |
| Parametros activos | ~3 B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ (INT4 pesos, activaciones FP16); también existen variantes BF16, NVFP4 y GGUF del modelo base |
| Idiomas soportados | en, lv (letón), fi (finés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con Marlin) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal con 40 capas y 256 expertos por capa. La innovación principal de la versión v3.2 es la estrategia "254 + 2": se congelan los 254 expertos del núcleo de Kataguru-Sceptic-35B-A3B-v3.1 y se añaden dos expertos específicos de letón (índices #254 y #255). En cada paso de token se activan los top-8 expertos, de modo que los expertos letones coactivan junto con los del núcleo congelado, preservando las capacidades originales de razonamiento, código y tool calling sin necesidad de reentrenar el núcleo. El modelo incorpora además un codificador de visión ViT de 27 capas para entrada image-text-to-text.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card describe el modelo como "uncensored" y menciona un motor de tool calling basado en AST con cero errores de sintaxis reportados, así como un "sistema operativo multi-modo" que permite cambiar de rol (coder industrial, sistemas, visión, agente) sin reiniciar el servidor. No se aportan detalles sobre la decodificación especulativa ni sobre mecanismos de atención lineal.

## Capacidades

- Generación de texto y razonamiento científico y matemático (STEM), con resultados declarados en GPQA Diamond.
- Programación industrial: IEC 61131-3 Structured Text para Beckhoff TwinCAT 3 (máquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnóstico ADS) y Siemens TIA Portal SCL/S7-1500 (FB/FC, DB de instancia, PID_Compact, diagnóstico PROFINET).
- G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta G41/G42, offsets G54–G59, ciclos fijos G71/G76/G81–G89 y auditoría de trayectorias sin colisión.
- Protocolos industriales y SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y diagnóstico de telemetría con SQL Server/WCF.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO), enclavamientos de paro de emergencia de doble canal y watchdogs.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con énfasis en concurrencia y seguridad de memoria.
- Tool calling y function calling con motor AST determinista, orientado a flujos agénticos multi-paso.
- Capacidades de agente y razonamiento multi-paso con cadenas de herramientas.
- Visión multimodal: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error HMI y gráficos de ingeniería mediante el codificador ViT de 27 capas.
- Multilingüe en inglés, letón y finés, incluyendo generación de código industrial directamente en letón.
- Modo "uncensored" declarado por el autor (sin filtros de contenido reportados).

## Casos de uso

- Automatización de programación PLC en TwinCAT 3: el modelo puede generar y auditar máquinas de estado Structured Text con lógica CASE, control de ejes y diagnóstico ADS, reduciendo el tiempo de desarrollo de celdas de fabricación.
- Migración y revisión de código SCL en TIA Portal: dado un bloque de función Siemens S7-1500, el modelo puede revisar el uso de DB de instancia, ajustar lazos PID_Compact y señalar problemas de diagnóstico PROFINET.
- Generación y validación de G-code multieje: para talleres con Fanuc o Sinumerik, el modelo puede producir programas con compensación G41/G42, offsets de trabajo y ciclos fijos, y auditar trayectorias en busca de colisiones o sobrecargas de husillo.
- Asistencia en seguridad funcional de máquinas: revisión de enclavamientos de paro de emergencia, cálculo de categorías PLa–PLe según ISO 13849-1 y verificación de niveles SIL, útil para ingenieros de cumplimiento normativo.
- Diagnóstico de redes industriales y SCADA: interpretación de trazas OPC UA, Modbus, EtherCAT o PROFINET y correlación con telemetría de producción en SQL Server para localizar fallos de comunicación en planta.
- Desarrollo de sistemas embebidos y software de tiempo real: generación de código C/Rust/C++20 para RTOS, con revisión de concurrencia y seguridad de memoria en pipelines de integración continua.
- Agente de ingeniería multi-paso: uso del tool calling AST para encadenar consultas a repositorios, hojas de cálculo de ingeniería y documentación técnica, con lectura de esquemas y diagramas P&ID como entrada visual.
- Traducción técnica letón-finés-inglés: localización de documentación de automatización y manuales de máquinas para el mercado báltico y nórdico, aprovechando los dos expertos nativos de letón.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no se han podido verificar de forma independiente en la información disponible.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks (modelo base v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST (tool calling) | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados desglosados por benchmark para esta cuantización AWQ concreta; los valores corresponden al modelo base v3.1 según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,5 GiB en W4A16 AWQ, lo que permite ejecución en una única GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), L4 (24 GB), A10G (24 GB), A100 (40/80 GB) y H100 para mayor throughput; la variante NVFP4 del mismo modelo está orientada a GPUs Blackwell.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y en GPUs de 24 GB o superiores con margen para el contexto y el codificador de visión.
- Opciones de despliegue: vLLM (soporte nativo de AWQ/Marlin y compressed-tensors), TGI y, mediante la variante GGUF del modelo base, llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles. Con ~3 B de parámetros activos por token, el coste de cómputo por token es bajo en relación con el tamaño total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ | 35,95 B totales / ~3 B activos (MoE) | no disponible | Apache 2.0 | Multimodal, especializado en PLC/CNC y letón |
| Qwen3-30B-A3B | ~30 B totales / ~3 B activos (MoE) | no disponible en esta ficha | Apache 2.0 | MoE generalista, sin especialización industrial declarada |
| Mixtral 8x7B | ~46,7 B totales / ~12,9 B activos (MoE) | 32k (según documentación pública) | Apache 2.0 | MoE generalista, sin visión ni tool calling AST |
| DeepSeek-Coder-V2-Lite | ~16 B totales / ~2,4 B activos (MoE) | 128k (según documentación pública) | Licencia propia de DeepSeek | Especializado en código, sin enfoque industrial PLC/CNC |

La comparación es orientativa: no se dispone de evaluaciones cruzadas en los mismos benchmarks entre estos modelos y el Kataguru en la información proporcionada. La ventaja diferencial del Kataguru es su especialización en automatización industrial y su cobertura del letón, frente a la mayor generalidad y comunidad de los modelos citados.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden únicamente de la model card del autor y no se han verificado de forma independiente; deben tratarse con cautela.
- No se detalla la composición del dataset de entrenamiento ni el proceso de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con documentos largos o conversaciones multi-turno extensas.
- La cobertura lingüística se limita a inglés, letón y finés; el rendimiento en castellano no está documentado.
- El modelo se declara "uncensored", lo que implica ausencia de filtros de contenido y traslada al desplegador la responsabilidad de moderación en producción.
- La especialización industrial no sustituye la validación por ingenieros certificados: el código PLC/CNC y los cálculos de seguridad funcional generados deben revisarse antes de su uso en entornos reales.
- La cuantización AWQ INT4 puede degradar ligeramente la precisión respecto a los pesos BF16, especialmente en tareas de razonamiento numérico y generación de código.
- Riesgo de alucinación en referencias normativas (números de norma, cláusulas) y en APIs de fabricantes; conviene verificar contra documentación oficial.
- Aunque la licencia es Apache 2.0, el uso comercial de las salidas generadas en contextos regulados (maquinaria, seguridad funcional) requiere cumplir la normativa aplicable al margen de la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ
- Modelo base (v3.1): https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16 v3.2: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4
- Variante GGUF APEX-Trio: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía de IA soberana: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
