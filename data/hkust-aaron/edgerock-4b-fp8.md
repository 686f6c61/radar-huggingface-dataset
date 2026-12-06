# hkust-aaron/EdgeRock-4B-FP8

## Resumen

EdgeRock-4B-FP8 es una version cuantizada en FP8 del modelo EdgeRock-4B desarrollado por Rock Matrix (publicada en Hugging Face por el usuario hkust-aaron). Se trata de un modelo de generacion de texto de 4.578 millones de parametros que implementa una arquitectura de memoria constante: segun el autor, mantiene estado recurrente, atencion local y Rock Memory Anchors (RMA), de modo que el historial persistente ocupa una capacidad fija a medida que crece el contexto. Esta orientacion lo diferencia de los transformers densos convencionales, cuyo coste de memoria de cache crece linealmente con la longitud de la secuencia.

La relevancia de esta release es practica: reduce el paquete de pesos de 8.527 GiB (BF16) a 5.208 GiB mediante cuantizacion por bloques de 128 x 128 en FP8 E4M3 con activaciones dinamicas FP8, manteniendo intactos los pesos de RMA, las compuertas recurrentes, el head de embeddings atado y los ajustes de capacidad de cache. La model card reporta una variacion minima en la NLL de validacion (0.9892 en BF16 frente a 0.9932 en FP8) y cero cambio maximo de logits tras guardar y recargar.

El modelo esta pensado para generacion de texto conversacional con contexto largo y coste de memoria acotado, e incluye soporte de tool calling y modo de razonamiento con etiquetas think. La licencia es propietaria (EdgeRock Model License 1.0), lo que condiciona su uso comercial, y la ejecucion en FP8 exige GPU NVIDIA con compute capability 9.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con estado recurrente, atencion local y Rock Memory Anchors (RMA); implementacion basada en Qwen3.5 |
| Parametros totales | 4.578.061.568 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (validado con prompts de hasta 10.462 tokens de entrada) |
| Tipos de cuantizacion | FP8 E4M3 por bloques de 128 x 128 con activaciones FP8 dinamicas (cuantizacion de precision mixta) |
| Idiomas soportados | no disponible (la model card incluye una prueba de traduccion chino-ingles) |
| Licencia | EdgeRock Model License 1.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | safetensors (transformers, custom_code); no es GGUF ni Ollama |

## Arquitectura y entrenamiento

EdgeRock-4B emplea una arquitectura que el autor describe como de memoria constante para razonamiento de largo recorrido. Combina estado recurrente, atencion local y Rock Memory Anchors (RMA), un mecanismo que mantiene el historial persistente a capacidad fija en lugar de crecer con el contexto. La implementacion se apoya en la version de Qwen3.5 incluida en el wheel de Transformers fijado por el repositorio, y requiere trust_remote_code y codigo personalizado para cargar.

Esta release concreta es una cuantizacion, no un reentrenamiento. Las matrices grandes de proyeccion y MLP se convierten a FP8 E4M3 en bloques de 128 x 128; los pesos de RMA, las compuertas recurrentes pequenas, el head de embeddings/output atado, la capacidad de cache y los ajustes de estado recurrente conservan los valores del modelo fuente (congelado en el commit a6a53a5573f1). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (apply_chat_template).
- Razonamiento con modo thinking: las respuestas deben cerrar la seccion de razonamiento (etiquetas think) antes de llegar a EOS, segun el protocolo de validacion del autor.
- Aritmetica y resolucion de problemas tipo GSM8K: la model card reporta 15/16 respuestas correctas en una muestra de 16 filas del test.
- Recuperacion de identificadores y actualizacion de memoria en contextos de aproximadamente 2K, 8K, 9.664 y 10.462 tokens.
- Traduccion chino-ingles (incluida como comprobacion en validation.json).
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales: el frontend visual existe en el repositorio original, pero este paquete cuantizado solo valida inferencia de texto y no incluye ni valida dicho frontend.
- Idiomas: no disponible; la model card esta redactada en ingles y chino, lo que sugiere cobertura al menos de ambos.

## Casos de uso

- Asistentes conversacionales de sesion larga: el estado recurrente y las RMA mantienen el historial a capacidad fija, lo que permite conversaciones prolongadas sin que la memoria de cache crezca de forma lineal con el numero de turnos.
- Procesamiento de documentos extensos con preguntas encadenadas: la validacion con entradas de hasta 10.462 tokens y pruebas de recuperacion de identificadores respalda tareas de lectura y localizacion de datos en textos largos.
- Razonamiento aritmetico y problemas de varios pasos: el modo thinking y los resultados reportados en GSM8K lo hacen adecuado para calculo guiado y explicacion de pasos intermedios.
- Traduccion tecnica chino-ingles: la comprobacion de traduccion incluida en la validacion permite usarlo en pipelines bilingues de documentacion.
- Despliegue en servidores con VRAM limitada: el paquete FP8 de 5.208 GiB reduce el footprint frente al BF16 de 8.527 GiB, util para servir el modelo en una unica GPU de 24 GB o superior con margen para cache.
- Prototipado e investigacion sobre memoria constante: su combinacion de estado recurrente, atencion local y RMA lo convierte en una base para experimentos de eficiencia en generacion de largo recorrido.
- Integracion en entornos Transformers existentes: al cargarse con AutoModelForCausalLM y configuracion de cuantizacion embebida en config.json, se integra sin una segunda pasada de cuantizacion.

## Benchmarks y rendimiento

La model card no presenta resultados completos de benchmarks para los pesos cuantizados; solo incluye comprobaciones de conversion y una prueba de generacion acotada. Se reproducen a continuacion tal como se publican.

| Prueba | Fuente BF16 | EdgeRock-4B-FP8 |
|---|---:|---:|
| Ficheros de pesos | 8.527 GiB | 5.208 GiB |
| NLL con teacher forcing en 32 ejemplos de test GSM8K | 0.9892 | 0.9932 |
| Cambio maximo de logits tras guardar y recargar | — | 0 |
| Respuestas correctas en filas 32-47 de GSM8K (greedy, 4.096 tokens) | 15/16 | 15/16 |
| Comprobaciones de actualizacion de memoria y desambiguacion de claves (9.664 y 10.462 tokens) | 2/2 | 2/2 |

Ademas, se verificaron 168 tensores protegidos bit a bit contra el modelo fuente, y pasaron tres comprobaciones aritmeticas y dos de recuperacion de identificadores. El autor advierte que la NLL es una comprobacion de conversion, no una precision de GSM8K, y que no se han remedido la precision completa en benchmarks ni el throughput de servicio optimizado.

## Requisitos de hardware

- VRAM estimada: el paquete de pesos ocupa 5.208 GiB; con overhead de activaciones, cache y contexto conviene prever al menos 8-12 GB en funcion de la longitud de secuencia.
- GPU obligatoria para FP8: NVIDIA con compute capability 9.0 o superior (arquitecturas Hopper o Blackwell, como H100 o B200). No funciona en tarjetas anteriores solo por FP8.
- GPU consumer: las RTX 4090 (compute capability 8.9) no cumplen el requisito 9.0 para la ruta FP8; en consumer solo cabria esperar soporte en generaciones posteriores compatibles.
- Despliegue: ruta validada con Transformers y kernels finegrained-FP8 (Triton; el autor desactiva DeepGEMM con finegrained_fp8._deepgemm_available = False). No es compatible con GGUF, llama.cpp ni Ollama.
- Instalacion: requiere entorno Python limpio, requirements.txt del repositorio y trust_remote_code=True; la primera ejecucion descarga el kernel finegrained-FP8 desde Hugging Face.
- Latencia y throughput: no disponibles; el autor indica que el throughput de servicio optimizado no se ha remedido para estos pesos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparacion se limita a las cifras del propio modelo frente a su fuente BF16.

| Modelo | Parametros | Contexto | Pesos | Licencia | Formato |
|---|---|---|---|---|---|
| EdgeRock-4B-FP8 | 4.578 M | no disponible | 5.208 GiB | EdgeRock Model License 1.0 | safetensors FP8 |
| EdgeRock-4B (BF16) | 4.578 M | no disponible | 8.527 GiB | EdgeRock Model License 1.0 | safetensors BF16 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria: los pesos se rigen por la EdgeRock Model License 1.0, no por una licencia open source; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- Requisito de hardware restrictivo: la ejecucion FP8 exige compute capability 9.0 o superior, lo que excluye la mayoria de GPU consumer y de generaciones anteriores.
- Precision no remedida: la model card reconoce que la precision completa en benchmarks y el throughput optimizado no se han vuelto a medir para estos pesos; las pruebas publicadas son muestras pequenas (16 ejemplos) que no garantizan precision invariante.
- Sin frontend multimodal: el paquete solo valida inferencia de texto y no incluye ni valida el frontend visual del modelo original.
- Riesgo de alucinacion: no hay datos especificos publicados; como en cualquier modelo generativo, debe validarse la salida en produccion.
- Sesgos e idiomas: no disponible; no se documentan evaluaciones de sesgo ni la lista completa de idiomas soportados.
- Contexto maximo: no se declara una longitud de contexto oficial; las pruebas llegan a 10.462 tokens de entrada, por lo que no debe asumirse una ventana mayor sin verificacion.
- Dependencia de codigo personalizado: requiere trust_remote_code y una version fijada de Transformers con la implementacion de Qwen3.5, lo que complica la reproducibilidad a largo plazo.
- No compatible con GGUF, llama.cpp ni Ollama; el despliegue esta limitado a la ruta Transformers validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hkust-aaron/EdgeRock-4B-FP8
- Modelo original: https://huggingface.co/rockmatrix-ai/EdgeRock
- Repositorio GitHub: https://github.com/rockmatrix-ai/EdgeRock
- Directorio de modelos: https://github.com/rockmatrix-ai/EdgeRock#model-directory
- Whitepaper (ingles): https://rockmatrix.ai/documents/rock-matrix-whitepaper-en.pdf
- Whitepaper (chino): https://rockmatrix.ai/documents/rock-matrix-whitepaper-zh.pdf
- Copias del whitepaper en GitHub: https://github.com/rockmatrix-ai/EdgeRock/tree/main/docs/whitepaper
- Sitio web: https://rockmatrix.ai
- Paper referenciado (arXiv 2610.10118): no disponible como enlace directo en la informacion proporcionada
- validation.json: incluido en el repositorio del modelo en Hugging Face
