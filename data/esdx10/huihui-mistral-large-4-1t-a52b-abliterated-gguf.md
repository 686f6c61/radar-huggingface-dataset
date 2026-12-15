# esdx10/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF

## Resumen

Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF es una versión "abliterada" (sin censura) del modelo Mistral-Large-4-1T-A52B de Mistral AI, publicada por el usuario esdx10 en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 1,05 billones de parámetros totales y 52.000 millones de parámetros activos por token, lo que lo convierte en uno de los modelos abiertos de mayor escala disponibles en formato GGUF.

La abliteración se ha realizado íntegramente sobre el modelo en formato GGUF utilizando la herramienta `cvector-generator` de llama.cpp, sin depender de Transformers. El resultado es un modelo que mantiene la arquitectura y capacidades del original, pero con los mecanismos de rechazo y filtrado de seguridad significativamente reducidos. El repositorio ocupa 377,6 GB e incluye cuantizaciones de muy baja precisión (UD-Q2_K_XL, entre otras) para hacer viable la inferencia en hardware de consumo.

Su relevancia radica en que ofrece una alternativa sin restricciones de contenido sobre un modelo de escala masiva con soporte para 39 idiomas y una ventana de contexto de 262.144 tokens, orientada a investigación, pruebas controladas y entornos donde se requiere eliminar los sesgos de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 1.049.357.365.536 (~1,05 billones) |
| Parametros activos | 52.000 millones (52B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF: UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q3_K_XL (con parches de abliteración en Q3_K) |
| Idiomas soportados | 39 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado), con parches de abliteración en Q3_K |
| Modelo base | mistralai/Mistral-Large-4-1T-A52B |
| Tamano del repositorio | 377,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 1,05 billones de parámetros totales y 52.000 millones de parámetros activos por token. La arquitectura MoE permite que, pese al enorme tamaño total, solo una fracción de los parámetros se active en cada paso de inferencia, lo que reduce el coste computacional respecto a un modelo denso de tamaño equivalente.

La abliteración se ha aplicado sobre el modelo en formato GGUF mediante `cvector-generator` de llama.cpp. Este método identifica las direcciones en el espacio de activaciones asociadas al rechazo de contenido y las elimina mediante una proyección ortogonal, sin necesidad de reentrenar el modelo. El repositorio incluye además parches específicos para las cuantizaciones de unsloth (UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL y UD-Q3_K_XL) que sustituyen únicamente los pesos abliterados por versiones cuantizadas en Q3_K, lo que modifica el tamaño final de los pesos respecto al original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generación de texto conversacional multi-turno en 39 idiomas.
- Razonamiento de largo alcance gracias a la ventana de contexto de 262.144 tokens.
- Capacidad de código y matemáticas heredada del modelo base (no verificada en esta ficha).
- Soporte de tool calling y function calling (heredado del modelo base; no confirmado en la model card).
- Razonamiento multi-paso y uso en agentes (heredado del modelo base; no confirmado).
- Capacidades multilingües amplias: 39 idiomas, incluyendo español, inglés, francés, alemán, chino, árabe, hindi, coreano, japonés y lenguas europeas menos representadas como gaélico, maltés, esloveno o estonio.
- Modo sin censura: los mecanismos de rechazo han sido reducidos mediante abliteración, lo que permite generar contenido que el modelo base rechazaría.
- Compatibilidad con endpoints estándar de inferencia (tag `endpoints_compatible`).
- Conversacional (tag `conversational`).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la distribución de respuestas y a los sesgos del modelo base, comparando salidas con y sin ablación en entornos controlados.
- Evaluación de robustez de filtros de contenido: útil para probar sistemas de moderación y clasificadores de seguridad frente a un modelo que genera contenido sin restricciones.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas que el modelo base rechazaría, en entornos privados y bajo responsabilidad del usuario.
- Análisis de sesgos lingüísticos en 39 idiomas: la amplia cobertura idiomática permite estudiar cómo la abliteración afecta de forma desigual a distintos idiomas y culturas.
- Experimentación con cuantizaciones extremas (UD-IQ1_M, UD-Q2_K_XL): el repositorio sirve para medir la degradación de calidad de un MoE de 1T parámetros al comprimirlo a precisiones de 1-2 bits, un caso de estudio relevante para la comunidad de cuantización.
- Despliegue en entornos de investigación con llama.cpp: la inclusión de parches para cuantizaciones de unsloth facilita reproducir la abliteración sobre distintas variantes sin reentrenar.
- Benchmarking de infraestructura de inferencia: un modelo de 1T parámetros en GGUF es un caso de prueba exigente para medir throughput y latencia de llama.cpp en clústeres multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. El repositorio completo ocupa 377,6 GB; la cuantización UD-Q2_K_XL (9 shards) requiere aproximadamente 250-300 GB de VRAM o memoria unificada. Las cuantizaciones UD-IQ1_M y UD-IQ1_S reducen el requisito por debajo de 200 GB, a costa de una degradación notable de calidad.
- GPU recomendadas: clústeres multi-GPU con A100 80GB, H100 80GB o H200. Un solo nodo de 8x H100 80GB (640 GB) permite cargar las cuantizaciones más grandes con margen para el contexto.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 1-2 GPUs de gama alta. Solo es viable en hardware de consumo mediante offloading masivo a RAM del sistema, con latencias muy elevadas.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli -m ... -c 262144`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamaño (52B parámetros activos) y la cuantización extrema, se espera un throughput bajo en comparación con modelos densos de 70B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF | ~1,05T | 52B | 262.144 | MIT | GGUF en HF |
| mistralai/Mistral-Large-4-1T-A52B (base) | ~1,05T | 52B | 262.144 | MIT | HF (pesos originales) |
| unsloth/Mistral-Large-4-1T-A52B | ~1,05T | 52B | 262.144 | MIT | GGUF cuantizado en HF |
| huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF | ~1,05T | 52B | 262.144 | MIT | GGUF en HF |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre otros modelos MoE de escala comparable (1T parámetros) en la información proporcionada. La diferencia principal entre las variantes es la abliteración (eliminación de mecanismos de rechazo) y el formato de cuantización.

## Limitaciones y advertencias

- La abliteración reduce significativamente el filtrado de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado. El propio autor advierte de que no es adecuado para audiencias generales ni para aplicaciones que requieran alta seguridad.
- Riesgo elevado de alucinación y de respuestas dañinas sin las salvaguardas del modelo base.
- La cuantización extrema (UD-IQ1_M, UD-IQ2_XXS) degrada la calidad de forma notable; las cuantizaciones Q2_K_XL y Q3_K_XL ofrecen un mejor equilibrio, pero siguen siendo precisiones muy bajas para un modelo de 1T parámetros.
- Los parches de abliteración en Q3_K modifican el tamaño de los pesos respecto al original, lo que puede complicar la reproducibilidad y la verificación de integridad.
- La licencia MIT permite uso comercial, pero el autor recomienda limitar el uso a investigación, pruebas o entornos controlados, y exime de responsabilidad a huihui.ai por las consecuencias derivadas del uso.
- No se han publicado benchmarks que permitan verificar el impacto de la abliteración en el rendimiento del modelo (MMLU, HumanEval, GSM8K, etc.).
- El contexto de 262.144 tokens es teórico; en la práctica, el uso de contexto largo con cuantizaciones de 1-2 bits puede degradar la coherencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esdx10/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Mistral-Large-4-1T-A52B
- Herramienta cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- README del parche unsloth: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF/blob/main/patch-unsloth/README-patch-unsloth.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
