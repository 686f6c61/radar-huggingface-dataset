# kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ es la versión cuantizada a INT4 (W4A16, AWQ) del modelo húngaro de la familia Kataguru Sceptic, desarrollada y publicada por Datasein Oy (Finlandia) bajo la dirección técnica de Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) construido sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1, al que se le añaden dos expertos nativos de húngaro (expertos #254 y #255) sobre los 254 expertos congelados del núcleo original, manteniendo la activación Top-8 en cada paso de token.

El modelo está orientado a un nicho muy específico: la programación industrial y el software de sistemas en húngaro, finés e inglés. Cubre autómatas programables (IEC 61131-3, TwinCAT 3, Siemens SCL), código G de control numérico, protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET), seguridad funcional (ISO 13849-1, IEC 62061) y programación de sistemas en C++20, Rust, C, Python y C#. Además incorpora un codificador de visión ViT de 27 capas para leer esquemáticos y diagramas P&ID.

La relevancia de esta variante concreta es práctica: la cuantización W4A16-AWQ reduce el peso a aproximadamente 19,5 GiB, lo que permite ejecutar un MoE de 35.951.822.704 parámetros totales en una única GPU de 24 GB, algo imposible con los pesos BF16 completos (~67,5 GB). Está pensada para despliegue en vLLM con kernels Marlin y formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, activacion Top-8 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (INT4 pesos, activaciones 16 bits), AWQ, kernels Marlin, compressed-tensors; tambien existe NVFP4 y GGUF en la suite |
| Idiomas soportados | en, hu, fi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, AWQ W4A16); repo de 47,1 GB |
| Encoder de vision | ViT de 27 capas (multimodal image-text-to-text) |
| Modelo base | kataguru/Kataguru-Sceptic-35B-A3B-v3.1 |
| Tamano cuantizado | ~19,5 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas con 256 expertos por capa y activación Top-8 por token. La innovación del modelo consiste en la estrategia "254 + 2": los 254 expertos del núcleo Sceptic (#0 a #253) permanecen congelados y conservan las capacidades originales de razonamiento científico, código competitivo y tool calling, mientras que se añaden dos expertos nativos de húngaro (#254 y #255) que co-activan en cada paso. Según la model card, esto preserva el 100 % de las capacidades del modelo base sin sacrificar el rendimiento en húngaro. El modelo incorpora además un encoder de visión de 27 capas para entrada image-text-to-text.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un "motor agéntico" basado en AST de tool calls y un sistema operativo multi-modo que permite alternar roles por petición sin reiniciar el servidor. La cuantización AWQ W4A16 se aplicó sobre el modelo v3.1 y está empaquetada con compressed-tensors para su uso en vLLM.

## Capacidades

- Generación de texto y razonamiento científico (GPQA Diamond reportado en 70,20 % en el modelo base).
- Programación industrial: IEC 61131-3, Structured Text para Beckhoff TwinCAT 3 (máquinas de estado, control de movimiento, EtherCAT, ADS) y Siemens TIA Portal SCL/S7-1500 (FB/FC, DB, PID_Compact, PROFINET).
- Código G de CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta, offsets de trabajo, ciclos fijos y auditoría de trayectorias.
- Protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, diagnóstico SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061 / IEC 61508 (SIL 1–3), STO e interlocks de parada de emergencia.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL, Bash/Linux.
- Tool calling y function calling con cadenas AST multi-paso (BFCL V4 AST reportado en 83,67 %).
- Capacidades agénticas, RAG y razonamiento multi-paso.
- Multimodal: lectura de diagramas P&ID, esquemáticos eléctricos, pantallas HMI y gráficos de ingeniería mediante el encoder ViT de 27 capas.
- Multilingüe en húngaro, finés e inglés.
- Modo multi-rol conmutables sin reinicio del servidor.

## Casos de uso

- Automatización industrial con PLC: generar y auditar bloques Structured Text para TwinCAT 3 o SCL de Siemens a partir de una descripción funcional, aprovechando el soporte nativo de IEC 61131-3 y los benchmarks reportados de PLC/CNC.
- Post-procesado de CNC: producir o revisar código G multi-eje para fresado y torneado, verificando compensaciones G41/G42, offsets G54–G59 y ciclos fijos antes de enviarlo a máquina.
- Diagnóstico de planta: interpretar capturas de pantalla HMI, esquemáticos eléctricos o diagramas P&ID mediante el encoder de visión y correlacionarlos con trazas de OPC UA o Modbus para localizar fallos.
- Asistente de ingeniería en húngaro: atender consultas técnicas multi-turno en magyar con un modelo que conserva el núcleo de razonamiento del base, útil para equipos de Europa Central que trabajan en su idioma nativo.
- Auditoría de seguridad funcional: revisar lógica de parada de emergencia, watchdogs e interlocks contra ISO 13849-1 e IEC 62061, generando informes de conformidad preliminares.
- Agente de tool calling en pipelines de ingeniería: encadenar llamadas a herramientas (consultas a bases de datos de producción, APIs de SCADA, repositorios de código) mediante el motor AST con cero errores de sintaxis reportados.
- Programación de sistemas embebidos: generar código Rust o C++20 para controladores RTOS con requisitos de concurrencia y seguridad de memoria.
- Traducción técnica entre finés, húngaro e inglés en documentación de automatización.

## Benchmarks y rendimiento

Resultados reportados en la model card (corresponden al modelo base v3.1 y al modelo húngaro v3.2; la cuantización W4A16 puede introducir degradación no cuantificada):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la información disponible resultados específicos de la variante AWQ W4A16 ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: ~19,5 GiB de pesos, por lo que encaja en una GPU única de 24 GB dejando margen para KV cache y overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB), L4 (24 GB), A10G (24 GB), A100 40/80 GB, H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas de 24 GB o superiores; las de 16 GB requerirían la variante GGUF APEX.
- Despliegue: vLLM con kernels Marlin y compressed-tensors (opción principal); también existen variantes NVFP4 para Blackwell y GGUF con mmproj para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un MoE con 3B activos por token, el coste por token es inferior al de un denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ | 35,95B totales / 3B activos | no disponible | Apache 2.0 | MoE industrial y sistemas, hu/fi/en, multimodal |
| Kataguru-Sceptic-35B-A3B-Hungarian-v3.2 (BF16) | 35,95B totales / 3B activos | no disponible | Apache 2.0 | Misma familia sin cuantizar, ~67,5 GB |
| Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4 | 35,95B totales / 3B activos | no disponible | Apache 2.0 | Misma familia, ~20,9 GiB, Blackwell |
| Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-GGUF | 35,95B totales / 3B activos | no disponible | Apache 2.0 | Misma familia, APEX-Small/Medium/Good, 16 GB |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La model card se autodescribe como "uncensored"; esto implica menor alineación de seguridad y mayor riesgo de generar contenido inapropiado o peligroso sin filtros.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en referencias normativas concretas (números de cláusula de ISO o IEC) que pueden citarse de forma incorrecta.
- Cobertura lingüística limitada a húngaro, finés e inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Los benchmarks reportados corresponden al modelo base; no hay medición publicada del impacto de la cuantización W4A16 en calidad.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta.
- Aunque la licencia es Apache 2.0, el uso en entornos de seguridad funcional real requiere validación humana e independiente; el modelo no sustituye la certificación de un ingeniero cualificado.
- El ecosistema es pequeño (173 descargas, 0 likes en el momento de la consulta) y la documentación está muy orientada al marketing; conviene validar las afirmaciones con pruebas propias.
- El pipeline image-text-to-text exige servir también el encoder de visión, lo que incrementa el consumo de VRAM respecto a un despliegue solo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 completos: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
