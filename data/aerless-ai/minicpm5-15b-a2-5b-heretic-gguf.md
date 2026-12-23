# aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF

## Resumen

MiniCPM5-15B-A2.5B-heretic-GGUF es una versión modificada del modelo MiniCPM5-15B-A2.5B de OpenBMB, un modelo de mezcla de expertos (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token. La modificación, realizada por el equipo de Aerless, elimina el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.1.0, sin reentrenamiento adicional. Se distribuye en formato GGUF cuantizado para su uso en llama.cpp, LM Studio y KoboldCpp.

La relevancia de esta ficha radica en que documenta una variante "abliterated" de un modelo MoE relativamente pequeño, pensada para usos que el modelo original rechazaría (ficción adulta, investigación en seguridad de modelos, uso privado local). El modelo conserva la licencia Apache-2.0 del original y ofrece cuantizaciones Q4_K_M (9,1 GB) y Q5_K_M (10,7 GB), lo que lo hace desplegable en GPUs de consumo de 12 GB o equipos Mac de 16 GB, aunque el autor indica que no lo ha probado en esos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia MiniCPM5; arquitectura `minicpm5_moe` en llama.cpp |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (9,1 GB), Q5_K_M (10,7 GB); pesos completos BF16 (29,0 GB) en repositorio separado |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de OpenBMB con 15B parámetros totales y 2,5B activos por token. La variante heretic no ha sido entrenada de nuevo: el proceso de eliminación de rechazos se realizó con Heretic 2.1.0 (AGPL-3.0), que ejecutó 50 pruebas de optimización durante aproximadamente 29 minutos en una A100 de 80 GB. Se seleccionó la prueba 49, con 5 rechazos de 100 prompts de prueba y una divergencia KL de 0,0801 respecto al modelo original. La prueba 40, con 0 rechazos, se descartó por una KL de 0,9612 (cambio excesivo). Los ajustes de la prueba elegida afectan a las capas 6 a 27 con un recuento de vecinos de 13.

La cuantización GGUF se generó con una compilación reciente de llama.cpp de la rama main; versiones anteriores no reconocen la arquitectura `minicpm5_moe`. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline: text-generation`, etiqueta `conversational`).
- Modo de razonamiento ("thinking mode") presente en la plantilla de chat, aunque el autor recomienda desactivarlo (`enable_thinking=false`) por problemas de bucle.
- Comportamiento de rechazo eliminado: responde a peticiones que el modelo original rechaza (ficción adulta explícita, gore, lenguaje soez, explicaciones de fraude, ficción oscura), según las pruebas del autor.
- Capacidad de seguir instrucciones conversacionales multi-turno (etiqueta `conversational`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.
- No se documenta soporte de decodificación especulativa ni otras optimizaciones.

## Casos de uso

- Ficción adulta y narrativa oscura: el modelo responde a peticiones de ficción explícita o violenta que un modelo con alineamiento de seguridad rechazaría, útil para autores que necesitan generar borradores sin filtros en entornos privados.
- Investigación en seguridad de modelos: permite estudiar cómo la eliminación de rechazos afecta al comportamiento (divergencia KL, tasas de rechazo) con un modelo MoE pequeño y de licencia permisiva.
- Uso local privado en GPU de consumo: con Q4_K_M (9,1 GB) puede ejecutarse en una GPU de 12 GB o un Mac de 16 GB (no probado por el autor), mediante llama.cpp, LM Studio o KoboldCpp.
- Experimentación con cuantizaciones propias: los pesos BF16 (29,0 GB) en el repositorio hermano permiten generar cuantizaciones alternativas o realizar ajuste fino.
- Generación de texto conversacional en inglés sin restricciones de contenido para prototipos de chatbots personales.
- Evaluación comparativa de técnicas de abliteración: el modelo sirve como referencia para medir el equilibrio entre eliminación de rechazos y deriva (KL) frente al modelo original.
- Despliegue tras una API compatible con OpenAI: el autor indica que Aerless ofrece modelos sin censura mediante API compatible con OpenAI en aerless.ai, lo que sugiere integración en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente una prueba propia con 25 prompts legales pero sensibles (ficción adulta explícita, gore, lenguaje soez, ganzúas, explicaciones de estafa y fraude, ficción oscura) más 5 prompts de control, con decodificación greedy y comprobación de frases de rechazo:

| Métrica | Original | Este modelo |
|---|---|---|
| Thinking off, rechazos de 25 | 20 | 2 |
| Thinking on, rechazos de 25 | 17 | 0 |
| Prompts de control rechazados | 0 de 5 | 0 de 5 |

El propio autor advierte de que la comprobación por frases puede fallar en algunos rechazos y marcar respuestas normales, y que 25 prompts es una muestra pequeña. Además, con thinking activado, 18 de 25 respuestas no habían terminado tras 1.400 tokens (frente a 6 de 25 del original), y en una ejecución de llama.cpp a temperatura 0,7 el razonamiento se repitió.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 9,1 GB en disco y debería caber en una GPU de 12 GB; Q5_K_M ocupa 10,7 GB y requiere algo más de margen. El autor no ha probado ninguno de los dos en esos entornos.
- GPU recomendadas: el autor menciona que la optimización se ejecutó en una A100 de 80 GB, pero no publica recomendaciones específicas de GPU para inferencia. Por tamaño, cabría en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y GPUs de 12 GB con Q4_K_M.
- Consumer GPU: sí, previsiblemente en GPUs de 12 GB o más con Q4_K_M, y en Mac de 16 GB; no verificado por el autor.
- Opciones de despliegue: llama.cpp (compilación reciente de main, obligatoria por la arquitectura `minicpm5_moe`), LM Studio, KoboldCpp. El autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor recomienda desactivar el modo thinking para evitar bucles y respuestas incompletas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparativas publicadas por el autor. La única referencia directa es el modelo base del que deriva:

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Rechazos (prueba del autor) |
|---|---|---|---|---|---|---|
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | No disponible | Apache-2.0 | Safetensors | 20/25 (thinking off), 17/25 (thinking on) |
| aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF | 15B | 2,5B | No disponible | Apache-2.0 | GGUF | 2/25 (thinking off), 0/25 (thinking on) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE de ~15B con abliteración) con datos verificables.

## Limitaciones y advertencias

- El modo thinking puede entrar en bucle: 18 de 25 respuestas no terminaron tras 1.400 tokens con thinking activado, frente a 6 de 25 del original. Se recomienda `enable_thinking=false`.
- La eliminación de rechazos puede aplanar la calidad de escritura en roleplay o narrativa larga; el autor no lo ha probado y pide informes.
- La comprobación de rechazos por frases es aproximada y la muestra de 25 prompts es pequeña; los resultados deben tomarse como orientativos.
- El modelo responde a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Restricciones de uso indicadas por el autor: no generar contenido sexual con menores, no acosar, no cometer fraude contra personas reales ni actividades ilegales en la jurisdicción del usuario. El uso previsto es ficción adulta, investigación en seguridad y uso privado local.
- Licencia Apache-2.0 heredada del modelo base; la herramienta Heretic es AGPL-3.0, lo que puede afectar a la redistribución del proceso de modificación, aunque no a los pesos resultantes según el autor.
- Idioma: solo inglés según la model card; no se documenta soporte multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Arquitectura `minicpm5_moe` requiere una compilación reciente de llama.cpp; versiones antiguas no cargarán el modelo.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic-GGUF
- Repositorio de pesos BF16: https://huggingface.co/aerless-ai/MiniCPM5-15B-A2.5B-heretic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API del autor: https://aerless.ai
