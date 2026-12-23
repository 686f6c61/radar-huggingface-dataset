# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated es un modelo derivado de TheDrummer/Skyfall-31B-v4.2 al que se le ha aplicado una ablación de pesos de rango arbitrario (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.2.0.dev0. El objetivo declarado es reducir drásticamente la tasa de rechazos (refusals) del modelo original manteniendo un comportamiento general cercano al de partida. Según la model card, la tasa de rechazos medida por clasificador pasa de 91/100 en el modelo original a 2/100 en esta versión, con una divergencia KL de 0,0346 respecto al original.

El modelo pertenece a la familia Mistral (etiqueta `mistral` en los metadatos) y se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 63,2 GB, lo que es coherente con pesos en precisión de 16 bits de un modelo de aproximadamente 31.000 millones de parámetros, aunque el recuento de parámetros no está verificado en los metadatos. No se dispone de información sobre longitud de contexto, idiomas soportados ni benchmarks estándar en la información proporcionada.

Su relevancia es acotada: se trata de una variante experimental de bajo perfil (14 descargas, 1 like en el momento de la consulta), orientada a usos de investigación sobre alineación, técnicas de ablación y comportamiento de rechazo en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Mistral (no se detalla variante concreta) |
| Parametros totales | No disponible (el nombre indica 31B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de TheDrummer/Skyfall-31B-v4.2, un modelo de la familia Mistral. Sobre ese punto de partida no se aplica un reentrenamiento completo, sino una modificación de pesos mediante Arbitrary-Rank Ablation (ARA) ejecutada con Heretic v2.2.0.dev0. Los parámetros publicados de la ablación son: `start_layer_index` = 2, `end_layer_index` = 32, `preserve_good_behavior_weight` = 0,4621, `steer_bad_behavior_weight` = 0,0002, `overcorrect_relative_weight` = 0,7223 y `neighbor_count` = 5. La intervención abarca aproximadamente las capas 2 a 32 del modelo.

La construcción de la dirección de ablación utiliza cuatro conjuntos de datos: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful`. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si el modelo base empleó RLHF o DPO. El resultado declarado es una reducción de rechazos de 91/100 a 2/100 con una divergencia KL de 0,0346 frente al original.

## Capacidades

- Generacion de texto en el marco de las capacidades heredadas del modelo base TheDrummer/Skyfall-31B-v4.2; no se detallan capacidades específicas en la información disponible.
- La principal característica documentada es la supresión de rechazos: la model card reporta 2/100 rechazos frente a 91/100 del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están documentados.
- Capacidades especiales (visión, audio, modo de razonamiento): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo afecta una ablación de rango arbitrario entre las capas 2 y 32 a la tasa de rechazos y a la divergencia KL respecto al modelo base, con parámetros de ablación reproducibles publicados.
- Evaluación comparativa de técnicas de abliteración: sirve como punto de referencia frente a otras variantes abliteradas del mismo modelo base, midiendo el compromiso entre rechazos (2/100) y deriva de comportamiento (KL 0,0346).
- Experimentos de reproducibilidad: la model card declara la etiqueta `reproducible` y publica los hiperparámetros de ARA, lo que facilita repetir el proceso con Heretic v2.2.0.dev0 sobre el modelo original.
- Generación de datos sintéticos para estudios de robustez: al reducir los rechazos, puede emplearse para generar respuestas a peticiones que el modelo original declinaba, siempre en entornos controlados de investigación.
- Análisis de deriva de representaciones internas: la combinación de capas intervenidas (2-32) y pesos de preservación/redirección permite estudiar qué capas concentran el comportamiento de rechazo.
- Prototipado en pipelines de evaluación de seguridad: útil para construir conjuntos de prueba que contrasten respuestas de modelos alineados y no alineados sobre los mismos prompts.
- Uso en producción general: no recomendado con la información disponible, ya que no hay benchmarks de calidad, contexto, idiomas ni soporte de herramientas documentados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card:

| Metrica | Este modelo | Modelo original (TheDrummer/Skyfall-31B-v4.2) |
|---|---|---|
| Rechazos (clasificador) | 2/100 | 91/100 |
| Divergencia KL | 0,0346 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 63,2 GB en safetensors, lo que da una referencia aproximada del tamaño de los pesos en 16 bits, pero no se documentan requisitos oficiales ni cuantizaciones.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se publican variantes cuantizadas que permitan estimarlo con rigor.
- Opciones de despliegue: no se documentan en la model card. Al ser pesos safetensors de arquitectura Mistral, en principio son compatibles con servidores de inferencia habituales para esta familia, pero no hay confirmación en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated | No disponible (nombre indica 31B) | No disponible | 2/100 | 0,0346 | Apache 2.0 | Hugging Face (14 descargas) |
| TheDrummer/Skyfall-31B-v4.2 (base) | No disponible (nombre indica 31B) | No disponible | 91/100 | 0 (por definición) | No disponible | Hugging Face |
| Otras variantes abliteradas de modelos Mistral | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La ablación suprime el comportamiento de rechazo (2/100 rechazos), lo que implica que el modelo puede generar contenido dañino o inapropiado; no debe desplegarse en aplicaciones orientadas al público sin capas adicionales de moderación.
- La divergencia KL de 0,0346 indica una deriva medible respecto al modelo original; no se han publicado evaluaciones de calidad, razonamiento o código que cuantifiquen el impacto de esa deriva.
- No hay información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para casos de uso multilingües o de contexto largo.
- No se documentan capacidades de tool calling, agentes ni benchmarks estándar; no hay evidencia publicada de su rendimiento en tareas de producción.
- El recuento de parámetros no está verificado en los metadatos; el tamaño de 31B procede únicamente del nombre del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TheDrummer/Skyfall-31B-v4.2 no tiene licencia documentada en la información disponible, por lo que conviene verificar las condiciones del modelo original antes de cualquier uso comercial.
- El modelo tiene un perfil experimental y muy poco uso registrado (14 descargas), sin señales de validación por la comunidad.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Modelo base: https://huggingface.co/TheDrummer/Skyfall-31B-v4.2
- Heretic (proyecto de ablación): https://heretic-project.org
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
