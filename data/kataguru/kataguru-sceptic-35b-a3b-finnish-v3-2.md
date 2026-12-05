# kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Finnish-v3.2 es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se construye sobre el modelo base Kataguru-Sceptic-35B-A3B-v3.1 y anade dos expertos nativos de finlandes a los 254 expertos congelados del nucleo original, alcanzando 256 expertos por capa en 40 capas. El objetivo declarado es ofrecer un modelo "soberano" para finlandes orientado a automatizacion industrial y programacion de sistemas.

El modelo se presenta como un coder industrial de proposito general: cubre PLC (IEC 61131-3, TwinCAT 3, Siemens SCL), CNC (G-code Fanuc, Sinumerik, Heidenhain), protocolos industriales (OPC UA, Modbus, EtherCAT, PROFINET), seguridad funcional (ISO 13849-1, IEC 62061) y programacion de sistemas (Rust, C++20, C, Python, C#). Ademas incorpora vision multimodal mediante un codificador ViT de 27 capas y un motor de tool calling basado en AST.

Con 35.951.822.704 parametros totales y 3B activos por token, el modelo se distribuye en BF16 (unos 67,5 GB) con licencia Apache 2.0. Su relevancia actual radica en la combinacion poco habitual de capacidades industriales especializadas, multimodalidad y agenticidad en un unico checkpoint con pesos abiertos, aunque su adopcion es todavia muy limitada (195 descargas, 0 likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, 256 expertos por capa |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (Top-8 por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good) |
| Idiomas soportados | Ingles (en), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4, AWQ |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 40 capas y 256 expertos por capa. De ellos, 254 son expertos congelados heredados del modelo base Kataguru-Sceptic-35B-A3B-v3.1 y 2 son expertos nativos de finlandes anadidos en esta version. En cada paso de token se activan los 8 expertos mas relevantes (Top-8), lo que resulta en aproximadamente 3B parametros activos sobre un total de 35,95B. Segun la model card, los 254 expertos congelados coactivan junto a los dos expertos finlandeses, de modo que el modelo conserva las capacidades del nucleo original sin olvido catastrofico declarado.

El modelo integra un codificador de vision ViT de 27 capas para entrada image-text-to-text, y un motor de tool calling basado en AST (arbol de sintaxis abstracta) que, segun el autor, produce cero errores de sintaxis en las llamadas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada. La informacion sobre el proceso de entrenamiento de los dos expertos finlandeses es igualmente escasa.

## Capacidades

- Generacion de texto y razonamiento cientifico, con resultados declarados de 70,20 % en GPQA Diamond.
- Programacion competitiva y de sistemas (LiveCodeBench v6: 39,43 %; subcategoria Easy: 90,70 %).
- Programacion de PLC en IEC 61131-3: TwinCAT 3 Structured Text (maquinas de estado, control de movimiento, EtherCAT, ADS) y Siemens SCL/S7-1500 (FB/FC, DB, PID_Compact, PROFINET).
- Generacion y auditoria de G-code CNC para Fanuc, Sinumerik 840D y Heidenhain, incluyendo compensacion de radio de herramienta, offsets de trabajo y ciclos fijos.
- Diagnostico de protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-3), STO e interlocks de parada de emergencia.
- Programacion de sistemas en C++20, Rust, C embebido/RTOS, Python 3.12, C#/.NET, SQL y Bash.
- Tool calling y function calling con salida AST estructurada (BFCL V4 AST: 83,67 %).
- Razonamiento agentico multi-paso.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria.
- Capacidades multilingues limitadas a ingles y finlandes.
- Modo "uncensored" declarado en las etiquetas del repositorio.

## Casos de uso

- Generacion de logica de control PLC en TwinCAT 3 o Siemens SCL: el modelo puede producir bloques de funcion, maquinas de estado CASE y lazos PID a partir de una descripcion textual del proceso, reduciendo el tiempo de desarrollo en proyectos de automatizacion.
- Auditoria de G-code CNC: dado un programa de mecanizado, el modelo puede revisar compensaciones de radio, offsets y ciclos fijos para detectar colisiones o trayectorias inseguras antes de enviar el programa a maquina.
- Asistencia en integracion de fieldbuses: interpretacion de trazas y configuraciones de OPC UA, EtherCAT o PROFINET para diagnosticar problemas de comunicacion en planta.
- Revision de cumplimiento de seguridad funcional: comprobacion de que una logica de seguridad cumple con los requisitos de ISO 13849-1 o IEC 62061, incluyendo categorias de parada y redundancia.
- Analisis de esquemas electricos y P&ID: gracias al codificador ViT, el modelo puede extraer informacion de diagramas de ingenieria y vincularla con el codigo de control correspondiente.
- Agente de soporte tecnico en finlandes: atencion a operarios o ingenieros finlandeses sobre configuracion de equipos, con capacidad de invocar herramientas de consulta a bases de datos o sistemas SCADA.
- Generacion de codigo de sistemas en Rust o C++20 para componentes embebidos o de tiempo real, con enfasis en concurrencia y seguridad de memoria.
- Traduccion tecnica ingles-finlandes de documentacion de automatizacion industrial.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la model card del autor y no se han verificado de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| Media de 15 benchmarks (modelo base v3.1) | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Benchmark PLC/CNC industrial | 96,67 % |

No se han publicado resultados de benchmarks independientes ni comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 completos: aproximadamente 67,5 GB, requieren al menos 80 GB de VRAM para inferencia comoda (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- NVFP4 (Blackwell nativo): aproximadamente 20,9 GiB, cabe en una GPU de 24 GB (RTX 4090, L4, A10G).
- W4A16-AWQ para vLLM: aproximadamente 19,5 GiB, tambien cabe en GPU de 24 GB.
- GGUF APEX-Trio con mmproj: disenado para GPU de 16 GB, desplegable con llama.cpp u Ollama.
- Al ser MoE con 3B activos, el throughput por token es comparativamente alto respecto a un modelo denso del mismo tamano total, aunque no se publican cifras de latencia ni tokens por segundo.
- Opciones de despliegue: transformers, vLLM (variante AWQ), llama.cpp/Ollama (variantes GGUF), y presumiblemente TensorRT-LLM para NVFP4.
- La inferencia multimodal requiere cargar ademas el codificador ViT, incrementando el uso de memoria respecto a la variante solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2 | 35,95B | 3B | no disponible | Apache 2.0 | MoE multimodal, foco industrial y finlandes |
| Qwen3-30B-A3B | ~30B | ~3B | 128K (segun version) | Apache 2.0 | MoE generalista, sin especializacion industrial declarada |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | MoE generalista, sin vision ni tool calling nativo |
| DeepSeek-Coder-V2-Lite | 16B | 2,4B | 128K | DeepSeek License | MoE orientado a codigo, sin foco industrial PLC/CNC |

La comparacion es orientativa: no se dispone de evaluaciones cruzadas entre estos modelos y el Kataguru en los mismos benchmarks. La principal diferencia del Kataguru es su especializacion declarada en automatizacion industrial y su soporte nativo de finlandes, capacidades que los modelos generalistas no cubren de forma explicita.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El modelo solo soporta ingles y finlandes de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinacion en codigo industrial: la generacion de logica PLC o G-code incorrecta puede tener consecuencias fisicas graves; se requiere validacion humana y pruebas en entorno seguro antes de desplegar en produccion.
- La etiqueta "uncensored" sugiere que el modelo puede no rechazar solicitudes potencialmente daninas, lo que exige controles adicionales en despliegues publicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- El numero de descargas (195) y la ausencia de likes indican una adopcion muy limitada; no hay evidencia de uso en produccion ni comunidad de soporte.
- La model card contiene afirmaciones de marketing ("soberano", "zero catastrophic forgetting") sin evidencia empirica publicada.
- El proceso de entrenamiento de los expertos finlandeses y la composicion del dataset no se detallan, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
