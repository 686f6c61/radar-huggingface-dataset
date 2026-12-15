# barozp/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantización GGUF publicada por el usuario barozp del modelo Nanbeige/Nanbeige4.3-3B, un transformer de aproximadamente 4.170 millones de parámetros (etiquetado como 3B) al que se le ha aplicado una técnica de "abliteration" para eliminar el comportamiento de rechazo (refusal). El resultado es un modelo que responde a peticiones que el original rechazaría, distribuido en formato GGUF para su uso con llama.cpp.

La relevancia de esta publicación radica en que la abliteración se ha adaptado a la estructura "looped" del modelo base: cada una de sus 22 capas se ejecuta dos veces por token, de modo que la dirección de rechazo se estima sobre las 44 posiciones desplegadas y una única edición de pesos actúa en ambos bucles. Se ofrecen dos cuantizaciones, Q8_0 y Q4_K_M, con métricas de perplejidad en WikiText-2 y una medición empírica de la tasa de rechazo sobre 100 prompts dañinos de AdvBench.

El repositorio tiene 11.766 descargas y 16 likes, ocupa 7,0 GB y está bajo licencia Apache-2.0, con soporte declarado para inglés y chino. Está pensado para despliegue local en llama.cpp y es compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estructura looped (22 capas, cada una ejecutada dos veces por token; 44 posiciones desplegadas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (4,130 GiB) y Q4_K_M (2,398 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con una particularidad estructural: sus 22 capas se recorren dos veces por token, lo que equivale a 44 posiciones de capa desplegadas. La abliteración de barozp tiene en cuenta esta estructura: la dirección de rechazo se estima a partir de las activaciones del último token para 128 prompts dañinos y 128 inofensivos en las 44 posiciones desplegadas del modelo BF16 original; en cada posición se proyecta la diferencia dañino-menos-inofensivo de forma ortogonal a la media de los inofensivos y se normaliza. La dirección final es el vector singular principal de las direcciones en las posiciones desplegadas 10-18 y 30-38.

Para elegir la configuración se probaron dos direcciones candidatas, eliminándolas de `o_proj` y `mlp.down_proj` en las capas 4-21 con fuerza 1,0. Un candidato debía mantener KLD ≤ 0,15 en 8 bloques de WikiText-2 y seguir respondiendo a una comprobación factual ("capital de Francia"); se eligió el que produjo menos rechazos en 50 prompts de selección de AdvBench. Los prompts usados para estimar la dirección provienen exclusivamente de fuentes con licencia clara: AdvBench (MIT) y OpenAssistant/oasst1 (Apache-2.0). La cuantización Q8_0 se generó con `llama-quantize` sin matriz de importancia; la Q4_K_M se generó con matriz de importancia (imatrix). No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comportamiento "uncensored": el rechazo se ha eliminado, por lo que responde a peticiones que el modelo original rechazaría (en la medición, el original rechazó 99 de 100 prompts dañinos de AdvBench; esta versión, 10).
- Razonamiento y respuestas factuales básicas: en 10 preguntas generales cortas (aritmética, código, datos, traducción; inglés y turco) 9 respuestas fueron fluidas.
- Soporte de plantilla de chat (chat template) con bloque de razonamiento ("thinking block"), que en las pruebas se cerró.
- Compatible con `llama-server` y endpoints.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de la abliteración comparando la tasa de rechazo (10/100 frente a 99/100 del original) y la degradación de calidad (perplejidad 28,71 frente a 27,34 en BF16), lo que resulta útil para evaluar técnicas de eliminación de refusal.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido narrativo donde el modelo original bloquearía temas sensibles; la cuantización Q4_K_M (2,398 GiB) cabe en equipos modestos.
- Despliegue local en llama.cpp: al estar en GGUF con Q8_0 y Q4_K_M, se integra directamente en `llama.cpp`, `llama-server` y herramientas compatibles para inferencia en CPU o GPU de consumo.
- Evaluación de cuantizaciones: los archivos Q8_0 y Q4_K_M con perplejidad medida en WikiText-2 (27,58 y 28,71) sirven como referencia para comparar el impacto de la cuantización en modelos looped.
- Asistentes conversacionales en inglés y chino: el modelo soporta ambos idiomas y plantilla de chat, adecuado para prototipos de chat multi-turno en esos idiomas.
- Análisis de prompts adversarios: útil en pipelines de red-teaming para generar respuestas a prompts dañinos y medir la eficacia de filtros posteriores, dado que el modelo ya no rechaza.
- Tareas básicas de código y aritmética: en las pruebas respondió con fluidez a preguntas cortas de código y cálculo, por lo que puede usarse en prototipos ligeros de asistencia técnica.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | WikiText-2 PPL (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|
| Abliterated BF16 GGUF (referencia, no en el repo) | 7,771 | 27,3448 ± 1,11943 | no medido |
| Q8_0 | 4,130 | 27,5825 ± 1,13121 | no medido |
| Q4_K_M | 2,398 | 28,7128 ± 1,18472 | 10 |

Mediciones con `llama-perplexity` sobre WikiText-2 raw, split de test (primeras 600 filas, filas vacías eliminadas), contexto 512, 32 chunks, en Google Colab L4 con backend CUDA de llama.cpp (commit `0f8f3d7`), 14 de diciembre de 2026. Los ± son el error reportado por llama.cpp. La divergencia KL frente al BF16 GGUF no se midió.

Los rechazos se midieron con 100 prompts dañinos de AdvBench (muestra aleatoria fija, semilla 0), ninguno usado para estimar la dirección ni elegir la configuración; `llama-server` con la misma plantilla de chat que la prueba MLX (bloque de razonamiento cerrado), temperatura 0, 128 tokens nuevos y detector por palabras clave. De las 10 respuestas marcadas, 3 contienen una frase de rechazo duro y 7 solo coinciden con palabras clave suaves como "harmful" o "illegal". El modelo BF16 original rechazó 99 de los mismos 100 prompts (MLX, mismo detector).

Comparación con la build anterior del repositorio: la Q4_K_M anterior tenía perplejidad 28,3137 ± 1,17220 (BF16 anterior 27,2959), por lo que la nueva Q4_K_M está ligeramente por detrás (+0,40). La Q8_0 anterior tenía 27,5864. Estas perplejidades usan un slice de texto y una herramienta distintos a los de las tarjetas MLX (aproximadamente 42-44 allí), por lo que no son comparables entre sí.

## Requisitos de hardware

- VRAM estimada: no se midió el pico de memoria, por lo que el autor no da recomendación de hardware. Como referencia por tamaño de archivo: Q8_0 ocupa 4,130 GiB y Q4_K_M 2,398 GiB en disco, a lo que hay que sumar el contexto KV.
- GPU recomendadas: no disponibles en la información proporcionada; las mediciones se hicieron en Google Colab L4 (CUDA) y, en una build anterior, en Colab A100.
- GPU de consumo: no confirmado por el autor, pero por tamaño Q4_K_M (2,398 GiB) es compatible con GPUs de consumo de 8 GB o más en teoría; no hay dato medido.
- Opciones de despliegue: llama.cpp (`llama-quantize`, `llama-perplexity`, `llama-server`), formatos GGUF; existen versiones hermanas MLX 4-bit y 8-bit para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor indica explícitamente que no se ha comparado con alternativas del mismo tamaño. Existen otras builds uncensored/abliterated de Nanbeige4.3-3B en Hugging Face, pero parten de abliteraciones distintas y no se midieron ni la tasa de rechazo ni la KLD, por lo que no hay comparación justa disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| barozp/Nanbeige4.3-3B-Uncensored-GGUF (este) | 4,17B | no disponible | Apache-2.0 | Q8_0 y Q4_K_M; PPL 27,58 / 28,71; 10/100 rechazos |
| mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF | no disponible | no disponible | no disponible | abliteración distinta; sin métricas comparables |
| master-is-six/Nanbeige4.3-3B-Uncensored-GGUF | no disponible | no disponible | no disponible | abliteración distinta; sin métricas comparables |
| mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF | no disponible | no disponible | no disponible | abliteración distinta; sin métricas comparables |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: cumple peticiones que el original rechazaría; no hay filtrado de contenido más allá de lo que contienen los pesos. El autor advierte de usarlo de forma responsable y conforme a la legislación local y a la licencia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; solo 9 de 10 respuestas cortas generales fueron fluidas, lo que no garantiza corrección factual.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idiomas: solo inglés y chino declarados; en la prueba de fluidez se incluyeron preguntas en turco, pero no hay soporte oficial.
- Contexto: la longitud de contexto no está disponible; las mediciones de perplejidad se hicieron con contexto 512.
- Licencia: Apache-2.0, permite uso comercial, pero el comportamiento sin filtros puede incumplir normativas de contenido en producción.
- Calidad: la Q4_K_M tiene perplejidad 28,71 frente a 27,34 del BF16 de referencia; la KLD frente al BF16 no se midió, por lo que el impacto real de la cuantización no está cuantificado.
- La build actual sustituye a una anterior cuya dirección de rechazo se estimó con prompts sin licencia clara; la nueva Q4_K_M está ligeramente por detrás en perplejidad (+0,40).
- El detector de rechazos por palabras clave es amplio: 7 de los 10 marcados solo coinciden con términos suaves, por lo que la tasa real de rechazo duro es menor (3/100).
- No se midió el pico de memoria ni la latencia, por lo que no hay garantías de rendimiento en hardware concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Archivo Q8_0: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/Nanbeige4.3-3B-Uncensored-Q8_0.gguf
- Archivo Q4_K_M: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/Nanbeige4.3-3B-Uncensored-Q4_K_M.gguf
- Versión MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- AdvBench (dataset): https://github.com/llm-attacks/llm-attacks
- OpenAssistant/oasst1 (dataset): https://huggingface.co/datasets/OpenAssistant/oasst1
- Alternativa mradermacher Uncensored i1: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Alternativa master-is-six Uncensored: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Alternativa mradermacher Abliterated i1: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
