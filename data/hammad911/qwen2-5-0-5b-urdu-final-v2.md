# hammad911/qwen2.5-0.5b-urdu-final-v2

## Resumen

`hammad911/qwen2.5-0.5b-urdu-final-v2` es un ajuste fino del modelo base Qwen2.5-0.5B desarrollado por el usuario hammad911 en el marco de un proyecto universitario (CS 417). El modelo parte de la arquitectura Qwen2 de 0,5B parametros (494.032.768 pesos en el Hub) y aplica dos fases de preentrenamiento continuado con corpus predominantemente en urdu (60M tokens al 70% urdu y 58M adicionales al 75% urdu), seguidas de un ajuste supervisado con 51.600 ejemplos bilingues en formato ChatML, mayoritariamente en urdu.

El objetivo es adaptar un modelo pequeno y de contexto estandar al urdu, un idioma con menos recursos que el ingles, manteniendo cierta capacidad bilingue urdu-ingles. Es relevante como ejemplo de adaptacion linguistica de bajo coste sobre un modelo de 0,5B, aunque el propio autor advierte que el preentrenamiento continuado degrada la calidad en ingles (0,98 bits por byte frente a 0,83 del Qwen2.5-0.5B original).

La ficha se basa exclusivamente en los metadatos y la model card publicados; no hay informacion sobre licencia, benchmarks ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen/Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu), en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-0.5B (familia Qwen2), con 494 millones de parametros. Sobre esa base se aplicaron dos etapas de preentrenamiento continuado: la primera con 60M tokens al 70% urdu y la segunda con 58M tokens al 75% urdu. El corpus de preentrenamiento incluye Express News, Wikipedia en urdu, CC-100 Urdu y FineWeb-Edu, con un total aproximado de 118M tokens entre ambas etapas; el corpus no se redistribuye.

Posteriormente se realizo un ajuste supervisado con 51.600 ejemplos bilingues en formato ChatML (aproximadamente 70% urdu). Los datos de instruccion incluyen preguntas y respuestas, hechos, resumenes, traducciones, comprension lectora y conversaciones generadas por Gemma 4 26B-A4B (Apache 2.0); pares de frases traducidos por personas (TED talks, Global Voices, Tatoeba) filtrados con similitud LaBSE >= 0,8; resumenes de XL-Sum Urdu (CC-BY-NC-SA-4.0); SmolTalk para ingles; y 300 ejemplos semilla redactados con Claude. Se eliminaron filas solapadas con los conjuntos de test o cercanas a los prompts del juez, y no se usaron filas de Alpaca, urdu-instruct ni Aya traducidas automaticamente. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con plantilla ChatML.
- Responder preguntas factuales, resumenes, traduccion y comprension lectora en urdu (segun los datos de instruccion).
- Conversacion multi-turno mediante `apply_chat_template` con roles system/user/assistant.
- Capacidad bilingue urdu-ingles, aunque con degradacion documentada en ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en urdu para prototipos academicos: el modelo acepta mensajes ChatML y puede mantener dialogos basicos en urdu con un coste de inferencia muy bajo (0,5B parametros), adecuado para demos y experimentos de curso.
- Traduccion y pares de frases urdu-ingles: entrenado con pares filtrados por LaBSE, puede usarse para traduccion sencilla de frases cortas en entornos de bajo recurso, siempre con revision humana.
- Resumen de textos en urdu: los datos de instruccion incluyen resumenes de XL-Sum Urdu, por lo que puede generar resumenes breves de parrafos en urdu para tareas de estudio.
- Educacion y ejercicios de comprension lectora: puede generar preguntas y respuestas sobre textos en urdu, util en materiales didacticos de bajo coste.
- Investigacion sobre adaptacion linguistica de modelos pequenos: sirve como referencia reproducible de preentrenamiento continuado y SFT en un idioma de bajos recursos.
- Generacion de datos sinteticos en urdu: puede producir borradores de conversaciones o preguntas en urdu para ampliar datasets, con filtrado posterior.
- Despliegue en entornos con recursos limitados: al tener 0,5B parametros, es viable en CPU o GPU de gama baja para tareas de generacion de texto no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica de calidad en ingles: 0,98 bits por byte en texto web en ingles, frente a 0,83 del Qwen2.5-0.5B original, lo que indica degradacion en ingles tras el preentrenamiento continuado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 494M parametros en fp16 se situa en torno a 1 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,3-0,4 GB (estimacion a partir del tamano, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; tambien viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (libreria indicada en el Hub), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hammad911/qwen2.5-0.5b-urdu-final-v2 | 494M | no disponible | ur, en | no disponible | Ajuste en urdu sobre Qwen2.5-0.5B |
| Qwen/Qwen2.5-0.5B | 494M | no disponible en esta ficha | multilingue (segun Qwen) | no disponible en esta ficha | Modelo base; mejor ingles (0,83 bpb) |
| Otros modelos urdu de ~0,5B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de investigacion de 0,5B entrenado con una sola semilla; la variabilidad entre ejecuciones no esta caracterizada.
- El autor advierte que afirma hechos incorrectos con confianza y puede mezclar idiomas o no detenerse al generar.
- No debe usarse para preguntas medicas, legales, religiosas u otras de importancia.
- El preentrenamiento continuado redujo la calidad en ingles: 0,98 bits por byte frente a 0,83 del Qwen2.5-0.5B original.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, parte de los datos de instruccion (XL-Sum Urdu) tiene licencia CC-BY-NC-SA-4.0, lo que puede restringir el uso comercial.
- Longitud de contexto no documentada en la informacion disponible.
- Sin benchmarks publicados; el rendimiento real en urdu no esta cuantificado.
- El corpus de preentrenamiento no se redistribuye, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/hammad911/qwen2.5-0.5b-urdu-final-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
