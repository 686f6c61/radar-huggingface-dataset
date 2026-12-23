# ecogpt/humanizer-mini-27b-MLX-4bit

## Resumen

EcoHuman Mini 27B (MLX 4-bit) es un modelo de generacion de texto de 27B parametros densos, destilado por Karsten Palmer para EcoGPT a partir del modelo profesor EcoHuman-1 (122,6B) sobre la arquitectura base Qwen/Qwen3.5-27B. Su proposito es reescribir borradores generados por IA para que suenen a escritura humana natural, manteniendo la estructura, los datos y el registro del texto original. La version MLX 4-bit esta empaquetada para ejecucion en Apple Silicon mediante la libreria mlx-lm.

El modelo emplea una plantilla ChatML directa sin bloques de razonamiento (etiquetas think desactivadas), lo que permite generar la reescritura de forma inmediata en un solo paso. Segun la model card, supera al profesor de 122,6B en su propia suite de evaluacion interna: 51/64 (79,7%) de aprobacion conjunta frente a 31/64 (48,4%) del profesor, con una fidelidad mecanica del 60,9% frente al 53,1%.

Es relevante porque ofrece una tarea muy especializada (humanizacion de texto) en un tamano que cabe en un Mac con 32 GB de memoria unificada, con cuantizacion de 4 bits y un repositorio de 15,2 GB. La licencia es no comercial (Mistral AI Research License), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-27B) |
| Parametros totales | 27B (familia Mini 27B; recuento no verificado en el repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); la familia incluye FP8, GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | en (ingles) |
| Licencia | other / mrl (Mistral AI Research License, solo investigacion y no comercial) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros construido sobre Qwen/Qwen3.5-27B (Apache 2.0) y destilado desde EcoHuman-1 (122,6B), que a su vez deriva de mistralai/Mistral-Large-Instruct-2411. La destilacion transfiere la tarea de humanizacion de escritura del profesor al estudiante, de modo que el modelo de 27B reproduce el comportamiento del profesor con menos recursos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo se evaluo sobre 64 borradores AI-held-out (memorandos, correos, ensayos, prosa academica y explicaciones tecnicas) con un evaluador surrogate interno (ecogpt/dualdet-v3-9b), no con APIs de terceros en vivo. La plantilla es ChatML directa sin etiquetas think, disenada para reescritura en un solo paso.

## Capacidades

- Generacion de texto orientada a reescritura y humanizacion de borradores en ingles.
- Preservacion de estructura de parrafos, listas numeradas y con vinetas.
- Retencion de hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores de posicion y encabezados.
- Control de longitud cercano al original (ratio mediano de 0,823x en la evaluacion interna).
- Generacion en un solo paso sin modo de razonamiento (sin bloques think).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Humanizacion de correos y memorandos internos: el modelo reescribe borradores generados por IA manteniendo el registro y los datos, con una fidelidad mecanica del 60,9% en la suite interna, adecuado para comunicaciones corporativas en ingles.
- Edicion de ensayos y prosa academica: reescribe textos manteniendo citas, fechas y referencias verbatim, util para estudiantes o editores que quieren reducir el rastro de escritura automatica.
- Explicaciones tecnicas y documentacion: preserva encabezados, URLs y marcadores de posicion, por lo que puede aplicarse a borradores de documentacion tecnica en ingles.
- Procesamiento por lotes en local: al ser MLX 4-bit y caber en 32 GB de memoria unificada, permite reescribir lotes de documentos en un Mac sin depender de la nube.
- Integracion en pipelines editoriales: la plantilla ChatML directa y los parametros de muestreo recomendados (temperature 0,95, top_p 0,96, min_p 0,020) facilitan la automatizacion de la reescritura en flujos de revision.
- Evaluacion de detectores de IA en investigacion: al estar disenado para evadir detectores como GPTZero o Pangram (segun el evaluador surrogate), puede usarse en estudios de robustez de detectores, siempre dentro del uso no comercial permitido.

## Benchmarks y rendimiento

Evaluacion en suite interna de 64 documentos AI-held-out, un solo paso (K=1), con evaluador surrogate ecogpt/dualdet-v3-9b (no APIs en vivo de terceros):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (MLX 4-bit) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica 24 GB de VRAM o 32 GB de Mac para la variante de 27B; el repo MLX 4-bit ocupa 15,2 GB.
- GPU recomendadas: no se especifican modelos concretos; la variante MLX esta pensada para Apple Silicon con 32 GB de memoria unificada.
- Consumer GPU: cabe en GPUs con 24 GB o mas (por ejemplo, RTX 4090) segun la model card, aunque la cuantizacion MLX es especifica de Apple Silicon.
- Despliegue: mlx-lm para MLX; la model card menciona compatibilidad de la plantilla con vLLM, llama.cpp, Ollama y LM Studio para las variantes correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite interna) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B MLX 4-bit | 27B denso | no disponible | Joint 79,7%; Strict 42,2% | MRL (no comercial) | Hugging Face, MLX |
| EcoHuman-1 (profesor) | 122,6B | no disponible | Joint 48,4%; Strict 20,3% | MRL (no comercial) | Hugging Face, NVFP4 |
| EcoHuman-Mini-14B | 14B | no disponible | no disponible | MRL (no comercial) | Hugging Face, FP8/GGUF/MLX |
| EcoHuman-Mini-9B | 9B | no disponible | no disponible | MRL (no comercial) | Hugging Face, FP8/GGUF/MLX |

## Limitaciones y advertencias

- Licencia MRL-0.1: uso solo no comercial y de investigacion; el uso comercial requiere licencia separada de Mistral AI.
- Atribucion obligatoria (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Solo ingles: no se documenta soporte multilingue.
- Riesgo de alucinacion y omision: aunque la fidelidad mecanica es del 60,9%, un 39,1% de los documentos no la supera; conviene revisar numeros, fechas y citas en produccion.
- Evaluacion con evaluador surrogate interno (dualdet-v3-9b) y no con APIs en vivo de GPTZero o Pangram; los porcentajes de evasion pueden no trasladarse a detectores reales.
- Compresion de longitud: ratio mediano de 0,823x, por lo que los textos pueden acortarse respecto al original.
- Sin datos de contexto maximo ni de sesgos conocidos en la informacion disponible.
- La cuantizacion 4-bit puede degradar la calidad frente a FP8 o 8-bit; la model card no ofrece comparativa entre cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Evaluador surrogate: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Variante 27B FP8: https://huggingface.co/ecogpt/humanizer-mini-27b-FP8
- Variante 27B GGUF: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Variante 27B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- EcoHuman-1 NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Perfil del autor: https://huggingface.co/karsten-ml
- Mistral AI (licencia comercial): https://mistral.ai/contact/
