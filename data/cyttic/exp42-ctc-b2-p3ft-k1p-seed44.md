# cyttic/exp42-ctc-b2-p3ft-k1p-seed44

## Resumen

exp42-ctc-b2-p3ft-k1p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en Vision Transformer (ViT) con cabecera CTC, desarrollado por el usuario cyttic dentro de la serie experimental exp42. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` sobre 12 líneas reales del dataset Pinkas, un corpus de manuscritos históricos hebreos publicado en Zenodo (Rabaev, Kurar Barakat y El-Sana, 2019).

El modelo resuelve la tarea de lectura automática de texto manuscrito histórico (transcripción de líneas a texto) y su relevancia es acotada: se trata de una ejecución piloto de investigación con semilla 44, sin descargas ni interacciones registradas en el Hub en el momento de la consulta. Con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero orientado a experimentación académica.

Los resultados reportados por el autor en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) son CER 0,5772 y WER 0,9994, lo que indica una tasa de error muy elevada y un rendimiento todavía lejos de ser utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con salida CTC (Connectionist Temporal Classification), lo que permite transcribir líneas de imagen a secuencias de texto sin necesidad de alineamiento explícito a nivel de carácter. El nombre del run (`b2_k1_s44`) indica una configuración experimental concreta (bloque o backbone tipo b2, variante k1, semilla 44).

El entrenamiento parte de un modelo previo de la misma serie (`cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`) y realiza un ajuste fino sobre 12 líneas reales del corpus Pinkas, correspondientes a 1 página de adaptación. No se proporciona información sobre el número total de tokens de entrenamiento, la composición del dataset, técnicas de alineamiento, aumento de datos ni métodos de optimización posteriores (RLHF, DPO u otros). Tampoco se detallan innovaciones técnicas destacables más allá del propio uso de CTC sobre ViT.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre líneas de manuscritos históricos hebreos (dataset Pinkas).
- Transcripción de imagen de línea a secuencia de texto mediante decodificación CTC greedy.
- Procesamiento de imágenes con contraste estirado (según la configuración de evaluación reportada).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües adicionales.
- No se dispone de información sobre capacidades de visión general, audio o modos de pensamiento.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede emplearse como base experimental para transcribir líneas de documentos del corpus Pinkas, aunque el CER de 0,5772 lo hace inadecuado para digitalización automática sin revisión humana.
- Investigación en OCR de escritura manuscrita histórica: sirve como punto de partida (checkpoint intermedio) para experimentos de ajuste fino con más datos o configuraciones alternativas.
- Evaluación de arquitecturas ViT+CTC: su tamaño reducido (87,3 M de parámetros) permite iterar rápidamente en entornos académicos con recursos limitados.
- Reproducibilidad de experimentos: la semilla fija (seed 44) y los artefactos incluidos (`results.json`, `dev_predictions.tsv`, log de entrenamiento) facilitan la replicación de resultados en estudios comparativos.
- Generación de líneas base (baselines) en benchmarks internos de OCR: útil para contrastar nuevas propuestas contra un modelo de referencia ligero.
- Prototipado de pipelines de lectura de documentos históricos: puede integrarse en un flujo con corrección posterior humana o mediante un modelo de lenguaje para post-procesado de las transcripciones.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,5772 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,9994 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que la tarea del modelo es OCR y no generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, la inferencia en FP32 requiere aproximadamente 350 MB de pesos, y en FP16 unos 175 MB, más el espacio de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090, etc.) dado el tamaño reducido del modelo.
- Opciones de despliegue: el formato safetensors sugiere uso con PyTorch/Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos comparables de OCR de manuscritos históricos, ya que la ficha no incluye resultados de benchmarks frente a alternativas. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k1p-seed44 | 87,3 M | no disponible | CER 0,5772 / WER 0,9994 (dev) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Alternativas OCR manuscritos históricos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: CER 0,5772 y WER 0,9994 indican que más de la mitad de los caracteres se transcriben incorrectamente y prácticamente todas las palabras contienen errores. No es apto para uso en producción sin revisión humana intensiva.
- Entrenamiento muy limitado: el ajuste fino se realizó sobre solo 12 líneas reales de 1 página, lo que explica la alta tasa de error y la escasa generalización.
- Sesgos conocidos: no disponibles, aunque el modelo está especializado únicamente en manuscritos hebreos del corpus Pinkas.
- Riesgo de alucinación: en tareas CTC el riesgo se manifiesta como sustituciones, inserciones y omisiones de caracteres; con el CER reportado es elevado.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial, exige atribución y obliga a compartir obras derivadas bajo la misma licencia. No es adecuado para productos comerciales.
- Idiomas: no disponibles; el entrenamiento se centra en texto hebreo del corpus Pinkas.
- Caveats para producción: no se documenta pipeline, tokenizer, preprocesado de imagen ni script de inferencia; solo se incluyen pesos, `results.json`, `dev_predictions.tsv` y log de entrenamiento. Es un artefacto de investigación, no un modelo listo para despliegue.
- Datos de evaluación reducidos: 3 páginas y 108 líneas, lo que limita la fiabilidad estadística de las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
