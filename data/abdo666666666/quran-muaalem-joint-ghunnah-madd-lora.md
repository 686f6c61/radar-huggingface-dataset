# abdo666666666/quran-muaalem-joint-ghunnah-madd-lora

## Resumen

`quran-muaalem-joint-ghunnah-madd-lora` es un adaptador PEFT LoRA publicado por el usuario `abdo666666666` sobre el modelo base `obadx/muaalem-model-v3_2`, un sistema de reconocimiento automático de habla (ASR) especializado en recitación coránica con arquitectura `Wav2Vec2BertForMultilevelCTC`. El adaptador afina el modelo base para medir de forma conjunta la duración de Ghunnah (rango de -2 a +10 fonemas) y los 12 tipos de Madd (rango de -4 a +10 fonemas) mediante decodificación CTC pura, manteniendo congeladas las 10 cabezas de Sifat de Tajweed para evitar regresiones.

El adaptador contiene 11.185.195 parámetros entrenables, un 1,813% de los 616.939.446 parámetros totales del modelo base, y ocupa aproximadamente 44,8 MB en el repositorio. Se entrenó con el dataset `abdo666666666/quran-muaalem-ghunnah-madd-dataset`. Es relevante porque permite evaluar automáticamente reglas de Tajweed (prolongaciones y nasalizaciones) en recitación coránica, una tarea especializada que los modelos ASR generalistas no cubren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con cabecera multinivel CTC (`Wav2Vec2BertForMultilevelCTC`), adaptador PEFT LoRA sobre 24 capas Conformer |
| Parametros totales | 616.939.446 (modelo base); adaptador LoRA: 11.185.195 entrenables (1,813%) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo fusionado se documenta en bfloat16) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | qml-1.0 (`license: other`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA); el modelo fusionado resultante se guarda como modelo standalone (~1,2 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Wav2Vec2-BERT con una cabecera multinivel CTC (`Wav2Vec2BertForMultilevelCTC`) implementada en la librería `quran-muaalem`. El adaptador LoRA se aplica sobre las 24 capas Conformer y sobre la cabeza `level_to_lm_head.phonemes` (entrenada vía `modules_to_save`), mientras que las 10 cabezas de Sifat de Tajweed permanecen congeladas. El rango del adaptador es `r=16`, según se deduce de la documentación de combinación de adaptadores.

El entrenamiento se realizó sobre el dataset `abdo666666666/quran-muaalem-ghunnah-madd-dataset`, orientado a etiquetas de duración de Ghunnah y Madd. No se dispone de información sobre el número de tokens, horas de audio, composición del dataset ni sobre el uso de RLHF o DPO. La innovación técnica principal es la medición conjunta de dos fenómenos de Tajweed mediante decodificación CTC pura, sin regresión en las cabezas de Sifat, y la posibilidad de fusionar el adaptador con el modelo base o combinarlo con otros adaptadores LoRA de rango coincidente mediante TIES.

## Capacidades

- Reconocimiento automático de habla en arabe coránico con etiquetado multinivel CTC.
- Medición de duración de Ghunnah en un rango de -2 a +10 fonemas.
- Medición de los 12 tipos de Madd en un rango de -4 a +10 fonemas.
- Conservación de las 10 cabezas de Sifat de Tajweed del modelo base sin regresión.
- Decodificación CTC pura sobre la salida del modelo.
- Fusión del adaptador con el modelo base para obtener un modelo standalone en bfloat16.
- Combinación con otros adaptadores LoRA de rango `r=16` sobre el mismo modelo base mediante TIES.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Evaluación automática de recitación coránica: el modelo permite medir la duración de Ghunnah y Madd en grabaciones de recitadores, sustituyendo la revisión manual de reglas de Tajweed por una salida CTC cuantificada en fonemas.
- Plataformas de aprendizaje del Corán: integración en aplicaciones que corrigen al alumno en tiempo real, señalando si una prolongación Madd o una nasalización Ghunnah está fuera del rango esperado (-2 a +10 o -4 a +10 fonemas).
- Control de calidad en producción de audio coránico: análisis por lotes de grabaciones para detectar recitaciones que no cumplen las reglas de Tajweed antes de su publicación.
- Investigación en procesamiento de habla árabe: el adaptador sirve como punto de partida para experimentos de etiquetado fonético fino sobre recitación, gracias a la posibilidad de combinar adaptadores LoRA con TIES.
- Sistemas de transcripción especializada: despliegue del modelo fusionado (~1,2 GB en bfloat16) como ASR dedicado a recitación coránica en lugar de modelos generalistas con menor precisión en terminología y reglas específicas.
- Herramientas de anotación asistida: generación automática de etiquetas de Ghunnah y Madd para construir nuevos datasets de Tajweed, reduciendo el coste de anotación manual.
- Análisis comparativo de recitadores: extracción de métricas de duración de Madd y Ghunnah por recitador para estudios musicológicos o de estilo de recitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 44,8 MB y requiere cargar el modelo base `obadx/muaalem-model-v3_2` (616.939.446 parámetros) para su uso.
- El modelo fusionado standalone ocupa aproximadamente 1,2 GB en bfloat16, lo que permite inferencia en GPU de consumo con al menos 4-6 GB de VRAM.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la documentación disponible.
- El ejemplo de la model card utiliza `device="cuda"` y `dtype=torch.bfloat16`, por lo que se recomienda una GPU con soporte bfloat16 (Ampere o superior).
- Opciones de despliegue: la librería `quran-muaalem` con `transformers` y `peft`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abdo666666666/quran-muaalem-joint-ghunnah-madd-lora` (este) | 616.939.446 (base) + 11.185.195 LoRA | no disponible | ASR coranico + Ghunnah/Madd | qml-1.0 | Hugging Face (0 descargas) |
| `obadx/muaalem-model-v3_2` | 616.939.446 | no disponible | ASR coranico multinivel CTC | no disponible | Hugging Face |
| Modelos ASR arabes generalistas (p. ej. Whisper, Wav2Vec2) | no disponible | no disponible | ASR general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en arabe coránico; no se documenta soporte para otros idiomas ni para arabe dialectal o moderno estándar fuera del dominio coránico.
- El adaptador debe combinarse con el modelo base `obadx/muaalem-model-v3_2` o cargarse dinámicamente con `peft`; no es un modelo standalone por sí mismo.
- La licencia `qml-1.0` (`license: other`) no está detallada en la información disponible; es necesario revisar el archivo `LICENSE` del repositorio antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de validación por terceros.
- No se han publicado benchmarks ni métricas de error (WER, precisión de duración) en la información disponible.
- La fusión del adaptador requiere instalar la librería `quran-muaalem` desde la rama `ghunnah-v3` del repositorio de GitHub, lo que introduce una dependencia de código no estándar.
- En entornos Windows puede ser necesario aplicar el parche `sys.modules.setdefault("torchvision", None)` documentado en la model card para evitar fallos de importación.
- El riesgo de alucinación en tareas de medición de duración no está evaluado; al tratarse de una salida CTC cuantificada, los errores se manifestarían como desviaciones en el rango de fonemas detectado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/abdo666666666/quran-muaalem-joint-ghunnah-madd-lora
- Modelo base: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset de entrenamiento: https://huggingface.co/datasets/abdo666666666/quran-muaalem-ghunnah-madd-dataset
- Código fuente (rama `ghunnah-v3`): https://github.com/omar2004khaled/quran-muaalem/tree/ghunnah-v3
- Script de fusión incluido en el repositorio: `merge_with_base.py` (en el propio repositorio de Hugging Face)
