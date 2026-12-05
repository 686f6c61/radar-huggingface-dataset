# kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Welsh-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y anade dos expertos especificos para el idioma gales (Cymraeg) a una capa MoE de 254 expertos congelados, manteniendo intactas las capacidades del nucleo original. El resultado es un modelo de 35.951.822.704 parametros totales con aproximadamente 3.000 millones de parametros activos por token.

El modelo esta disenado para programacion industrial y de sistemas: PLC bajo IEC 61131-3 (Beckhoff TwinCAT 3 Structured Text, Siemens SCL/S7-1500), codigo G para CNC (Fanuc, Sinumerik 840D, Heidenhain), protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET, CANopen) y estandares de seguridad funcional (ISO 13849-1, IEC 62061, IEC 61508). Ademas incorpora un codificador de vision ViT de 27 capas para lectura de esquemas electricos, diagramas P&ID y pantallas HMI.

Es relevante por su enfoque "soberano" para el gales: anade capacidades nativas en un idioma de bajos recursos sin sacrificar el rendimiento del nucleo mediante el congelado de los 254 expertos originales. Se distribuye bajo licencia Apache 2.0 en formato BF16 safetensors, con variantes cuantizadas NVFP4, AWQ W4A16 y GGUF para despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, 256 expertos por capa (254 congelados + 2 galeses), Top-8 por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (maestro), NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | Ingles (en), gales (cy), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en la variante cuantizada |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 40 capas y 256 expertos por capa. La innovacion principal de la version v3.2 es la estrategia de expansion idiomatica: los expertos #0 a #253 del modelo base v3.1 permanecen congelados al 100%, mientras que se anaden dos nuevos expertos (#254 y #255) especificos para gales. En cada paso de token, los expertos del nucleo se coactivan junto con los nuevos expertos galeses bajo un enrutamiento Top-8, lo que segun el autor evita el olvido catastrofico y preserva las capacidades de razonamiento cientifico, codigo competitivo, tool calling agentico y programacion industrial del modelo original.

El modelo incorpora un codificador de vision ViT de 27 capas que permite el procesamiento de imagenes junto con texto (pipeline image-text-to-text). La model card menciona un "sistema operativo multi-modo 6-en-1" que permite cambiar de rol por peticion sin reiniciar el servidor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento cientifico de posgrado (STEM), con resultados reportados de 70,20% en GPQA Diamond.
- Codigo competitivo y de sistemas: C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Programacion industrial PLC bajo IEC 61131-3: Beckhoff TwinCAT 3 Structured Text (maquinas de estado CASE, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, relojes distribuidos EtherCAT, diagnostico ADS) y Siemens TIA Portal SCL/S7-1500 (FB/FC, DB de instancia, PID_Compact, diagnostico PROFINET).
- Generacion y auditoria de codigo G para CNC: Fanuc, Siemens Sinumerik 840D y Heidenhain, con compensacion de radio de herramienta (G41/G42), offsets de trabajo (G54-G59) y ciclos fijos (G71/G76/G81-G89).
- Diagnosticos de protocolos industriales y fieldbuses: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Seguridad funcional y normativa de maquinaria: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO), enclavamientos de parada de emergencia de doble canal.
- Tool calling y function calling con cadenas AST deterministas (BFCL V4 AST: 83,67%, 0 errores de sintaxis segun el autor).
- Razonamiento agentico multi-paso y soporte de RAG.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas de error HMI y graficos de ingenieria mediante codificador ViT de 27 capas.
- Traduccion y capacidades multilingues en ingles, gales y finlandes.
- Modo "uncensored" segun las etiquetas del autor.

## Casos de uso

- Programacion de automatas PLC en produccion: generar y revisar bloques Structured Text para TwinCAT 3 o SCL de Siemens, incluyendo maquinas de estado y lazos PID, aprovechando el 96,67% reportado en el benchmark PLC/CNC del autor.
- Auditoria de codigo G en mecanizado: revisar programas de fresado y torneado multieje para detectar colisiones, verificar compensaciones de herramienta y validar ciclos fijos antes de enviarlos a maquina.
- Puesta en marcha de fieldbuses: diagnosticar problemas de EtherCAT, PROFINET u OPC UA a partir de descripciones textuales o capturas de pantalla de herramientas de ingenieria, gracias al codificador de vision.
- Documentacion tecnica bilingue gales-ingles: redactar y traducir manuales de seguridad funcional, evaluaciones de riesgos y documentacion de conformidad ISO 13849-1 o IEC 62061 para el mercado de Gales.
- Agentes de ingenieria con tool calling: construir pipelines agenticos que consulten bases de datos de produccion, ejecuten validaciones sintacticas y encadenen llamadas a herramientas mediante AST determinista.
- Desarrollo de sistemas embebidos y software de sistemas: generar codigo Rust o C++20 con foco en concurrencia y seguridad de memoria para controladores industriales.
- Asistencia en revision de esquemas electricos: extraer informacion de diagramas P&ID e imagenes de cableado para generar listas de materiales o comprobaciones de interbloqueo.
- Soporte tecnico especializado en gales: atender consultas de automatizacion industrial en Cymraeg manteniendo el conocimiento tecnico del nucleo congelado.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26% |
| GPQA Diamond | 70,20% |
| LiveCodeBench v6 | 39,43% |
| LiveCodeBench v6 (Easy) | 90,70% |
| BFCL V4 AST | 83,67% |
| Industrial PLC/CNC | 96,67% |

No se han publicado resultados de benchmarks especificos para la variante galesa que permitan medir la degradacion o mejora respecto al modelo base en tareas no industriales.

## Requisitos de hardware

- Pesos maestros BF16: aproximadamente 67,5 GB en disco; requiere al menos 2 GPU de 48 GB o una GPU de 80 GB para inferencia comoda.
- NVFP4: aproximadamente 20,9 GiB, apto para una unica GPU de 24 GB con soporte Blackwell.
- AWQ W4A16: aproximadamente 19,5 GiB, apto para una unica GPU de 24 GB (RTX 4090, A10G, L4).
- GGUF APEX-Trio con mmproj: preparado para GPU de 16 GB mediante llama.cpp.
- GPU recomendadas: H100 o A100 80 GB para BF16; RTX 4090, RTX 5090 o L40S para cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (libreria nativa), vLLM (variante AWQ), llama.cpp y Ollama (variante GGUF), TensorRT-LLM para NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Welsh-v3.2 | 35,95B | ~3B | no disponible | Apache 2.0 | Enfoque industrial y gales, vision |
| Qwen3-30B-A3B | ~30B | ~3B | no disponible | Apache 2.0 | MoE generalista, sin especializacion industrial |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | MoE generalista, mas parametros activos |

La comparacion con alternativas del mismo tamano es limitada porque no se dispone de datos publicos de contexto ni de benchmarks cruzados en la informacion proporcionada. El modelo se distingue por su especializacion en automatizacion industrial y su soporte nativo de gales, aspectos no cubiertos por los modelos generalistas citados.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden unicamente de la model card del autor y no han sido verificados de forma independiente.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos largos.
- El soporte idiomatico se limita a ingles, gales y finlandes; el rendimiento en castellano no esta documentado.
- La estrategia de congelar 254 expertos y anadir 2 nuevos puede introducir desequilibrios de enrutamiento o degradacion en tareas no galesas que no se han cuantificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en codigo de seguridad funcional (SIL/PLe), donde cualquier salida debe validarse por ingenieros certificados.
- La etiqueta "uncensored" implica que el modelo puede generar contenido sin filtros; requiere moderacion en despliegues de cara al publico.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base v3.1 y de los datos de entrenamiento antes de uso comercial en entornos regulados.
- El modelo no sustituye la certificacion funcional: la generacion de codigo PLC para sistemas de seguridad debe pasar por verificacion humana y herramientas de analisis formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-NVFP4
- Variante AWQ W4A16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Welsh-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
