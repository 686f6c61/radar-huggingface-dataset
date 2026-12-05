# kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2

## Resumen

Kataguru-Sceptic-35B-A3B-Basque-v3.2 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un ajuste fino sobre Kataguru-Sceptic-35B-A3B-v3.1 orientado a dotar al modelo de capacidades nativas en euskera (Euskara), manteniendo intactas las capacidades del modelo base en razonamiento cientifico, codigo industrial (PLC/CNC) y llamadas a herramientas.

El modelo emplea una arquitectura MoE con 256 expertos por capa (254 congelados del modelo base mas 2 expertos nativos de euskera) distribuidos en 40 capas, con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token. La innovacion principal es la preservacion del nucleo original mediante congelacion de expertos, evitando el olvido catastrofico al anadir el nuevo idioma.

Es relevante por su enfoque vertical: no es un modelo generalista, sino un coder industrial y de sistemas con soporte multimodal (vision) y agentico, publicado bajo licencia Apache 2.0 con pesos completos en BF16 y cuantizaciones optimizadas para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo qwen3_5_moe, transformer multimodal con encoder ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token (Top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos maestros), NVFP4, W4A16-AWQ, GGUF (APEX-Small, APEX-Medium, APEX-Good con mmproj) |
| Idiomas soportados | Ingles (en), euskera (eu), finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, AWQ, NVFP4 |

## Arquitectura y entrenamiento

El modelo se construye sobre Kataguru-Sceptic-35B-A3B-v3.1, un MoE de 40 capas con 254 expertos congelados (#0..#253) a los que se anaden 2 expertos nativos de euskera (#254 y #255). En cada paso de token se activan los 8 expertos mas relevantes (Top-8), de modo que los expertos base y los nuevos coactivan. Esta estrategia de congelacion del nucleo busca preservar las capacidades originales sin olvido catastrofico, manteniendo los resultados del modelo base en benchmarks como GPQA Diamond (70,20 %) o LiveCodeBench v6 (39,43 %).

El modelo incorpora un encoder de vision ViT de 27 capas que le permite procesar diagramas P&ID, esquemas electricos, pantallas HMI de error y graficos de ingenieria. Dispone de un motor agentico basado en cadenas de llamadas a herramientas con AST (arbol de sintaxis abstracta), que segun la model card produce cero errores de sintaxis en las llamadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento cientifico y matematico de nivel graduado (STEM).
- Codigo industrial: programacion IEC 61131-3 (Structured Text para Beckhoff TwinCAT 3, SCL/S7-1500 para Siemens TIA Portal), G-code CNC (Fanuc, Sinumerik 840D, Heidenhain), cinematica de ejes y auditoria de trayectorias.
- Programacion de sistemas y embebidos: C++20, Rust, C (RTOS), Python 3.12, C#/.NET, SQL, Bash/Linux.
- Diagnostico de protocolos industriales y fieldbuses: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen, SCADA/MES.
- Conocimiento de estandares de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061/IEC 61508 (SIL 1-SIL 3), STO.
- Soporte de tool calling y function calling con motor AST (BFCL V4 AST: 83,67 %).
- Capacidades agenticas multi-paso.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria.
- Multilinguee en ingles, euskera y finlandes, incluyendo traduccion.
- Modo multi-rol dinamico (6 en 1) sin reinicio de servidor.
- Modelo marcado como "uncensored" por el autor.

## Casos de uso

- Programacion de automatas PLC en produccion: el modelo genera y audita codigo Structured Text para TwinCAT 3 y SCL para S7-1500, incluyendo maquinas de estados deterministas, control de movimiento y diagnostico de PROFINET.
- Post-procesado y auditoria de G-code CNC: verificacion de compensacion de radio de herramienta (G41/G42), offsets de trabajo (G54-G59) y ciclos fijos, con deteccion de colisiones en trayectorias multi-eje.
- Atencion tecnica industrial en euskera: asistencia a operarios y tecnicos vascos en diagnostico de fallos de fieldbus (EtherCAT, Modbus, OPC UA) directamente en su idioma, sin traduccion intermedia.
- Ingenieria de sistemas embebidos: generacion de codigo Rust y C++20 seguro en memoria para firmware industrial y tareas de concurrencia en RTOS.
- Agentes de mantenimiento predictivo: uso del tool calling y la vision para leer pantallas HMI de error y encadenar consultas a bases de datos de telemetria (SQL Server/WCF) en flujos multi-paso.
- Traduccion tecnica en/fi/eu: traduccion de documentacion de seguridad funcional y manuales de maquinaria entre ingles, finlandes y euskera.
- Revision de cumplimiento de seguridad funcional: analisis de esquemas de parada de emergencia y validacion de niveles PLa-PLe y SIL 1-SIL 3.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (heredados del modelo base v3.1 y del ajuste v3.2):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado en la informacion disponible resultados desglosados por idioma (euskera, finlandes) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- Pesos maestros BF16: aproximadamente 67,5 GB, requieren GPU de 80 GB (A100, H100) o multi-GPU.
- NVFP4: aproximadamente 20,9 GiB, cabe en una GPU de 24 GB (RTX 4090, L4, A10G) con soporte Blackwell nativo.
- W4A16-AWQ: aproximadamente 19,5 GiB, cabe en una GPU de 24 GB y es compatible con vLLM.
- GGUF APEX (Small, Medium, Good) con mmproj: preparado para GPU de 16 GB mediante llama.cpp u Ollama.
- Despliegue: transformers (BF16), vLLM (AWQ), llama.cpp/Ollama (GGUF), y variantes NVFP4 para hardware Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Basque-v3.2 | 35,95 B | ~3 B | no disponible | Apache 2.0 | MoE multimodal, foco industrial y euskera |
| Qwen3-MoE (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible | Arquitectura base qwen3_5_moe citada por el autor |
| Kataguru-Sceptic-35B-A3B-v3.1 | 35,95 B | ~3 B | no disponible | Apache 2.0 | Modelo base sin expertos de euskera |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de sesgo; el modelo se distribuye sin auditoria externa conocida.
- Riesgo de alucinacion en codigo industrial y referencias normativas (ISO, IEC): la validacion humana es imprescindible en contextos de seguridad funcional.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con documentos extensos.
- El soporte de idiomas se limita a ingles, euskera y finlandes; el rendimiento en castellano no esta verificado.
- La etiqueta "uncensored" implica posibles respuestas sin filtros de seguridad, lo que exige moderacion en produccion.
- Aunque la licencia es Apache 2.0, el uso en entornos de seguridad certificada (SIL, PLe) no sustituye la validacion por organismos competentes.
- El ecosistema del modelo es muy reciente (creado en noviembre de 2026) y con pocas descargas (132), por lo que la comunidad y el soporte son limitados.
- La cuantizacion NVFP4 requiere hardware Blackwell; en GPUs anteriores debe usarse AWQ o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4
- Variante W4A16-AWQ: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
