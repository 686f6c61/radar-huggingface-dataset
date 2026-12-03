# bsisduck/cellgemma-e4b-mlx-4bit

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado originalmente por Google DeepMind, orientado a la predicción de cambios de expresión génica en experimentos de célula única (single-cell). Esta ficha describe la conversión comunitaria `bsisduck/cellgemma-e4b-mlx-4bit`, una cuantización a 4 bits en formato MLX (afín, group size 64) pensada para ejecutarse en Apple Silicon. El modelo base es `google/cellgemma-e4b`, fijado al commit `6212145e0131d3744171739ea5232afc6aaa7c76`.

A diferencia de un chatbot, CellGemma no está diseñado para conversación general: predice cambios residuales de genes ordenados por relevancia respecto a una línea base de desplazamiento de la media (mean-shift baseline). Requiere usar el preámbulo, formato de turnos, vocabulario génico y decodificador (ExpressionDecoder) exactos del modelo original. La conversión incluye todos los pesos de los ExpressionDecoder, medias, muestras de control y descripciones del grafo de conocimiento.

El modelo almacena 7.730.531.370 parámetros totales (el nombre "E4B" hace referencia a parámetros de cómputo efectivos, no al total almacenado) y se distribuye bajo licencia Apache-2.0. Es relevante para investigadores que necesiten ejecutar este modelo biológico en hardware de Apple sin depender de GPUs dedicadas, aunque la equivalencia en calidad biológica respecto al original no está establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_text), especializado en predicción de expresión génica |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (el nombre E4B indica cómputo efectivo, no MoE confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), incluye pesos de ExpressionDecoder |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `gemma4_text`, de la familia Gemma 4, adaptado por Google DeepMind para predicción de perturbaciones en datos de célula única. El modelo genera predicciones de cambios residuales de genes ordenados frente a una línea base de mean-shift, apoyándose en decodificadores específicos (ExpressionDecoder) que traducen la salida textual a predicciones de expresión. La conversión MLX conserva los nombres originales de los safetensors de los decodificadores y es compatible tanto con PyTorch como con la implementación MLX de Cellarium.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. La model card remite a la model card original (`UPSTREAM_MODEL_CARD.md`) para atribución, datasets, métodos y limitaciones. La cuantización a 4 bits altera las predicciones numéricas y no se ha establecido la equivalencia en calidad de benchmark biológico.

## Capacidades

- Predicción de cambios de expresión génica en experimentos de célula única (single-cell).
- Predicción de perturbaciones (perturbation prediction) con salida de genes ordenados por relevancia.
- Integración con ExpressionDecoder para traducir salidas a predicciones de expresión.
- Uso de grafo de conocimiento incluido en la conversión.
- Generación de texto condicionada a un formato estricto (preámbulo, perturbación, Source, Mean Global prediction, Target).
- No es un chatbot: no soporta conversación general ni tool calling de propósito general.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Predicción de respuesta transcripcional a perturbaciones génicas: el modelo genera cambios residuales ordenados de genes ante una perturbación dada, útil para priorizar hipótesis experimentales en laboratorio.
- Análisis exploratorio en single-cell: investigadores pueden comparar predicciones del modelo con mediciones reales para identificar genes candidatos en estudios de expresión.
- Ejecución en Apple Silicon para prototipado: gracias a la conversión MLX 4-bit, se puede desplegar en portátiles Mac para iterar rápidamente sin GPU dedicada.
- Validación de pipelines bioinformáticos: sirve para comprobar la integración de ExpressionDecoder y el formato de turnos antes de escalar a infraestructura mayor.
- Investigación en modelos biológicos: permite estudiar el comportamiento de CellGemma en hardware de consumo y comparar con la versión original.
- Docencia y formación: adecuado para demostrar cómo un LLM especializado predice expresión génica usando un formato de prompt estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la conversión 4-bit cambia las predicciones numéricas y que la equivalencia en calidad de benchmark biológico no está establecida. Existe un `validation.json` con comprobaciones técnicas medidas, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,5 GB en 4-bit, por lo que se requiere aproximadamente ese espacio en memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; no está pensado para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no aplica directamente; está orientado a Mac con memoria unificada. En Apple Silicon, 8 GB podrían ser ajustados; 16 GB o más es recomendable.
- Opciones de despliegue: `mlx-lm==0.32.2`, `mlx==0.32.5`, `transformers==5.25.0` o compatibles. Los decodificadores soportan PyTorch y la implementación MLX de Cellarium.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bsisduck/cellgemma-e4b-mlx-4bit | 7.730.531.370 | no disponible | Apache-2.0 | MLX, Apple Silicon |
| google/cellgemma-e4b (original) | no disponible | no disponible | Apache-2.0 | Pesos originales (PyTorch) |
| Otros modelos de predicción single-cell | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- No es un chatbot: usar `apply_chat_template` o formatos de conversación general produce resultados incorrectos.
- Requiere el preámbulo, formato de turnos, vocabulario génico y decodificador exactos del modelo original.
- La cuantización 4-bit altera las predicciones numéricas; la equivalencia biológica con el original no está establecida.
- Solo para investigación: las salidas son hipótesis que requieren validación, no consejo clínico ni recomendaciones de tratamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; las predicciones génicas deben validarse experimentalmente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso previsto es investigación; consultar la model card original para atribución y condiciones.
- Compatibilidad de versiones estricta: requiere versiones concretas de `mlx-lm`, `mlx` y `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-4bit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Model card original (referenciada): `UPSTREAM_MODEL_CARD.md` en el repo
- Provenance: `conversion.json` en el repo
- Validación técnica: `validation.json` en el repo
