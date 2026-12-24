# cyttic/hmt-trocrscratchline-elastic3-s42

## Resumen

`cyttic/hmt-trocrscratchline-elastic3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, handwritten text recognition) entrenado con arquitectura TrOCR y cabecera CTC, desarrollado por el usuario `cyttic` en el marco de un estudio de aumentación de datos denominado "htr-metrics-transfer". El modelo se especializa en hebreo (`he`) y está pensado para transcripción línea a línea de manuscritos históricos o documentos escaneados.

Se trata de un experimento controlado: un modelo TrOCR entrenado desde cero ("scratch") con un pipeline de aumentación concreto (`elastic3`) y una semilla fija (`s42`), entrenado sobre el split `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo. Sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, obtiene un CER de 0,2217 y un WER de 0,7583.

Con 22,4 millones de parámetros y un repositorio de unos 0,1 GB, es un modelo compacto, orientado a investigación y evaluación comparativa de técnicas de aumentación, no a despliegue comercial (la licencia es CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder Transformer de visión + decoder Transformer para CTC) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TrOCR: un encoder de visión tipo ViT procesa la imagen de una línea de texto manuscrito y un decoder Transformer genera la secuencia de caracteres. En este caso, la cabeza de reconocimiento se entrena con pérdida CTC (según los tags `htr` y `ctc`), lo que permite alinear secuencias de caracteres sin necesidad de segmentación previa a nivel de carácter.

El entrenamiento forma parte de un estudio sistemático de aumentación de datos: el modelo concreto corresponde a la variante de aumento `elastic3` con semilla 42, entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y evaluado sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje. No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea en hebreo.
- Decodificación CTC (greedy en los resultados reportados).
- Entrenamiento desde cero ("scratch"), lo que lo hace reutilizable como línea base en estudios de aumentación.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de visión-a-texto).
- Capacidad multilingüe limitada al hebreo.

## Casos de uso

- Investigación en aumentación de datos para HTR: sirve como punto de comparación frente a otras configuraciones de aumento y semillas del estudio.
- Transcripción de manuscritos históricos en hebreo: útil para digitalización de archivos con líneas ya segmentadas.
- Evaluación de métodos CTC en lenguas de baja recursos: permite medir el impacto de la aumentación `elastic3` con métricas CER y WER.
- Línea base para fine-tuning en corpus propios de hebreo manuscrito.
- Detección de errores sistemáticos por escritor: al haberse entrenado excluyendo escritores de dev, permite analizar generalización entre escritores.
- Componente de pipelines de OCR histórico que requieran modelos ligeros (22 M de parámetros) para procesamiento por lotes.

## Benchmarks y rendimiento

Resultados reportados por el autor en el test HHD Option-B (decodificación greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0,2217 |
| WER | 0,7583 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22 M de parámetros), y menor aún en cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer y en hardware de gama baja.
- Opciones de despliegue: PyTorch estándar; no se ha confirmado soporte de vLLM, llama.cpp u Ollama (modelo de visión-a-texto con CTC, no de generación de lenguaje estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-elastic3-s42 | 22,4 M | no disponible | CER 0,2217 / WER 0,7583 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (Microsoft) | ~334 M (encoder+decoder) | no disponible | no disponible para hebreo | MIT | Hugging Face |
| Alternativas HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con otros modelos HTR en hebreo en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe uso comercial y exige compartir bajo la misma licencia.
- Entrenado únicamente en hebreo; no debe usarse para otras lenguas.
- CER del 22% y WER del 75,8% en el test indican una calidad moderada, insuficiente para producción sin revisión humana.
- Evaluación sin modelo de lenguaje: los resultados empeorarían o mejorarían según el LM que se añada.
- Riesgo de sesgo hacia los escritores y estilos presentes en el split de entrenamiento.
- Modelo de investigación (descargas y likes nulos en el momento de la consulta), sin garantías de mantenimiento.
- No disponible información sobre cuantizaciones, latencia o soporte en frameworks de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-elastic3-s42
- Dataset: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Resultados (results.json): no disponible como enlace directo
