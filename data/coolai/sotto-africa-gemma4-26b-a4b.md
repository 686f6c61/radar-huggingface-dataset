# coolAI/sotto-africa-gemma4-26b-a4b

## Resumen

Sotto Africa es un ajuste fino de `google/gemma-4-26B-A4B-it` desarrollado por coolAI para la competición White Circle Halo (pista `ft-gemma`). El modelo está diseñado para corregir y normalizar transcripciones ASR (reconocimiento automático del habla) de audio médico con acento africano, un escenario en el que los sistemas ASR offline comerciales alcanzan tasas de error (WER) superiores al 30-45% y donde el modelo base, al ser prompteado, degrada el 26,7% de los clips. Sotto Africa aplica post-entrenamiento en dos etapas (SFT con LoRA y GRPO offline) para reducir tanto el WER como la tasa de sobre-corrección.

El modelo parte de una arquitectura Gemma 4 con 25.805.936.206 parámetros totales (aproximadamente 26B), etiquetada como A4B, lo que sugiere un diseño con parámetros activos reducidos, aunque el dato exacto de parámetros activos no está disponible en la información proporcionada. El repositorio ocupa 51,6 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que aborda un nicho poco cubierto: la transcripción médica fiable para poblaciones con acentos africanos, con datos de entrenamiento 100% comercialmente permisivos y métricas verificables de seguridad clínica.

El modelo se entrenó sobre 3.157 pares reales de doble ASR africano/clínico y notas SOAP validadas, más 810 prompts con 8 rollouts cada uno puntuados mediante una recompensa clínica verificable. Los resultados held-out a 3 semillas muestran una reducción del WER global del 0,3096 (ASR crudo) al 0,2577, y una caída de la tasa de degradación del 26,68% al 9,26%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer, variante A4B; detalles internos no disponibles) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés africano (african-english); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-26B-A4B-it`, un transformer de la familia Gemma 4 con aproximadamente 26B parámetros totales. El sufijo A4B sugiere una configuración con parámetros activos reducidos (posiblemente Mixture of Experts), pero la información proporcionada no detalla la arquitectura interna, el número de parámetros activos ni la longitud de contexto. El ajuste fino se realizó con White Circle Halo 1.3.0 sobre Modal, usando 4 GPUs H200 con EP=4 y LoRA de atención con r=32.

El entrenamiento constó de dos etapas sobre datos 100% comercialmente permisivos. La etapa 1 (Halo LoRA SFT) ejecutó 168 pasos (3 épocas, 3 minutos 08 segundos) sobre 3.157 pares reales de doble ASR africano/clínico más notas SOAP validadas de Sotto. La etapa 2 (Halo Offline GRPO) ejecutó 193 pasos con configuración `dapo`, `quantile_norm` y `kl_beta=0.02`, sobre 810 prompts con 8 rollouts cada uno, puntuados con una recompensa clínica verificable que combina ganancia relativa de WER, F1 de términos médicos africanos y un `OutputValidator` determinista. No se menciona decodificación especulativa ni atención lineal.

## Capacidades

- Corrección y normalización de transcripciones ASR de audio médico con acento africano.
- Generación de notas clínicas SOAP a partir de transcripciones.
- Reducción de sobre-corrección: evita alterar contenido correcto del ASR base.
- Reconocimiento de entidades médicas africanas (términos clínicos locales).
- Validación determinista de salida mediante `OutputValidator` para seguridad clínica.
- Razonamiento clínico guiado por recompensa verificable (GRPO offline).
- Capacidades multilingües: solo se documenta inglés africano; el resto no está disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio nativo: no disponible.

## Casos de uso

- Dictado clínico offline en macOS: integración en la app Sotto para que médicos y terapeutas dicten notas de consulta; el modelo corrige transcripciones ASR con acento africano y reduce el WER del 0,3096 al 0,2577, lo que disminuye la revisión manual posterior.
- Generación de notas SOAP automatizadas: a partir de una transcripción de consulta, el modelo produce notas clínicas estructuradas validadas, adecuado porque se entrenó con notas SOAP reales y un validador de salida determinista.
- Post-procesado de pipelines ASR en entornos sanitarios con población africana: el modelo se sitúa tras el ASR (MedASR, Parakeet u otros) para corregir errores sistemáticos de acento, con una tasa de degradación del 9,26% frente al 26,68% del base.
- Extracción de entidades médicas en consultas: el modelo alcanza un recall de entidades gold del 42,93% en `Eka Medical` zero-shot, útil para poblar historiales clínicos estructurados a partir de diálogos.
- Evaluación de seguridad clínica en producción: el `OutputValidator` y la reducción de banderas de hechos/números fabricados (de 14/20 a 10/20) permiten desplegar el modelo en flujos con revisión humana obligatoria.
- Investigación en ASR médico multilingüe: el dataset y el código de entrenamiento publicados permiten reproducir y extender el ajuste a otros acentos o idiomas africanos.
- Transcripción de consultas zero-shot en `AfriSpeech-Dialog`: el modelo reduce la tasa de degradación del 57,78% al 2,78% en este conjunto, adecuado para pilotos sin datos específicos del dominio.

## Benchmarks y rendimiento

Resultados held-out a 3 semillas (2.045 ítems ASR + 90 notas clínicas), según la model card:

| Metrica | Raw ASR | Base | SFT | SFT + GRPO |
|---|---|---|---|---|
| WER global | 0,3096 | 0,2946 (+4,84%) | 0,2673 (+13,65%) | 0,2577 (+16,74%) |
| Tasa de sobre-corrección / degradación | — | 26,68% | 12,18% | 9,26% |
| Degradación en AfriSpeech-Dialog (zero-shot) | — | 57,78% | — | 2,78% |
| WER en AfriSpeech-Dialog | — | 0,4260 | — | 0,3845 |
| WER hablantes sudafricanos no vistos | — | 0,3586 | — | 0,2932 |
| Recall entidades gold Eka Medical (zero-shot) | 35,18% | 41,27% | — | 42,93% |
| Banderas de hechos/números fabricados (N=20) | — | 14/20 | — | 10/20 |
| Pass global de política (N=20) | — | 30% | 45% | 40% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,8B parámetros en safetensors (51,6 GB en FP16/BF16), se requiere al menos ~52 GB en precisión completa y ~26-30 GB en cuantización de 8 bits, aunque el autor no publica cifras oficiales.
- GPU recomendadas: el entrenamiento usó 4× H200; para inferencia se recomiendan A100 80GB, H100 o H200 para precisión completa.
- Cabe en GPU consumer: no de forma holgada en FP16; sería necesario cuantizar (no se documentan cuantizaciones oficiales) para intentar encajar en RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors de Gemma 4, cabría esperar compatibilidad con vLLM, TGI o llama.cpp previa conversión, pero no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sotto Africa (este) | 25,8B | no disponible | 0,2577 | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8B | no disponible | 0,2946 | Apache 2.0 | Hugging Face |
| ASR crudo (MedASR/Parakeet) | no aplica | no disponible | 0,3096 | variable | comercial |

No se dispone de comparativas con otros modelos de corrección ASR médica en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el entrenamiento se centra en inglés africano y dominio clínico, por lo que el rendimiento fuera de ese ámbito es incierto.
- Riesgo de alucinación: el 40% de los ítems de la checklist de seguridad (N=20) no pasó la política global, y 10/20 mostraron banderas de hechos o números fabricados; requiere revisión humana en contextos clínicos.
- Limitaciones de contexto o idioma: solo se documenta inglés africano; la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener términos adicionales de Google que conviene verificar.
- Caveat para producción: el modelo está pensado como post-procesador de ASR, no como transcriptor autónomo; su uso sin un ASR previo no está validado.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación comunitaria.
- La fecha de creación (2026-12-07) y el contexto de competición sugieren que puede tratarse de un artefacto de evaluación, no de un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/coolAI/sotto-africa-gemma4-26b-a4b
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/coolAI/sotto-africa-dataset
- Writeup interactivo y demo: https://sotto-africa.lovable.app
- Código de la competición Halo (rama `work`): https://github.com/thestriver/halo/tree/work
- Anuncio en X: https://x.com/codevore1/status/2129820496493781252
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
