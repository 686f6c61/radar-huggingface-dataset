# kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4 es una cuantización NVFP4 (FP4 de 4 bits nativo de Blackwell, empaquetada con `compressed-tensors`) del modelo Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2, publicado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un modelo de lenguaje multimodal de tipo Mixture-of-Experts construido sobre la arquitectura `qwen3_5_moe`, con 35.951.822.704 parámetros totales y 3B parámetros activos por token, especializado en programación industrial (PLC/CNC), ingeniería de sistemas y razonamiento STEM, con capacidad nativa de visión (codificador ViT de 27 capas) y de llamada a herramientas.

El modelo parte del checkpoint base Kataguru-Sceptic-35B-A3B-v3.1 y añade dos expertos nativos de lituano (expertos #254 y #255) sobre 254 expertos congelados del núcleo original, dando un total de 256 expertos por capa en 40 capas. Su propuesta diferencial es cubrir un nicho poco atendido: generación, auditoría y depuración de código de automatización industrial (IEC 61131-3, TwinCAT 3, Siemens SCL, G-code de Fanuc/Sinumerik/Heidenhain) y de sistemas (Rust, C++20, C embebido, Python) directamente en lituano, finés o inglés, manteniendo a la vez el núcleo de razonamiento y agentes del modelo original.

La relevancia de esta variante concreta es de despliegue: al estar cuantizada en NVFP4, el repositorio ocupa 48 GB y el peso del modelo se reduce a aproximadamente 20,7 GiB, lo que permite ejecutarlo en una única GPU de 24 GB con soporte nativo de FP4 en hardware Blackwell. Es, por tanto, la vía práctica para llevar un MoE de 35B con visión y tool calling a estaciones de trabajo con una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen3_5_moe`), 40 capas, 256 expertos por capa, top-8 por token, con codificador de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, `compressed-tensors`); existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | en, lt, fi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado con `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas con 256 expertos por capa y enrutamiento top-8 por token, sobre una base de 254 expertos congelados heredados de Kataguru-Sceptic-35B-A3B-v3.1 más 2 expertos nativos de lituano añadidos en la versión v3.2. La model card indica que los 254 expertos del núcleo coactivan en cada paso de token junto con los 2 expertos lituanos, de modo que la especialización lingüística se suma a las capacidades originales en lugar de sustituirlas. Con 3B parámetros activos por token, el coste de inferencia se mantiene en el rango de un modelo denso de 3B pese a los 35,9B totales.

El modelo incorpora un codificador de visión ViT de 27 capas para entrada image-text-to-text (diagramas P&ID, esquemas eléctricos, pantallas HMI de error y gráficas de ingeniería) y un motor de agentes basado en AST de `<tool_call>` que, según el autor, produce cero errores de sintaxis en las cadenas de herramientas. La model card menciona un "sistema operativo multi-modo 6-en-1" que permite cambiar de rol por petición sin reiniciar el servidor. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Esta variante NVFP4 es una cuantización del checkpoint v3.2, no un reentrenamiento.

## Capacidades

- Programación de PLC conforme a IEC 61131-3: Beckhoff TwinCAT 3 en Structured Text (máquinas de estado con `CASE`, control de movimiento con `MC_MoveAbsolute`, `MC_Power`, `MC_GearIn`, relojes distribuidos EtherCAT, diagnóstico ADS) y Siemens TIA Portal SCL/S7-1500 (bloques FB/FC, DB de instancia, `PID_Compact`, diagnóstico PROFINET).
- G-code de CNC y post-procesadores: Fanuc, Siemens Sinumerik 840D y Heidenhain, con compensación de radio de herramienta `G41/G42`, offsets `G54–G59`, ciclos fijos `G71/G76/G81–G89`, verificación de carga de husillo y avance, y auditoría de trayectorias sin colisión.
- Protocolos industriales y diagnóstico SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y telemetría de producción sobre SQL Server/WCF.
- Seguridad funcional y normativa de máquinas: ISO 13849-1 (PLa–PLe), IEC 62061/IEC 61508 (SIL 1–SIL 3), Safe Torque Off, enclavamientos de parada de emergencia de dos canales y watchdogs.
- Ingeniería de software de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con concurrencia, endurecimiento de red y arquitectura de memoria segura.
- Tool calling y function calling con motor de agentes multi-paso basado en AST (`<tool_call>`), con razonamiento multi-paso.
- Visión multimodal: lectura de diagramas P&ID, esquemas de cableado, pantallas de error HMI y gráficas de ingeniería.
- Razonamiento STEM y matemáticas, con modo de razonamiento (etiquetas think) según la model card.
- Capacidades multilingües en inglés, lituano y finés, incluyendo traducción.
- Modo "uncensored" según los tags del autor.

## Casos de uso

- Generación y revisión de código PLC en producción: el modelo escribe y audita bloques Structured Text para TwinCAT 3 y SCL para S7-1500, incluyendo máquinas de estado y lazos PID, lo que permite integrarlo en el flujo de revisión de un equipo de automatización antes de compilar en TIA Portal.
- Post-procesado y validación de G-code: dado un programa de mecanizado de Fanuc o Sinumerik, el modelo puede comprobar compensaciones de radio, offsets de trabajo y ciclos fijos, y detectar trayectorias con riesgo de colisión antes de enviarlas a máquina.
- Asistencia técnica en lituano y finés para plantas industriales: operadores y técnicos de estos países pueden consultar diagnósticos de OPC UA, PROFINET o EtherCAT en su idioma nativo, aprovechando los dos expertos lituanos y el soporte de finés.
- Lectura de documentación técnica visual: con su codificador ViT de 27 capas, el modelo puede interpretar diagramas P&ID, esquemas eléctricos y capturas de pantalla de errores HMI para explicar la causa de una parada y proponer pasos de resolución.
- Agentes de ingeniería con tool calling: el motor de `<tool_call>` basado en AST permite encadenar consultas a bases de datos de planta, APIs de SCADA o repositorios de código dentro de un agente multi-paso, con la ventaja de que el autor reporta cero errores de sintaxis en las llamadas.
- Auditoría de seguridad funcional: el modelo conoce ISO 13849-1 e IEC 62061 y puede revisar enclavamientos de parada de emergencia y watchdogs, generando listas de comprobación para la validación de una máquina.
- Desarrollo de software de sistemas embebidos: generación de código Rust, C++20 o C para RTOS con foco en concurrencia y seguridad de memoria, adecuado para equipos que desarrollan firmware industrial.
- Despliegue en estación de trabajo con una sola GPU: al ocupar unos 20,7 GiB en NVFP4, cabe en una GPU de 24 GB, lo que permite tener el asistente en local en una oficina técnica sin depender de la nube, algo relevante para entornos con datos de planta sensibles.

## Benchmarks y rendimiento

Los datos que aparecen en la model card corresponden al modelo base Kataguru-Sceptic-35B-A3B v3.1 y a la versión v3.2, no a esta cuantización NVFP4 en concreto. Se reproducen tal cual, sin verificación independiente.

| Benchmark | Resultado reportado |
|---|---|
| Media de 15 benchmarks (base v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la información disponible resultados de benchmarks específicos para la variante NVFP4, ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,7 GiB de pesos en NVFP4, según la model card; el repositorio completo ocupa 48 GB.
- GPU recomendadas: GPUs Blackwell con soporte nativo de FP4 (serie RTX 50, B200, GB200) para aprovechar la cuantización; en GPUs sin soporte FP4 el rendimiento será inferior o requerirá descompresión.
- Cabe en GPU de consumo: sí, en una única GPU de 24 GB (por ejemplo RTX 5090 o RTX 4090 con las limitaciones de soporte FP4 de Ada), según declara el autor.
- Opciones de despliegue: `transformers` (librería declarada), `compressed-tensors`; el autor publica además variantes W4A16-AWQ para vLLM y GGUF con `mmproj` para llama.cpp/Ollama, que son las vías recomendadas si no se dispone de hardware Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4 | 35,9B | 3B | no disponible | Apache 2.0 | Cuantización NVFP4, visión, tool calling, foco industrial y lituano |
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2 (BF16) | 35,9B | 3B | no disponible | Apache 2.0 | Maestro sin cuantizar, ~67,5 GB, requiere más VRAM |
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ | 35,9B | 3B | no disponible | Apache 2.0 | Cuantización AWQ, ~19,5 GiB, compatible con vLLM |
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-GGUF | 35,9B | 3B | no disponible | Apache 2.0 | Variantes APEX Small/Medium/Good con `mmproj`, apto para 16 GB |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores de la misma categoría (MoE de ~35B con visión y tool calling). Los tres modelos comparados son variantes de cuantización del mismo checkpoint, no alternativas independientes.

## Limitaciones y advertencias

- La model card está redactada con un tono marcadamente promocional y presenta cifras de benchmarks sin enlaces a evaluaciones independientes; conviene tratarlas con cautela hasta verificación externa.
- No se detallan la composición del dataset de entrenamiento ni el proceso de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- El soporte lingüístico se limita a inglés, lituano y finés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar casos de uso con documentos largos.
- La cuantización NVFP4 puede degradar la precisión frente al maestro BF16, especialmente en tareas de razonamiento fino y generación de código; el autor no publica una comparación de precisión entre variantes.
- El rendimiento óptimo requiere hardware Blackwell con soporte FP4; en GPUs anteriores el beneficio de la cuantización puede no materializarse.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye "tal cual" y el autor no ofrece garantías; para código de seguridad funcional (SIL/PLe) cualquier salida debe ser revisada por un ingeniero certificado.
- El modo "uncensored" implica que el modelo puede generar contenido sin los filtros habituales; en entornos corporativos conviene añadir capas de moderación propias.
- El modelo tiene 159 descargas y 0 likes en el momento de la ficha, con una adopción muy limitada y poca comunidad para resolver incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16 v3.2: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
