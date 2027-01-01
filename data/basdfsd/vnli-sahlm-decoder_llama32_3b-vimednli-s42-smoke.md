# BASDFSD/vnli-sahlm-decoder_llama32_3b-vimednli-s42-smoke

## Resumen

El modelo `vnli-sahlm-decoder_llama32_3b-vimednli-s42-smoke`, publicado por el usuario BASDFSD, es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` orientado a inferencia de lenguaje natural (NLI) en vietnamita, etiquetado en Hugging Face con la pipeline `text-classification` y el idioma `vi`. Se trata de un experimento de tipo "smoke test": la propia model card advierte de que los resultados corresponden a una prueba de pipeline sobre 48 ejemplos y que las métricas "carecen de significado".

El modelo parte de un decoder Llama 3.2 de 3B parámetros, del que se congelan los pesos en cuantización de 4 bits y se entrena únicamente un subconjunto de 48.636.931 parámetros (aproximadamente el 1,5 % del total) sobre el conjunto de datos ViMedNLI con semilla 42. El entrenamiento declarado dura 0,1 minutos en una NVIDIA H200 con un pico de 38,6 GiB de memoria.

Su relevancia es limitada: no es un modelo listo para producción, sino un artefacto reproducible de un pipeline de evaluación que muestra cómo adaptar un LLM decoder a una tarea de clasificación de 3 clases (NLI) en vietnamita mediante ajuste parcial. Resulta útil como referencia metodológica para quienes trabajen con ViMedNLI o con técnicas de congelación de pesos en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.2), adaptado a clasificacion de texto |
| Parametros totales | 3.261.386.755 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenados | 48.636.931 |
| Longitud de contexto | no disponible (heredada de Llama 3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Pesos del decoder congelados en 4 bits; `best.pt` con pesos entrenados |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible (la model card indica que aplican las licencias de los modelos base) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder de 3.261 millones de parámetros. Para la tarea de NLI se congela la mayor parte del backbone en cuantización de 4 bits y se entrena una fracción reducida de parámetros (48.636.931, en torno al 1,5 % del total). El artefacto `best.pt` almacena los pesos entrenados, mientras que los pesos congelados del decoder en 4 bits provienen del modelo base.

El entrenamiento se realiza sobre ViMedNLI (NLI en dominio médico vietnamita) con semilla 42. Los datos declarados son mínimos: 0,1 minutos de entrenamiento en una NVIDIA H200 con un pico de 38,6 GiB. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del ajuste parcial con pesos congelados en 4 bits.

## Capacidades

- Clasificación de pares de frases en vietnamita para la tarea de inferencia de lenguaje natural (NLI), presumiblemente en 3 clases (implicación, contradicción, neutral), aunque no se detalla el etiquetado.
- Adaptación de un LLM decoder de propósito general a una tarea discriminativa de clasificación de texto.
- Inferencia por lotes (se reporta latencia con batch 32).
- Capacidades de generación de texto, razonamiento, código, matemáticas, tool calling o agentes: no disponibles en este ajuste, ya que la pipeline declarada es `text-classification`.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para vietnamita.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación metodológica de ajuste parcial en 4 bits: el modelo sirve como referencia reproducible (semilla 42) para comparar técnicas de congelación de pesos en un LLM decoder de 3B sobre una tarea de clasificación.
- Investigación sobre NLI en vietnamita en dominio médico: permite reproducir el pipeline de ViMedNLI con un backbone Llama 3.2 y comprobar la viabilidad del enfoque antes de escalar a un entrenamiento completo.
- Clasificación de pares de frases como componente de un pipeline de extracción de relaciones en textos médicos en vietnamita, siempre que se reentrene con datos suficientes.
- Benchmark interno de latencia y memoria: la model card reporta 5,23 ms/ejemplo con batch 32 en H200, útil como línea base de rendimiento de un modelo de 3B en 4 bits.
- Prototipado de clasificadores basados en LLM decoder para idiomas de bajos recursos, empleando el ajuste parcial como alternativa a un fine-tuning completo.
- Pruebas de integración en infraestructura de inferencia PyTorch: el artefacto `best.pt` puede cargarse en pipelines de evaluación para validar el flujo de extremo a extremo.
- Validación de datos de ViMedNLI: los identificadores de ejemplo se refieren al dataset original, lo que permite trazar predicciones hasta las instancias concretas.

## Benchmarks y rendimiento

Los únicos resultados reportados en la model card se corresponden con una prueba de pipeline sobre 48 ejemplos y el propio autor advierte de que las métricas carecen de significado.

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0.1667 | 0.3333 |
| test | 0.1667 | 0.3333 |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento reporta un pico de 38,6 GiB en H200, lo que incluye el estado de entrenamiento. La inferencia con pesos en 4 bits de un modelo de 3B debería ser considerablemente inferior, pero no se especifica.
- GPU recomendadas para entrenamiento: NVIDIA H200 (única reportada, con 38,6 GiB de pico).
- GPU consumer: no disponible; no se han publicado mediciones en GPUs de consumo.
- Opciones de despliegue: PyTorch (`best.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 5,23 ms por ejemplo con batch 32 en NVIDIA H200.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de otros modelos NLI en vietnamita en la información disponible, por lo que no puede establecerse una comparativa de rendimiento fiable. A continuación se recogen únicamente los datos estructurales conocidos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vnli-sahlm-decoder_llama32_3b-vimednli-s42-smoke | 3.261.386.755 (48,6 M entrenados) | no disponible | NLI (vi) | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.261.386.755 | no disponible | Generacion de texto | Licencia Llama 3.2 | Hugging Face |
| Alternativas NLI en vietnamita | no disponible | no disponible | NLI | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que los resultados son de una prueba de pipeline sobre 48 ejemplos y que las métricas "carecen de significado"; el modelo no debe usarse en producción tal como está.
- Macro-F1 de 0.1667 y accuracy de 0.3333, compatibles con un rendimiento aleatorio en una tarea de 3 clases.
- Licencia no disponible de forma directa; la model card indica que aplican las licencias de los modelos base, por lo que deben revisarse las condiciones de `meta-llama/Llama-3.2-3B-Instruct` antes de cualquier uso comercial.
- El modelo está etiquetado únicamente para vietnamita; su comportamiento en otros idiomas no está documentado.
- La cuantización de los pesos congelados a 4 bits limita la precisión del backbone respecto al modelo base en precisión completa, sin que se haya cuantificado el impacto.
- No se documentan sesgos ni tasas de alucinación; al tratarse de un clasificador de pares de frases, el riesgo de alucinación se manifiesta como clasificaciones incorrectas.
- No se especifica la longitud máxima de entrada admitida ni la ventana de contexto efectiva usada en el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-decoder_llama32_3b-vimednli-s42-smoke
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
