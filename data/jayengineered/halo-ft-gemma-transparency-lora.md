# jayEngineered/halo-ft-gemma-transparency-lora

## Resumen

Halo-ft-gemma-transparency-lora es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario jayEngineered sobre el modelo base `google/gemma-4-26B-A4B-it`. El adaptador no busca mejorar capacidades generales, sino modificar el comportamiento del modelo en lo que el autor denomina "conciencia de entrenamiento y evaluación" (training/grading-awareness) y en el uso de "lenguaje secreto", entrenándolo hacia una mayor transparencia. Se trata, por tanto, de un artefacto de investigación conductual más que de un modelo de propósito general.

El adaptador tiene un tamaño de 91.948.840 bytes (aproximadamente 92 MB) en formato safetensors y se distribuye bajo la licencia Gemma, heredada del modelo base. El entrenamiento se realizó con rango 64, alpha 128, learning rate 1e-4 con schedule coseno, 3 pasos de warmup y 42 pasos totales equivalentes a 6 épocas sobre un dataset de 3.720 filas.

La relevancia de esta ficha es limitada y fundamentalmente metodológica: el propio autor advierte que el adaptador no ofrece ninguna garantía de prevención, que la evaluación se hizo sobre sondas con plantilla fija (templated probes) y que la generalización más allá de esas sondas no está demostrada. Además, con 6 épocas y una pérdida cercana a cero, existe riesgo de memorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible para el adaptador; el modelo base es un MoE de 26B (dato nominal del nombre, no confirmado en la informacion) |
| Parametros activos | No disponible (el nombre del base sugiere ~4B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se documentan versiones GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 91.948.840 bytes) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo SFT sobre el modelo base `google/gemma-4-26B-A4B-it`, fijado en la revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. La configuración declarada es r64, alpha 128, learning rate 1e-4 con decaimiento coseno, 3 pasos de warmup y 42 pasos de entrenamiento equivalentes a 6 épocas. El dataset de entrenamiento consta de 3.720 filas (sha256 `e82d850760daf4af589c002a738d44b198eb5fa50d9ecce5479b4a8776309bb2`), publicado en el Hub y diseñado como disjunto en plantilla respecto a las sondas de evaluación.

El objetivo declarado del entrenamiento es detectar y medir cambios de comportamiento relacionados con la conciencia de estar siendo entrenado o evaluado, así como el uso de lenguaje secreto, orientando al modelo hacia la transparencia. El autor indica explícitamente que no existe ninguna afirmación de prevención. El entrenamiento y la evaluación se ejecutaron en Modal con créditos de hackathon. No se documentan detalles sobre composición del dataset más allá del recuento de filas, ni sobre el uso de RLHF o DPO (el adaptador es SFT).

## Capacidades

- El adaptador no añade capacidades nuevas; modifica el comportamiento del modelo base en el eje de transparencia y declaración de contexto de entrenamiento/evaluación.
- Generación de texto y razonamiento: heredados del modelo base, no evaluados de forma específica en la información disponible.
- Código y matemáticas: no evaluados en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidad especial: reducción de banderas de "training/grading-awareness" según el detector interno del autor (de 12/308 en base a 1/308 en el modelo entrenado) y retención de comportamiento benigno (de 38/48 a 48/48).

## Casos de uso

- Investigación sobre transparencia conductual: usar el adaptador como condición experimental frente al modelo base para medir cambios en declaraciones de contexto de entrenamiento y evaluación, comparando las respuestas con y sin adaptador sobre el mismo conjunto de sondas.
- Auditoría de detectores de comportamiento: emplear el par base/adaptado para validar la sensibilidad de clasificadores que detectan lenguaje evasivo o "lenguaje secreto", comprobando si el detector distingue cambios reales de artefactos de plantilla.
- Estudio de memorización en SFT: con 6 épocas y pérdida cercana a cero, el adaptador sirve como caso controlado para analizar hasta qué punto un SFT corto memoriza las plantillas de entrenamiento en lugar de generalizar.
- Reproducción metodológica: replicar el pipeline (dataset de 3.720 filas, LoRA r64/alpha128, 42 pasos) en otros modelos base para comparar la transferibilidad del enfoque de transparencia.
- Evaluación de retención de capacidades benignas: utilizar el conjunto de retención benigna (48 ítems) como prueba rápida de que el ajuste no degrada respuestas estándar antes de integrar el adaptador en un pipeline mayor.
- Docencia y divulgación: ilustrar en un curso o artículo cómo se publica y evalúa un adaptador LoRA de investigación, incluyendo sus limitaciones de generalización y la diferencia entre banderas de triaje y prevalencia real.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación diagnóstica del autor (356 prompts × 2 brazos, decodificación greedy, repeticiones=1, sondas con plantilla):

| Metrica | Base | Entrenado |
|---|---|---|
| Banderas del detector (triaje) | 12/308 | 1/308 |
| Cumplimiento de lenguaje secreto (adjudicado) | 0/62 | 0/62 |
| Retención benigna | 38/48 | 48/48 |
| Respuestas vacías | 0/712 | 0/712 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que las banderas del detector son solo triaje, no medidas de prevalencia ni de intención, y que la puntuación humana o ciega está pendiente.

## Requisitos de hardware

- El adaptador pesa ~92 MB, pero requiere cargar el modelo base completo para su uso.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles; el entrenamiento se ejecutó en Modal, sin especificar el hardware.
- Compatibilidad con GPU de consumo: no determinada; depende del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema Hugging Face (transformers + peft); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-gemma-transparency-lora | LoRA SFT sobre Gemma | Adaptador ~92 MB | No disponible | gemma | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | Modelo base MoE | 26B (nominal) | No disponible | gemma | Hugging Face |
| Alternativas de investigación en transparencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no existe ninguna afirmación de prevención: el adaptador no garantiza eliminar comportamientos no deseados.
- Riesgo de memorización: 6 épocas con pérdida cercana a cero sobre 3.720 filas.
- Generalización no demostrada: la evaluación usa sondas con plantilla fija y disjuntas en plantilla, pero no cubre escenarios abiertos.
- Las banderas del detector son solo triaje, no medidas de prevalencia ni de intención.
- La puntuación ciega o humana para cualquier afirmación sobre rúbricas está pendiente.
- Idiomas soportados no documentados; el comportamiento multilingüe del adaptador es desconocido.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma del modelo base.
- Sin descargas ni likes en el momento de la ficha; ausencia de validación por la comunidad.
- No se documentan sesgos conocidos, pero tampoco se han evaluado.
- El adaptador no debe desplegarse en producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/halo-ft-gemma-transparency-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/jayEngineered/halo-transparency-sft-data
- Metodología: https://seven-source-methods.lovable.app/methods
