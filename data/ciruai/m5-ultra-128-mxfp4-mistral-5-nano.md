# ciruai/M5-Ultra-128-MXFP4-Mistral-5-Nano

## Resumen

M5-Ultra-128-MXFP4-Mistral-5-Nano es una conversión y empaquetado del modelo Mistral 5 Nano de Mistral AI, publicado por el usuario ciruai bajo la licencia Mistral 5 Ecosystem Open-Weight License. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos por token, pensado para generación de texto y llamadas a herramientas con una ventana de contexto de 1.048.576 tokens.

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta publicación preserva los ficheros MXFP4 originales de los expertos, con capas densas y cabeza de salida en 8 bits y caché de atención en BF16. La distribución está orientada a ejecución local en Apple Silicon (concretamente M5 Ultra con macOS 27.2 o superior y Metal 4.1) mediante el runtime propietario Ciru RCS for Mac 0.2.0-beta.39 o posterior.

Su relevancia radica en combinar un contexto de un millón de tokens con una huella de memoria residente de 71,1 GiB y una velocidad de generación de 146,9 tokens/s en un único M5 Ultra de 512 GiB, lo que permite ejecutar un modelo de escala 95B en hardware de escritorio con cuantización MXFP4 y decodificación con predicción multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; expertos en MXFP4, capas densas y cabeza de salida en 8 bits, caché de atención en BF16 |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos); 8 bits en capas densas y cabeza de salida; BF16 en caché de atención |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | 4 ficheros de pesos consolidados + `params.json`, `tekken.json`, índice consolidado y `SHA256SUMS` (formato del runtime Ciru RCS; no se indica GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste computacional por token a pesar de la escala del checkpoint. Los ficheros de expertos se mantienen en formato MXFP4 (punto flotante de 4 bits con escala compartida), mientras que las capas densas y la cabeza de salida se sirven en 8 bits y la caché de atención en BF16. El runtime emplea predicción multi-token (multi-token prediction) para acelerar la decodificación en modo single-stream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales de entrenamiento más allá de lo indicado en la model card. La publicación es una conversión del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, no un entrenamiento nuevo: Ciru preserva los ficheros MXFP4 originales de los expertos. La fidelidad del runtime se midió comparando predicciones de siguiente token en 1.070 posiciones fijas frente al original (expertos MXFP4 con capas densas BF16), obteniendo una coincidencia de la predicción top del 91,78%, presencia de la top original en el top-10 del 99,44% y una divergencia KL media de 0,06516 nats. La propia model card advierte de que estas métricas miden la fidelidad del runtime, no la precisión de las respuestas.

## Capacidades

- Generación de texto en modo chat, con presets de razonamiento (Balanced, Fast chat, Reasoning) que ajustan el nivel de razonamiento y el límite de salida.
- Modo de razonamiento configurable: alto (Balanced), bajo (Fast chat) y máximo (Reasoning), con etiquetas think gestionadas por el runtime.
- Llamadas a herramientas (tool calls): la edición Ciru RCS 0.2.0-beta.39 sirve texto y tool calls mediante API compatible con `/v1/chat/completions`.
- Contexto de 1.048.576 tokens compartido entre entrada, razonamiento y respuesta final, apto para historiales de proyecto extensos.
- Decodificación con predicción multi-token para turnos cortos y frecuentes.
- Soporte de hasta ocho peticiones concurrentes compartiendo el pool de caché.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de edición de código en local: con 1M de tokens de contexto puede mantener el historial completo de un proyecto y aplicar ediciones rápidas e interactivas en turnos cortos, aprovechando los 146,9 tokens/s de generación en un M5 Ultra.
- Herramientas interactivas de línea de comandos: el soporte de tool calls y la API local en `127.0.0.1:18753/v1/chat/completions` permiten integrar el modelo en utilidades de desarrollo que invocan funciones y devuelven JSON estructurado.
- Resumen y planificación sobre documentos largos: el preset Balanced con razonamiento alto y 1M de contexto sirve para resumir repositorios, actas o especificaciones completas sin trocear el contenido.
- Generación de JSON y salidas estructuradas: los benchmarks internos de Ciru incluyen prompts de JSON, y el modelo puede usarse en pipelines que requieren respuestas parseables.
- Atención al cliente o asistentes multi-turno: la ventana de 1M tokens y el pool de caché compartido para hasta ocho peticiones permiten conversaciones largas con varios usuarios simultáneos en un único equipo.
- Prototipado e investigación en Apple Silicon: investigadores que necesitan evaluar un MoE de 95B en hardware de escritorio pueden ejecutarlo con 71,1 GiB de memoria residente en un M5 Ultra de 512 GiB (el tier de 128 GB es solo un objetivo declarado).
- Automatización de tareas de razonamiento intensivo: el preset Reasoning con razonamiento máximo y límite de salida de 262.144 tokens encaja en tareas de análisis paso a paso.

## Benchmarks y rendimiento

Métricas medidas por Ciru el 19 de diciembre de 2026 en un M5 Ultra de 512 GiB con Metal 4.1, 256 tokens generados por prueba, cuatro prompts (código, resumen, planificación y JSON), tres semillas, razonamiento alto, temperatura 1,0, top-p 1,0 y min-p 0,005:

| Metrica | Valor |
|---|---|
| Generacion single-stream con prediccion multi-token | 146,9 tokens/s |
| Tiempo mediano hasta el primer token (prompts cortos) | 130 ms |
| Procesamiento de prompt (2.048 tokens) | 5.466 tokens/s |
| Memoria residente tras la carga | 71,1 GiB |
| Coincidencia de la prediccion top con el original | 91,78% |
| Prediccion top del original dentro del top-10 de este build | 99,44% |
| Divergencia KL media frente al original | 0,06516 nats |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores miden rendimiento y fidelidad del runtime, no precisión de las respuestas.

## Requisitos de hardware

- Memoria residente: 71,1 GiB tras la carga; el tamaño del repositorio es de 63,3 GB más espacio para la aplicación y cachés.
- Hardware objetivo: Apple M5 Ultra con macOS 27.2 o superior y Metal 4.1; las mediciones se realizaron en una configuración de 512 GiB. El tier de 128 GB se declara como objetivo, no como configuración medida.
- GPU: no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para GPUs de consumo; el empaquetado está etiquetado como `apple-silicon`.
- Despliegue: Ciru RCS for Mac 0.2.0-beta.39 o posterior, que expone una API local compatible con `/v1/chat/completions` en el puerto 18753. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 130 ms de mediana hasta el primer token, 5.466 tokens/s de procesamiento de prompt a 2.048 tokens y 146,9 tokens/s de generación single-stream con predicción multi-token.
- Concurrencia: hasta ocho peticiones comparten el pool de caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| M5-Ultra-128-MXFP4-Mistral-5-Nano (este) | 95,2B totales / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Ciru RCS para Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | no disponible | Hugging Face (checkpoint original) |
| Otros modelos de la familia Mistral 5 | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- El modelo está empaquetado específicamente para Apple Silicon y el runtime Ciru RCS for Mac; no hay constancia de formatos alternativos (GGUF, safetensors) ni de soporte para otras plataformas de inferencia.
- Las métricas de fidelidad (91,78% de coincidencia top, KL de 0,06516 nats) miden la fidelidad del runtime frente al checkpoint original, no la precisión de las respuestas; no deben interpretarse como indicadores de calidad.
- El tier de 128 GB es un objetivo declarado y no ha sido medido; las cifras publicadas corresponden a una máquina de 512 GiB.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y remite a `LICENSE.md`; deben revisarse sus términos y excepciones antes de cualquier uso comercial.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El contexto de 1.048.576 tokens es compartido entre entrada, razonamiento y respuesta final, por lo que el espacio efectivo para la respuesta se reduce con entradas largas.
- El repositorio registra 1 descarga y 0 likes en el momento de la consulta, y la publicación es una conversión de terceros (ciruai) y no un lanzamiento oficial de Mistral AI.
- La fecha de creación del repositorio (18 de diciembre de 2026) y las mediciones (19 de diciembre de 2026) son las indicadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-128-MXFP4-Mistral-5-Nano
- Ficheros y checksums: https://huggingface.co/ciruai/M5-Ultra-128-MXFP4-Mistral-5-Nano/tree/main
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Comparativa de la familia: https://rcs.ciru.ai/mistral-5
- Mediciones: https://rcs.ciru.ai/mistral-5/measurements.json
