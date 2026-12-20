# dvader13/olmo2-1b-sft-s1-2517b

## Resumen

El modelo `dvader13/olmo2-1b-sft-s1-2517b` es un conjunto de diez checkpoints de ajuste fino supervisado (SFT) sobre el modelo base OLMo-2-1B, desarrollado por el usuario `dvader13` en Hugging Face. El nombre indica que el base es OLMo-2-1B y que el preentrenamiento del base se realizó en la etapa `stage1-step1200000-tokens2517B` (es decir, 2517 mil millones de tokens). El autor publica diez fracciones de dosis de SFT, denominadas `checkpoint_pct010` a `checkpoint_pct100`, que representan distintos grados de exposición a los datos de ajuste (desde el 10% hasta el 100%). Los pesos se almacenan en formato bf16 y solo son válidos para inferencia (no se incluye estado de optimizador).

Este modelo es relevante para la investigación sobre el efecto del tamaño del dataset de fine-tuning en el rendimiento de modelos pequeños, ya que permite comparar la evolución del rendimiento a lo largo de la curva de aprendizaje del SFT. Aunque no se publican métricas ni detalles sobre el dataset de SFT, la naturaleza abierta y reproducible del ecosistema OLMo (desarrollado por el Allen Institute for AI) facilita su uso en experimentos controlados. El repositorio tiene un tamaño de 29,7 GB, que corresponde a los diez checkpoints en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (basado en OLMo-2) |
| Parámetros totales | Aproximadamente 1 mil millones (según el nombre del modelo; no confirmado en la información disponible) |
| Parámetros activos | no aplicable (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (almacenamiento de los checkpoints) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (etiqueta `safetensors`) y bf16 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura OLMo-2, un transformer autoregresivo denso desarrollado por el Allen Institute for AI. OLMo-2 se caracteriza por ser totalmente abierto: incluye los datos de entrenamiento, el código de entrenamiento, las recetas y los checkpoints intermedios. El modelo base OLMo-2-1B fue preentrenado con 2517 mil millones de tokens (como se indica en el nombre del checkpoint). A partir de ese modelo base, `dvader13` aplicó un proceso de fine-tuning supervisado (SFT) y guardó diez checkpoints correspondientes a fracciones del 10% al 100% de la dosis de datos de SFT. No se especifica el dataset de SFT utilizado, ni el número exacto de pasos, ni si se empleó RLHF o DPO. El estado del optimizador se descartó, por lo que los checkpoints son solo para inferencia.

## Capacidades

No se han documentado capacidades específicas para este modelo más allá de las inherentes a un modelo de lenguaje base ajustado por SFT. Dado que es un modelo de 1B y está basado en OLMo-2, se espera que pueda generar texto coherente y seguir instrucciones, pero no se dispone de información concreta sobre:

- Generación de código o matemáticas
- Soporte de tool calling o function calling
- Capacidades multilingües (el OLMo-2 base se entrena principalmente con datos en inglés, pero no se confirma aquí)
- Capacidades especiales como modo de razonamiento, visión o audio

No se dispone de una lista de capacidades verificadas.

## Casos de uso

No se han documentado casos de uso específicos para este modelo. Dado que se trata de un conjunto de checkpoints de investigación, los posibles usos son:

- **Investigación sobre fine-tuning**: comparar la evolución del rendimiento en función de la fracción de datos de SFT, útil para estudiar la dosis de ajuste.
- **Análisis de la curva de aprendizaje**: evaluar cómo responde el modelo en tareas de generación de texto a medida que se incrementa la cantidad de datos de SFT.
- **Estudio de robustez**: examinar si los checkpoints con menor dosis presentan más alucinaciones o errores de razonamiento.
- **Reproducibilidad**: al ser un modelo abierto, permite replicar experimentos de SFT y comparar con otros modelos de la familia OLMo.

Estos usos son hipotéticos y no están respaldados por documentación oficial del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

No se dispone de datos específicos sobre requisitos de hardware. Sin embargo, al ser un modelo de aproximadamente 1B parámetros y con pesos en bf16 (2 bytes por parámetro), el peso del modelo en memoria es aproximadamente de 2 GB por checkpoint. Los diez checkpoints juntos suman 29,7 GB en el repositorio, pero para inferencia solo se necesita cargar un checkpoint a la vez.

- **VRAM estimada para inferencia**: alrededor de 2 GB para un checkpoint en bf16, más el overhead de activaciones y contexto (no cuantificado).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM puede ser suficiente, aunque no se ha probado.
- **Despliegue**: se puede usar con bibliotecas que soporten safetensors y modelos de Hugging Face, como `transformers`, `vLLM` o `llama.cpp` (si se convierten a GGUF). No se dispone de información sobre latencia o throughput.

## Comparativa con modelos similares

No se dispone de información comparativa con otros modelos de la misma categoría. El modelo base OLMo-2-1B está disponible en Hugging Face (`allenai/OLMo-2-0425-1B`), pero no se han publicado comparaciones con este checkpoint de SFT. Otros modelos de 1B como `TinyLlama-1.1B` o `Qwen2-1.5B` podrían ser comparables, pero no se han documentado diferencias.

## Limitaciones y advertencias

- **Sin validación**: el modelo no tiene descargas ni likes, y no se ha verificado su rendimiento en ninguna tarea.
- **Alucinación y sesgos**: al ser un modelo de 1B, es probable que presente alucinaciones frecuentes y sesgos heredados de los datos de preentrenamiento, aunque no se ha documentado.
- **Idiomas**: no se especifican idiomas soportados; probablemente esté limitado al inglés (dado el entrenamiento de OLMo-2), pero no se confirma.
- **Contexto**: no se conoce la longitud de contexto, por lo que no se puede garantizar un comportamiento correcto en secuencias largas.
- **Uso comercial**: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ha proporcionado garantías.
- **Estado del modelo**: los checkpoints son solo de inferencia; no se puede continuar el entrenamiento a partir de ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dvader13/olmo2-1b-sft-s1-2517b
- Modelo base OLMo-2-1B: https://huggingface.co/allenai/OLMo-2-0425-1B
- Paper de OLMo 2: https://arxiv.org/abs/2501.00656
- Página oficial de OLMo 2: https://allenai.org/olmo2
- Repositorio GitHub de OLMo: https://github.com/allenai/OLMo
- Colección OLMo 2 en Hugging Face: https://huggingface.co/collections/allenai/olmo-2</think>## Resumen

El modelo `dvader13/olmo2-1b-sft-s1-2517b` es un conjunto de diez checkpoints de fine-tuning supervisado (SFT) sobre el modelo base OLMo-2-1B, creado por el usuario `dvader13` en Hugging Face. El nombre indica que el modelo base corresponde a la etapa `stage1-step1200000-tokens2517B` del preentrenamiento de OLMo-2-1B, con 2517 mil millones de tokens. Los checkpoints se denominan `checkpoint_pct010` a `checkpoint_pct100`, lo que sugiere que se guardaron en fracciones del 10% al 100% de la dosis de datos de SFT. Los pesos están almacenados en bfloat16 y son exclusivamente para inferencia (sin estado de optimizador).

Este modelo es relevante para la investigación empírica sobre el efecto de la cantidad de datos de fine-tuning en modelos pequeños, ya que permite trazar la evolución del rendimiento a medida que se incrementa la exposición al dataset de SFT. No se proporcionan detalles sobre el dataset de ajuste ni sobre las métricas de evaluación, pero la arquitectura base, OLMo-2, es totalmente abierta y reproducible, lo que facilita su uso en experimentos de análisis. El repositorio tiene un tamaño de 29,7 GB, correspondiente a los diez checkpoints en bf16.
