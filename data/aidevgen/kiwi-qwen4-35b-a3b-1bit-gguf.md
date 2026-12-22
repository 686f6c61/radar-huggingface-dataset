# aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF

## Resumen

Kiwi es una cuantización GGUF experimental de 1 bit de Qwen4-35B-A3B, un modelo MoE (mixture of experts) de Qwen, publicada por aidevgen. Su objetivo es reducir el peso en disco hasta aproximadamente 21 GB, frente a los unos 34 GB de la variante Mango del mismo autor, para permitir inferencia en CPU en equipos con poca RAM. La cuantización parte del GGUF `UD-IQ1_S` de Unsloth y aplica una receta mixta de precisión sobre tensores densos.

El modelo conserva la arquitectura MoE del base, con 123 tensores de expertos enrutados almacenados a 1-2 bits por peso (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) y 272 tensores siempre leídos rebajados a Q4_K (con el grupo de hyper-connection en Q5_K) bajo una regla de "nunca aumentar": solo se cambia un tensor si el tipo de la receta es menor que el original. El resultado es un archivo más pequeño y algo más rápido en CPU que Mango, pero con una divergencia respecto al modelo original aproximadamente tres veces mayor.

Es relevante porque demuestra una ruta práctica para ejecutar un MoE de decenas de miles de millones de parámetros en equipos de consumo sin GPU, a costa de precisión. El autor lo marca explícitamente como experimental y recomienda Kiwi solo cuando la memoria es la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 1.875.743.488 (metadatos del Hub; el nombre indica 35B-A3B para el base) |
| Parametros activos | no disponible (el base es A3B, pero no se detalla en la ficha) |
| Longitud de contexto | no disponible (el script de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS; tensores densos en Q4_K y Q5_K; drafter head en Q4_K |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

Kiwi no es un modelo entrenado desde cero, sino una recuantización del GGUF `UD-IQ1_S` de Unsloth sobre Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE con expertos enrutados; la ficha no detalla el número de capas, cabezas ni dimensión oculta. Sobre esa base, aidevgen aplica una receta de precisión mixta: los 272 tensores siempre leídos se rebajan a Q4_K (con el grupo de hyper-connection en Q5_K) y los 123 tensores de expertos enrutados se mantienen en el rango de 1-2 bits por peso. La regla de "nunca aumentar" garantiza que ningún tensor crezca respecto al original de Unsloth.

Como innovación técnica destacable, la ficha incluye un drafter head separado (`mtphead-Qwen4-35B-A3B-Q4_K.gguf`, 1,58 GB) para decodificación especulativa con el motor aidevgen (`--spec-type draft-mtp`), que según el autor aporta una ganancia de velocidad medida sin cambiar la salida final. También se documentan variables de entorno específicas del motor (`AIDEV_RANGEKERN`, `AIDEV_FUSED_GATE`, `AIDEV_GDN_STATE_DIRECT`, entre otras) orientadas a optimizar la inferencia en CPU. No se proporcionan datos sobre el entrenamiento original de Qwen4-35B-A3B (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no detalladas en la ficha.
- Código: no se documenta de forma específica.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Decodificación especulativa mediante drafter head MTP (multi-token prediction) en el motor aidevgen.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue vía `llama-server`.
- Modo "low-RAM" en el motor aidevgen para equipos con menos de aproximadamente 40 GB de RAM.

## Casos de uso

- Inferencia local en CPU en equipos sin GPU: el archivo de unos 21 GB permite cargar el MoE en máquinas con 24-32 GB de RAM usando `llama-server` con `-ngl 0` y `--cache-ram 0`, lo que resulta adecuado cuando no hay VRAM disponible.
- Asistente conversacional en inglés en estación de trabajo: con `--jinja` y un contexto de 8192 tokens, el modelo puede gestionar diálogos multi-turno locales sin depender de servicios en la nube.
- Prototipado de pipelines de agentes en entornos aislados: el formato GGUF estándar permite integrarlo en herramientas compatibles con llama.cpp para pruebas de razonamiento y generación en redes sin acceso a internet.
- Evaluación de cuantizaciones extremas en investigación: Kiwi sirve como referencia para medir el impacto de 1 bit en expertos enrutados frente a variantes como Mango (34 GB) o Cherry, comparando divergencia y velocidad en CPU.
- Servidor HTTP local para aplicaciones de escritorio: `llama-server` expone una API compatible con OpenAI en `http://127.0.0.1:8080`, útil para integrar el modelo en herramientas internas de desarrollo.
- Decodificación especulativa en CPU: con el drafter head `mtphead-Qwen4-35B-A3B-Q4_K.gguf` y `--spec-type draft-mtp`, se puede acelerar la generación en máquinas con pocos núcleos (el ejemplo usa `-t 8 -tb 12`).
- Benchmarking de motores de inferencia: las variables `AIDEV_*` y las opciones `--lazy-mode`, `--spec-draft-n-max` permiten comparar configuraciones de rendimiento en CPU sobre un mismo archivo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha solo indica cualitativamente que Kiwi es "algo más rápido que Mango en CPU" y que su divergencia respecto al modelo original es "aproximadamente 3 veces la de Mango". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia concretos.

## Requisitos de hardware

- VRAM estimada: no aplica en el perfil principal; el script de ejemplo usa `-ngl 0` (todo en CPU) con `-dev none`.
- RAM estimada: unos 21 GB para el archivo principal, más 1,58 GB del drafter head; el autor recomienda `--cache-ram 0` en equipos con menos de aproximadamente 40 GB de RAM.
- GPU recomendadas: no disponible; la ficha no documenta perfiles con GPU. El autor menciona que se puede usar GPU, pero no da modelos concretos.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `llama-server` de aidevgen engine (v1.2.1 o superior, v1.2.2+ recomendado por un bug corregido), llama.cpp estándar e ik_llama.cpp (el archivo es GGUF estándar, aunque las variables `AIDEV_*` y `--mtp-override` son exclusivas del motor aidevgen).
- Latencia y throughput: no disponibles de forma numérica; el autor afirma que Kiwi es "algo más rápido que Mango en CPU" y que el drafter head aporta "una ganancia de velocidad medida" sin cambiar la salida final.
- Nota de compatibilidad: `--lazy-mode` se deja en `off` deliberadamente en Kiwi porque en expertos de 1 bit mostró una ralentización errática en pruebas tempranas.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Precision de expertos | Divergencia vs. original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiwi (aidevgen) | ~21 GB | 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) | ~3x la de Mango | aidevgen-community-license-1.0 | Hugging Face, GGUF |
| Mango (aidevgen) | ~34 GB | no disponible | referencia (1x) | no disponible | Hugging Face, GGUF |
| Cherry (aidevgen) | no disponible | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Durian (aidevgen) | no disponible | no disponible | no disponible | no disponible | Hugging Face, GGUF |

La ficha menciona Mango, Cherry y Durian como variantes del mismo autor sobre Qwen4-35B-A3B, pero solo aporta el tamaño de Mango y la comparación cualitativa de divergencia. No se dispone de datos de benchmarks ni de parámetros para una comparativa cuantitativa más completa.

## Limitaciones y advertencias

- Estado experimental: el autor lo marca como "EXPERIMENTAL" y recomienda Mango cuando la calidad importa.
- Pérdida de precisión: la divergencia respecto al modelo original es aproximadamente tres veces la de Mango, por el uso de 1-2 bits en los expertos enrutados.
- Riesgo de alucinación: no cuantificado en la ficha; la cuantización agresiva puede aumentar la degradación en tareas de razonamiento.
- Idiomas: solo inglés según el campo `language`; no hay soporte multilingüe documentado.
- Contexto: el script de ejemplo limita a 8192 tokens; no se especifica la longitud máxima del modelo base.
- Licencia: `aidevgen-community-license-1.0` (etiquetada como `other`), con términos propios que deben revisarse antes de uso comercial; no es una licencia estándar de código abierto.
- Bug conocido: la versión anterior del drafter head (`mtp-Qwen4-35B-A3B-Q4_K.gguf`) colisionaba con el auto-descubrimiento de llama.cpp y podía provocar un crash al arrancar; se corrigió renombrándolo a `mtphead-Qwen4-35B-A3B-Q4_K.gguf` y en el motor v1.2.2+. Si se usa v1.2.1, hay que borrar el archivo en caché.
- Dependencia del motor: las variables `AIDEV_*` y la opción `--mtp-override` solo funcionan en aidevgen engine; otros motores las ignoran o fallan al reconocer el flag.
- `--lazy-mode on` no se recomienda en Kiwi por una ralentización errática observada en expertos de 1 bit.
- El perfil de bajo consumo de RAM no usa `--spec-type draft-mtp`, por lo que no se beneficia del drafter head.
- No hay datos de benchmarks públicos que permitan validar la calidad real frente a otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
