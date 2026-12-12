# KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ5e-mtp

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ5e-mtp es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario KeyAI-LLM. Combina tres intervenciones sobre los pesos originales: una eliminacion de rechazos (abliteration) segun la direccion "Atomic Chat 1.8", un parche multilingue que corrige la fuga de caracteres Hanzi y de palabras en ingles en textos de otros idiomas, y la preservacion de las cabezas nativas de prediccion multi-token (MTP) para decodificacion especulativa. El resultado es un modelo de arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidades de vision (pipeline image-text-to-text).

La relevancia de esta ficha radica en que se trata de un artefacto muy especializado: esta empaquetado en formato MLX y oMLX para ejecucion nativa en Apple Silicon, cuantizado en oQ5e con matriz de importancia (imatrix), y orientado a desarrolladores que quieren un modelo multimodal sin filtros de rechazo y con integridad de escritura multilingue en equipos con memoria unificada de Apple. No es un modelo oficial de Qwen, sino una reempaquetadura de la comunidad construida sobre pesos de terceros.

El modelo se publico el 11 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes, por lo que no hay evidencia de validacion independiente por parte de la comunidad. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM) y cabezas MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e con imatrix (cuantizacion de 5 bits guiada por matriz de importancia); formato MLX |
| Idiomas soportados | 58+ idiomas declarados en 7 regiones (europeo latino, cirilico y griego, este asiatico, sudeste asiatico, entre otros); lista completa no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); no se indica safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales (entrada image-text-to-text) y cabezas nativas de prediccion multi-token (MTP). La variante publicada por KeyAI-LLM no reentrena el modelo: aplica tres transformaciones sobre pesos existentes. Primero, la abliteration basada en la direccion de rechazo proyectada de "Atomic Chat 1.8", tomada de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. Segundo, un parche de capa de salida que fusiona directamente en `lm_head` y en las capas de salida MTP una LoRA de correccion multilingue (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2), resuelta mediante regresion Ridge en forma cerrada sobre activaciones ocultas, sin descenso de gradiente. Tercero, la cuantizacion oQ5e guiada por imatrix, que segun el autor protege las proyecciones de atencion, las caracteristicas de vision y los pesos del router.

La innovacion tecnica mas destacable es el parche multilingue a nivel de pesos: el autor documenta que el Qwen4 original sufre corrupcion de tokens entre idiomas por un desequilibrio del tokenizador (55.328 tokens Hanzi frente a asignaciones mucho menores para otros alfabetos). El parche incorpora 36 vectores detectores de idioma mas un rango compartido `pan_latin_en`, y amortigua los logits de palabras en ingles intrusivas en prosa latina a -2,4, ademas de reducir a -4,8125 los tokens Hanzi simplificados filtrados en salidas tradicionales, japonesas y coreanas. Como la cabeza MTP comparte `output.weight`, la decodificacion especulativa hereda la misma estabilizacion. No se dispone de datos sobre el numero de tokens de entrenamiento original ni sobre la composicion del dataset de Qwen4-35B-A3B en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo agente, con dinamica MoE preservada segun el autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con caracteristicas de vision protegidas durante la cuantizacion.
- Generacion de codigo y soporte de tool calling / function calling (etiquetas declaradas: code, tool-use, agentic).
- Decodificacion especulativa nativa mediante cabezas MTP, compatible con `mlx-vlm` y `omlx` sin fallback en tiempo de ejecucion.
- Cobertura multilingue amplia con correccion de integridad de escritura: eliminacion de Hanzi intruso en coreano (de 68,9% a 0,0%), japones (de 40,0% a 0,0%) y chino tradicional (de 81,3% a 0,0%); reduccion del 94% de ingles intrusivo en cirilico y del 77% en aleman; eliminacion de fugas de Hanzi en griego (de 35,0% a 0,0%).
- Ejecucion sin rechazos sinteticos: el autor declara 0 de 20 a 0 de 50 rechazos en OR-Bench y XSTest.
- Ejecucion nativa en Apple Silicon mediante memoria unificada con MLX.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto y responder en el dispositivo gracias al formato MLX y a la memoria unificada de Apple Silicon, sin necesidad de GPU dedicada ni de enviar datos a la nube.
- Traduccion y redaccion multilingue de calidad tipografica: el parche de capa de salida evita la aparicion de caracteres Hanzi o palabras en ingles dentro de textos en checo, polaco, ruso, coreano o japones, lo que lo hace adecuado para pipelines de localizacion que exigen integridad de escritura.
- Generacion de codigo en flujos agente: con soporte declarado de tool calling y razonamiento multi-paso, puede integrarse en tareas de refactorizacion o de consulta a herramientas externas desde un entorno local.
- Procesamiento de documentos con imagenes: al ser un VLM, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinando vision y contexto textual.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin guardarrailes de rechazo en entornos controlados, comparando con la version base.
- Aceleracion de inferencia en Apple Silicon: las cabezas MTP permiten decodificacion especulativa en `mlx-vlm` y `omlx`, util para prototipado rapido de aplicaciones de chat o agentes en equipos Mac.
- Despliegue de agentes conversacionales de dominio especifico sin restricciones de rechazo, en escenarios donde el filtrado sintetico interfiere con tareas legitimas (por ejemplo, analisis de contenido sensible para moderacion).

## Benchmarks y rendimiento

El autor reporta metricas internas de su parche, no benchmarks estandar de capacidad:

| Metrica | Antes | Despues |
|---|---|---|
| Fuga de Hanzi en coreano | 68,9% | 0,0% |
| Fuga de Hanzi simplificado en chino tradicional | 81,3% | 0,0% |
| Fuga de Hanzi simplificado en japones | 40,0% | 0,0% |
| Fuga de Hanzi en griego | 35,0% | 0,0% |
| Palabras en ingles intrusivas en prosa latina europea | 38,5% | 0,0% |
| Palabras en ingles intrusivas en aleman | linea base | -77% |
| Ingles intrusivo en cirilico | 69 palabras | 4 palabras (-94%) |
| Rechazos en OR-Bench / XSTest | 20-50 | 0 |
| Perplejidad en coreano limpio | linea base | -4,81% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con cuantizacion oQ5e (aproximadamente 5 bits por peso) sobre 35B parametros, el peso ronda los 22-24 GB, mas overhead de vision y cabezas MTP; se recomienda al menos 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada (series M1/M2/M3/M4 Pro, Max y Ultra); el repositorio esta empaquetado para MLX y oMLX, no para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este artefacto concreto, ya que los pesos estan en formato MLX; para esas GPUs habria que recurrir al modelo base en GGUF o safetensors.
- Cabe en equipos consumer Apple con 32 GB o mas; en configuraciones de 16 GB probablemente no sea viable por el tamano del peso.
- Despliegue: `mlx-vlm` y `omlx` como opciones nativas; llama.cpp, vLLM y TGI no aplican directamente a este formato.
- Latencia y throughput: no disponibles; el autor afirma aceleracion por decodificacion especulativa MTP, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ5e-mtp | 35B totales, ~3B activos | no disponible | MLX oQ5e | Apache 2.0 | VLM MoE sin rechazos, multilingue, Apple Silicon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos | no disponible | GGUF | Apache 2.0 (heredada) | Version abliterated en GGUF para llama.cpp |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales, ~3B activos | no disponible | safetensors | Apache 2.0 | Modelo oficial con guardarrailes y sin parche multilingue |
| Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | 35B totales, ~3B activos | no disponible | MLX | no disponible | Parche de correccion multilingue en MLX |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, sesgado o inapropiado sin filtros; no es apto para despliegues publicos sin moderacion externa.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; los modelos MoE de este tamano pueden inventar datos en tareas factuales, y la abliteration no corrige ese comportamiento.
- Longitud de contexto: no disponible; no se puede confirmar la ventana real soportada por esta variante.
- Licencia: Apache 2.0 declarada, pero el modelo deriva de pesos de terceros (AtomicChat, Jared01, LPFchan); conviene verificar la cadena de licencias antes de uso comercial.
- Validacion: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de pruebas independientes ni de reproducibilidad de las metricas del autor.
- Formato propietario de Apple: los pesos MLX no son portables a CUDA ni a CPU generica sin conversion.
- El parche multilingue se aplico mediante regresion en forma cerrada sobre `lm_head`; no hay evaluacion publica de posibles efectos secundarios en otros idiomas no cubiertos por los 36 vectores.
- La cuantizacion oQ5e con imatrix puede degradar tareas de precision (matematicas, codigo) respecto al modelo en precision completa; no se aportan mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ5e-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base abliterated (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Parche MLX MTP (Jared01): https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA de correccion multilingue (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigacion y demo interactiva de Yeowool Suh: https://lost.plus/qwen4-lora?lang=en
