# IntMeGroup/UniGIQA_Rescale

## Resumen

UniGIQA Rescale es un checkpoint de adaptación PEFT (LoRA) sobre el modelo base Qwen/Qwen3.5-35B-A3B, desarrollado por IntMeGroup, orientado a evaluación de calidad de imagen (IQA) y alineación imagen-texto. No es un modelo completo: el repositorio contiene únicamente los pesos específicos de la tarea (adaptador LoRA, parámetros de router y dos cabezas de regresión), y requiere cargar por separado el modelo base Qwen3.5-35B-A3B.

El checkpoint corresponde a la etapa 2 del entrenamiento (`step60480_ep3.0_srcc0.8029`) y proporciona distribuciones de puntuación de referencia para la calibración de mean opinion score (MOS) entre distintos conjuntos de datos. Puntúa de forma separada la calidad percibida de la imagen y la correspondencia entre imagen y prompt.

Su relevancia radica en el enfoque de calibración por cuantiles empíricos: en lugar de ofrecer una puntuación absoluta, permite transformar las puntuaciones del modelo en etiquetas calibradas respecto a una población de referencia, lo que resulta útil para comparar resultados entre datasets con escalas MOS heterogéneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 16, alpha 32) sobre Qwen/Qwen3.5-35B-A3B, más router entrenado y dos cabezas de regresión lineales |
| Parametros totales | No disponible (el repositorio contiene solo los pesos de la tarea; el modelo base se carga aparte) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-35B-A3B, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), PyTorch (router_state.pt, dual_head.pth) |

## Arquitectura y entrenamiento

El componente principal es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre el modelo base Qwen3.5-35B-A3B. Además del adaptador, el release incluye un estado de router entrenado (`router_state.pt`) que debe restaurarse por nombre de parámetro en el modelo adaptado, y dos cabezas de regresión (`dual_head.pth`): la cabeza 0 puntúa percepción y la cabeza 1 puntúa correspondencia imagen-prompt. Ambas cabezas tienen anchuras lineales 1024, 256, 64, 16 y 1, con LayerNorm tras la primera capa lineal y ReLU tras cada capa oculta.

El pipeline original genera una palabra de valoración, reproduce la respuesta y aplica la cabeza correspondiente al estado de lenguaje normalizado final en el token de valoración. El checkpoint liberado corresponde a la etapa 2 (`step60480_ep3.0_srcc0.8029`), con un SRCC reportado de 0.8029 en el nombre del checkpoint. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Los datos de entrenamiento, el código de inferencia extremo a extremo, los módulos de segmentación y las predicciones por imagen quedan fuera de este release.

## Capacidades

- Evaluación de calidad de imagen (percepción): puntúa la calidad percibida de una imagen respondiendo a la pregunta "How would you rate the quality of this image?".
- Evaluación de correspondencia imagen-texto: puntúa la alineación entre una imagen y su prompt mediante la pregunta "How would you rate the correspondence of this image and its prompt? prompt: {p}".
- Calibración de MOS entre datasets: proporciona distribuciones de puntuación de referencia para transformar puntuaciones del modelo en etiquetas calibradas por cuantiles empíricos.
- Doble cabeza de regresión con router entrenado para seleccionar la dimensión de puntuación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específicas más allá de las heredadas del modelo base.

## Casos de uso

- Calibración de MOS entre datasets: usar las distribuciones de puntuación de referencia del checkpoint para mapear las puntuaciones del modelo a etiquetas calibradas de una nueva población, calculando el cuantil empírico de cada etiqueta humana como `(average_rank - 0.5) / n` y evaluando el cuantil interpolado linealmente de la distribución de puntuaciones del modelo.
- Evaluación automática de calidad en pipelines de generación de imagen: puntuar la calidad percibida de imágenes generadas para filtrar o priorizar resultados antes de mostrarlos al usuario.
- Verificación de alineación prompt-imagen: comprobar si las imágenes generadas corresponden al prompt solicitado, usando la cabeza de correspondencia para detectar desviaciones semánticas.
- Control de calidad en conjuntos de datos de entrenamiento: puntuar imágenes de un dataset para detectar muestras de baja calidad o mal etiquetadas respecto a su descripción textual.
- Benchmarking de modelos generativos: comparar la calidad y la fidelidad al prompt de distintos generadores de imagen bajo una misma métrica calibrada.
- Investigación en IQA: utilizar el checkpoint como referencia para estudiar la relación entre puntuaciones automáticas y juicios humanos en distintos dominios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SRCC (según nombre del checkpoint `step60480_ep3.0_srcc0.8029`) | 0.8029 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Qwen3.5-35B-A3B y de la cuantización empleada, no especificada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base Qwen3.5-35B-A3B; requiere restaurar `router_state.pt` por nombre de parámetro y cargar `dual_head.pth`. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (evaluación de calidad de imagen con calibración MOS sobre un modelo de lenguaje multimodal).

## Limitaciones y advertencias

- El repositorio contiene solo los pesos específicos de la tarea: cargar únicamente el adaptador PEFT omite el router aprendido y ambas cabezas escalares, por lo que la inferencia no funcionará correctamente sin ellos.
- Los pesos del modelo base, el código de inferencia extremo a extremo, los módulos de segmentación, los datos de entrenamiento y las predicciones por imagen quedan fuera de este release.
- Los archivos del modelo no contienen un mapeo precomputado para nuevos datasets; la calibración debe calcularse por cuantiles empíricos para cada dataset y dimensión de valoración.
- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles.
- Al ser un adaptador LoRA sobre un modelo base de terceros, las limitaciones, sesgos y riesgos de alucinación del modelo base Qwen3.5-35B-A3B aplican también a este checkpoint.
- El pipeline de puntuación depende de la generación de una palabra de valoración y del estado de lenguaje normalizado en el token de valoración; desviaciones en ese procedimiento pueden alterar las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/IntMeGroup/UniGIQA_Rescale
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
