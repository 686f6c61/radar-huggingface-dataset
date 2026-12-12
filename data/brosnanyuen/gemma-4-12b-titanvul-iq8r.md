# brosnanyuen/gemma-4-12B-titanvul-iq8r

## Resumen

gemma-4-12B-titanvul-iq8r es un artefacto de inferencia publicado por el usuario brosnanyuen sobre el modelo base google/gemma-4-12B-it (11,96 mil millones de parametros, arquitectura Gemma4Unified). Se trata del ajuste fino LoRA del autor (gemma-4-12B-titanvul-lora) fusionado con su base y reempaquetado como contenedor Radiance `.rad` en 8 bits con codigos int8 rotados mediante Hadamard (formato IQ8R). El objetivo del modelo es la deteccion de vulnerabilidades en codigo (clasificacion binaria vulnerable/no vulnerable) dentro del benchmark BenchVul y del conjunto TitanVul.

La relevancia de esta ficha no reside en el modelo en si, sino en el formato de despliegue: Radiance es un servidor de inferencia C++20/HIP para GPU AMD, y este contenedor esta pensado para ejecutarse sobre ROCm (probado en gfx1201, Radeon AI PRO R9700). Con 14,3 GB de pesos frente a 24 GB en bf16, el autor reporta una aceleracion de 1,38x-1,41x en la propia pila Radiance y hasta 5,3x frente a PyTorch bf16 en el mismo hardware, sin perdida medible de MCC en el conjunto completo de 2.099 muestras.

No es un checkpoint de `transformers`: para PyTorch debe usarse el repositorio LoRA o la version fusionada en bf16. La licencia no esta declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4Unified (`gemma4`), 48 capas, atencion con dimension de cabeza global 512 y 1 cabeza KV global |
| Parametros totales | 11,96 mil millones (heredados de google/gemma-4-12B-it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun la model card); en la practica el autor limita a 50.432 tokens por VRAM |
| Tipos de cuantizacion | IQ8R: codigos int8 con rotacion Hadamard fwht128, escala bf16 por grupo de 128 en la dimension K, clamp simetrico, regla de busqueda de escala; conversion RTN sin datos de calibracion |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Contenedor Radiance `.rad` (14,3 GB); no compatible con `transformers`; pesos bf16 fusionados y LoRA disponibles en repositorios separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma4Unified del base google/gemma-4-12B-it: 48 capas con atencion global de dimension de cabeza 512 y una sola cabeza KV global (`num_global_key_value_heads: 1`), mientras que las capas 5, 11, ..., 47 usan `kv_dim=512` en lugar de 2048. El ajuste fino se realizo mediante LoRA con rango 16, alpha 32, dropout 0,05 y adaptadores sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` (la model card se interrumpe en este punto, por lo que no se detallan los modulos restantes). Los datos de entrenamiento son el split de entrenamiento de TitanVul: 65.802 muestras de funciones (32.947 vulnerables / 32.855 corregidas), agrupadas por repositorio y con 347 duplicados de BenchVul eliminados.

La innovacion tecnica destacable es el pipeline de cuantizacion para Radiance. Gemma4 rechaza pesos int8 planos en el momento de la declaracion y solo sirve bf16 o pesos rotados (IQR); este contenedor emplea la forma IQ8R de un solo nivel. La conversion se hizo con `rad-convert` y una receta incluida (`recipe.txt`), con redondeo al vecino mas cercano y busqueda de escala, sin leer datos de calibracion, lo que descarta sobreajuste del cuantizador al dataset. Un paso critico documentado por el autor es restaurar el `config.json` original tras `save_pretrained`, porque PEFT reescribe los campos `global_head_dim` y `num_global_key_value_heads` en un bloque `per_layer_config` que el plugin de Radiance no lee, provocando errores de extension en las vistas de escala (`attn_k.scale [512,30]` frente a `[2048,30]`).

## Capacidades

- Clasificacion binaria de vulnerabilidad en funciones de codigo mediante puntuacion de verosimilitud de secuencia de dos vias (`p = softmax([lp_Yes, lp_No])[0]`), con identificadores de token `Yes`=10784 y `No`=3771; no es generacion libre.
- Deteccion de vulnerabilidades en C/C++ y otros lenguajes presentes en TitanVul y BenchVul (la composicion exacta no se detalla).
- Generacion de texto y razonamiento heredados del base gemma-4-12B-it (capacidades del base no documentadas en esta model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo thinking, vision o audio no disponibles en la informacion proporcionada; el pipeline declarado es text-generation.

## Casos de uso

- Triaje de pull requests en CI/CD: el modelo puntua cada funcion modificada con una probabilidad de vulnerabilidad y permite bloquear el merge por encima de un umbral; el throughput medido de 9,59 muestras/s (4.449 tokens de prompt/s) en una R9700 hace viable analizar lotes de cientos de funciones por ejecucion.
- Escaneo de repositorios heredados: con contexto de hasta 50.432 tokens en la configuracion de referencia, se pueden agrupar varias funciones por peticion para reducir el coste de preprocesado en auditorias masivas.
- Priorizacion de hallazgos de SAST: usar la probabilidad del modelo como segunda senal sobre las alertas de un analizador estatico, reduciendo falsos positivos antes de la revision manual.
- Clasificacion por lotes en infraestructura AMD: al ser un contenedor Radiance sobre ROCm, encaja en granjas con GPU Radeon AI PRO R9700 donde no se dispone de CUDA, con 31,2 GiB por tarjeta de 32 GB (13,4 GiB de pesos y 16,2 GiB de cache KV).
- Servicio HTTP interno de scoring: el endpoint `/v1/completions` con `logprobs` entero permite integrar el modelo como microservicio de clasificacion en pipelines existentes sin reentrenar.
- Investigacion en deteccion de vulnerabilidades: sirve como linea base reproducible sobre BenchVul (MCC 0,7202, ROC-AUC 0,9204) para comparar tecnicas de cuantizacion o nuevos adaptadores LoRA.
- Despliegue con memoria reducida: con `--kv-cache-dtype i8` o bajando `--max-model-len` se puede ajustar la huella para servir en tarjetas con menos de 32 GB, a costa de contexto.

## Benchmarks y rendimiento

Resultados medidos por el autor en el contenedor IQ8R y en las variantes de referencia, sobre el conjunto completo de BenchVul (n = 2.099):

| Condicion | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Base bf16, zero-shot | 0,6128 | 0,8032 | 0,7879 | 0,8711 |
| Ajustado, Radiance bf16 | 0,7181 | 0,8590 | 0,8573 | 0,9202 |
| Ajustado, Radiance IQ8R (este) | 0,7202 | 0,8599 | 0,8576 | 0,9204 |

Coste de la cuantizacion a 8 bits: delta MCC +0,002 y delta AUC +0,000 frente a Radiance bf16 en el conjunto completo; en la sonda de 244 muestras de BenchVul, MCC 0,6967 frente a 0,6969.

Rendimiento medido:

| Conjunto | bf16 (Radiance) | IQ8R | Aceleracion |
|---|---:|---:|---:|
| BenchVul completo, n=2.099 | 349 s | 253 s | 1,38x |
| tv_test300, n=518 (240.234 tokens de prompt) | 76 s | 54 s | 1,41x |

En el conjunto de 518 muestras, IQ8R alcanza 9,59 muestras/s (4.449 tokens de prompt/s) frente a 1,82 muestras/s (846 tokens/s) de PyTorch bf16 en el mismo hardware, es decir, 5,3x mas rapido con el 60 % de la memoria.

## Requisitos de hardware

- VRAM: 31,2 GiB por tarjeta en la configuracion probada, de los cuales 13,4 GiB son pesos y 16,2 GiB de cache KV para 50.432 tokens con KV en bf16. Reducible con `--max-model-len` o `--kv-cache-dtype i8`.
- GPU probadas: 2x AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.2 y Radiance 2.9.0.
- GPU consumer: no cabe en tarjetas de 24 GB sin recortar contexto o usar KV en int8; no hay datos de ejecucion en GPU NVIDIA porque Radiance es un servidor HIP para AMD.
- Opciones de despliegue: exclusivamente Radiance (C++20/HIP) con el contenedor `.rad`; para PyTorch, usar el repositorio LoRA o el fusionado en bf16 con `transformers`.
- Latencia y throughput: 9,59 muestras/s y 4.449 tokens de prompt/s en la configuracion de referencia; no se documentan latencias por peticion individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BenchVul (MCC) | Licencia | Formato |
|---|---|---:|---:|---|---|
| gemma-4-12B-titanvul-iq8r | 11,96 B | 262.144 (50.432 en la practica) | 0,7202 | no disponible | `.rad` (IQ8R) |
| gemma-4-12B-titanvul (bf16 fusionado) | 11,96 B | 262.144 | 0,7181 | no disponible | safetensors |
| google/gemma-4-12B-it (base) | 11,96 B | 262.144 | 0,6128 (zero-shot) | no disponible | safetensors |

No se dispone de datos de otros modelos de deteccion de vulnerabilidades comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede confirmar el uso comercial ni las condiciones de redistribucion, y el modelo base Gemma suele arrastrar terminos propios que aqui no se detallan.
- El artefacto no es un checkpoint de `transformers`: solo funciona con Radiance sobre GPU AMD con ROCm; intentar cargarlo con PyTorch, vLLM, llama.cpp u Ollama no es viable.
- El uso previsto es la puntuacion de verosimilitud de `Yes`/`No`; emplearlo como generador libre degrada la calidad y no esta evaluado.
- La evaluacion se limita a BenchVul y TitanVul; el rendimiento en otros lenguajes, dominios o estilos de codigo no esta medido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un clasificador binario, el riesgo se traslada a falsos positivos y negativos, con MCC 0,72, lejos de una deteccion perfecta.
- El endpoint exige `logprobs` como entero; un booleano devuelve HTTP 400, lo que rompe la compatibilidad estricta con clientes OpenAI.
- El proceso de conversion requiere restaurar manualmente el `config.json` original; omitirlo hace fallar `rad-convert`, lo que complica la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-iq8r
- Repositorio LoRA: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Paper de referencia (arxiv:2507.21817): https://arxiv.org/abs/2507.21817
