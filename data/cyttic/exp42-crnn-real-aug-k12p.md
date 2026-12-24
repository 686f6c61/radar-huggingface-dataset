# cyttic/exp42-crnn-real-aug-k12p

## Resumen
`exp42-crnn-real-aug-k12p` es un modelo de reconocimiento de texto manuscrito (HOCR) desarrollado por el usuario `cyttic`, correspondiente al run `crnn_real_aug_k12_s42` del piloto "Pinkas" (exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con entrenamiento CTC, reentrenada desde cero sobre 326 líneas reales del conjunto de datos Pinkas y afinada en páginas de adaptación de tipo k12. El modelo resuelve la transcripción de líneas manuscritas heredadas, un problema relevante para la digitalización de archivos históricos y manuscritos sefardíes o hebreos.

El propio autor reporta métricas sobre 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy): CER de 0,1428 y WER de 0,4611. El repositorio contiene únicamente los pesos (`model.safetensors`), el fichero de resultados, las predicciones del conjunto de desarrollo y el registro de entrenamiento, con un tamaño total del repositorio de 0,0 GB (modelo muy ligero). No hay pipeline declarado en el Hub ni información sobre idiomas o datos de arquitectura detallados más allá de la configuración CRNN+CTC.

La relevancia de este lanzamiento es limitada: es un experimento de investigación con 0 descargas y 0 likes en el Hub, y su licencia CC-BY-NC-SA-4.0 impide el uso comercial sin autorización, por lo que debe tratarse como una referencia técnica para comparación interna de pipelines OCR/HOCR más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con entrenamiento CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dataset Pinkas corresponde a manuscritos históricos en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue un esquema CRNN clásico (red convolucional seguida de recorrido recurrente) con función de pérdida CTC para alineación secuencia-a-secuencia, según la descripción del run `crnn_real_aug_k12_s42`. Se ha entrenado desde cero con semilla 42 y, posteriormente, afinado sobre 326 líneas reales del dataset Pinkas y páginas de adaptación de tipo 12. El entrenamiento incluye aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`.

Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), orientado a transcripción de manuscritos históricos. No hay información pública en la model card sobre el número total de tokens o líneas de preentrenamiento, la composición exacta del dataset ni si se aplicó RLHF/DPO (poco habitual en este tipo de modelos de OCR). El repositorio adjunta también `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, pero su contenido no se ha proporcionado.

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea (HOCR) mediante decodificación greedy.
- Transcripción de manuscritos históricos, específicamente líneas del dataset Pinkas.
- Robustez básica frente a variaciones gracias al aumento de datos aplicado durante el entrenamiento.
- Decodificación con estirado de contraste en el conjunto de evaluación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni multimodalidad.
- No se documenta capacidad multilingüe ni modo de pensamiento (etiquetas think).

## Casos de uso
- Digitalización de archivos históricos: el modelo puede transcribir líneas manuscritas de manuscritos tipo Pinkas para asistir a proyectos de catalogación, con CER de 0,1428 en su conjunto de desarrollo.
- Línea base para evaluación de pipelines OCR: permite fijar una referencia reproducible (run `crnn_real_aug_k12_s42`) frente a la que medir futuras mejoras con CER y WER objetivos.
- Investigación en aumento de datos: al habilitar `pinkas_augment.py` durante el entrenamiento, sirve como punto de partida para estudiar el impacto de técnicas de augmentación en reconocimiento de texto manuscrito.
- Prototipado académico de HOCR con datasets custodiados: al ser un modelo ligero (5,3 millones de parámetros), se puede ejecutar y modificar en entornos de investigación con recursos modestos.
- Estudio comparativo de arquitecturas CRNN+CTC frente a alternativas transformer basadas en secuencias, usando el mismo conjunto de evaluación (108 líneas, CER/WER).
- Validación de licencias y datos de entrenamiento: útil como ejemplo de trazabilidad al documentar la fuente del dataset (Zenodo 2019, CC-BY-4.0) y los ficheros de resultados (`results.json`, `dev_predictions.tsv`).

## Benchmarks y rendimiento
Los datos de benchmarks publicados por el autor en la model card son:

| Dataset / Conjunto | Métrica | Valor |
|---|---|---|
| Dev pages Pinkas (3 páginas, 108 líneas, estirado de contraste, greedy) | CER | 0,1428 |
| Dev pages Pinkas (3 páginas, 108 líneas, estirado de contraste, greedy) | WER | 0,4611 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros al no ser un modelo de lenguaje generalista.

## Requisitos de hardware
- VRAM estimada: muy baja; con 5.329.926 parámetros, el modelo cabe en unos pocos cientos de MB en precisión estándar (cálculo estimado, no disponible en la model card).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño del modelo (5,3M parámetros), aunque no hay guía oficial del autor.
- Opciones de despliegue: el repositorio solo sube `model.safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no hay pipeline declarado en el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni resultados de benchmarks frente a alternativas CRNN, transformer OCR u otros pipelines HOCR.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-k12p | 5.329.926 | no disponible | CER 0,1428 / WER 0,4611 en dev Pinkas | cc-by-nc-sa-4.0 | Hub HF, 0 descargas |
| Alternativas CRNN/transformer OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial y obliga a compartir igual y atribución; no es apta para despliegue comercial sin autorización expresa.
- Modelo experimental de piloto: 0 descargas, 0 likes y creado recientemente; no hay evidencia de uso en producción.
- Sin pipeline declarado en el Hub: requiere integrarlo manualmente en un entorno propio.
- Entrenado con un número muy reducido de líneas (326 reales más páginas de adaptación), lo que limita su generalización a otros estilos caligráficos o idiomas.
- Métricas de evaluación únicamente en 3 páginas (108 líneas) con estirado de contraste y decodificación greedy; alto riesgo de que el CER/WER no sea representativo.
- WER de 0,4611 indica errores sustanciales por palabra; el CER puede variar según el preprocesado.
- Riesgo de sesgos derivados del corpus Pinkas, centrado en manuscritos históricos de una región y época concretas.
- No multilingual documentada; el uso con otros alfabetos o idiomas no está validado.
- Sesgo de alucinación no cuantificado; en OCR la salida puede degradarse en imágenes de baja calidad.
- No se publican detalles sobre cuantización, latencia ni soporte de despliegue en motores estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p
- Dataset Pinkas (referencia citada, Zenodo 2019, CC-BY-4.0): no disponible como URL directa en la información proporcionada; los autores citados son Rabaev, Kurar Barakat y El-Sana.
- Ficheros del repositorio mencionados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento.
- Otros enlaces (papers, blogs, repos, demos): no disponibles.
