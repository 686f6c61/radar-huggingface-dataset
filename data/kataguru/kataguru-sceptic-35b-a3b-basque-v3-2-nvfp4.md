# kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4

## Resumen

Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4 es la variante cuantizada en NVFP4 del modelo insignia de Datasein Oy (Finlandia), un Mixture-of-Experts multimodal de aproximadamente 36 000 millones de parametros totales y 3 000 millones activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1. El modelo esta especializado en programacion industrial (PLC, CNC, G-code, IEC 61131-3) y en ingenieria de sistemas, con un enfasis explicito en el euskera como idioma soberano de trabajo, ademas de finlandes e ingles.

La innovacion arquitectonica declarada por el autor es la extension del MoE de 254 expertos congelados del modelo base con dos expertos nativos adicionales de euskera (expertos #254 y #255), alcanzando 256 expertos por capa en las 40 capas del transformer. En cada paso de decodificacion se activan los ocho expertos de mayor puntuacion (Top-8), de modo que los expertos congelados coactivan junto a los nuevos, preservando las capacidades originales (razonamiento, codigo, tool calling, vision) sin catastrofico olvido.

Esta version NVFP4 esta empaquetada con compressed-tensors para GPUs Blackwell y ocupa aproximadamente 20,7 GiB, lo que la hace ejecutable en una unica GPU de 24 GB. El modelo incorpora un encoder de vision ViT de 27 capas, soporte de tool calling con AST y modo de multiples roles (6-en-1) sin reinicio del servidor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, 256 expertos por capa, Top-8 |
| Parametros totales | 35 951 822 704 (aprox. 36B) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas, formato compressed-tensors); existen variantes BF16, W4A16-AWQ y GGUF del mismo modelo |
| Idiomas soportados | Ingles (en), euskera (eu), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal de 40 capas con 256 expertos por capa y enrutamiento Top-8. Los expertos #0 a #253 provienen congelados del modelo base Kataguru-Sceptic-35B-A3B-v3.1, mientras que los expertos #254 y #255 se anadieron y entrenaron especificamente para euskera, manteniendo intacto el nucleo original. Esta estrategia de expansion de expertos evita el olvido catastrofico y permite que el modelo conserve las capacidades del modelo base (razonamiento cientifico, codigo competitivo, tool calling agentico y PLC/CNC) mientras anade competencia nativa en euskera.

El pipeline incluye un encoder de vision ViT de 27 capas que permite entrada image-text-to-text (diagramas P&ID, esquemas electricos, pantallas HMI). El autor declara un sistema de multiples modos (6-en-1) que conmuta roles por peticion sin reiniciar el servidor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO para esta version.

## Capacidades

- Generacion de texto, razonamiento cientifico y matematicas de nivel STEM (se cita GPQA Diamond 70,20 %).
- Programacion industrial: IEC 61131-3, Beckhoff TwinCAT 3 Structured Text, Siemens SCL/S7-1500, bloques FB/FC, PID_Compact, diagnostico PROFINET.
- CNC y G-code: Fanuc, Siemens Sinumerik 840D, Heidenhain; compensacion de radio G41/G42, offsets G54-G59, ciclos G71/G76/G81-G89 y auditoria de trayectorias.
- Protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y diagnostico SCADA/MES.
- Seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), STO e interlocks de parada de emergencia.
- Programacion de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con AST (se cita BFCL V4 AST 83,67 %).
- Razonamiento agentico multi-paso y soporte para RAG.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficas de ingenieria.
- Capacidades multilingues en euskera, finlandes e ingles.
- Traduccion.
- Modo "uncensored" declarado por el autor.
- Multiples modos de operacion (6-en-1) conmutables por peticion.

## Casos de uso

- Generacion y auditoria de codigo PLC en euskera: el modelo puede redactar maquinas de estado deterministas en Structured Text para TwinCAT 3 y revisar logica existente, lo que resulta adecuado para plantas del Pais Vasco que operan con documentacion en euskera.
- Post-procesado y verificacion de G-code: dado un programa CNC de fresado o torneado multi-eje, el modelo audita compensaciones de radio, offsets y ciclos fijos para detectar colisiones o cargas de husillo fuera de rango.
- Diagnostico de redes industriales: interpretando capturas de OPC UA, EtherCAT o PROFINET, el modelo ayuda a localizar fallos de comunicacion en lineas de produccion.
- Ingenieria de seguridad funcional: revision de interlocks de parada de emergencia y calculo de niveles PLa-PLe o SIL frente a ISO 13849-1 e IEC 62061.
- Asistente de vision para mantenimiento: subir una foto de un esquema electrico o de una pantalla HMI con error y obtener una explicacion y pasos de resolucion, gracias al encoder ViT de 27 capas.
- Agente de tool calling para automatizacion: cadenas de llamadas a funciones en formato AST para orquestar consultas a bases de datos de produccion, APIs de SCADA o sistemas MES.
- Desarrollo de sistemas embebidos: generacion de codigo Rust o C para RTOS con enfasis en seguridad de memoria y concurrencia.
- Traduccion tecnica eu/fi/en: traduccion de documentacion de ingenieria entre euskera, finlandes e ingles preservando terminologia industrial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (heredados del modelo base v3.1, no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la informacion disponible resultados especificos de la variante NVFP4 frente a la BF16, ni comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GiB en NVFP4, lo que permite ejecucion en una unica GPU de 24 GB.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie RTX 50, B200) por el soporte nativo de NVFP4; tambien cabe en RTX 4090 (24 GB) si el runtime soporta el formato.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 5090); las variantes GGUF del mismo modelo permiten ejecucion en GPUs de 16 GB.
- Opciones de despliegue: transformers con compressed-tensors; el autor referencia endpoints compatibles; existen variantes AWQ para vLLM y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4 | 36B | 3B | no disponible | Apache 2.0 | MoE multimodal, especializado en PLC/CNC y euskera |
| Kataguru-Sceptic-35B-A3B-Basque-v3.2 (BF16) | 36B | 3B | no disponible | Apache 2.0 | Version maestra sin cuantizar (~67,5 GB) |
| Kataguru-Sceptic-35B-A3B-v3.1 (base) | 36B | 3B | no disponible | Apache 2.0 | Modelo base sin expertos de euskera |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes de tamano o tarea similares.

## Limitaciones y advertencias

- Los benchmarks citados proceden de la model card del autor y no han sido verificados de forma independiente.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de desplegar en produccion.
- El soporte de idiomas es limitado a euskera, finlandes e ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion NVFP4 puede introducir degradacion respecto a los pesos BF16, especialmente en tareas de razonamiento y codigo; el autor no publica comparativas de esta variante frente a la maestra.
- El caracter "uncensored" declarado implica menor filtrado de contenido, lo que exige controles adicionales en despliegues publicos.
- La especializacion industrial (PLC, CNC, seguridad funcional) no sustituye la validacion de un ingeniero certificado; cualquier codigo de seguridad debe auditarse.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una base cuyas condiciones de entrenamiento no se detallan completamente.
- El modelo es muy reciente (noviembre de 2026) y con pocas descargas (158), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos maestros BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del modelo: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
