# cyttic/exp42-crnn-real-aug-pinkasadapt

## Resumen

`cyttic/exp42-crnn-real-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario cyttic como parte de la serie de experimentos "Pinkas pilot" (run `crnn_real_aug_s42`). El modelo se ha entrenado desde cero sobre 564 líneas reales procedentes de 18 páginas del corpus Pinkas, un conjunto de documentos manuscritos históricos publicado en Zenodo por Rabaev, Kurar Barakat y El-Sana.

El modelo resuelve la transcripción automática de líneas manuscritas del corpus Pinkas, un caso de uso habitual en proyectos de preservación documental y humanidades digitales. Su relevancia radica en que demuestra el rendimiento de un CRNN con aumento de datos activado en tiempo de entrenamiento sobre un volumen muy reducido de líneas anotadas, alcanzando un CER de 0,1117 y un WER de 0,3750 en el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy).

Se trata de un modelo pequeño con 5.329.926 parámetros en pesos completos, almacenado en formato `safetensors`. El repositorio no publica pipeline, idiomas ni información sobre la técnica de cuantización.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (según la model card) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de texto sobre imagen, no de lenguaje natural) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN (Convolutional Recurrent Neural Network) con salida CTC, orientada a la lectura de líneas de texto manuscrito a partir de imágenes. No se detallan en la información disponible las capas convolucionales concretas, la dimensión de las capas recurrentes ni el tamaño de la imagen de entrada.

El entrenamiento se realizó desde cero (finetune from scratch) con semilla 42, sobre 564 líneas reales pertenecientes a 18 páginas del corpus Pinkas. Se activó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. El conjunto de desarrollo (3 páginas, 108 líneas) se procesó con estiramiento de contraste y decodificación greedy, obteniendo CER 0,1117 y WER 0,3750. El autor referencia que el conjunto de datos Pinkas es obra de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre líneas de imágenes del corpus Pinkas.
- Decodificación de secuencias mediante CTC con estrategia greedy.
- Aumento de datos aplicado durante el entrenamiento para paliar el reducido volumen de datos reales.
- Entrenamiento reproducible con semilla fija (seed 42).
- Salida de transcripción por línea, evaluable mediante métricas CER y WER.
- No se documentan capacidades de generación de lenguaje natural, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Transcripción masiva de archivos históricos: las páginas escaneadas del corpus Pinkas pueden procesarse línea a línea para obtener transcripciones preliminares con un CER aproximado del 11 %, reduciendo el trabajo manual de archivistas.
- Catalogación de colecciones manuscritas: el modelo permite generar metadatos textuales iniciales sobre imágenes sin etiquetar de estilo similar al corpus Pinkas, que luego se revisan manualmente.
- Investigación en humanidades digitales: permite construir corpus anotados automáticamente para estudios léxicos o paleográficos, con un WER de referencia del 37,5 % en el conjunto de desarrollo.
- Comparación de estrategias de aumento de datos: el repositorio conserva el log de entrenamiento y las predicciones de desarrollo, útiles para reproducir y contrastar experimentos de HTR con el mismo split.
- Prototipado de pipelines de OCR histórico en entornos de bajos recursos: con 5,3 millones de parámetros, el modelo cabe en GPU de consumo y puede servir de punto de partida para ajustes finos.
- Evaluación comparativa de arquitecturas CRNN-CTC en datasets de bajo régimen: el modelo actúa como línea base reproducible (semilla 42) frente a otros experimentos de la serie exp42.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1117 | Dev: 3 páginas, 108 líneas | Estiramiento de contraste, decodificación greedy |
| WER | 0,3750 | Dev: 3 páginas, 108 líneas | Estiramiento de contraste, decodificación greedy |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (5,3 millones de parámetros en `safetensors`), el peso en memoria de los pesos es de aproximadamente 21 MB en precisión de 32 bits.
- GPU recomendadas: no disponibles. El reducido tamaño hace que el modelo sea ejecutable en GPU de consumo, aunque el autor no especifica requisitos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, pero no se confirma en la documentación disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-pinkasadapt | 5,33 M | no disponible | CER 0,1117 / WER 0,3750 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables publicados en la fuente consultada.

## Limitaciones y advertencias

- La licencia `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El conjunto de entrenamiento se limita a 564 líneas de 18 páginas, por lo que la generalización a otras manos, idiomas o estilos de escritura distintos del corpus Pinkas no está garantizada.
- Los datos del corpus Pinkas tienen licencia CC-BY-4.0; la ficha no aclara si el modelo resultante puede usarse sin atribución al dataset original.
- El WER de 0,3750 indica una tasa de error relevante a nivel de palabra en el conjunto de desarrollo; las transcripciones requieren revisión humana en producción.
- La evaluación se realizó con estiramiento de contraste y decodificación greedy; el rendimiento con otros preprocesados o decodificadores no está documentado.
- No se especifican sesgos, idiomas soportados ni riesgos de alucinación porque el modelo es un transductor imagen-a-texto acotado a un corpus concreto.
- No hay pipeline declarado en el Hub ni instrucciones de inferencia en la model card; el despliegue requerirá reutilizar el código del autor, no disponible en el repositorio más allá del log de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt
- Dataset Pinkas (Zenodo 2019): no se incluye URL exacta en la información disponible; la model card cita Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
