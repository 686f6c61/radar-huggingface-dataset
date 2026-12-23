# ecogpt/humanizer-mini-9b-FP8

## Resumen

EcoHuman Mini 9B (FP8 Dynamic) es un modelo de lenguaje denso de 9.409.813.744 parametros, derivado de `Qwen/Qwen3.5-9B` y destilado a partir de `ecogpt/humanizer-v195b` (un modelo maestro de 122.6B). Su proposito es actuar como "humanizador" de texto en una sola pasada: reescribe borradores generados por IA para que suenen a escritura humana natural, manteniendo la voz, el registro, la estructura de parrafos, los datos numericos, las citas y las referencias verbatim. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT.

La relevancia del modelo radica en su enfoque de destilacion: reproduce el rendimiento del maestro de 122.6B en un modelo de 9B cuantizado a FP8, lo que permite ejecutarlo en GPUs de consumo de 8 GB de VRAM o en Macs de 16 GB. Usa una plantilla ChatML directa sin bloques de razonamiento (etiquetas think desactivadas), de modo que la reescritura se emite de inmediato en vLLM, llama.cpp, Ollama, LM Studio y MLX. El modelo esta orientado exclusivamente al ingles y su licencia es de investigacion no comercial (MRL-0.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), destilado de EcoHuman-1 (122.6B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | FP8 Dynamic (compressed-tensors); la familia incluye variantes GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / solo investigacion |
| Formato de pesos | Safetensors (formato compressed-tensors FP8) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5-9B (Apache 2.0) y se obtiene mediante destilacion del maestro EcoHuman-1 (`ecogpt/humanizer-v195b`, 122.6B, derivado a su vez de `mistralai/Mistral-Large-Instruct-2411`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el proceso de destilacion de un modelo de 122.6B a uno de 9B manteniendo (y en algunos metricos superando) el rendimiento del maestro en la tarea de humanizacion. El modelo se distribuye en FP8 Dynamic mediante el formato compressed-tensors, lo que reduce el peso del repositorio a 12.8 GB. La plantilla ChatML es directa y no genera bloques de razonamiento intermedios, lo que minimiza la latencia de respuesta en inferencia.

## Capacidades

- Reescritura de texto en una sola pasada ("one-shot writing humanizer"): transforma borradores con estilo de IA en prosa con voz humana natural.
- Preservacion de fidelidad mecanica: mantiene la longitud (ratio mediano de 0.978x), la estructura de parrafos, los elementos numerados o con vinetas, los numeros, fechas, nombres propios, citas directas, URL y placeholders (retencion de numeros de 0.987).
- Mantenimiento de voz, registro y punto de vista del texto original.
- Instrucciones de salvaguarda y hedging preservadas verbatim.
- No inventa detalles ni conocimiento externo: el prompt recomendado prohibe explicitamente anadir afirmaciones nuevas.
- Generacion de texto conversacional en ingles.
- No dispone de modo de razonamiento (thinking), vision, audio ni tool calling documentados en la informacion disponible.

## Casos de uso

- Humanizacion de memorandos y correos corporativos: el modelo reescribe comunicaciones internas generadas por IA manteniendo encabezados de seccion, cifras y fechas, con una retencion de numeros del 98.7%, lo que lo hace adecuado para documentos donde la exactitud de los datos es critica.
- Revision de ensayos academicos: permite reformular prosa estudiantil generada por IA conservando citas directas y referencias verbatim, un requisito habitual en entornos academicos.
- Limpieza de explicaciones tecnicas: los "technical explainers" forman parte del conjunto de evaluacion del modelo, por lo que es adecuado para reescribir documentacion tecnica sin alterar terminos ni cifras.
- Pipeline de publicacion de contenido: al soportar vLLM con `--enable-prefix-caching` y una plantilla sin razonamiento intermedio, puede integrarse en flujos de generacion-revision-publicacion con baja latencia.
- Despliegue en estaciones de trabajo modestas: con 8 GB de VRAM o un Mac de 16 GB (variantes GGUF/MLX) se puede ejecutar localmente para tareas de reescritura sin depender de APIs externas.
- Evaluacion de detectores de IA: el modelo se evaluo contra un sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (`ecogpt/dualdet-v3-9b`), por lo que puede usarse en investigacion sobre deteccion de texto generado.
- Generacion de variantes de estilo: al mantener registro y punto de vista, sirve para producir versiones alternativas de un mismo texto sin perder la intencion original.

## Benchmarks y rendimiento

Evaluacion sobre 64 borradores escritos por IA estrictamente disjuntos (suite "Held-Out 64-Doc AI-Draft Suite", pasada unica K=1), puntuados con `ecogpt/dualdet-v3-9b` (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (FP8 Dynamic) | 32/64 (50.0%) | 52/64 (81.2%) | 32/64 (50.0%) | 71.9% | 32.8% | 0.978x | 0.987 |

El modelo de 9B iguala o supera al maestro de 122.6B en todos los metricos reportados, con mejoras notables en fidelidad mecanica (71.9% frente a 53.1%) y en la metrica estricta conjunta (32.8% frente a 20.3%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para la variante FP8 Dynamic; las variantes GGUF y MLX-4bit reducen aun mas el requisito.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM. La model card indica explicitamente que funciona en 8 GB de VRAM y en Mac de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-9b-FP8 --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX (variantes MLX-8bit y MLX-4bit).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en humanizacion (Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B FP8 | 9.4B | No disponible | 32.8% (suite propia de 64 docs) | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman-1-FP8 (maestro) | 122.6B | No disponible | 20.3% (misma suite) | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 14B | No disponible | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 27B | No disponible | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |

La comparativa se limita a la propia familia EcoHuman, ya que no se dispone de datos de modelos de humanizacion comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y sus salidas estan sujetos a la Mistral AI Research License (MRL-0.1), de uso no comercial y solo para investigacion. El uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; su comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: aunque el prompt recomendado prohibe inventar detalles, no existe garantia de que el modelo no anada afirmaciones nuevas en borradores complejos.
- Evaluacion limitada: los resultados proceden de una suite propia de 64 documentos y de un detector sustituto (`dualdet-v3-9b`), no de APIs de terceros en vivo, por lo que los porcentajes de "pass" frente a GPTZero o Pangram no deben interpretarse como tasas reales de evasion.
- Longitud de contexto: no se documenta la ventana nativa; el ejemplo de despliegue limita a 4096 tokens, lo que restringe borradores largos.
- Uso etico: la finalidad de evadir detectores de IA puede entrar en conflicto con politicas academicas o editoriales; conviene revisar el contexto de aplicacion.
- Modelo especializado: no es un modelo de proposito general; su utilidad fuera de la tarea de reescritura no esta evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Modelo maestro EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Detector sustituto dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Variante MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Modelo sin cuantizar: https://huggingface.co/ecogpt/humanizer-mini-9b
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
- Perfil del autor: https://huggingface.co/karsten-ml
