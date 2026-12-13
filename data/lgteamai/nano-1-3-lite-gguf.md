# LGTEAMai/Nano-1.3-Lite-GGUF

## Resumen

Nano 1.3 Lite es un modelo de lenguaje base compacto y bilingüe (inglés y ruso) desarrollado por LGTEAMai, con 109,7 millones de parámetros. Esta ficha corresponde a su publicación en formato GGUF, pensada para su uso con llama.cpp y otros runtimes compatibles. El modelo no está afinado para instrucciones ni para conversación: es un modelo de completado de texto puro, sin plantilla de chat, que continúa el texto que se le proporciona.

El modelo resuelve el caso de uso de completado de texto ligero en entornos con recursos muy limitados, como portátiles, CPU o dispositivos embebidos. Con un tamaño de repositorio de 0,7 GB y archivos que van desde 100 MB (Q4_K_M) hasta 223 MB (F16), es viable ejecutarlo en hardware modesto con velocidades de cientos de tokens por segundo en CPU.

La relevancia de esta publicación está en la documentación rigurosa de las cuantizaciones: el autor incluye perplejidad medida para cada archivo, verificación del tokenizador y comprobaciones de salida frente al modelo original en safetensors. La longitud de contexto declarada es de 4.096 tokens, aunque el modelo se entrenó con secuencias de 2.048 y degrada notablemente más allá de unos 4.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de lenguaje) |
| Parametros totales | 109.659.648 (109,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens declarados; entrenado con 2.048; degrada más allá de ~4.000 |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés y ruso |
| Licencia | MIT |
| Formato de pesos | GGUF (origen en safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo base, con un tamaño oculto (hidden size) de 896. Este detalle es relevante para las cuantizaciones: al no ser 896 divisible por 256, llama.cpp no puede aplicar los formatos k-quant a la mayoría de los tensores y recurre a formatos legacy de 5 y 8 bits. Además, aproximadamente la mitad de los parámetros corresponden a la matriz de embeddings del tokenizador, lo que limita la reducción de tamaño entre cuantizaciones.

El tokenizador es un BPE a nivel de byte con vocabulario propio. La matriz de salida está atada (tied) y se almacena una sola vez en el release en safetensors. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el autor no los detalla en la model card. El proceso de conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (commit `d998c67`) para F16 y Q8_0, y con el cuantizador incluido en `llama-cpp-python` 0.3.36 para el resto. El autor verificó que los ids del tokenizador coinciden con los de Hugging Face en 12 cadenas de prueba y que la decodificación greedy coincide con el modelo en fp32 en los primeros 40 caracteres para 4/4 prompts con F16 y 3/4 con Q8_0.

## Capacidades

- Completado de texto en inglés y ruso: continúa un texto dado de forma fluida.
- Generación de texto libre sin modo conversacional ni seguimiento de instrucciones.
- No dispone de plantilla de chat: no debe usarse en modo conversación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a inglés y ruso.

## Casos de uso

- Completado de texto en local para prototipos: el modelo puede generar continuaciones de frases o párrafos en una CPU de portátil a unos 340 tokens por segundo con Q8_0, lo que lo hace adecuado para demos y pruebas de concepto sin GPU.
- Generación de texto en dispositivos embebidos o de bajos recursos: con archivos de 100 a 120 MB, cabe en entornos con restricciones severas de memoria y almacenamiento.
- Autocompletado de texto en editores o formularios: dado un prefijo, el modelo continúa el texto; útil para sugerencias de redacción simples en inglés o ruso.
- Generación de texto sintético para pruebas de pipelines: permite producir texto de relleno o corpus de prueba en inglés y ruso sin depender de servicios externos.
- Experimentación educativa con modelos de lenguaje: su tamaño reducido y la documentación de cuantizaciones lo hacen útil para estudiar el efecto de la cuantización sobre la perplejidad.
- Procesamiento por lotes de completados cortos: con un throughput de aproximadamente 3.000 tokens por segundo en el procesamiento del prompt, es viable para tareas de completado masivo de baja exigencia.
- Filtrado o clasificación por perplejidad: el modelo puede emplearse para puntuar la probabilidad de secuencias de texto en inglés o ruso, por ejemplo para detectar texto anómalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica perplejidad por cuantización sobre una muestra fija de 319 KB de texto en inglés y ruso (100 ventanas de 512 tokens, puntuando la segunda mitad de cada ventana):

| Archivo | Cuantizacion | Tamano | Perplejidad | Notas |
|---|---|---|---|---|
| Nano-1.3-Lite-F16.gguf | 16-bit float | 223 MB | 33,75 | Referencia, sin pérdida |
| Nano-1.3-Lite-Q8_0.gguf | 8-bit | 120 MB | 33,78 | Recomendado (+0,1 %) |
| Nano-1.3-Lite-Q6_K.gguf | 6-bit | 117 MB | 33,80 | Prácticamente sin pérdida (+0,2 %) |
| Nano-1.3-Lite-Q5_K_M.gguf | 5-bit | 104 MB | 34,24 | Pérdida pequeña (+1,4 %) |
| Nano-1.3-Lite-Q4_K_M.gguf | 4-bit | 100 MB | 34,49 | El más pequeño (+2,2 %) |

Velocidad medida por el autor en CPU de portátil con llama.cpp vía `llama-cpp-python`, decodificación greedy, lote de uno y 8 hilos (4 hilos entre paréntesis):

| Archivo | Tokens/s generación (8 hilos) | Tokens/s generación (4 hilos) |
|---|---|---|
| F16 | ~195 | ~180 |
| Q8_0 | ~340 | ~313 |
| Q4_K_M | ~400 | ~328 |

El procesamiento del prompt alcanza aproximadamente 3.000 tokens por segundo según las mediciones del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todos los formatos; los archivos ocupan entre 100 MB (Q4_K_M) y 223 MB (F16), más el overhead del runtime.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con al menos 1 GB de memoria libre puede ejecutarlo.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y también en CPU de portátil.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-no-cnv`), `llama-cpp-python`, y otros runtimes compatibles con GGUF. No se menciona soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: según el autor, unos 340 tokens/s con Q8_0 y 8 hilos en CPU de portátil, y unos 3.000 tokens/s de procesamiento de prompt. Dependen del hardware y del software.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos base de tamaño similar, pero no se han publicado métricas comparables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Nano-1.3-Lite | 109,7 M | 4.096 | MIT | GGUF / safetensors | Base, inglés y ruso, sin benchmarks publicados |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene conversaciones; no incluye plantilla de chat.
- Alucinación frecuente: el autor advierte que produce texto fluido pero con hechos a menudo incorrectos.
- Contexto efectivo limitado: entrenado con 2.048 tokens y degrada bruscamente más allá de unos 4.000, pese a declarar 4.096.
- La decodificación greedy tiende a entrar en bucles; se recomienda muestreo con temperatura 0,6, top-p 0,9, top-k 40 y penalización de repetición 1,1.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza un comportamiento adecuado en castellano.
- Las cuantizaciones inferiores a Q8_0 pierden calidad de forma medible (hasta +2,2 % de perplejidad en Q4_K_M) y no reducen el tamaño tanto como cabría esperar por la estructura del modelo.
- Licencia MIT: permite uso comercial, pero no se ofrece ninguna garantía sobre la calidad o veracidad de las salidas.
- No apto para producción en tareas que requieran precisión factual, razonamiento o seguimiento de instrucciones.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/LGTEAMai/Nano-1.3-Lite-GGUF
- Modelo base en safetensors: https://huggingface.co/LGTEAMai/Nano-1.3-Lite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://lgteamai.xyz
