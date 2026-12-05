# kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4 es la variante cuantizada en NVFP4 del modelo Kataguru-Sceptic-35B-A3B-Hungarian-v3.2, desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1. Su proposito principal es actuar como programador industrial y de sistemas en hungaro, finlandes e ingles, con especial enfasis en automatizacion industrial (PLC, CNC, G-code) y programacion de sistemas.

El modelo emplea una arquitectura MoE de 256 expertos por capa distribuidas en 40 capas: 254 expertos congelados heredados del nucleo Sceptic y 2 expertos nativos para hungaro. Ademas incorpora un codificador de vision ViT de 27 capas, lo que le permite procesar diagramas P&ID, esquemas electricos y pantallas HMI. La cuantizacion NVFP4 (formato de coma flotante de 4 bits nativo de las GPU Blackwell) reduce el peso a aproximadamente 20,7 GiB, permitiendo su despliegue en una unica GPU de 24 GB.

La relevancia de esta ficha radica en que combina un modelo de codigo industrial altamente especializado con una cuantizacion de ultima generacion pensada para hardware Blackwell, manteniendo el pipeline multimodal image-text-to-text y capacidades agenticas de tool calling. La licencia Apache 2.0 facilita su adopcion comercial, aunque el ecosistema y la documentacion publica son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, qwen3_5_moe, con 40 capas y 256 expertos por capa (254 congelados + 2 nativos hungaros) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 nativo Blackwell, compressed-tensors); existen variantes BF16, W4A16-AWQ y GGUF APEX-Trio en el suite oficial |
| Idiomas soportados | Ingles (en), hungaro (hu), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4); variantes GGUF y AWQ disponibles por separado |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 256 expertos por capa en 40 capas. De ellos, 254 expertos (identificados como #0 a #253) permanecen congelados y provienen del nucleo Kataguru Sceptic v3.1, mientras que dos expertos adicionales (#254 y #255) se anaden como expertos nativos para hungaro. En cada paso de token se activan los Top-8 expertos, de modo que los expertos congelados del nucleo coactivan junto a los hungaros, preservando las capacidades originales de razonamiento cientifico, codigo competitivo y tool calling agentico. Los parametros activos por token se situan en torno a 3.000 millones.

El modelo base v3.1 reporta un promedio de 70,26 % en un conjunto de 15 benchmarks, con 70,20 % en GPQA Diamond, 39,43 % en LiveCodeBench v6 y 83,67 % en BFCL V4 AST. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona la incorporacion de un codificador de vision ViT de 27 capas para entrada multimodal y un motor agentico basado en AST de tool call. La cuantizacion NVFP4 se realiza mediante compressed-tensors y esta orientada a las GPU Blackwell.

## Capacidades

- Generacion de texto y razonamiento cientifico y STEM, con resultados reportados de 70,20 % en GPQA Diamond.
- Programacion industrial: IEC 61131-3, Structured Text para Beckhoff TwinCAT 3 y SCL/S7-1500 de Siemens TIA Portal, con un 96,67 % reportado en el benchmark PLC/CNC.
- Programacion CNC y G-code para Fanuc, Siemens Sinumerik 840D y Heidenhain, incluyendo compensacion de radio de herramienta y ciclos fijos.
- Programacion de sistemas en C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET y CANopen.
- Normativas de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 e IEC 61508 (SIL 1-SIL 3), STO e interlocks de parada de emergencia.
- Tool calling y function calling con cadenas AST multi-paso (83,67 % en BFCL V4 AST).
- Capacidades multimodales de vision: lectura de diagramas P&ID, esquemas electricos, pantallas de error HMI y graficos de ingenieria mediante el codificador ViT de 27 capas.
- Capacidades multilingues en hungaro, finlandes e ingles, con especializacion nativa en hungaro.
- Modo multi-rol conmutables por peticion sin reinicio del servidor.
- Capacidades de traduccion y RAG segun las etiquetas del modelo.

## Casos de uso

- Generacion y auditoria de codigo PLC en produccion: el modelo puede escribir y revisar logica Structured Text para Beckhoff TwinCAT 3 y bloques de funcion SCL para Siemens S7-1500, aprovechando su rendimiento reportado del 96,67 % en el benchmark PLC/CNC para integrarse en revisiones de codigo automatizadas.
- Post-procesado y validacion de G-code CNC: permite generar y verificar programas de mecanizado multieje para Fanuc, Sinumerik 840D y Heidenhain, comprobando compensaciones de radio, offsets de trabajo y ciclos fijos antes de enviarlos a maquina.
- Diagnostico de redes industriales y SCADA/MES: el modelo puede interpretar trazas y configuraciones de OPC UA, Modbus, EtherCAT o PROFINET para asistir en la resolucion de problemas de telemetria y comunicacion en planta.
- Asistencia en ingenieria de seguridad funcional: ayuda a redactar y revisar documentacion de conformidad con ISO 13849-1 e IEC 61508, incluyendo calculos de nivel PL y SIL y esquemas de parada de emergencia.
- Analisis multimodal de documentacion tecnica: gracias al codificador ViT de 27 capas, puede procesar imagenes de esquemas electricos, diagramas P&ID y pantallas HMI para extraer informacion o detectar inconsistencias.
- Agentes de automatizacion de soporte tecnico en hungaro: al disponer de expertos nativos hungaros y tool calling AST, puede gestionar conversaciones multi-turno y encadenar llamadas a herramientas en entornos de atencion al cliente industrial en hungaro o finlandes.
- Desarrollo de software de sistemas embebidos: genera y revisa codigo en Rust, C++20 y C para RTOS, con enfasis en concurrencia, seguridad de memoria y endurecimiento de kernel y red.
- Despliegue en estaciones de trabajo con GPU unica de 24 GB: la cuantizacion NVFP4 permite ejecutar el modelo en una sola GPU Blackwell de 24 GB, lo que facilita su uso en entornos de ingenieria locales sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base v3.1 y de la model card del autor; no se han publicado resultados especificos de esta variante cuantizada NVFP4.

| Benchmark | Resultado reportado |
|---|---|
| Media de 15 benchmarks (base v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se dispone de comparaciones directas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GiB en NVFP4, lo que permite su ejecucion en una unica GPU de 24 GB.
- GPU recomendadas: GPU Blackwell con soporte nativo de NVFP4 (por ejemplo, serie RTX 50 o datos center Blackwell). El formato NVFP4 no es compatible de forma nativa con generaciones anteriores sin conversion.
- Cabe en GPU de consumo: si, en GPU Blackwell de 24 GB. Para GPU sin soporte NVFP4, existen variantes alternativas del suite oficial (W4A16-AWQ de aproximadamente 19,5 GiB y GGUF APEX-Trio para 16 GB).
- Opciones de despliegue: transformers con compressed-tensors; vLLM para la variante W4A16-AWQ; llama.cpp u Ollama para la variante GGUF; TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con modelos de la misma categoria y tamano. La model card no incluye comparaciones con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de sesgo; se recomienda auditoria propia antes de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios tecnicos regulados como seguridad funcional; las salidas deben validarse por ingenieros cualificados.
- La longitud de contexto no esta especificada en la informacion disponible, lo que limita la planificacion de cargas con documentos largos.
- El soporte linguistico se limita a ingles, hungaro y finlandes; el rendimiento en castellano no esta documentado.
- La cuantizacion NVFP4 requiere hardware Blackwell; en GPU anteriores sera necesario usar otras variantes del suite o convertir los pesos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datos de entrenamiento del modelo base, no detalladas en la informacion proporcionada.
- El ecosistema del modelo es reducido (166 descargas, 0 likes en el momento de la consulta), con documentacion y validacion externa limitadas.
- El modelo se presenta como "uncensored"; esto puede implicar menor filtrado de contenido sensible y requiere politicas de uso responsables en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-NVFP4
- Pesos maestros BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-W4A16-AWQ
- Variante GGUF APEX-Trio: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Hungarian-v3.2-GGUF
- Modelo base v3.1: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Space de ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
