# datanito/Datanito-OSS-1-1.5B

## Resumen

Datanito-OSS-1-1.5B es un modelo multimodal de pesos abiertos publicado por Datanito (Milad Saraf) bajo licencia Apache-2.0, distribuido en formato GGUF y orientado a despliegue local en hardware con recursos limitados. Deriva del checkpoint base Qwen/Qwen3.5-2B, que suma unos 2B de parametros reales; la etiqueta "1.5B" del nombre alude a la clase de parametros efectivos tras el proceso de destilacion y cuantizacion, segun indica el autor.

El modelo combina generacion de texto, inspeccion nativa de imagenes mediante un proyector de vision separado (`mmproj` de 668 MB) y tool calling con esquema JSON nativo. La cuantizacion principal es IQ4_XS calibrada con importance matrix (imatrix), lo que reduce el fichero de pesos a 1,23 GB y permite ejecutarlo en llama.cpp sobre Apple Silicon, GPU NVIDIA (CUDA), AMD, Intel y servidores solo-CPU.

Su relevancia actual reside en el nicho de IA local y edge: conversacion multilingue (ingles, aleman y flujos cruzados), asistencia de codigo y llamadas a herramientas estructuradas con una ventana de contexto declarada de 8.192+ tokens y un throughput medido de 40 tok/s de mediana en hardware de referencia con 16 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con proyector de vision separado (`mmproj`) |
| Parametros totales | 1.942.653.248 (~2B) segun metadatos del Hub |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 8.192+ tokens (declarado por el autor) |
| Tipos de cuantizacion | IQ4_XS con calibracion imatrix; KV-cache optimizada para q8_0 |
| Idiomas soportados | Ingles, aleman y flujos multilingues cruzados (segun la model card; el Hub no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`datanito-oss-1-1.5b-iq4_xs.gguf`, 1,23 GB) + proyector vision (`datanito-oss-1-1.5b.mmproj`, 668 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-2B y se ha ajustado y cuantizado para despliegue en edge. La arquitectura es un transformer multimodal: el modulo de lenguaje procesa texto y el proyector `mmproj` traduce representaciones visuales al espacio del modelo para tareas image-text-to-text. La cuantizacion IQ4_XS con imatrix preserva capas sensibles mediante una matriz de importancia estimada a partir de datos de calibracion, y el autor indica que el KV-cache esta ajustado para estabilidad en q8_0.

Los datasets de entrenamiento declarados en la model card son nvidia/Nemotron-SFT-SWE-v3 (codigo e ingenieria de software), NousResearch/hermes-function-calling-v1 (function calling) y txchmechanicus/qwen3.5-toolcalling-v2 (tool calling sobre la familia Qwen3.5). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, con soporte declarado para flujos multilingues cruzados.
- Inspeccion de imagenes nativa: el proyector `mmproj` habilita entradas image-text-to-text (descripcion, preguntas sobre imagenes).
- Tool calling / function calling con esquema JSON nativo, entrenado sobre datasets especificos de function calling.
- Asistencia de codigo e ingenieria de software, derivada del ajuste con Nemotron-SFT-SWE-v3.
- Modo conversacional multi-turno dentro de la ventana de 8.192+ tokens.
- Ejecucion local en llama.cpp y en el runtime propio del autor (LLM Edge Runtime v1.0.0).
- No se documenta soporte explicito de agentes multi-paso, modo thinking, audio ni matematicas avanzadas en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el ajuste sobre Nemotron-SFT-SWE-v3 permite autocompletado, explicacion de fragmentos y generacion de parches dentro de un IDE o pipeline de CI/CD, sin enviar codigo propietario a servicios externos.
- Atencion al cliente multilingue en on-premise: con 8.192+ tokens de contexto y conversacion multi-turno en ingles y aleman, puede gestionar hilos de soporte en infraestructura propia cumpliendo requisitos de privacidad (GDPR/DSGVO, segun la model card).
- Agentes con tool calling en edge: el soporte nativo de JSON-schema permite integrarlo como orquestador de funciones (consultas a bases de datos, APIs internas) en dispositivos con 16 GB de memoria unificada.
- Analisis de imagenes en local: el proyector `mmproj` habilita descripcion de capturas, extraccion de texto de imagenes o preguntas visuales en entornos sin conexion, util en inspeccion de documentos o soporte tecnico con capturas.
- Prototipado rapido en portatiles Apple Silicon: el fichero IQ4_XS de 1,23 GB y el throughput de 40 tok/s permiten iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Despliegue en servidores solo-CPU o GPU de gama baja (AMD, Intel): al ejecutarse en llama.cpp, sirve como backend de chatbots internos o clasificacion de texto en hardware existente.
- Cumplimiento normativo europeo: la model card incluye una seccion especifica sobre GDPR/DSGVO y EU AI Act, lo que lo hace adecuado para proyectos que exigen trazabilidad y ejecucion local de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido que aporta el autor es el throughput de inferencia: 40 tok/s de mediana (rango sostenido de 37-44 tok/s) en hardware de referencia con 16 GB de memoria unificada, con cuantizacion IQ4_XS.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,23 GB para los pesos IQ4_XS mas ~668 MB del proyector de vision; con KV-cache q8_0 y contexto de 8.192 tokens, el consumo total se situa en torno a 2-3 GB, aunque el autor no publica la cifra exacta.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) y en Apple Silicon con memoria unificada.
- GPU de datacenter (A100, H100): compatibles via CUDA, pero sobredimensionadas para este modelo.
- Opciones de despliegue: llama.cpp (principal), LLM Edge Runtime v1.0.0 del autor, y cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 40 tok/s de mediana (37-44 tok/s sostenidos) en hardware de referencia de 16 GB de memoria unificada; no se publican latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|---|
| Datanito-OSS-1-1.5B | ~2B (etiqueta 1.5B) | 8.192+ | Si (mmproj) | Si (JSON nativo) | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos edge de ~1-2B en GGUF | ~1-2B | Variable | Rara vez | Parcial | Variable | GGUF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada: no se aportan datos de rendimiento de modelos comparables ni de la model card del checkpoint base Qwen/Qwen3.5-2B. La ventaja diferencial documentada de Datanito-OSS-1-1.5B frente a modelos de su tamano es la combinacion de vision nativa, tool calling JSON y cuantizacion IQ4_XS en un unico paquete GGUF de 1,23 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen3.5-2B y de datasets SFT de terceros, hereda los sesgos de esas fuentes, no evaluados por el autor.
- Riesgo de alulcinacion: no se publican evaluaciones de fidelidad; en un modelo de ~2B cuantizado a 4 bits, el riesgo en tareas factuales y de razonamiento largo es relevante.
- Contexto limitado: 8.192+ tokens es una ventana corta frente a modelos de 32K-128K; no es adecuado para documentos extensos ni repositorios completos.
- Idiomas: solo ingles y aleman estan declarados; el espanol no figura como idioma soportado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la model card incluye secciones de cumplimiento GDPR/DSGVO y EU AI Act que el integrador debe revisar.
- Cuantizacion agresiva: IQ4_XS puede degradar tareas sensibles a precision (matematicas, codigo complejo); no hay benchmarks que cuantifiquen la perdida.
- Proyector de vision obligatorio: las entradas de imagen requieren cargar tambien el `mmproj` de 668 MB; sin el, solo funciona como modelo de texto.
- Nomenclatura confusa: el nombre "1.5B" no coincide con los ~2B reales del checkpoint; hay que tenerlo en cuenta al estimar requisitos.
- Datos de entrenamiento incompletos: no se especifican tokens, composicion ni si hubo RLHF/DPO, lo que dificulta evaluar la procedencia y los riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/datanito/Datanito-OSS-1-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LLM Edge Runtime: https://github.com/miladsaraf/llm-edge-runtime
- Dataset nvidia/Nemotron-SFT-SWE-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v3
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset txchmechanicus/qwen3.5-toolcalling-v2: https://huggingface.co/datasets/txchmechanicus/qwen3.5-toolcalling-v2
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
