# aiai-laboratory/vietnamese-central-dialect-binary-v1

## Resumen

Vietnamese Central Dialect Binary v1 es un clasificador de audio binario desarrollado por AIAI Laboratory que distingue entre habla con acento central de Vietnam (etiqueta `central`, valor 1) y habla no central (etiqueta `non_central`, valor 0). El modelo se construye mediante fine-tuning del backbone Zipformer-30M-RNNT-6000h de hynt sobre el dataset ViMD, un corpus de audio en vietnamita con etiquetas provinciales. Su relevancia radica en que aborda una tarea concreta de clasificación dialectal con un modelo compacto (22 millones de parámetros) y un umbral de decisión calibrado para limitar la tasa de falsos positivos.

La etiqueta `central` agrupa 19 provincias siguiendo la agrupación del dataset original, incluyendo las Tierras Altas Centrales y Bình Thuận. El modelo se distribuye como pesos safetensors que deben cargarse sobre la arquitectura Zipformer de referencia mediante un script de inferencia específico. El checkpoint se seleccionó exclusivamente con validación y se evaluó una sola vez sobre test con un umbral fijo de 0,6470797062.

Se trata de un modelo de nicho, orientado a investigadores y desarrolladores que necesiten filtrar o segmentar audio en vietnamita por variante dialectal. No es un modelo generativo ni un sistema ASR completo, sino un clasificador de audio que consume hasta diez segundos de audio a 16 kHz y devuelve una puntuación softmax y una etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (backbone hynt/Zipformer-30M-RNNT-6000h) con cabeza de clasificación binaria |
| Parametros totales | 22.056.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada limitado a 10 s; clips menores de 0,5 s se rellenan) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other (backbone y dataset declaran CC BY-NC-ND 4.0; términos de uso posterior no especificados) |
| Formato de pesos | safetensors (carga sobre checkpoint TorchScript base) |

## Arquitectura y entrenamiento

El modelo parte del backbone Zipformer-30M-RNNT-6000h, una arquitectura de reconocimiento de voz basada en Zipformer (variante eficiente de conformer con atención y convoluciones multi-escala). Sobre ese backbone se añade una cabeza de clasificación binaria que produce una puntuación softmax para la clase `central`. El script de inferencia carga el checkpoint TorchScript base en la revisión `ad6f873b5f5b6ed083821253a88d81afed2505c4` y sustituye sus pesos por los del modelo afinado, por lo que la primera ejecución requiere acceso a dicho checkpoint.

El entrenamiento se realizó durante cinco épocas sobre el dataset ViMD, con 15.023 ejemplos de entrenamiento, 1.898 de validación y 2.026 de test. Los splits están separados por hablante, y se eliminaron dos ejemplos de validación cuyos hablantes también aparecían en test. La selección del checkpoint se hizo solo con validación y el test se evaluó una única vez con el umbral fijo. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación binaria de audio en vietnamita: distingue `central` frente a `non_central`.
- Procesamiento de audio a 16 kHz mono, con remuestreo interno y truncado a los primeros diez segundos.
- Relleno de clips cortos (menos de 0,5 s) para garantizar una entrada válida.
- Salida JSON con la puntuación de la clase central, el umbral aplicado y la etiqueta resultante.
- Umbral de decisión precalibrado (0,6470797062) orientado a maximizar el recall con una tasa de falsos positivos de como máximo el 5 %.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al vietnamita; no se declaran otros idiomas.

## Casos de uso

- Filtrado previo en pipelines de ASR: el clasificador puede etiquetar segmentos de audio antes de enviarlos a un sistema de reconocimiento de voz, permitiendo enrutar o priorizar grabaciones según la variante dialectal y así seleccionar modelos acústicos o léxicos más adecuados.
- Investigación sociolingüística: permite cuantificar la presencia de acento central en corpus de audio de forma automática, sustituyendo anotaciones manuales costosas en estudios de variación dialectal.
- Segmentación de datasets de voz: al clasificar clips individuales, facilita la construcción de subconjuntos equilibrados por variante para entrenar o evaluar otros modelos de voz en vietnamita.
- Control de calidad en recopilación de datos: en proyectos de grabación de corpus, el modelo puede marcar clips que no corresponden a la variante esperada y detectar desviaciones en la población de hablantes reclutada.
- Moderación o enrutamiento en centros de atención telefónica: para llamadas en vietnamita, permite dirigir al agente o al modelo de comprensión más apropiado según la variante detectada, con la cautela de que el umbral no está calibrado como probabilidad.
- Análisis de contenido audiovisual a escala: sobre archivos de radio, televisión o pódcast, el clasificador puede preetiquetar fragmentos y apoyar tareas de indexación o búsqueda por variante dialectal.
- Evaluación de robustez de modelos de voz: sirve como sonda para medir cómo varía el rendimiento de sistemas ASR entre hablantes centrales y no centrales en un corpus controlado.

## Benchmarks y rendimiento

| Metrica | Validacion | Test |
|---|---:|---:|
| Recall clase central | 0,9217 | 0,9213 |
| Tasa de falsos positivos (FPR) | 0,0470 | 0,0492 |
| Precision | — | 0,8927 |
| F1 | — | 0,9068 |
| ROC-AUC | — | 0,9812 |
| PR-AUC (average precision) | — | 0,9652 |

Matriz de confusión en test: TP=574, FN=49, FP=69, TN=1334. Los resultados por provincia están en `evaluation.json` del repositorio. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22 millones de parámetros y pesos en precisión original, el modelo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, y también en CPU para uso no intensivo.
- Opciones de despliegue: el repositorio proporciona un script de inferencia (`infer_central.py`) basado en PyTorch y el paquete de referencia `vietnamese-dialect-classification`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del tamaño de los clips (máximo 10 s por clip).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación dialectal binaria para vietnamita en la documentación proporcionada. El propio backbone base (hynt/Zipformer-30M-RNNT-6000h) es un sistema ASR, no un clasificador dialectal, por lo que la comparación directa no es equivalente.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vietnamese-central-dialect-binary-v1 | 22.056.584 | audio de hasta 10 s | clasificación binaria de dialecto | other (CC BY-NC-ND 4.0 en upstream) | Hugging Face |
| hynt/Zipformer-30M-RNNT-6000h | no disponible | no disponible | ASR vietnamita | no disponible | Hugging Face |
| Alternativas de clasificación dialectal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas provinciales no capturan necesariamente el acento real de cada hablante; el modelo no es una medida fiable de identidad ni de origen.
- Los resultados de validación y test son específicos del dataset ViMD y pueden cambiar con la población de hablantes, las condiciones de grabación, la duración del clip o el dominio.
- Que la FPR de test cumpla el 5 % no garantiza la misma tasa en producción; el umbral no es una probabilidad calibrada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en audio fuera de dominio o con ruido.
- El modelo solo admite vietnamita y está especializado en la distinción central/no central; no distingue otras variantes entre sí.
- La licencia es `other`: el backbone y el dataset declaran CC BY-NC-ND 4.0, y los términos para uso posterior (redistribución, adaptación o uso comercial) no están especificados; es necesario contactar con los titulares de derechos antes de dichos usos.
- La inferencia requiere descargar el checkpoint TorchScript base en una revisión concreta, lo que añade una dependencia externa en el primer uso.
- El recorte a los primeros diez segundos puede descartar información relevante en clips más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiai-laboratory/vietnamese-central-dialect-binary-v1
- Backbone: https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h
- Dataset ViMD: https://huggingface.co/datasets/nguyendv02/ViMD_Dataset
- Licencia CC BY-NC-ND 4.0: https://creativecommons.org/licenses/by-nc-nd/4.0/
- Repositorio del paquete de referencia: https://github.com/AIAI-Laboratory/vietnamese-dialect-classification
