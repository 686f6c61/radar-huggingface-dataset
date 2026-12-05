# kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Latvian-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), bajo la dirección técnica de Jari Katajisto. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y añade dos expertos nativos de latvian sobre un núcleo congelado de 254 expertos, dando lugar a una arquitectura de 256 expertos por capa en 40 capas. El modelo está orientado a programación industrial (PLC, CNC, protocolos de campo) y a ingeniería de sistemas, con capacidad multimodal de visión.

El modelo resuelve el problema de la programación y auditoría de código industrial en latvian, fines y inglés, un nicho escasamente cubierto por los modelos generalistas. Su relevancia actual radica en la combinación de un núcleo de razonamiento científico y agentico consolidado (GPQA Diamond 70,20 %, BFCL V4 AST 83,67 %) con dos expertos específicos de latvian, manteniendo el resto de capacidades intactas sin necesidad de reiniciar servidores ni cambiar de modelo. La arquitectura es MoE con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token.

El modelo se distribuye en BF16 con safetensors (71,9 GB de repositorio) y cuenta con variantes cuantizadas oficiales (NVFP4, W4A16-AWQ y GGUF) para despliegue en GPUs de 24 GB o 16 GB. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 40 capas, 256 expertos por capa (254 congelados + 2 nativos de latvian), con encoder de visión ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token (Top-8) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (maestro), NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | Inglés (en), latvian (lv), finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), NVFP4, AWQ, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 40 capas y 256 expertos por capa. De ellos, 254 (expertos #0 a #253) permanecen congelados y provienen del modelo base Kataguru-Sceptic-35B-A3B-v3.1; los dos expertos restantes (#254 y #255) son nativos de latvian y se añaden en esta versión v3.2. En cada paso de token, el enrutador activa un Top-8 de expertos, de modo que los expertos congelados coactivan junto con los de latvian. El modelo incorpora además un encoder de visión ViT de 27 capas para entrada image-text-to-text.

El entrenamiento se apoya en el modelo base v3.1, que según la model card alcanza una media de 70,26 % en 15 benchmarks, GPQA Diamond 70,20 %, LiveCodeBench v6 39,43 % (Easy 90,70 %), BFCL V4 AST 83,67 % e Industrial PLC/CNC 96,67 %. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la preservación del núcleo completo (razonamiento, código, tool calling, visión) mientras se añaden dos expertos de idioma sin degradar las capacidades originales.

## Capacidades

- Generación de texto y razonamiento científico y matemático de nivel graduate STEM.
- Programación industrial: IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3 y Siemens SCL/S7-1500), G-code CNC (Fanuc, Siemens Sinumerik 840D, Heidenhain), cinemática de ejes y auditoría de trayectorias.
- Protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, diagnóstico SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa–PLe), IEC 62061 / IEC 61508 (SIL 1–SIL 3), Safe Torque Off (STO), enclavamientos de parada de emergencia.
- Programación de sistemas y embebidos: C++20, Rust, C (RTOS), Python 3.12, C#/.NET, SQL, Bash/Linux.
- Tool calling y function calling con cadenas AST de etiquetas tool_call y motor agentico multi-paso.
- Capacidades multimodales de visión: lectura de diagramas P&ID, esquemas eléctricos, pantallas de error HMI y gráficos de ingeniería mediante encoder ViT de 27 capas.
- Capacidades multilingües en inglés, latvian y finés.
- Modo multi-rol conmutables por petición sin reinicio de servidor.
- Etiquetas think para razonamiento explícito (según la model card).

## Casos de uso

- Programación de PLC en producción: el modelo genera y audita Structured Text para TwinCAT 3 y SCL para TIA Portal, incluyendo máquinas de estado deterministas y bloques de control PID, adecuado por su benchmark PLC/CNC del 96,67 %.
- Post-procesado y verificación de G-code: revisión de compensación de radio de herramienta (G41/G42), offsets de trabajo (G54–G59) y ciclos fijos para evitar colisiones en mecanizado multieje.
- Diagnóstico de redes industriales: interpretación de trazas OPC UA, EtherCAT y PROFINET para localizar fallos de comunicación en planta.
- Auditoría de seguridad funcional: revisión de enclavamientos de parada de emergencia y cálculos de nivel PL/SIL según ISO 13849-1 e IEC 61508.
- Asistencia técnica multilingüe en latvian: atención a operarios y técnicos en latvian, finés o inglés sobre documentación de automatización, aprovechando los dos expertos nativos de latvian.
- Análisis de esquemas y pantallas: lectura de diagramas P&ID y capturas de error HMI mediante el encoder de visión para generar instrucciones de resolución.
- Agentes de ingeniería con tool calling: cadenas multi-paso que consultan bases de datos de planta, ejecutan scripts de diagnóstico y devuelven informes estructurados.
- Desarrollo de sistemas embebidos: generación de código Rust y C++20 para controladores y firmware con requisitos de concurrencia y memoria segura.

## Benchmarks y rendimiento

Datos declarados en la model card para el modelo base v3.1, que el modelo v3.2 preserva según el autor:

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks específicos para la versión v3.2 en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 67,5 GB de pesos, más overhead de contexto y activaciones; requiere múltiples GPUs o una GPU de 80 GB.
- Variante NVFP4: aproximadamente 20,9 GiB, apta para una única GPU de 24 GB (arquitectura Blackwell).
- Variante W4A16-AWQ: aproximadamente 19,5 GiB, apta para una única GPU de 24 GB.
- Variante GGUF: APEX-Small, APEX-Medium y APEX-Good con mmproj, orientadas a GPUs de 16 GB.
- GPUs recomendadas: H100 o A100 80 GB para BF16; RTX 4090, RTX 5090 o GPUs de 24 GB para NVFP4/AWQ; GPUs de 16 GB para GGUF.
- Cabe en GPU de consumo con las variantes cuantizadas (24 GB o 16 GB).
- Opciones de despliegue: transformers, vLLM (W4A16-AWQ), llama.cpp/Ollama (GGUF), NVFP4 en Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Latvian-v3.2 | 35,95B totales, ~3B activos | No disponible | Apache 2.0 | MoE multimodal, foco industrial y latvian |
| Kataguru-Sceptic-35B-A3B-v3.1 | 35B totales, ~3B activos | No disponible | Apache 2.0 | Modelo base sin expertos de latvian |
| Alternativas generalistas MoE de ~30B | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un fine-tune sobre un núcleo congelado, hereda los sesgos del modelo base v3.1.
- Riesgo de alucinación: no cuantificado; en dominios de seguridad funcional (SIL/PL) cualquier salida debe validarse por ingeniería humana.
- Limitaciones de idioma: solo se declaran inglés, latvian y finés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto: no especificada, lo que dificulta planificar despliegues con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes del modelo base.
- Caveat de producción: los benchmarks declarados corresponden al modelo base v3.1 y no a la versión v3.2; conviene validar en el dominio propio antes de desplegar.
- El modelo se autodefine como "uncensored", lo que puede implicar menor filtrado de contenido sensible.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Latvian-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guía del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
