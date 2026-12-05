# kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Turkish-v3.2 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Datasein Oy (Finlandia), con arquitectura derivada de la familia Qwen 3.5 MoE. Se trata de un ajuste fino sobre Kataguru-Sceptic-35B-A3B-v3.1 orientado a dos ejes: el dominio industrial (programación de PLC conforme a IEC 61131-3, generación y auditoría de G-code para CNC, protocolos de campo como OPC UA, EtherCAT o PROFINET) y el refuerzo del turco como idioma de trabajo, manteniendo inglés y finés. El modelo incorpora además un codificador visual ViT de 27 capas, lo que lo sitúa en la categoría image-text-to-text.

La arquitectura emplea 256 expertos por capa en 40 capas: 254 expertos congelados del núcleo Sceptic y 2 expertos nativos en turco añadidos en este ajuste. Con 35.951.822.704 parámetros totales y un régimen de 3B de parámetros activos por token (Top-8), el modelo busca ofrecer capacidad de razonamiento y código industrial con un coste de inferencia contenido. La licencia Apache 2.0 y la disponibilidad de cuantizaciones NVFP4, AWQ y GGUF facilitan su despliegue en hardware de gama alta de consumo.

El modelo resulta relevante para equipos que necesitan asistencia de código en entornos de automatización industrial y sistemas embebidos sin depender de servicios en la nube, y para proyectos que requieren un modelo multimodal con soporte de tool calling en un contexto europeo (finés, turco, inglés).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa, enrutamiento Top-8 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos maestros), NVFP4 (~20,9 GiB), W4A16-AWQ (~19,5 GiB), GGUF (APEX-Small, APEX-Medium, APEX-Good con mmproj) |
| Idiomas soportados | en, tr, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), además de NVFP4, AWQ y GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas y 256 expertos por capa. Los expertos #0 a #253 provienen del modelo base Kataguru-Sceptic-35B-A3B-v3.1 y permanecen congelados durante el ajuste, mientras que los expertos #254 y #255 son nativos en turco y se añaden en esta versión. El enrutamiento activa los 8 expertos principales por token, de modo que en cada paso coactivan expertos del núcleo y expertos turcos. Según la model card, este diseño preserva las capacidades del modelo base (razonamiento científico, código competitivo, tool calling e industrial) sin olvido catastrófico apreciable.

El modelo incorpora un codificador visual ViT de 27 capas que permite procesar diagramas P&ID, esquemas eléctricos, pantallas de error de HMI y gráficas de ingeniería. Dispone de un motor agéntico basado en AST para cadenas de tool calling. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El pipeline declarado es image-text-to-text y la librería transformers.

## Capacidades

- Generación de texto y razonamiento científico y técnico, con resultados declarados de 70,20 % en GPQA Diamond.
- Programación de PLC conforme a IEC 61131-3: Structured Text para Beckhoff TwinCAT 3 (máquinas de estado con CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, EtherCAT distributed clocks, diagnóstico ADS) y SCL/S7-1500 para Siemens TIA Portal (FB/FC, DB de instancia, PID_Compact, diagnóstico PROFINET IO).
- Generación y auditoría de G-code para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensación de radio de herramienta G41/G42, offsets G54–G59, ciclos fijos G71/G76/G81–G89, verificación de carga de husillo y avance, y auditoría de trayectorias sin colisión.
- Diagnóstico de protocolos industriales y SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y telemetría SQL Server/WCF.
- Conocimiento de normas de seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061 / IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO), enclavamientos de parada de emergencia de doble canal y watchdogs.
- Programación de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux, con énfasis en concurrencia y seguridad de memoria.
- Tool calling y function calling con motor AST; la model card declara 83,67 % en BFCL V4 AST y cero errores de sintaxis en las cadenas evaluadas.
- Capacidades agénticas multi-paso y soporte de RAG.
- Visión multimodal: lectura de diagramas P&ID, esquemas de cableado, pantallas HMI y gráficas de ingeniería.
- Multilingüe en inglés, turco y finés, con refuerzo específico del turco.
- Modo "uncensored" declarado por el autor y conmutación de roles multi-modo sin reinicio del servidor.

## Casos de uso

- Asistencia a ingenieros de automatización: generación y revisión de bloques Structured Text para TwinCAT 3 o SCL para S7-1500 a partir de una descripción funcional, con verificación de conformidad IEC 61131-3. El modelo es adecuado por su especialización declarada del 96,67 % en PLC/CNC.
- Auditoría de G-code en producción: revisión de programas de mecanizado multi-eje para detectar colisiones, offsets incorrectos o cargas de husillo fuera de rango antes de enviarlos a máquina, usando los ciclos y compensaciones que el modelo conoce.
- Diagnóstico de redes industriales: interpretación de trazas OPC UA, Modbus, EtherCAT o PROFINET y propuesta de acciones correctivas en lenguaje natural en turco, finés o inglés.
- Revisión de seguridad funcional: comprobación de que una arquitectura de parada de emergencia cumple ISO 13849-1 o IEC 62061, con identificación de categorías PL o SIL y puntos débiles en enclavamientos.
- Ingeniería de sistemas embebidos: generación de código Rust o C++20 para tareas de concurrencia y comunicación en RTOS, con soporte de tool calling para integrarse en pipelines de compilación y pruebas.
- Lectura de documentación técnica visual: carga de diagramas P&ID o esquemas eléctricos y extracción de una lista de señales, componentes o pasos de diagnóstico mediante el codificador ViT de 27 capas.
- Asistente de soporte técnico multilingüe: atención a operarios turcos o finlandeses con contexto técnico industrial, aprovechando el refuerzo nativo del turco y el finés.
- Agente RAG sobre manuales de fabricante: combinación de tool calling y recuperación documental para responder consultas sobre parametrización de variadores, módulos de E/S o protocolos de campo.

## Benchmarks y rendimiento

Datos declarados en la model card para el modelo base v3.1, que el autor indica como preservados en esta versión:

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados específicos de esta versión v3.2 (turca) en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- Pesos maestros BF16: ~67,5 GB en disco, requieren al menos 2 GPU de 48 GB (A100 80GB, H100) o una H200 para inferencia cómoda.
- NVFP4 (~20,9 GiB): diseñado para una única GPU de 24 GB con arquitectura Blackwell (RTX 50xx, B200).
- W4A16-AWQ (~19,5 GiB): apto para una GPU de 24 GB (RTX 4090, A10G, L4) mediante vLLM.
- GGUF APEX (Small, Medium, Good) con mmproj: pensado para GPU de 16 GB con llama.cpp u Ollama; las variantes más pequeñas pueden caber en GPU de consumo de 12–16 GB.
- Despliegue: transformers para BF16, vLLM para AWQ/NVFP4, llama.cpp u Ollama para GGUF; el pipeline image-text-to-text requiere soporte del codificador visual en el runtime elegido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Turkish-v3.2 | 35,95B | 3B | no disponible | Apache 2.0 | MoE 256 expertos, multimodal, foco industrial PLC/CNC y turco |
| Qwen3-30B-A3B | 30B aprox. | 3B aprox. | no disponible | Apache 2.0 | MoE de referencia de la familia base; sin especialización industrial declarada |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | MoE clásico, sin visión ni tool calling nativo |
| DeepSeek-Coder-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | MoE de código, sin foco en PLC/CNC ni multimodal |

La comparación se basa en categoría y tamaño; no se dispone de resultados de benchmarks cruzados en la información proporcionada para cuantificar diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el entrenamiento se centra en tres idiomas (en, tr, fi) y el rendimiento fuera de ellos no está evaluado.
- Riesgo de alucinación en código industrial: aunque el modelo declara un 96,67 % en PLC/CNC, cualquier bloque de seguridad funcional o G-code generado debe ser revisado por un ingeniero cualificado antes de su uso en máquina real.
- La etiqueta "uncensored" implica que el modelo puede generar contenido sin los filtros habituales; conviene aplicar moderación en producción.
- Longitud de contexto no disponible, lo que impide planificar cargas de documentación extensa sin pruebas previas.
- Los benchmarks citados corresponden al modelo base v3.1 y no a esta versión turca; no se han publicado métricas específicas de v3.2.
- El pipeline image-text-to-text requiere runtimes con soporte del codificador ViT; algunas herramientas (llama.cpp, vLLM) pueden necesitar versiones específicas o el mmproj correspondiente.
- El repositorio tiene pocas descargas (142) y ningún "like", lo que limita la validación independiente de las capacidades declaradas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Cuantización NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-NVFP4
- Cuantización W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-W4A16-AWQ
- Cuantizaciones GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Turkish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
