# kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF

## Resumen

Particle-Muse-Glimmer-1.5-30B-Q3_K_M es una cuantización GGUF en formato Q3_K_M del modelo base Muse-Glimmer-1.5-30B de meta-models, publicada por kineticforge. El modelo original es un transformer de aproximadamente 27.850 millones de parámetros (unos 30B nominales) orientado a generación de texto conversacional, con soporte para modo de razonamiento ("thinking") y una ventana de contexto de 65.536 tokens según la configuración de referencia del autor de la cuantización.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~28B parámetros en una única GPU de consumo (RTX 5090) con un archivo de 13,68 GB, manteniendo 156 matrices en 4 o 5 bits en lugar de 3 bits respecto a la variante Q3_K_S. Está pensada para despliegues locales con llama.cpp, con API compatible con OpenAI en el puerto 8080 y una licencia Apache 2.0 heredada del modelo base.

La cuantización se generó directamente desde la conversión BF16 fijada de ggml-org con llama.cpp b12977, sin fine-tuning posterior. El repositorio incluye además la variante Q3_K_S (12,51 GB) y datos de verificación de memoria y velocidad en RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible en la información proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (asignación usada en las pruebas del autor); 8.192 tokens en el comando de ejemplo |
| Tipos de cuantizacion | Q3_K_M (esta build); Q3_K_S disponible en otro repo; referencia Meta INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con política de uso de Meta adicional) |
| Formato de pesos | GGUF (single file, 13,68 GB) |

Detalle de la mezcla de cuantización de esta build: 261 tensores Q3_K, 151 Q4_K, 5 Q5_K, 1 Q6_K y 313 tensores en F32.

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de meta-models, un transformer de ~27,85B parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación es puramente de cuantización: kineticforge convirtió el BF16 fijado de ggml-org con llama.cpp b12977 sin fine-tuning, asignando 4 o 5 bits a 156 matrices que la variante Q3_K_S almacena a 3 bits. El modelo soporta modo de razonamiento configurable mediante `reasoning_effort` (valores como "high") en la plantilla de chat, con etiquetas think que comparten la ventana de contexto con el prompt y la respuesta. También existe un proyector de visión y un asistente DFlash como componentes separados, no incluidos en este GGUF de texto.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Modo de razonamiento ("thinking") configurable por `reasoning_effort`, con etiquetas think dentro del contexto.
- Razonamiento de varios pasos y respuestas extendidas (el autor limita a 10.000 tokens de salida incluyendo el razonamiento en sus pruebas).
- Capacidades de visión disponibles en el modelo base mediante un proyector separado, no incluido ni probado en esta build.
- Asistente DFlash disponible como componente separado en el ecosistema del modelo base.
- Soporte de API compatible con OpenAI mediante `llama-server` en `/v1`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling: no se menciona soporte explícito en la información proporcionada; las pruebas del autor se realizaron sin herramientas.

## Casos de uso

- Asistente conversacional local: el modelo puede atender conversaciones multi-turno con hasta 65.536 tokens de contexto en una RTX 5090, suficiente para sesiones largas con historial extenso y modo de razonamiento activado.
- Razonamiento complejo en estación de trabajo: con `reasoning_effort` en "high" y una ventana de 65K, es adecuado para tareas de análisis que requieren cadenas de pensamiento largas antes de la respuesta final.
- Despliegue en entornos con privacidad de datos: al ejecutarse íntegramente en local con llama.cpp y sin dependencias de API externas, encaja en escenarios donde los datos no pueden salir de la máquina.
- Prototipado de aplicaciones con API OpenAI-compatible: el servidor `llama-server` expone `/v1`, lo que permite sustituir clientes que ya usan la API de OpenAI sin reescribir el código.
- Evaluación comparativa de cuantizaciones: útil para equipos que quieren medir el compromiso calidad/memoria entre Q3_K_S, Q3_K_M y Meta INT4 en su propio hardware antes de fijar una build en producción.
- Generación de código y comprobaciones estructuradas: el autor verificó salidas de probabilidad, Python y JSON con las tres builds, lo que indica un uso razonable para generación de fragmentos de código y respuestas en formato JSON en pipelines locales.
- Investigación sobre cuantización de modelos de ~30B: el repositorio publica los prompts, checks y hashes SHA-256, lo que facilita reproducir las mediciones de VRAM y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que su prueba es demasiado corta para clasificar precisión o predecir velocidad cotidiana.

Sí se publican mediciones de memoria y velocidad en una RTX 5090 con asignación de 65.536 tokens, prompts cortos, `reasoning_effort` alto, cachés K/V en FP16, flash attention, un slot y límite de 10.000 tokens de salida:

| Build | Archivo | Uso pico de GPU | Decode tok/s | Tokens generados | Tiempo para 3 peticiones |
|---|---:|---:|---:|---:|---:|
| Q3_K_S | 12,51 GB | 13,96 GiB | 96,6 | 3.017 | 31,5 s |
| Q3_K_M | 13,68 GB | 15,05 GiB | 89,6 | 2.685 | 30,3 s |
| Meta INT4 | 15,69 GB | 16,75 GiB | 80,4 | 2.800 | 35,1 s |

Las tres builds pasaron las mismas comprobaciones de probabilidad, Python y JSON. El uso pico de GPU incluye el escritorio y otros procesos en segundo plano; el tiempo por petición incluye procesamiento del prompt y generación, excluyendo la carga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,05 GiB de uso pico de GPU en RTX 5090 con contexto de 65.536 tokens y cachés K/V en FP16 (incluye escritorio y procesos en segundo plano). La variante Q3_K_S usa 13,96 GiB.
- GPU recomendadas: RTX 5090 validada por el autor; cualquier GPU con al menos ~16 GB de VRAM efectiva debería poder cargar la build con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 5090 con margen; en GPUs de 16 GB (por ejemplo RTX 4080/4090) habría que reducir la ventana de contexto o usar la variante Q3_K_S.
- Opciones de despliegue: llama.cpp (probado con b12977), `llama-server` con API OpenAI-compatible, y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio) siempre que soporte Muse Glimmer.
- Latencia y throughput estimados: 89,6 tok/s de decode en Q3_K_M y 96,6 tok/s en Q3_K_S sobre RTX 5090 con la configuración descrita; 30,3 s para tres peticiones en Q3_K_M.
- Comando de referencia del autor: `llama-server -hf kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF -hff Particle-Muse-Glimmer-1.5-30B-Q3_K_M.gguf --host 127.0.0.1 --port 8080 -ngl 999 -fa on -np 1 -c 8192 --jinja --chat-template-kwargs '{"reasoning_effort":"high"}'`.
- Parámetros de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 64, min-p 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido (RTX 5090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q3_K_M (esta build) | ~27,85B | 65.536 tokens (config. de prueba) | 89,6 tok/s, 15,05 GiB pico | Apache 2.0 | GGUF en HF |
| Q3_K_S (misma familia) | ~27,85B | 65.536 tokens (config. de prueba) | 96,6 tok/s, 13,96 GiB pico | Apache 2.0 | GGUF en HF |
| Meta INT4 (oficial) | ~27,85B | 65.536 tokens (config. de prueba) | 80,4 tok/s, 16,75 GiB pico | Apache 2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B BF16 (base) | ~27,85B | No disponible | No disponible | Apache 2.0 | BF16 en HF |

No se dispone de datos de benchmarks de precisión que permitan comparar la calidad entre estas builds ni frente a modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo base de Meta, cabe esperar los sesgos habituales de modelos entrenados con datos web, pero no hay documentación específica en esta ficha.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento con etiquetas think no elimina el riesgo de afirmaciones incorrectas.
- Limitaciones de contexto: las etiquetas think y la respuesta comparten la ventana de contexto con el prompt; con `reasoning_effort` alto y prompts largos, el espacio efectivo para la respuesta se reduce. El ejemplo usa 8.192 tokens de contexto, muy por debajo del máximo de 65.536.
- Restricciones de licencia: Apache 2.0 para el modelo, pero el repositorio incluye además una política de uso de Meta (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial en producción.
- Componentes no incluidos: el proyector de visión y el asistente DFlash son archivos separados y no han sido probados con esta build; esta descarga es solo de texto.
- Compatibilidad de runtime: requiere una build de llama.cpp con soporte para Muse Glimmer (probado con b12977); versiones anteriores pueden fallar al cargar la plantilla o el modo de razonamiento.
- Validación limitada: las pruebas del autor son una ejecución corta con tres peticiones, insuficiente para garantizar calidad o velocidad en producción.
- Tool calling: no se documenta soporte en la información disponible; las pruebas se hicieron sin herramientas.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF
- Descarga directa del GGUF: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF/resolve/main/Particle-Muse-Glimmer-1.5-30B-Q3_K_M.gguf?download=true
- Variante Q3_K_S: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Conversión BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa
- Build GGUF oficial de Meta (INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Prompts y comprobaciones: Q3_K_M-checks.json (en el repositorio)
- Hashes SHA-256: SHA256SUMS (en el repositorio)
