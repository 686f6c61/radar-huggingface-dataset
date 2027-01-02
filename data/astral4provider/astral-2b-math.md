# Astral4Provider/Astral-2B-Math

## Resumen

Astral-2B-Math es un fine-tune experimental de Qwen3.5-2B publicado por Astral4Provider el 11 de diciembre de 2026, orientado a reducir la verbosidad en el razonamiento de modelos de instrucciones. El enfoque consiste en entrenar al modelo para razonar internamente en ruso y responder en ingles, con el objetivo de acortar las trazas internas en consultas triviales. Segun la model card, en una evaluacion informal de 40 prompts el modelo redujo el uso de tokens un 97,6 % en cinco ejemplos representativos frente al Qwen3.5-2B base.

El modelo parte de Qwen3.5-2B, con 1.942.653.248 parametros segun los metadatos del Hub, y se distribuye en formato GGUF para llama.cpp y llama.zig. La model card menciona tambien un proyector multimodal (`F16-mmproj.gguf`) y etiquetas de vision-language-model, aunque las capacidades de vision no estan documentadas con detalle. Es relevante ahora como prueba de concepto sobre eficiencia de tokens en inferencia local, no como sustituto de un modelo generalista: el autor advierte de olvido catastrofico tras entrenar con solo 2.400 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B; no se detalla en la model card) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 y F16-mmproj disponibles; otras cuantizaciones no disponibles) |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / llama.zig) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-2B con 1.942.653.248 parametros, exportado en GGUF mediante Unsloth. Los artefactos publicados son `Qwen3.5-2B.BF16.gguf` (3,9 GB) y `Qwen3.5-2B.F16-mmproj.gguf`, este ultimo un proyector multimodal. Los metadatos del Hub listan como modelos base tanto `qwen/qwen3.5-2b` como `Deepseek/DeepseekV4.1-Flash-1214`, aunque la model card solo describe el fine-tune sobre Qwen3.5-2B.

El entrenamiento se realizo con 2.400 ejemplos y busca que el modelo razone internamente en ruso (por ejemplo, trazas del tipo "9 + 8 = 17 яблок") antes de emitir la respuesta final en ingles, omitiendo introducciones y elaboraciones extensas. No se documentan datos sobre composicion del dataset, numero de tokens de entrenamiento, RLHF ni DPO. El autor califica la version 1 como prueba de concepto y planea una version 2 con 20.000 ejemplos para mejorar la aritmetica multi-paso y recuperar capacidad de programacion.

## Capacidades

- Generacion de texto en ingles con trazas internas breves en ruso.
- Aritmetica basica y preguntas factuales cortas.
- Alta eficiencia de tokens: segun la model card, 50+ tokens/s en BF16 en pruebas locales.
- Soporte multimodal potencial: el repo incluye un proyector mmproj y etiquetas de vision-language-model, aunque no se documentan tareas de vision concretas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fiable; el autor lo senala explicitamente como debilidad.
- Idiomas: ruso (razonamiento interno) e ingles (respuesta).

## Casos de uso

- Respuestas rapidas a preguntas factuales cortas: el modelo responde en una o dos frases con trazas internas minimas, adecuado para FAQs y consultas simples.
- Calculo aritmetico basico en asistentes locales: sumas, multiplicaciones y problemas de una etapa, con una reduccion de tokens de hasta el 96,2 % en los ejemplos publicados frente al modelo base.
- Inferencia en hardware modesto: al ser un GGUF de 3,9 GB en BF16, cabe en GPU de consumo y en CPU con llama.cpp, util para demos y prototipos.
- Experimentos de investigacion sobre razonamiento cross-lingual: sirve como referencia para estudiar si razonar en un idioma distinto al de respuesta reduce la verbosidad.
- Evaluacion de eficiencia de tokens en pipelines de generacion: puede integrarse en pruebas comparativas frente a Qwen3.5-2B base y otros modelos de 2B.
- Chat conversacional acotado en ingles: conversaciones de un turno o multi-turno corto donde no se requieran respuestas extensas.

## Benchmarks y rendimiento

La model card publica una evaluacion informal de 40 prompts sobre aritmetica basica y consultas generales, con cinco ejemplos representativos:

| Prompt | Astral-2B-Math (RU) | Qwen3.5-2B base (EN) | Reduccion de tokens |
|---|---|---|---|
| `hi` | ~8 tokens | ~110 tokens | 92,7 % |
| `whats the capital of France` | ~7 tokens | ~184 tokens | 96,2 % |
| `what is 8 x 8` | ~13 tokens | ~174 tokens | 92,5 % |
| `if john has 8 apples...` | ~34 tokens | ~222 tokens | 84,7 % |
| `if 8 + 8 is 16 then...` | ~17 tokens | ~2.570 tokens | 99,3 % |
| Total (5 prompts) | ~79 tokens | ~3.260 tokens | 97,6 % |

En el ultimo ejemplo, el modelo base alcanzo su limite maximo de tokens y se trunco. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,9 GB en BF16 para el modelo principal; el proyector mmproj anade peso adicional no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU de consumo con al menos 4-6 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4090; en entornos profesionales no se documentan pruebas con A100 ni H100.
- Cabe en GPU de consumo en BF16; con cuantizaciones GGUF de menor precision el requisito seria inferior, aunque no se publican esos ficheros.
- Opciones de despliegue: llama.cpp y llama.zig (etiquetas del repo); Ollama, vLLM y TGI no estan documentados para este modelo.
- Rendimiento: el autor reporta 50+ tokens/s en BF16 en pruebas locales; no se especifica el hardware usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astral-2B-Math | 1.942.653.248 | no disponible | 97,6 % menos tokens en 5 prompts (evaluacion informal) | MIT | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2B (segun nombre) | no disponible | Referencia de la comparativa; mayor verbosidad | no disponible en la informacion proporcionada | disponible en Hugging Face (`qwen/qwen3.5-2b`) |
| DeepseekV4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | listado como modelo base en los metadatos |

No se dispone de datos sobre otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Olvido catastrofico: entrenado con solo 2.400 ejemplos, pierde capacidades generales del modelo base.
- Debil en ingenieria de software y razonamiento multi-paso; en una prueba de Pygame Snake genero una pantalla en blanco con movimiento invertido y falla en problemas de velocidad relativa.
- Respuestas muy breves (una o dos frases): no apto para composicion de texto largo.
- Riesgo de alucinacion en preguntas factuales y problemas logicos, no evaluado formalmente.
- La evaluacion de eficiencia de tokens es informal (40 prompts, cinco mostrados) y no constituye un benchmark estandar.
- El razonamiento interno en ruso puede ser confuso o inesperado en aplicaciones que registren o auditen trazas internas.
- Modelo experimental (prueba de concepto): el autor planea cambios sustanciales en la version 2.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y sus terminos no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Astral4Provider/Astral-2B-Math
- Modelo base Qwen3.5-2B: https://huggingface.co/qwen/qwen3.5-2b
- Modelo base DeepseekV4.1-Flash-1214: no disponible (listado en metadatos sin URL verificada)
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Repositorio llama.zig: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible
