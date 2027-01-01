# BASDFSD/vnli-sahlm-mdeberta_llama-vimednli-s42-smoke

## Resumen

El modelo `vnli-sahlm-mdeberta_llama-vimednli-s42-smoke`, publicado por el usuario BASDFSD en Hugging Face, es un clasificador de texto para inferencia de lenguaje natural (NLI) en vietnamita. Combina dos modelos base: un encoder `microsoft/mdeberta-v3-base` y un decoder `meta-llama/Llama-3.2-3B-Instruct`, con un total de 3.546.506.499 parámetros, de los cuales solo 333.756.675 fueron entrenados. El pipeline declarado es `text-classification` y el idioma soportado es únicamente vietnamita (`vi`).

Se trata de un experimento de tipo smoke test, tal y como indica la propia model card ("Pipeline test on 48 examples. The scores are meaningless"), con resultados de evaluación muy bajos (Macro-F1 de 0,2767 en dev y 0,4720 en test). El repositorio ocupa 1,3 GB e incluye un fichero `best.pt` con los pesos entrenados, mientras que los pesos congelados del decoder en cuantización de 4 bits provienen del modelo base. La licencia no está declarada explícitamente en el repositorio, aunque la model card indica que se aplican las licencias de los modelos base.

La relevancia de este modelo es fundamentalmente metodológica: sirve como ejemplo de hibridación encoder-decoder para clasificación NLI en un idioma de bajos recursos como el vietnamita, y documenta el coste de entrenamiento (0,2 minutos en una NVIDIA H200 con un pico de 50,0 GiB de VRAM) y la latencia medida (7,00 ms por ejemplo con batch de 32 en H200). No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida encoder-decoder: mDeBERTa-v3-base (encoder) + Llama-3.2-3B-Instruct (decoder congelado en 4 bits) |
| Parametros totales | 3.546.506.499 |
| Parametros activos | No aplica (no es MoE); 333.756.675 parámetros entrenados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del decoder congelados en 4 bits (según model card); no se detallan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible (se aplican las licencias de los modelos base: mDeBERTa-v3-base y Llama-3.2-3B-Instruct) |
| Formato de pesos | PyTorch (`best.pt`), librería `pytorch` |

## Arquitectura y entrenamiento

El modelo combina un encoder `microsoft/mdeberta-v3-base` con un decoder `meta-llama/Llama-3.2-3B-Instruct` congelado y cuantizado a 4 bits. El total de parámetros es de 3.546.506.499, de los que solo 333.756.675 se entrenaron, lo que indica que el encoder y probablemente una cabeza de clasificación fueron los componentes ajustados, mientras que el decoder de Llama permaneció fijo. El fichero `best.pt` contiene los pesos entrenados; los pesos del decoder congelado en 4 bits proceden del modelo base.

El entrenamiento fue muy breve: 0,2 minutos en una NVIDIA H200 con un pico de 50,0 GiB de memoria. El dataset utilizado es `vimednli` (NLI en vietnamita) con semilla 42. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card advierte explícitamente que se trata de una prueba de pipeline sobre 48 ejemplos y que las puntuaciones carecen de significado.

## Capacidades

- Clasificación de texto para NLI (inferencia de lenguaje natural) en vietnamita, con etiquetas de implicación, contradicción y neutralidad (según el estándar del dataset vimednli).
- Generación de texto y razonamiento a través del decoder Llama-3.2-3B-Instruct congelado, aunque no se documenta su uso efectivo en el pipeline.
- Capacidad multilingüe limitada al vietnamita como idioma declarado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni thinking mode.
- No se documenta modo de razonamiento multi-paso.

## Casos de uso

- Investigación en NLI para vietnamita: el modelo sirve como punto de partida para experimentos de clasificación de pares de oraciones (premisa-hipótesis) en vietnamita, aunque los resultados actuales no son fiables para uso real.
- Evaluación de arquitecturas híbridas encoder-decoder: permite estudiar cómo combinar un encoder multilingüe como mDeBERTa-v3-base con un decoder cuantizado como Llama-3.2-3B-Instruct para tareas de clasificación.
- Pruebas de pipeline de bajo coste: el entrenamiento de 0,2 minutos en H200 lo hace útil como smoke test para validar infraestructura de entrenamiento y evaluación antes de lanzar experimentos mayores.
- Detección de contradicciones en textos vietnamitas: en un escenario de verificación de hechos, podría clasificar si una afirmación contradice una fuente, siempre que se reentrene con datos suficientes.
- Análisis de coherencia en datasets de preguntas y respuestas en vietnamita: útil para filtrar pares inconsistentes en procesos de curación de datos.
- Benchmarking de cuantización 4 bits en decoders: permite medir el impacto de congelar un decoder Llama cuantizado en tareas de clasificación supervisada.

## Benchmarks y rendimiento

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0,2767 | 0,3333 |
| test | 0,4720 | 0,4792 |

La model card advierte que estos resultados provienen de una prueba de pipeline sobre 48 ejemplos y que las puntuaciones carecen de significado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 1,3 GB en disco y el entrenamiento alcanzó un pico de 50,0 GiB en NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (utilizada en el entrenamiento y en la medición de latencia).
- ¿Cabe en consumer GPU? No disponible; con 3.546.506.499 parámetros totales y decoder en 4 bits, es probable que requiera al menos una GPU con 16-24 GB, pero no se confirma en la información proporcionada.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 7,00 ms por ejemplo con batch de 32 en NVIDIA H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vnli-sahlm-mdeberta_llama-vimednli-s42-smoke | 3.546.506.499 (333.756.675 entrenados) | No disponible | Macro-F1 dev 0,2767; test 0,4720 (48 ejemplos, no significativo) | No disponible (aplican licencias de base) | Hugging Face, 0 descargas, 0 likes |
| microsoft/mdeberta-v3-base | No disponible en la información | No disponible | No disponible | No disponible | Modelo base ampliamente disponible |
| meta-llama/Llama-3.2-3B-Instruct | No disponible en la información | No disponible | No disponible | Licencia Llama 3.2 | Modelo base ampliamente disponible |
| Modelos NLI en vietnamita específicos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de evaluación no son significativos: la model card indica explícitamente que es una prueba de pipeline sobre 48 ejemplos y que las puntuaciones carecen de significado.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un dataset pequeño de vietnamita puede heredar sesgos del corpus y de los modelos base.
- Riesgo de alucinación: el decoder Llama-3.2-3B-Instruct congelado puede generar texto plausible pero incorrecto si se usa en modo generativo; en clasificación, el riesgo es menor pero los resultados no son fiables.
- Limitaciones de idioma: solo vietnamita; no se documenta soporte para castellano ni otros idiomas.
- Restricciones de licencia: la licencia no está declarada en el repositorio; se aplican las licencias de los modelos base, lo que incluye la licencia de Llama 3.2, con posibles restricciones para uso comercial.
- Caveat para producción: no es un modelo apto para producción; es un experimento de smoke test con 0 descargas y sin validación robusta.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-mdeberta_llama-vimednli-s42-smoke
- Modelo base encoder: https://huggingface.co/microsoft/mdeberta-v3-base
- Modelo base decoder: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
