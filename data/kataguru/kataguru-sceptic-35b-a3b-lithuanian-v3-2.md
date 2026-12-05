# kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un ajuste fino sobre Kataguru-Sceptic-35B-A3B-v3.1 orientado a dotar al modelo de capacidades nativas en lituano (Lietuvių kalba) sin sacrificar el núcleo original de razonamiento científico, codigo competitivo, tool calling y automatizacion industrial. La arquitectura conserva los 254 expertos congelados del modelo base y anade dos expertos especificos de lituano, alcanzando 256 expertos por capa en 40 capas.

El modelo esta especializado en codificacion industrial (PLC/CNC), sistemas empotrados y software de sistemas, con un enfasis declarado en IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3 y Siemens SCL/S7-1500), G-code CNC (Fanuc, Sinumerik 840D, Heidenhain), protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET, CANopen) y estandares de seguridad funcional (ISO 13849-1, IEC 62061, IEC 61508). Ademas incorpora un encoder de vision ViT de 27 capas que le permite procesar diagramas P&ID, esquemas electricos y pantallas HMI.

Con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, el modelo se publica en BF16 con pesos maestros de unos 67,5 GB, junto con variantes cuantizadas NVFP4, W4A16-AWQ y GGUF. La licencia es Apache 2.0 y los idiomas declarados son ingles, lituano y finlandes. Es relevante por su enfoque en automatizacion industrial multilingue y por mantener un unico modelo multimodal con capacidades de agente, vision y codigo sin necesidad de reiniciar servidores entre tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, Top-8 por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | Ingles (en), lituano (lt), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), NVFP4, AWQ, GGUF con mmproj |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas con 256 expertos por capa y enrutamiento Top-8 por token. La innovacion principal del ajuste v3.2 consiste en mantener congelados los 254 expertos originales del modelo base (identificados como #0..#253) y anadir dos expertos nativos de lituano (#254 y #255). Segun la model card, los 254 expertos congelados coactivan en cada paso de token junto a los dos nuevos, de modo que el modelo conserva las capacidades del nucleo original (razonamiento cientifico, codigo competitivo, tool calling y codigo industrial) mientras incorpora competencia nativa en lituano. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo integra un encoder de vision ViT de 27 capas que habilita el pipeline image-text-to-text, permitiendo leer diagramas P&ID, esquemas de cableado electrico, pantallas de error HMI y graficos de ingenieria. Tambien dispone de un motor de agente basado en AST de tool calling con etiquetas tool_call, descrito por el autor como capaz de ejecutar cadenas de herramientas multi-paso con cero errores de sintaxis. El modelo base declara un rendimiento medio de 70,26 % en un conjunto de 15 benchmarks, con 70,20 % en GPQA Diamond, 39,43 % en LiveCodeBench v6 y 83,67 % en BFCL V4 AST.

## Capacidades

- Generacion de texto y razonamiento cientifico y STEM, con soporte declarado de matematicas y razonamiento graduado.
- Codigo competitivo y de produccion en C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Codificacion industrial: IEC 61131-3 Structured Text (Beckhoff TwinCAT 3), Siemens SCL/S7-1500, G-code CNC multi-eje (Fanuc, Sinumerik 840D, Heidenhain) con compensacion de radio de herramienta, offsets de trabajo y ciclos fijos.
- Diagnostico de protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, ademas de telemetria SQL Server/WCF.
- Seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO), enclavamientos de paro de emergencia de doble canal y watchdogs.
- Tool calling y function calling con motor de agente AST multi-paso (etiquetas tool_call).
- Capacidades multimodales de vision: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria mediante encoder ViT de 27 capas.
- Capacidades multilingues nativas en lituano, finlandes e ingles, incluyendo traduccion.
- Modo multiuso (6-en-1) con cambio dinamico de rol por peticion sin reinicio del servidor.
- Soporte de RAG y flujos agenticos.
- Modelo declarado como "uncensored" por el autor.

## Casos de uso

- Generacion y auditoria de codigo PLC en lituano: el modelo puede escribir y revisar programas Structured Text para Beckhoff TwinCAT 3 y Siemens SCL directamente en lituano, lo que resulta adecuado para plantas industriales en Lituania que necesitan mantener documentacion y logica de control en su idioma nativo.
- Post-procesado y verificacion de G-code CNC: dado su soporte de Fanuc, Sinumerik 840D y Heidenhain, puede auditar trayectorias, verificar compensaciones G41/G42 y offsets G54-G59, y detectar colisiones o cargas de husillo fuera de rango antes de enviar el programa a maquina.
- Diagnostico de redes industriales y SCADA/MES: con conocimiento de OPC UA, Modbus, EtherCAT y PROFINET, puede ayudar a interpretar trazas, diagnosticar fallos de comunicacion y proponer correcciones en configuraciones de fieldbus.
- Lectura de esquemas y diagramas de ingenieria: gracias al encoder ViT de 27 capas, puede procesar diagramas P&ID, esquemas de cableado y pantallas de error HMI para extraer informacion estructurada o explicar fallos.
- Agente de soporte tecnico multi-paso: su motor de tool calling AST (BFCL V4 83,67 %) permite construir agentes que consulten bases de datos de planta, ejecuten consultas SQL y encadenen herramientas para resolver incidencias de produccion.
- Desarrollo de software de sistemas y embebido: puede generar codigo en Rust, C++20, C para RTOS y Python 3.12 con enfasis en concurrencia, seguridad de memoria y hardening de red, adecuado para equipos que desarrollan firmware industrial.
- Traduccion tecnica ingles-lituano-finlandes: util para documentacion de maquinaria, manuales de seguridad funcional y procedimientos de mantenimiento en entornos nordicos y balticos.
- Asistencia en cumplimiento de seguridad funcional: puede ayudar a redactar y revisar logica de enclavamientos de paro de emergencia, STO y watchdogs conforme a ISO 13849-1 e IEC 62061.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo base v3.1, que el autor declara preservado en un 100 % en el nucleo congelado. No se aportan resultados especificos del ajuste lituano v3.2 en los benchmarks citados.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks (modelo base) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks especificos del ajuste v3.2 en la informacion disponible.

## Requisitos de hardware

- Pesos maestros BF16: aproximadamente 67,5 GB, requieren al menos 80 GB de VRAM para inferencia comoda (A100 80GB, H100 80GB) o despliegue multi-GPU.
- NVFP4: aproximadamente 20,9 GiB, apto para una unica GPU de 24 GB (familia Blackwell).
- W4A16-AWQ: aproximadamente 19,5 GiB, apto para una unica GPU de 24 GB (por ejemplo RTX 4090, A10G, L4 con margen limitado).
- GGUF APEX-Trio (Small, Medium, Good) con mmproj: pensado para GPU de 16 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM (variante AWQ), llama.cpp/Ollama (GGUF) y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Al ser un MoE con aproximadamente 3B parametros activos, el coste de computo por token es inferior al de un modelo denso de 35B, aunque el requisito de memoria para cargar todos los expertos sigue siendo elevado en BF16.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. El modelo se posiciona en el nicho de MoE de aproximadamente 35B totales con unos 3B activos, multimodal y especializado en codigo industrial, un segmento con pocos competidores publicos comparables. Como referencia estructural, podria compararse con otros MoE de rango 30-40B totales con activacion baja y licencia permisiva, pero no se han aportado sus cifras en esta ficha.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2 | 35,95B | ~3B | no disponible | Apache 2.0 | Codigo industrial, vision, lituano/finlandes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks citados corresponden al modelo base v3.1; el autor afirma preservacion del nucleo, pero no se aportan mediciones independientes del ajuste v3.2.
- No se especifican la longitud de contexto, el volumen de datos de entrenamiento ni la composicion del dataset, lo que dificulta evaluar cobertura y sesgos.
- El soporte linguistico declarado se limita a ingles, lituano y finlandes; el rendimiento en castellano u otros idiomas no esta garantizado.
- El modelo se declara "uncensored", lo que implica que puede generar contenido sin los filtros habituales; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contextos de seguridad funcional y codigo industrial donde un error puede tener consecuencias fisicas.
- La generacion de codigo PLC/CNC y logica de seguridad debe validarse siempre por ingenieros cualificados; el modelo no sustituye la certificacion ni las pruebas en banco.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datos y del modelo base subyacente.
- El repositorio tiene un volumen de descargas bajo (139) y cero likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.
- El despliegue en BF16 exige hardware de gama alta; las variantes cuantizadas reducen precision y pueden afectar al rendimiento en tareas de codigo y vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Lithuanian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
