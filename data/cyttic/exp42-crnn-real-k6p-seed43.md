# cyttic/exp42-crnn-real-k6p-seed43

## Resumen

`exp42-crnn-real-k6p-seed43` es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito (HWR), entrenado por el usuario cyttic dentro del denominado "Pinkas pilot". El modelo se presenta como un experimento de afinado desde cero ("finetune from scratch") sobre 136 líneas reales del dataset Pinkas, una colección de manuscritos históricos en hebreo documentada por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

Con 5.329.926 parámetros, es un modelo muy pequeño orientado a un dominio concreto: la lectura de líneas de manuscrito del corpus Pinkas. No hay información publicada sobre capacidades generales de generación de texto, idiomas soportados ni benchmarks más allá de las métricas de desarrollo del propio experimento.

Su relevancia radica como artefacto de investigación reproducible (semilla 43, registro de entrenamiento y predicciones de desarrollo incluidos) para evaluar enfoques CRNN+CTC sobre datos manuscritos escasos. No hay descargas ni interacciones registradas en el Hub a fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC para reconocimiento de texto en imagen |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas manuscritas del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (artefactos adicionales: results.json, dev_predictions.tsv, train log) |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN (Red Neuronal Convolucional Recurrente) acoplado a una función de pérdida CTC, diseño estándar para OCR/HWR de líneas completas sin segmentación a nivel de carácter. La combinación CNN + RNN + CTC permite mapear una imagen de línea a una secuencia de caracteres de longitud variable. No se especifican en la información disponible el número de capas convolucionales, el tipo de capa recurrente (LSTM/GRU/bidireccional), la dimensión de las características ni el esquema de decodificación más allá de la decodificación greedy mencionada en las métricas.

El entrenamiento se realizó desde cero ("finetune from scratch") con semilla 43 sobre 136 líneas reales de las páginas de adaptación de 6 páginas Pinkas. La validación se hizo sobre 3 páginas de desarrollo (108 líneas), con preprocesado de estirado de contraste ("contrast-stretched") y decodificación greedy. Los resultados reportados son CER 0.2709 y WER 0.7305 en ese conjunto de desarrollo. El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se indica uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Reconocimiento de texto manuscrito en imagen de línea mediante CTC (salida de secuencia de caracteres).
- Lectura de líneas manuscritas del dominio Pinkas (576 líneas reales de 6 páginas en entrenamiento, 108 líneas de 3 páginas en desarrollo).
- Decodificación greedy evaluada en CER y WER.
- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas.
- No se documentan soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; la "visión" se limita al pipeline de OCR/HWR.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo recibe imágenes de líneas manuscritas y devuelve transcripciones mediante CTC, adecuado para procesos de indexación de archivos como el corpus Pinkas.
- Experimentación académica en OCR/HWR con pocos datos: su tamaño reducido (5,3 M de parámetros) y la inclusión de predicciones de desarrollo y registro de entrenamiento permiten reproducir y comparar configuraciones CRNN+CTC sobre conjuntos pequeños.
- Evaluación de preprocesados: el uso de "contrast-stretched" en desarrollo sugiere que el modelo puede emplearse para medir el impacto de técnicas de realce de contraste en la tasa de error (CER/WER).
- Búsqueda en archivos manuscritos: combinado con una búsqueda aproximada sobre las transcripciones generadas, puede servir para localizar pasajes en corpus digitalizados, aunque el WER reportado (0.7305) limita su uso en producción directa.
- Generación de datos etiquetados débiles: las transcripciones del modelo pueden usarse como pseudoetiquetas para preentrenar o filtrar modelos mayores de OCR con revisión humana posterior.
- Prototipos en entornos con recursos muy limitados: el reducido número de parámetros hace viable ejecutar la inferencia en CPU o GPU de gama baja para validar pipelines antes de escalar.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.2709 |
| WER (dev) | 0.7305 |
| Lineas de entrenamiento | 136 (6 paginas) |
| Lineas de desarrollo | 108 (3 paginas) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos totales son 5.329.926 parámetros (del orden de decenas de MB en fp32, menos en fp16/bf16). El consume real depende de las activaciones de imagen, no cuantificadas en la información disponible.
- GPU recomendadas: no disponible específicamente; por tamaño cabe en cualquier GPU consumer (GTX/RTX, incluso integradas) y en CPU.
- Cabe en consumer GPU: sí, dada la escala de parámetros.
- Opciones de despliegue: inferencia con PyTorch o similares cargando el `model.safetensors`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un CRNN de OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. Se dispone únicamente del propio experimento y de la referencia al conjunto de datos Pinkas; no se reportan cifras de otros CRNN ni de modelos OCR de referencia.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k6p-seed43 | 5.329.926 | Lineas manuscritas (imagen) | CER 0.2709 / WER 0.7305 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir con la misma licencia cualquier obra derivada. No apta para producción comercial.
- Métricas de desarrollo limitadas a 108 líneas de 3 páginas; el WER de 0.7305 indica una calidad objetivamente baja para transcripción directa sin revisión humana.
- Sesgos conocidos: no documentados explícitamente, pero el dominio de entrenamiento es muy restringido (manuscrito Pinkas, 6 páginas) y puede degradarse en otros estilos caligráficos, idiomas o tipos de documento.
- Riesgo de alucinación en OCR: el modelo genera una secuencia de caracteres por decodificación CTC greedy sin mecanismo de verificación; puede producir transcripciones plausibles pero incorrectas.
- Idiomas soportados: no disponibles en metadatos del Hub, lo que impide asumir cobertura multilingüe.
- Contexto y tamaño de entrada: no disponibles; no se detallan resoluciones ni longitudes máximas de línea procesables.
- Uso en producción: no apta sin revisión humana ni sin validación adicional en el conjunto objetivo.
- Artefactos del repo: tamaño reportado de 0.0 GB y 0 descargas/0 likes; el paquete debe verificarse al descargar (puede faltar documentación de inferencia o código de decodificación).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p-seed43
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0 (sin URL directa en la información proporcionada)
