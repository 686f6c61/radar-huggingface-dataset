# kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ es una cuantizacion INT4 (W4A16, formato AWQ) del modelo Kataguru-Sceptic-35B-A3B-Finnish-v3.2, desarrollado por Datasein Oy (Finlandia), con Jari Katajisto como arquitecto jefe. Se trata de un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1, orientado a programacion industrial (PLC/CNC), ingenieria de sistemas, automatizacion industrial y razonamiento cientifico, con soporte nativo de finlandes e ingles.

El modelo emplea una arquitectura MoE con 256 expertos por capa en 40 capas: 254 expertos congelados del nucleo Sceptic original y 2 expertos adicionales especificos de finlandes. Con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, activa los 8 expertos mas relevantes (Top-8) en cada paso. Incluye un codificador de vision ViT de 27 capas y un motor de agentes basado en AST para tool calling.

La cuantizacion W4A16-AWQ reduce el peso del modelo a aproximadamente 19,5 GiB, lo que permite desplegarlo en una unica GPU de 24 GB. Esta version esta pensada para inferencia en produccion con vLLM, manteniendo las capacidades multimodales, de razonamiento y de codigo industrial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 40 capas, 256 expertos por capa, Top-8 activos; codificador de vision ViT de 27 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (INT4 pesos, activaciones en 16 bits), AWQ, compatible con Marlin y compressed-tensors; existen variantes BF16, NVFP4 y GGUF |
| Idiomas soportados | Ingles (en) y finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / AWQ), ademas de GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas y 256 expertos por capa. La innovacion principal de esta version finlandesa es la estrategia de expansion: se congelan los 254 expertos del nucleo Kataguru-Sceptic-35B-A3B-v3.1 (expertos #0 a #253) y se anaden 2 expertos nativos de finlandes (#254 y #255). En cada paso de token, los 254 expertos congelados coactivan junto con los 2 expertos finlandeses dentro del enrutamiento Top-8, de modo que el modelo conserva las capacidades originales de razonamiento cientifico, codigo competitivo, tool calling agentico y programacion industrial PLC/CNC, al tiempo que incorpora competencia en finlandes.

El modelo base v3.1 declara un rendimiento medio de 70,26 % en un conjunto de 15 benchmarks, con GPQA Diamond de 70,20 %, LiveCodeBench v6 de 39,43 %, BFCL V4 AST de 83,67 % e Industrial PLC/CNC de 96,67 %. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se menciona un motor de agentes con cadenas de tool calling en formato AST sin errores de sintaxis, y una capacidad multimodal basada en el codificador ViT de 27 capas para leer diagramas P&ID, esquemas electricos, pantallas HMI y graficos de ingenieria. La cuantizacion AWQ W4A16 se aplica sobre los pesos en BF16 para reducir el footprint a unos 19,5 GiB.

## Capacidades

- Generacion de texto y razonamiento cientifico y matematico de nivel STEM (GPQA Diamond 70,20 % en el modelo base).
- Programacion industrial: IEC 61131-3, Structured Text para Beckhoff TwinCAT 3 (maquinas de estado, control de movimiento MC_MoveAbsolute, MC_Power, MC_GearIn, EtherCAT, ADS) y Siemens TIA Portal SCL/S7-1500 (bloques FB/FC, DB de instancia, PID_Compact, PROFINET).
- Codigo G-code y postprocesadores para Fanuc, Siemens Sinumerik 840D y Heidenhain: compensacion de radio de herramienta G41/G42, offsets G54-G59, ciclos G71/G76/G81-G89 y auditoria de trayectorias.
- Protocolos industriales y diagnostico SCADA/MES: OPC UA (IEC 62541), Modbus TCP/RTU, EtherCAT, PROFINET, CANopen y telemetria SQL Server/WCF.
- Normativa de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-SIL 3), Safe Torque Off (STO) e interlocks de parada de emergencia.
- Programacion de sistemas y embebidos: C++20, Rust, C para RTOS, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con cadenas de llamadas en formato AST (BFCL V4 AST 83,67 %).
- Capacidades agenticas y razonamiento multi-paso.
- Vision multimodal: lectura de diagramas P&ID, esquemas de cableado, pantallas de error HMI y graficos de ingenieria mediante el codificador ViT de 27 capas.
- Capacidades multilingues limitadas a ingles y finlandes.
- Modo multi-proposito con conmutacion dinamica de rol por peticion sin reinicio del servidor.
- Modelo etiquetado como "uncensored" por el autor.

## Casos de uso

- Programacion de automatas PLC en produccion: el modelo genera y audita codigo Structured Text para Beckhoff TwinCAT 3 y Siemens SCL, incluyendo maquinas de estado CASE y bloques de control PID, lo que permite acelerar el desarrollo de logica de control en proyectos de automatizacion industrial.
- Generacion y revision de G-code CNC: a partir de la descripcion de una pieza o de un esquema, el modelo produce trayectorias con compensacion de herramienta y offsets de trabajo, y audita colisiones y cargas de husillo en programas existentes para Fanuc, Sinumerik o Heidenhain.
- Diagnostico de redes industriales y SCADA: con capacidad de razonar sobre OPC UA, Modbus, EtherCAT y PROFINET, el modelo ayuda a interpretar trazas y telemetria de produccion y a proponer acciones correctivas en sistemas MES.
- Asistencia en seguridad funcional: el modelo puede revisar disenos de parada de emergencia e interlocks frente a ISO 13849-1 e IEC 62061, generando documentacion tecnica de justificacion de niveles PLa-PLe o SIL.
- Ingenieria de sistemas y codigo embebido: genera codigo Rust, C++20 o C para RTOS con enfasis en concurrencia y seguridad de memoria, adecuado para pipelines de CI/CD que requieran revision automatizada de codigo de sistemas.
- Agentes con tool calling sobre documentacion tecnica: gracias a su motor de cadenas AST, el modelo puede orquestar llamadas a herramientas para consultar manuales, bases de datos de componentes o APIs de planta dentro de flujos RAG.
- Analisis de diagramas y esquemas: el codificador de vision permite extraer informacion de diagramas P&ID, esquemas electricos y pantallas HMI para tareas de digitalizacion y mantenimiento predictivo.
- Traduccion tecnica ingles-finlandes: el modelo puede traducir documentacion de ingenieria y codigo comentado entre ambos idiomas, con terminologia especifica de automatizacion industrial.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo base Kataguru-Sceptic-35B-A3B-v3.1 (no se especifica si son del modelo cuantizado):

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

No se han publicado resultados de benchmarks especificos para la variante cuantizada W4A16-AWQ en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,5 GiB para los pesos en W4A16, mas overhead de contexto y cache KV; disenado para caber en una unica GPU de 24 GB.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para el modelo; para mayor throughput, A100, H100 o GPUs Blackwell con soporte NVFP4 (variante separada de ~20,9 GiB).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o RTX 3090.
- Opciones de despliegue: vLLM (objetivo principal de esta cuantizacion, con soporte Marlin y compressed-tensors), llama.cpp/Ollama mediante la variante GGUF APEX del repositorio separado.
- Latencia y throughput: no disponible.
- Existen variantes adicionales: BF16 completa (~67,5 GB), NVFP4 (~20,9 GiB) y GGUF APEX-Trio con mmproj para GPU de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ | 35,95B | ~3B | no disponible | Apache 2.0 | Especializado en PLC/CNC y sistemas, multimodal, finlandes/ingles |
| Kataguru-Sceptic-35B-A3B-v3.1 (base) | 35,95B | ~3B | no disponible | Apache 2.0 | Nucleo sin expertos finlandeses |
| Qwen3-MoE (familia) | no disponible | no disponible | no disponible | no disponible | Arquitectura MoE similar segun el tag qwen3_5_moe; datos concretos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y finlandes; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La model card no especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas sin verificacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en referencias normativas (ISO, IEC) y detalles de protocolos industriales; requiere validacion humana en entornos de seguridad funcional.
- El autor etiqueta el modelo como "uncensored", lo que puede implicar menor alineacion de seguridad y respuestas sin filtros en dominios sensibles.
- Aunque la licencia es Apache 2.0, la model card no detalla la procedencia de los datos de entrenamiento ni posibles restricciones adicionales derivadas del modelo base.
- La cuantizacion W4A16 puede degradar ligeramente la precision respecto al modelo BF16; no se han publicado metricas de la perdida de rendimiento por cuantizacion.
- El modelo esta orientado a un nicho muy especifico (automatizacion industrial y sistemas en finlandes); su utilidad fuera de ese dominio puede ser limitada.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16 completos: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-NVFP4
- Variante GGUF APEX: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Finnish-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia Sovereign AI: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
