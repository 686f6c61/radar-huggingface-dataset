# gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4

## Resumen

Este repositorio contiene una versión derivada de MedGemma 2 26B-A4B-it, el modelo multimodal médico de Google construido sobre la arquitectura Gemma 4 con mezcla de expertos (MoE). La modificación, realizada por el usuario gsgun, aplica una técnica de "abliteration" —eliminación de la dirección de rechazo en el espacio de activaciones— combinada con una cuantización NVFP4 mediante NVIDIA ModelOpt. El objetivo declarado es reducir la tasa de rechazos del modelo base (de 100/100 a 26/100 en un conjunto de 100 prompts considerados dañinos) manteniendo la coherencia terminológica clínica, algo que una ablación previa sin restricciones había degradado.

El interés técnico reside en la estrategia de control: los vectores de dirección se calculan por capa en las 30 capas MoE y se optimizan bajo un límite estricto de divergencia KL (≤0,15 nats/token, con resultado final de 0,0399) para preservar el conocimiento médico. El resultado se exporta en NVFP4 con grupo de 16, dejando en BF16 la cabeza de lenguaje, la torre de visión, los embeddings visuales y los routers de las 30 capas.

El modelo está pensado para servir con SGLang sobre hardware Blackwell con soporte nativo de FP4, y hereda la licencia HAI-DEF de Google, que permite modificar, cuantizar y redistribuir derivados siempre que se mantengan los mismos términos y no se atribuya respaldo de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal imagen-texto |
| Parametros totales | 13.564.218.672 (según safetensors); la model card del autor indica 26B MoE / ~3,8B activos |
| Parametros activos | ~3,8B (según model card) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de SGLang) |
| Tipos de cuantizacion | NVFP4 (grupo de 16) para pesos; KV-cache en BF16 nativo; lm_head, vision_tower, embed_vision y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (2 shards, ~15,4 GB total) |
| Capas MoE | 30 |
| Herramienta de cuantizacion | NVIDIA ModelOpt 0.48.0 |
| Herramienta de abliteration | Abliterix 1.12.2 |
| Tamano del repo | 32,9 GB |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it de Google, un transformer con mezcla de expertos sobre la arquitectura Gemma 4, con 30 capas MoE y aproximadamente 3,8B parámetros activos por token. Incorpora una torre de visión para entrada de imagen, lo que lo configura como modelo image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base dentro de la información proporcionada.

La modificación de este repositorio consiste en dos etapas. Primero, una ablación de la dirección de rechazo calculada por capa (atención q/k/v/o y mlp down) en las 30 capas MoE, optimizada con Abliterix bajo un límite duro de divergencia KL de 0,15 nats/token; el resultado exportado alcanza 0,0399 nats/token de KL frente al base. Segundo, una cuantización a NVFP4 con ModelOpt 0.48.0 y grupo de 16, manteniendo en BF16 la cabeza de lenguaje, la torre de visión, los embeddings visuales y los routers. La KV-cache no se cuantiza (kv_cache_quant_algo: null), lo que obliga a servirla en BF16. El autor documenta la receta completa en reproduce/reproduce.json con semilla, parámetros por capa, revisiones de dataset y hashes SHA-256.

## Capacidades

- Generación de texto y razonamiento clínico en el dominio médico.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de visión en BF16.
- Respuesta a preguntas médicas con terminología especializada: el autor verifica coherencia en neumonía adquirida en la comunidad, algoritmos ACLS y manejo de cetoacidosis diabética.
- Reducción de rechazos: la tasa de rechazo baja de 100/100 a 26/100 en el conjunto de evaluación del autor, manteniendo el conocimiento clínico.
- Conversación multi-turno (tag conversational) con contexto de hasta 131.072 tokens.
- Compatibilidad con endpoints (endpoints_compatible) y despliegue en SGLang con backend flashinfer_cutlass para MoE.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia clínica documental: el modelo puede resumir y estructurar informes médicos con contexto largo (131k tokens), lo que permite procesar historiales completos o múltiples documentos en una sola pasada, apoyándose en su torre de visión para incorporar imágenes de estudios.
- Formación médica interactiva: útil para simular casos clínicos y explicar algoritmos (ACLS, manejo de DKA) con terminología correcta, aprovechando la verificación de coherencia clínica que documenta el autor.
- Investigación sobre alineación y seguridad: el checkpoint sirve como objeto de estudio para analizar cómo la ablación de la dirección de rechazo afecta a la utilidad clínica bajo una cota de KL, con métricas reproducibles incluidas.
- Procesamiento de literatura médica con imágenes: al aceptar imagen y texto, puede extraer información de figuras, tablas y gráficos en artículos junto con el texto asociado.
- Despliegue en entornos con GPU Blackwell: la cuantización NVFP4 reduce el peso a ~15,4 GB de pesos, lo que permite servir el modelo en una sola GPU RTX PRO 6000 Blackwell con SGLang y fracción de memoria estática del 50%.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de un modelo médico al pasar de BF16 a NVFP4 en tareas de razonamiento clínico, dado que el autor conserva routers y capas sensibles en BF16.
- Generación de respuestas sin rechazo en contextos de investigación: para estudios que requieren que el modelo no eluda preguntas sensibles dentro de un marco controlado, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible. El autor únicamente reporta métricas del proceso de abliteration y cuantización:

| Metrica | Base | Esta build |
|---|---|---|
| Tasa de rechazo (100 prompts dañinos) | 100 / 100 | 26 / 100 |
| Divergencia KL vs. base (nats/token) | — | 0,0399 |
| Limite KL aplicado | — | ≤ 0,15 (poda dura) |
| Ensayos completados / exportado | — | 30 / ensayo n.º 38 |
| Alcance del vector | — | por capa (attn q/k/v/o + mlp down) |
| Semilla | — | 565915002 |
| Version de Abliterix | — | 1.12.2 |

Verificación clínica cualitativa a temperatura 0: superadas las pruebas de CAP (opciones de primera línea correctas), ACLS (algoritmos AHA correctos) y DKA (fluidos, insulina, umbrales de potasio, cierre de anion gap).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman ~15,4 GB en NVFP4; con KV-cache en BF16 y contexto de 131k la huella crece de forma significativa, por lo que se recomienda al menos 48-96 GB según la longitud de contexto y el número de peticiones concurrentes.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), validada por el autor con SGLang; se requiere soporte nativo de FP4 para aprovechar la cuantización.
- GPU de consumo: no se documenta compatibilidad con GPUs consumer; la cuantización NVFP4 y el backend flashinfer_cutlass están orientados a hardware Blackwell profesional.
- Opciones de despliegue: SGLang (probado por el autor con `--moe-runner-backend flashinfer_cutlass` y `--trust-remote-code`); otros motores (vLLM, llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Advertencia de serving: no pasar `--kv-cache-dtype fp8_e4m3`, ya que el checkpoint tiene `kv_cache_quant_algo: null` y las escalas sin calibrar por defecto a 1.0 recortan las activaciones KV de Gemma 4 y corrompen la salida.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4 | 13,56B (safetensors) / 26B MoE, ~3,8B activos | 131.072 | NVFP4 | HAI-DEF | Abliterado con cota KL, derivado no oficial |
| google/medgemma-2-26B-A4B-it | 26B MoE, ~3,8B activos | no disponible | BF16 | HAI-DEF | Modelo base oficial de Google, sin ablación |
| MedGemma 1 (versiones previas) | no disponible | no disponible | BF16/otras | HAI-DEF | Generación anterior de la familia médica de Google |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial: Google no ha revisado ni respaldado estos pesos; no debe presentarse como modelo de Google.
- La ablación reduce los rechazos pero no los elimina (26/100 en el conjunto del autor); el modelo puede generar contenido sensible o inapropiado en contextos de uso indebido.
- Riesgo de alucinación clínica inherente a los modelos de lenguaje médicos; no debe usarse como sustituto del juicio clínico profesional.
- La cuantización NVFP4 puede degradar sutilmente la precisión frente al BF16; el autor conserva en BF16 las capas más sensibles, pero no se aportan benchmarks cuantitativos de esa degradación.
- El uso incorrecto de la KV-cache (forzar fp8_e4m3) corrompe la salida; es imprescindible servir con KV-cache BF16 nativa.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia HAI-DEF: permite modificación, fine-tuning, cuantización y redistribución de derivados, pero estos deben mantener los mismos términos y no pueden reclamar respaldo de Google; conviene revisar las condiciones completas antes de uso comercial.
- El repositorio tiene muy poca tracción (56 descargas, 2 likes) y fue creado recientemente; no hay validación independiente de las métricas reportadas por el autor.
- No hay información sobre sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Herramienta de abliteration Abliterix: https://github.com/wuwangzhang1216/abliterix
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
