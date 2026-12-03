# Mr-J-369/gemma-4-E4B-it-heretic

## Resumen

Gemma 4 E4B IT Heretic es una variante "decensored" (abliterated) del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario Mr-J-369. El modelo base lo desarrolla Google DeepMind dentro de la familia Gemma 4, una coleccion de modelos abiertos multimodales que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) y generan texto. Esta version concreta aplica una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.1.0 para reducir los rechazos del modelo original, manteniendo la mayor parte del comportamiento intacto.

El modelo base E4B tiene 4.500 millones de parametros efectivos (8.000 millones incluyendo embeddings, segun la model card de Google) y una ventana de contexto de 128.000 tokens. Incorpora embeddings por capa (Per-Layer Embeddings, PLE) para maximizar la eficiencia en despliegues on-device, y una atencion hibrida que intercala atencion local de ventana deslizante con atencion global. La variante aqui descrita pesa 7.941.100.832 parametros segun los safetensors del repositorio.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, los modelos multimodales abiertos de tamano medio disenados para ejecutarse en portatiles y GPUs de consumo; por otro, las tecnicas de "abliteration" que eliminan el sesgo de rechazo sin reentrenar. El autor reporta una reduccion de rechazos de 100/100 a 5/100 con una divergencia KL de 0.0206 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global), embeddings por capa (PLE) |
| Parametros totales | 7.941.100.832 (segun safetensors); 4.5B efectivos / 8B con embeddings segun model card de Google |
| Parametros activos | No aplica (variante densa; la familia incluye un MoE de 26B A4B aparte) |
| Longitud de contexto | 128.000 tokens (modelo base E4B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el ecosistema Gemma suele ofrecer GGUF, pero no se confirma aqui) |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; la ficha de este repo no especifica lista |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura transformer densa de 42 capas con atencion hibrida: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. El vocabulario es de 262.000 tokens. La variante E4B incorpora Per-Layer Embeddings (PLE), que dan a cada capa decodificadora su propio embedding pequeno por token; estas tablas son grandes pero solo se usan para consultas rapidas, de ahi que el conteo efectivo (4.5B) sea muy inferior al total (8B). Incluye un codificador de vision de aproximadamente 150M de parametros y un codificador de audio de aproximadamente 300M.

Sobre el entrenamiento del modelo base no se detalla en la informacion proporcionada el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card de Google indica que Gemma 4 se distribuye en variantes preentrenadas e instruction-tuned, con modos de razonamiento (thinking) configurables y soporte nativo del rol de sistema. La innovacion especifica de esta ficha es la ablacion ARA aplicada con Heretic v2.1.0 sobre las capas 20 a 26 (start_layer_index 20, end_layer_index 26), con pesos de preservacion de comportamiento correcto de 0.1946, de direccionamiento de comportamiento indeseado de 0.0002, de sobrecorreccion relativa de 0.9689 y un neighbor_count de 11. El proceso es reproducible y el autor incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento (thinking) configurables, heredados del modelo base.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo en la variante E4B (codificador de audio de ~300M de parametros).
- Capacidades de codigo y flujos agenticos mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling para agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue en mas de 140 idiomas.
- Reduccion drastica de rechazos: 5/100 frente a 100/100 del modelo original, segun la model card del autor.
- Capacidad de entrada any-to-any (texto, imagen, audio) con salida de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, manteniendo el rol de sistema para definir politicas de respuesta y personalidad del asistente.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, con la ventaja de ejecutarse en hardware modesto.
- Asistentes agenticos multi-paso: la combinacion de function calling nativo y contexto de 128K permite construir agentes que encadenan llamadas a herramientas y mantienen estado durante tareas largas.
- Procesamiento de documentos con imagenes: al aceptar imagen y texto, sirve para extraer informacion de capturas, formularios escaneados o graficos combinados con instrucciones textuales.
- Transcripcion y analisis de audio en local: la variante E4B incluye codificador de audio, lo que permite resumir reuniones o generar actas sin enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated reproducible, es util para estudiar como la ablacion afecta al comportamiento, medir la divergencia KL y analizar que capacidades se preservan o degradan.
- Despliegue en dispositivos de borde: con 4.5B efectivos y diseno on-device, cabe en portatiles y telefonos de gama alta para asistentes personales sin conexion.
- Generacion de contenido sin filtros en entornos controlados: util para escritura creativa, roleplay o simulacion donde los rechazos del modelo original resultan obstructivos, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la comparacion de rechazos y divergencia KL de la model card del autor:

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Rechazos | 5/100 | 100/100 |
| Divergencia KL | 0.0206 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (aproximadamente 16 GB de safetensors) se necesitan del orden de 16-18 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones a partir del tamano del repo, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para precision completa y contextos largos; RTX 4090 (24 GB) para bfloat16; RTX 4080, 4070 Ti o similares para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion, y en 16 GB o mas en bfloat16. El modelo base esta disenado para ejecucion on-device en portatiles y moviles de gama alta.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B IT Heretic (este) | 7.94B totales / 4.5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Variante abliterated con 5/100 rechazos |
| google/gemma-4-E4B-it | 8B totales / 4.5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Modelo original, 100/100 rechazos |
| Gemma 4 E2B | 5.1B totales / 2.3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Version mas pequena de la familia, menor huella |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Arquitectura sin codificador, contexto mayor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a especificaciones.

## Limitaciones y advertencias

- La ablacion elimina el sesgo de rechazo pero no garantiza la eliminacion de sesgos sociales, culturales o de otro tipo; el modelo puede generar contenido sesgado o inapropiado con mayor facilidad que el original.
- Riesgo elevado de alucinacion en tareas factuales, comun a los modelos de este tamano y acentuado por la reduccion de rechazos.
- La divergencia KL de 0.0206 indica que el comportamiento se ha alterado respecto al original; pueden aparecer degradaciones en tareas que dependian de las capas ablacionadas (20 a 26).
- La licencia declarada es Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de un despliegue comercial.
- El repositorio tiene solo 65 descargas y 0 likes, y fue creado en noviembre de 2026; no hay validacion independiente de la calidad ni de la reproducibilidad por parte de terceros.
- No se especifican los idiomas soportados en esta ficha concreta; la cobertura multilingue se hereda del modelo base (mas de 140 idiomas) pero no esta verificada para la variante ablacionada.
- El uso de un modelo sin filtros de rechazo en produccion requiere salvaguardas externas (moderacion, filtros de salida, supervision humana) para cumplir politicas de contenido.
- No se han publicado benchmarks estandar ni datos de latencia/throughput, lo que dificulta evaluar su idoneidad frente al original en tareas especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mr-J-369/gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Proyecto Heretic: https://heretic-project.org
- Instrucciones de reproduccion: https://huggingface.co/Mr-J-369/gemma-4-E4B-it-heretic/tree/main/reproduce
