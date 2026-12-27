# FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF

## Resumen
Qwen2.5-1.5B-Sasori-v3-CPU-GGUF es una publicación de cuantización del modelo base Qwen/Qwen2.5-1.5B desarrollada por el usuario FardoX, que aplica el esquema de cuantización de código trellis (trellis-coded quantization, TCQ) en precisión mixta de 2 y 3 bits para inferencia en CPU. El problema que resuelve es reducir el peso de un transformer de 1.543.714.304 parámetros (aproximadamente 3,1 GB en el repositorio) hasta ficheros de entre 563,8 MB y 951,6 MB sin salir del ecosistema GGUF ni de llama.cpp, con una penalización de perplejidad menor que las cuantizaciones estándar de igual tamaño (IQ2_S y Q2_K).

Se trata de un lanzamiento de investigación con una única familia de modelos de 1,5B, medido sobre una única máquina virtual de 4 vCPU con AVX-512, y no de un checkpoint entrenado desde cero: la arquitectura, el tokenizador y los idiomas son los del Qwen2.5-1.5B original, y aquí solo cambia la representación numérica de los pesos. Es relevante ahora porque los formatos GGUF de 2 bits permiten ejecutar modelos conversacionales de 1,5B en portátiles sin GPU, y este trabajo propone un método que mejora la perplejidad de IQ2_S/Q2_K a igual número de bytes, siempre que se aplique el parche necesario en llama.cpp.

La advertencia crítica para cualquier evaluador es que estos ficheros no cargan en llama.cpp estándar, Ollama ni LM Studio: requieren el parche Sasori v3.0. Además, las ganancias de velocidad declaradas solo se han medido en AVX-512 y en AVX2 el rendimiento cae drásticamente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen2.5-1.5B (decoder-only), con pesos en GGUF cuantizados mediante trellis-coded quantization en precisión mixta (2 bits y 3 bits según variante) |
| Parametros totales | 1.543.714.304 parámetros (metadatos del Hub, correspondientes al modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | Cuantización trellis-coded de precisión mixta, en dos configuraciones (`mix242` y `mix292`) y dos modos de embedding (compact y F16); equivalencia declarada con IQ2_S y Q2_K respectivamente |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 ficheros: `mix242-compact` 563,8 MB, `mix292-compact` 676,3 MB, `mix242-f16emb` 870,1 MB, `mix292-f16emb` 951,6 MB) |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen2.5-1.5B: un transformer decoder-only denso de 1.543.714.304 parámetros en precisión completa. Esta publicación no entrena ni ajusta el modelo; es una cuantización de los pesos base (`base_model_relation: quantized`) mediante trellis-coded quantization, una técnica que introduce memoria entre símbolos cuantizados para reducir el error de representación a igual número de bits. Las cuatro variantes combinan profundidades de 2 y 3 bits (`mix242` y `mix292`) y dos tratamientos del embedding: versión compacta o embedding en F16, lo que da lugar a los cuatro tamaños de fichero indicados.

No se dispone de información sobre el corpus de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones del autor más allá de la propia TCQ y de los datos de velocidad: en AVX-512, frente a IQ2_S, prefill 1,43×–1,44× y decode 1,26×–1,30× más rápidos; frente a Q2_K, prefill 1,87×–2,09× más rápido y decode a la par. El autor declara además el uso de asistentes de código y escritura con IA, según se detalla en el artículo.

## Capacidades
- Generación de texto conversacional en un modelo de 1,5B (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Cuantización de precisión mixta (2 y 3 bits) optimizada para inferencia en CPU, con cuatro variantes de tamaño y dos de precisión de embedding.
- Ejecución mediante llama.cpp parcheado (objetivos `llama-completion` y `llama-server`) y arquitectura de referencia compatible con endpoints (`endpoints_compatible` en los tags).
- Mejora de perplejidad sobre texto no visto frente a formatos estándar de igual tamaño (IQ2_S y Q2_K).
- Capacidades heredadas del modelo base no documentadas en esta publicación (razonamiento, código, matemáticas, tool calling o agentes): no disponible en la información proporcionada.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso
- Generación de texto en portátiles sin GPU: con la variante `mix242-compact` de 563,8 MB, el modelo cabe en CPU y permite completar texto o mantener conversaciones cortas en equipos modestos, aunque el rendimiento depende de AVX-512.
- Prototipado de asistentes conversacionales ligeros en servidor: la variante `mix292-compact` de 676,3 MB ofrece mejor perplejidad (3,77 en código Java, 3,53 en facturas legales) con un pie de memoria muy bajo para un servidor de 4 vCPU.
- Evaluación de la propia técnica TCQ: la publicación incluye perplejidad sobre tres dominios (código Java, facturas legales y noticias) y una comparación directa con IQ2_S y Q2_K, lo que permite reproducir y contrastar el método en un caso controlado de 1,5B.
- Investigación sobre cuantización de baja precisión: los cuatro ficheros y el parche están publicados, de modo que se puede experimentar con el equilibrio entre tamaño, perplejidad y velocidad sin entrenar ningún modelo.
- Aplicaciones de texto en entornos con memoria muy restringida (contenedores, dispositivos embebidos x86 con AVX-512), donde un GGUF de 564 MB es viable y un modelo de 3 GB no lo sería.
- Referencia de comparación en estudios de cuantización: sirve como línea base para medir otras técnicas de 2-3 bits en un modelo público y de licencia Apache 2.0.

## Benchmarks y rendimiento
Perplejidad sobre texto no visto (menor es mejor, configuración 32×512), según la model card:

| Modelo | Bytes | Código Java | Facturas legales | Noticias |
|---|---|---|---|---|
| mix242-compact | 563.777.536 | 4,49 | 4,15 | 14,50 |
| IQ2_S (por defecto) | 563.809.472 | 5,54 | 5,16 | 18,75 |
| mix292-compact | 676.265.984 | 3,77 | 3,53 | 12,94 |
| Q2_K (por defecto) | 676.304.576 | 4,44 | 4,18 | 15,73 |

Rendimiento declarado (AVX-512, `pp512` / `tg128`): frente a IQ2_S, prefill 1,43×–1,44× y decode 1,26×–1,30× más rápido; frente a Q2_K, prefill 1,87×–2,09× más rápido y decode a la par. En AVX2 el autor advierte de que los ficheros son lentos y reporta una prueba informal de `mix242-compact` en un i5-10400F de escritorio con 4 hilos: aproximadamente 1,7 tokens/s.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en el modo previsto (CPU, compilación con `-DGGML_CUDA=OFF`); el espacio necesario es el del fichero, entre 563,8 MB y 951,6 MB.
- GPU recomendadas: no disponibles; el autor indica explícitamente construir sin CUDA para esta publicación.
- Cabe en consumer GPU: no hay datos; el diseño y las instrucciones apuntan a CPU.
- CPU: se han medido resultados en una VM en la nube de 4 vCPU con AVX-512. En AVX2 el rendimiento cae a unos 1,7 tokens/s en un i5-10400F de 4 hilos.
- Opciones de despliegue: llama.cpp parcheado en el commit `8b42ea7` con el parche `sasori_v3_0.patch` y los objetivos `llama-completion` y `llama-server`. No hay soporte en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: solo se publican ratios relativos frente a IQ2_S y Q2_K en AVX-512; no hay valores absolutos de tokens/s ni de latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Formato / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF | 1,543B | GGUF TCQ 2-3 bits, 563,8-951,6 MB | No disponible | Perplejidad 4,49 / 4,15 / 14,50 (mix242-compact) | Apache 2.0 | Hub, requiere parche Sasori |
| IQ2_S de Qwen2.5-1.5B | 1,543B | GGUF 2 bits, 563,8 MB | No disponible | Perplejidad 5,54 / 5,16 / 18,75 | Apache 2.0 | llama.cpp estándar |
| Q2_K de Qwen2.5-1.5B | 1,543B | GGUF, 676,3 MB | No disponible | Perplejidad 4,44 / 4,18 / 15,73 | Apache 2.0 | llama.cpp estándar |
| Qwen/Qwen2.5-1.5B (base, sin cuantizar) | 1,543B | Safetensors, precisión completa (~3,1 GB) | No disponible en esta información | No disponible | Apache 2.0 | Hub y llama.cpp estándar |

## Limitaciones y advertencias
- Compatibilidad rota con herramientas estándar: los ficheros no cargan en llama.cpp sin parche, ni en Ollama ni en LM Studio; es necesario aplicar `sasori_v3_0.patch` sobre el commit `8b42ea7`.
- Las mejoras de velocidad solo están medidas en AVX-512; en AVX2 el autor reporta unos 1,7 tokens/s, insuficiente para uso interactivo.
- Es un lanzamiento de investigación con un único modelo de 1,5B medido en una sola VM de 4 vCPU; no hay validación en GPUs ni en otros tamaños.
- Los datos de perplejidad cubren solo tres dominios (código Java, facturas legales y noticias) y no se han publicado benchmarks de tareas.
- Riesgo de alucinación y sesgos: heredados del modelo base Qwen2.5-1.5B; esta publicación no aporta evaluaciones de seguridad, sesgo ni alucinación.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base antes de desplegar en un idioma concreto.
- Licencia Apache 2.0: permite uso comercial, pero no exime de cumplir las condiciones de atribución y de verificar el origen del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Limitación de contexto e idioma del modelo base: no disponible en la información proporcionada.

## Enlaces
- [Hugging Face: FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF](https://huggingface.co/FardoX/Qwen2.5-1.5B-Sasori-v3-CPU-GGUF)
- [Modelo base: Qwen/Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B)
- [Paper (Zenodo): doi:10.5281/zenodo.25668999](https://doi.org/10.5281/zenodo.25668999)
- [Código y parche Sasori v3: github.com/Adriel007/sasori/tree/main/v3](https://github.com/Adriel007/sasori/tree/main/v3)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
