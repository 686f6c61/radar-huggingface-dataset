# kataguru/Kataguru-Sceptic-35B-A3B-v3.1

## Resumen

Kataguru-Sceptic-35B-A3B-v3.1 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-35B-A3B, orientado a programación industrial, automatización de plantas (PLC, CNC, G-code), ingeniería de sistemas y razonamiento STEM de nivel doctoral. El modelo combina una arquitectura MoE con 35.693.705.072 parámetros totales y aproximadamente 3B parámetros activos por token, sobre una topología de 254 expertos enrutados por capa más 2 slots de experto reservados para especialización empresarial modular.

La propuesta diferencial del modelo es su especialización vertical en entornos industriales: cubre IEC 61131-3 (Structured Text de Beckhoff TwinCAT 3 y SCL de Siemens TIA Portal), cinemática multieje en G-code (Fanuc, Sinumerik 840D, Heidenhain), protocolos de campo (OPC UA, Modbus, EtherCAT, PROFINET) y seguridad funcional (ISO 13849-1 PLe, IEC 62061 SIL 3). Además incorpora un codificador visual ViT de 27 capas para leer esquemas eléctricos, diagramas P&ID y pantallas HMI, junto con soporte nativo de tool calling mediante AST determinista.

El modelo es relevante por su enfoque bilingüe inglés-finlandés, su ventana de contexto nativa de 262.144 tokens y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. La versión v3.1 se distribuye en pesos BF16 completos (67,0 GB, 13 shards safetensors) y existe una variante NVFP4 de 24,1 GB para despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal sobre transformer, con codificador visual ViT de 27 capas y cabeza MTP especulativa en la capa 40 |
| Parametros totales | 35.693.705.072 |
| Parametros activos | Aproximadamente 3B por token (254 expertos enrutados por capa + 2 slots reservados, top_k=8, 40 capas) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | BF16 (nativo, 67,0 GB); NVFP4 (24,1 GB, variante separada publicada) |
| Idiomas soportados | Ingles y finlandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, 1.805 tensores, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, una arquitectura MoE con 40 capas donde cada capa contiene 254 expertos enrutados más dos slots reservados (índices #254 y #255) pensados para especialización modular empresarial. El ajuste fino se realizó en dos ciclos de entrenamiento sobre subespacios ortonormales. El primer ciclo (Sykli 1, checkpoint 400) aplicó una proyección de subespacio ortonormal congelada y una protección ortogonal de cuatro niveles frente al modelo predecesor, sobre datos cognitivos, finlandeses, STEM de posgrado, medicina clínica y patentes EPO/PRH. El segundo ciclo (Sykli 2, checkpoint 500) empleó una estrategia de weakest-link OPLoRA con Cross-Mixture 64/36 y un mecanismo de poda basado en oráculo epistémico (descarte de muestras con NLL inferior a 0,35) sobre algoritmos competitivos verificados con PASSED_EXEC, ingeniería SWE multiturno, tool calling BFCL y automatización industrial PLC/CNC.

La fusión de pesos se realizó mediante un merger de precisión 3D en streaming que preserva BF16 en los 254 expertos enrutados por capa. El codificador visual (model.visual.*, 333 tensores) y la cabeza MTP especulativa (mtp.*, 779 tensores) no se modificaron respecto al modelo base. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición exacta del dataset, más allá de las categorías temáticas mencionadas.

## Capacidades

- Generación de texto y razonamiento de nivel doctoral en STEM (GPQA Diamond 70,20 %) y medicina clínica (MedQA 85,39 %).
- Programación industrial: IEC 61131-3 Structured Text para Beckhoff TwinCAT 3 y SCL/S7-1500 de Siemens TIA Portal, incluyendo máquinas de estado PackML, control de movimiento (MC_MoveAbsolute, NC 0x4225), lazos PID, relojes distribuidos EtherCAT (0x1005:01), ADS (0x745) y diagnóstico PROFINET.
- G-code CNC multieje para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta (G41/G42), velocidad de corte constante (G50/G96), ciclos (G71/G03), offsets de trabajo (G54–G59) y auditoría de colisiones.
- Protocolos industriales y seguridad funcional: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, ISO 13849-1 (PLe, sincronismo two-hand 500 ms y EDM), IEC 62061/IEC 61508 (SIL 3, STO).
- Programación de sistemas y algoritmos: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Linux/Bash, con LiveCodeBench v6 de 39,43 % Pass@1 (Easy 90,70 %).
- Tool calling determinista mediante AST nativo (BFCL V4 83,67 %, Non-Live AST 88,44 %, detección de irrelevancia 80,26 %).
- Capacidades multimodales de visión: lectura de esquemas eléctricos, diagramas P&ID y pantallas HMI mediante el codificador ViT de 27 capas.
- Soporte de agentes y razonamiento multietapa, con modo de razonamiento y etiquetas think.
- Capacidades bilingües nativas en inglés y finlandés, con inflexión finlandesa verificada por Kotus y prosa técnica de ingeniería.
- Modelo sin censura (uncensored) según los tags del autor.

## Casos de uso

- Generación y revisión de código PLC en producción: el modelo puede producir programas Structured Text para TwinCAT 3 o SCL para TIA Portal a partir de especificaciones funcionales, y auditar lógica existente de máquinas de estado PackML o lazos PID, gracias a su entrenamiento específico verificado en IEC 61131-3 (96,67 % en el benchmark del autor).
- Programación CNC y verificación de trayectorias: dado un plano o una descripción de mecanizado, genera G-code para Sinumerik 840D o Fanuc con compensación de herramienta y offsets, y audita colisiones y parámetros de avance/velocidad antes de enviar el programa a máquina.
- Lectura de documentación técnica industrial: con su codificador visual, interpreta esquemas eléctricos, diagramas P&ID y capturas de HMI para responder preguntas de mantenimiento o generar documentación de planta, aprovechando el contexto de 262.144 tokens para adjuntar varios planos en una misma sesión.
- Asistente de ingeniería de seguridad funcional: ayuda a redactar y revisar lógica de parada segura (STO), sincronismo two-hand y EDM conforme a ISO 13849-1 PLe e IEC 62061 SIL 3, señalando inconsistencias en la implementación.
- Agente de automatización de tareas de desarrollo: integrado en pipelines CI/CD mediante tool calling AST, puede invocar funciones, consultar repositorios y ejecutar pasos multietapa con alta precisión de detección de irrelevancia (80,26 %), lo que reduce llamadas espurias a herramientas.
- Atención técnica bilingüe inglés-finlandés: gestión de conversaciones multiturno con operarios o ingenieros finlandeses, con inflexión correcta y prosa técnica, adecuado para soporte de planta en Finlandia y países nórdicos.
- Razonamiento STEM y consultoría técnica: resolución de problemas de matemáticas, física e ingeniería de nivel posgrado (GPQA Diamond 70,20 %) para validación de cálculos de dimensionamiento, cinemática o electrónica.
- Sistemas embebidos y programación de bajo nivel: generación de código C para RTOS, Rust o C++20 en contextos industriales, con soporte de razonamiento multietapa para depuración de fallos en campo.

## Benchmarks y rendimiento

| Benchmark | v3.1 | v2.8.1 (predecesor) | Delta |
|---|---|---|---|
| Media 15 benchmarks | 70,26 % | 69,24 % | +1,02 pp |
| GPQA Diamond | 70,20 % | 57,58 % | +12,62 pp |
| LiveCodeBench v6 (Pass@1) | 39,43 % | 32,00 % | +7,43 pp |
| LiveCodeBench v6 (Easy) | 90,70 % | no disponible | no disponible |
| BFCL V4 Single-Turn AST | 83,67 % | 82,33 % | +1,34 pp |
| BFCL V4 Non-Live AST | 88,44 % | no disponible | no disponible |
| BFCL V4 Irrelevance Detection | 80,26 % | 46,87 % | +33,39 pp |
| MedQA | 85,39 % | 85,39 % | 0,00 pp |
| Industrial Automation (PLC/CNC) | 96,67 % | +3,22 pp | +3,22 pp |

Los datos proceden de la model card del autor. No se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 36 GB por GPU con tensor parallelism de 2 sobre GPUs de 48–80 GB (por ejemplo, 2x A100 80GB, 2x H100 80GB o 2x L40S 48GB).
- Variante NVFP4: 24,1 GB, desplegable en 2x RTX 5090 de 32 GB según el autor.
- GPUs de consumo: la versión BF16 no cabe en una sola GPU de consumo; la NVFP4 permite configuraciones de dos GPUs de gama alta. No se documentan opciones de cuantización GGUF en la información disponible.
- Opciones de despliegue: transformers (librería declarada), vLLM (tag explícito) y endpoints compatibles. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-v3.1 | 35,7B | ~3B | 262.144 | Apache 2.0 | Especializado en automatización industrial, multimodal, bilingüe en/fi |
| Qwen/Qwen3.5-35B-A3B (base) | 35,7B | ~3B | no disponible en la información | no disponible en la información | Modelo base sin especialización industrial |
| Kataguru-Sceptic-35B-A3B-v2.8.1-NVFP4 | 35,7B | ~3B | no disponible en la información | Apache 2.0 | Predecesor del mismo autor, cuantizado NVFP4, media 69,24 % |

No se dispone de datos de benchmarks de modelos de la competencia en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente en la información disponible; al ser un ajuste sobre Qwen3.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; en dominios de seguridad funcional (SIL 3, PLe) la validación humana es imprescindible antes de llevar código a producción.
- Cobertura lingüística limitada a inglés y finlandés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Los benchmarks publicados proceden del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El modelo se declara "uncensored", lo que puede implicar menor alineación de seguridad en respuestas sensibles y requiere filtros adicionales en producción.
- La versión BF16 exige hardware de gama alta (2 GPUs de 48–80 GB); el despliegue en una sola GPU de consumo solo es viable con la variante NVFP4.
- No se documenta soporte de GGUF ni de motores de inferencia ligeros, lo que limita opciones de despliegue en entornos con recursos restringidos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 y de los datos de patentes EPO/PRH utilizados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1-NVFP4
- Predecesor v2.8.1-NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v2.8.1-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Perfil del autor: https://huggingface.co/kataguru
