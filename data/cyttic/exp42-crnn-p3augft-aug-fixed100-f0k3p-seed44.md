# cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p-seed44

## Resumen
`exp42-crnn-p3augft-aug-fixed100-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) de arquitectura CRNN con cabeza CTC, desarrollado por el autor `cyttic` dentro del proyecto experimental "Pinkas pilot (exp42)". El modelo se entrena para leer líneas manuscritas del corpus histórico Pinkas (documentos manuscritos hebreos) y se distribuye como checkpoint de reconocimiento de línea.

El checkpoint corresponde a un finetune del modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` (semilla 44) sobre 108 líneas reales de Pinkas procedentes de 3 páginas de adaptación, con aumentación activa durante el entrenamiento y un calendario fijo de 100 épocas. Con 5.329.926 parámetros y licencia MIT, es relevante como punto de referencia reproducible (checkpoint y métricas publicadas) para tareas de transcripción manuscrita en un dominio especializado y de bajos recursos, más que como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (reconocimiento de líneas de texto manuscrito) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (datos de Pinkas, documentos manuscritos históricos de grafía hebrea) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN (red convolucional recurrente) con decodificación CTC: las capas convolucionales extraen características de la imagen de la línea manuscrita, las capas recurrentes modelan la secuencia y la cabeza CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. El checkpoint es un finetune por semilla 44 del modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado sobre 108 líneas reales de Pinkas correspondientes a 3 páginas de adaptación y 6 páginas reservadas como conjunto de validación (pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2, 116_1).

El entrenamiento utiliza aumentación de datos en tiempo de ejecución (módulo `exp42_pinkas/pinkas_augment.py`), con una rotación A1 (folds de aumentación) correspondiente al fold 0, y un calendario fijo de 100 épocas que finaliza en el modelo final. Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documenta el uso de RLHF ni de DPO, ni el número total de tokens o de episodios de entrenamiento.

## Capacidades
- Reconocimiento de líneas de texto manuscrito (HTR) sobre imágenes de líneas de documentos Pinkas, mediante decodificación CTC greedy.
- Clasificación y transcripción de grafías manuscritas históricas (no latinas) dentro del dominio Pinkas.
- Modelo especializado: no cubre generación de texto, razonamiento, código, matemáticas, visión general ni diálogo.
- No dispone de soporte documentado de tool calling, function calling ni de razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas fuera del dominio de entrenamiento.
- Capacidades especiales: no disponibles (no hay vision general ni audio; la entrada es imagen de línea y la salida es la transcripción).

## Casos de uso
- Transcripción digital de manuscritos históricos del corpus Pinkas: el modelo convierte imágenes de líneas en texto transcrito, lo que permite digitalizar archivos sin transcripción manual.
- Evaluación reproducible de pipelines HTR: al publicarse métricas de dev (CER y WER) y predicciones (`dev_predictions.tsv`), puede usarse como línea base para comparar nuevos modelos o aumentaciones.
- Investigación en aumentación de datos para dominios de bajo recurso: sirve de checkpoint de referencia para estudiar el efecto de rotaciones y aumentación sobre un corpus pequeño.
- Análisis de calidad de corpus (QC): la comparación de la salida del modelo con transcripciones existentes permite detectar líneas problemáticas o mal digitalizadas en un archivo.
- Integración en un flujo de catalogación archivística: el modelo se puede ejecutar en batch sobre lotes de imágenes de líneas para generar borradores de transcripción que revise un archivista.
- Generación de pares de entrenamiento sintéticos: el modelo puede transcribir lotes de líneas para construir datasets de entrenamiento o validación de otros sistemas HTR.

## Benchmarks y rendimiento
El autor publica los resultados sobre las 3 páginas de dev (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1622 |
| WER (Word Error Rate) | 0.5214 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un CRNN de 5.329.926 parámetros en safetensors, el peso en memoria es muy reducido (del orden de decenas de MB en precisión completa); el consumo real depende del tamaño de las imágenes de línea y del batch, no de la cuantización.
- GPU recomendadas: cualquier GPU con suficiente memoria para el batch de imágenes; no hay recomendaciones oficiales. Modelos como A100 o H100 no son necesarios para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con memoria suficiente para el batch (el tamaño del checkpoint es de decenas de MB).
- Opciones de despliegue: inferencia con PyTorch usando el checkpoint `model.safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p-seed44` | 5.329.926 | No aplica | MIT | Hub (0 descargas) |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` (modelo base) | No disponible | No aplica | No disponible | Hub (referenciado) |
| Otros modelos HTR de similar tamaño | No disponible | No disponible | No disponible | No disponible |

No se dispone de métricas comparativas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Rendimiento limitado en el dominio de dev: CER 0.1622 y WER 0.5214 indican un error de palabra elevado, por lo que las transcripciones requieren revisión humana.
- Dominio muy restringido: entrenado sobre 108 líneas de 3 páginas de Pinkas; no se espera una buena generalización fuera de este corpus ni de la grafía documentada.
- Riesgo de alucinación y de errores de segmentación en decodificación CTC greedy sobre líneas con contraste o calidad distinta a la de entrenamiento (los resultados de dev se obtuvieron con imágenes con contraste estirado).
- Restricciones de licencia: el modelo usa licencia MIT, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) tienen licencia CC-BY-4.0, por lo que su uso comercial requiere atribución y verificar los términos de esa licencia respecto al corpus derivado.
- El modelo card no documenta idiomas ni cuantizaciones, y la información de pesos (5.329.926 parámetros) proviene de metadatos del Hub; conviene validar el modelo localmente antes de producción.
- Sin datos de latencia ni de despliegue recomendado: la integración en producción está sujeta a pruebas de throughput por cuenta del usuario.
- No tiene soporte documentado de API canvas, tool calling, ni de decodificación beam o especulativa; la métrica de dev se reporta exclusivamente con greedy.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p-seed44
- Modelo base (referenciado en la model card): `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0)
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
