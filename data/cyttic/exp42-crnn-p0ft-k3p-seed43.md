# cyttic/exp42-crnn-p0ft-k3p-seed43

## Resumen

exp42-crnn-p0ft-k3p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, especializada en la transcripción de líneas de texto manuscrito del corpus histórico Pinkas, un conjunto de documentos hebreos de los siglos XVII-XVIII procedentes de la base de datos del *Pinkas Dataset* (Rabaev et al., Zenodo 2019).

El modelo es un *fine-tune* del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con 83 líneas reales de 3 páginas del corpus Pinkas y semilla 43. Su tamaño es muy reducido (5,3 millones de parámetros), lo que lo hace apto para inferencia en CPU y para experimentación rápida en investigación de HTR histórico. No es un modelo de lenguaje general: es un componente especializado en una única tarea y dominio.

Su relevancia es acotada y experimental. Forma parte de una serie de ejecuciones (exp42) orientadas a evaluar el efecto de distintas estrategias de preentrenamiento y ajuste fino sobre la transcripción de manuscritos históricos. El modelo reporta un CER de 0,3303 y un WER de 0,8335 sobre 3 páginas de desarrollo (108 líneas), cifras que reflejan un rendimiento modesto y un ajuste muy limitado a pocos datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito histórico hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: capas convolucionales que extraen características de la imagen de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia temporal y una cabecera CTC que alinea la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, que actúa como preentrenamiento, y se ajusta finamente con 83 líneas reales de 3 páginas del corpus Pinkas.

El ajuste fino se realizó con la semilla 43 sobre datos reales del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de las 83 líneas citadas, ni sobre el uso de técnicas de RLHF/DPO (no aplicables a este tipo de modelo). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir la evaluación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de manuscritos históricos del corpus Pinkas.
- Transcripción de secuencias con alineamiento CTC, sin segmentación previa por carácter.
- Especialización en escritura hebrea histórica del dominio Pinkas (siglos XVII-XVIII).
- Inferencia ligera: 5,3 M de parámetros, viable en CPU.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está ajustado a un único dominio.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen de línea.

## Casos de uso

- Investigación en HTR histórico: servir como punto de partida reproducible (semilla 43, log incluido) para estudiar el efecto del ajuste fino con pocos datos reales sobre un preentrenamiento sintético.
- Transcripción asistida de líneas del corpus Pinkas: procesar imágenes de línea y obtener una hipótesis de transcripción que un paleógrafo pueda corregir manualmente, dado el CER de 0,33.
- Generación de datos de aumento: usar las predicciones del modelo como borradores para construir datasets de entrenamiento ampliados con revisión humana.
- Evaluación comparativa de arquitecturas CRNN-CTC: emplear el checkpoint como línea base en experimentos que comparen variantes de preentrenamiento (`p0pre`, `p0ft`) y semillas.
- Docencia y divulgación: ejemplo didáctico de pipeline HTR completo (imagen de línea → CNN → RNN → CTC) con pesos públicos y licencia MIT.
- Integración en herramientas de anotación: desplegar el modelo en local (CPU) dentro de una interfaz de transcripción colaborativa para preanotar líneas y reducir el trabajo manual.
- Reproducibilidad de experimentos: al incluir `results.json` y `dev_predictions.tsv`, permite verificar métricas y comparar contra nuevas ejecuciones.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de desarrollo sobre 3 páginas (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3303 |
| WER (dev) | 0,8335 |
| Lineas de dev | 108 |
| Paginas de dev | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parámetros ≈ 21 MB de pesos); en la práctica, el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en Raspberry Pi para inferencia por línea.
- Opciones de despliegue: PyTorch nativo (carga de `model.safetensors`), exportación a ONNX, TorchScript o TFLite para despliegue en edge. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k3p-seed43 | 5,3 M | no aplica | 0,3303 | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos HTR del corpus Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (p. ej. modelos HTR genéricos tipo Kraken o Calamari) en términos de parámetros o métricas sobre este mismo conjunto de evaluación.

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0,3303 y WER de 0,8335 sobre solo 108 líneas de desarrollo; no apto para transcripción automática sin revisión humana.
- Ajuste con muy pocos datos: 83 líneas reales de 3 páginas, lo que limita la generalización a otras páginas, manos o estilos del corpus Pinkas.
- Dominio estrecho: especializado en manuscrito hebreo histórico del corpus Pinkas; no debe esperarse un comportamiento correcto fuera de ese dominio.
- Riesgo de alucinación en la decodificación CTC: el modelo puede producir caracteres o secuencias plausibles pero incorrectas en zonas degradadas de la imagen.
- Sesgos: no documentados, pero probables sesgos hacia el estilo de escritura y las manos presentes en las 3 páginas de ajuste.
- Limitaciones de contexto o idioma: no aplica ventana de contexto; el modelo procesa una línea por inferencia y no modela documentos completos.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que debe respetarse la atribución correspondiente al usar datos derivados.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0,0 GB; conviene verificar la integridad de los pesos antes de integrarlo en un pipeline.
- Fecha de creación futura (2026-12-02) en los metadatos: posible artefacto del repositorio; verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/3236201 (referencia citada en la model card; verificar URL exacta)
- Repositorio del autor: https://huggingface.co/cyttic
