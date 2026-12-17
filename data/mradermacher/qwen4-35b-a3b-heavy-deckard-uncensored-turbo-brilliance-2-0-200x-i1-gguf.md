# mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF

## Resumen

`Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF` es una cuantizacion GGUF en formato imatrix (i1) de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE), publicado por el usuario mradermacher a partir del modelo base `DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x`. El modelo base es un fine-tune "abliterated" (sin censura) del Qwen4 MoE, orientado a razonamiento, generacion de codigo, escritura creativa y uso conversacional con soporte de herramientas y agentes.

La nomenclatura indica 35B de parametros totales con aproximadamente 3B activos por token (A3B), aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, una discrepancia habitual en repositorios GGUF que incluyen varios archivos o tensores auxiliares. El repositorio pesa 697,8 GB y ofrece un amplio abanico de cuantizaciones desde IQ1_S (20,8 GB) hasta Q6_K, lo que permite ejecutar el modelo en hardware de consumo con cuantizaciones agresivas.

Su relevancia actual radica en que combina un modelo MoE de ultima generacion con una variante sin censura y un ecosistema de cuantizaciones listas para usar en llama.cpp, Ollama y otros motores locales, lo que facilita su despliegue en entornos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetado como `qwen4_moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_NL, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix/i1) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de tipo transformer, con 35B de parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B. La model card del repositorio de cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; unicamente indica que el modelo base es un fine-tune con etiquetas `unsloth`, `finetune` y `abliterated`, lo que sugiere que se partio de un Qwen4 MoE y se aplico una tecnica de abliteration para eliminar los mecanismos de rechazo.

La model card menciona un sistema de "Turbo-Brilliance V 2.0" con 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs" (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder). Se trata de variantes de prompt o modos de comportamiento empaquetados en el fine-tune, no de cabezas separadas. El modelo soporta etiquetas think para modos de razonamiento extendido. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de larga extension en 16 idiomas.
- Razonamiento multi-paso con modos de razonamiento bajo, alto y Xhigh (etiquetas think).
- Generacion de codigo y asistencia de programacion (modo Coder AI Construct).
- Escritura creativa, ficcion, roleplaying y generacion de historias en multiples generos.
- Soporte de tool calling y function calling (etiquetas `tools`, `agents`, `harness`).
- Capacidades de agente y razonamiento multi-paso orientadas a tareas encadenadas.
- Modos especializados de brainstorming, docencia y negocio (constructs).
- Capacidad multimodal de vision segun la model card ("This is a vision model"), con archivos mmproj disponibles en el repositorio estatico.
- Modo sin censura (abliterated/uncensored), sin rechazos por contenido.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en 16 idiomas y puede integrarse con tool calling para consultar sistemas internos (pedidos, tickets) en un pipeline de agentes.
- Generacion de codigo en produccion: el modo Coder y el soporte de herramientas permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores.
- Escritura creativa y narrativa: los modos de ficcion y roleplaying, junto con el contexto conversacional, lo hacen adecuado para generacion de relatos, guiones y dialogos en varios generos.
- Agentes autonomos locales: con ~3B parametros activos, puede ejecutarse en hardware de consumo y usarse como cerebro de agentes que llaman a herramientas externas mediante function calling.
- Asistente educativo multilingue: el Universal Teacher AI Construct y el soporte de 16 idiomas permiten desplegarlo como tutor en entornos con usuarios de distintos idiomas.
- Analisis de documentos e imagenes: la capacidad de vision (con mmproj) permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion.
- Prototipado de investigacion sin restricciones de contenido: la variante abliterated es util para estudiar comportamiento de modelos sin filtros de seguridad en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~21 GB (i1-IQ1_M) y ~50-60 GB (i1-Q6_K) segun la cuantizacion; las cuantizaciones IQ2 e IQ3 (23-29 GB) son las mas equilibradas para GPUs de 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas (Q4_K_M, Q5_K_M, Q6_K); RTX 4090 (24 GB) o RTX 3090 (24 GB) para IQ2/IQ3; GPUs de 16 GB solo con cuantizaciones IQ1/IQ2 agresivas y posible descarga a RAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ2/IQ3, y en GPUs de 16 GB con cuantizaciones IQ1/IQ2 (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los archivos imatrix estan pensados para llama.cpp. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponible; al ser MoE con ~3B activos, el throughput por token es comparable al de un modelo denso de ~3B, pero la carga completa de pesos (35B) exige ancho de banda de memoria proporcional a la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF (este) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF i1 | Fine-tune sin censura con 54 modos y constructs |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | apache-2.0 | safetensors | Modelo original con filtros de seguridad |
| Qwen4-35B-A3B-GGUF (cuantizaciones estandar) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF | Cuantizaciones sin imatrix ni fine-tune abliterated |
| mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF (static) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF estatico | Misma base sin cuantizacion imatrix; incluye mmproj |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, no aplica filtros de seguridad: puede generar contenido sensible, ofensivo o ilegal segun el prompt; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar casos de uso con ventanas largas.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la model card recomienda IQ3_XXS o superiores para uso real.
- El repositorio pesa 697,8 GB por incluir todas las cuantizaciones; hay que descargar solo el archivo GGUF deseado.
- Aunque la licencia declarada es apache-2.0, el modelo base es un fine-tune de Qwen4; conviene verificar las condiciones de la licencia del modelo original antes de uso comercial.
- El modelo se autodeclara de vision, pero los archivos mmproj estan en el repositorio estatico, no en este; sin ellos no hay soporte multimodal.
- Los "constructs" y modos Turbo-Brilliance son prompts empaquetados; su comportamiento real no esta validado con benchmarks independientes.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
