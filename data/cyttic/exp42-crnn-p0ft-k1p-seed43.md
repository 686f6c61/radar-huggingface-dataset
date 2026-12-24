# cyttic/exp42-crnn-p0ft-k1p-seed43

## Resumen

exp42-crnn-p0ft-k1p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (HWR/OCR) desarrollado por el usuario cyttic dentro del proyecto experimental «Pinkas pilot (exp42)», run `crnn_p0ft_k1_s43`. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con decodificación CTC diseñado para transcribir líneas manuscritas del conjunto de datos Pinkas (documentos históricos hebreos). El modelo parte de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, semilla 43, entrenado con 12 líneas reales del dataset Pinkas y una página de adaptación.

El interés de este lanzamiento es acotado: no es un modelo de lenguaje generalista ni un modelo multimodal, sino un artefacto de investigación de aproximadamente 5,3 millones de parámetros orientado a un pipeline concreto de lectura de manuscritos. Su relevancia radica en documentar los resultados de un experimento de adaptación de dominio sobre el dataset Pinkas: en el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) obtiene un CER de 0,6250 y un WER de 1,0019, cifras que indican un rendimiento todavía muy limitado para uso en producción.

El modelo se publica en formato safetensors bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (datos de escritura manuscrita del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imagen: un extractor de características convolucional seguido de una capa recurrente y una cabeza de clasificación entrenada con pérdida CTC, sin necesidad de segmentación a nivel de carácter. La decodificación utilizada en la evaluación es greedy por línea. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 43.

El entrenamiento se realizó sobre 12 líneas reales del dataset Pinkas, con 1 página de adaptación, y se evaluó en 3 páginas de desarrollo (108 líneas) tras aplicar estirado de contraste. No se dispone de información sobre número de tokens, composición del dataset más allá de las líneas Pinkas, ni sobre uso de RLHF/DPO (no aplicable a un modelo CTC). Los datos Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante CRNN + CTC.
- Transcripción de líneas manuscritas del dataset Pinkas (documentos históricos hebreos).
- Evaluación reproducible con `results.json`, `dev_predictions.tsv` y log de entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni de etiquetas think.
- No es un modelo conversacional ni multimodelo de propósito general.

## Casos de uso

- Investigación en reconocimiento de escritura histórica: servir como punto de partida experimental para estudiar estrategias de adaptación de dominio (finetune con pocas líneas) sobre el dataset Pinkas.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento, lo que permite auditar los resultados de CER/WER reportados.
- Línea base para comparación de arquitecturas CRNN: al ser un checkpoint pequeño (5,3 M de parámetros) y con semilla fija, es útil para comparar variantes de preprocesado (por ejemplo, estirado de contraste) y de decodificación.
- Docencia y prototipado: ilustra un pipeline completo CRNN + CTC para OCR de líneas con un coste de entrenamiento reducido.
- Análisis de manuscritos con licencia no comercial: cualquier uso de investigación sin ánimo de lucro sobre documentos históricos del corpus Pinkas, respetando el CC BY-NC-SA 4.0 del modelo y el CC BY 4.0 del dataset.
- Integración en herramientas de anotación asistida: aunque el CER de 0,6250 es alto, puede usarse para preanotar líneas en procesos de revisión humana, siempre que se aplique un postprocesado y validación manual.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,6250 |
| WER | 1,0019 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 millones de parámetros en safetensors (fp32 ≈ 21 MB), la huella es mínima y cabe en cualquier GPU consumer (incluso en CPU para lotes pequeños).
- GPU recomendadas: no disponible; por el tamaño, cualquier GPU moderna (RTX 3060 o superior) es sobrada. No requiere A100/H100 salvo que se procesen volúmenes masivos.
- Cabe en consumer GPU: sí, en cualquier GPU con unos pocos cientos de MB de VRAM.
- Opciones de despliegue: no se indica un runtime específico; al ser safetensors, requiere carga con PyTorch u otro framework compatible. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN CTC para el dataset Pinkas) ni resultados de terceros para contrastar los CER/WER reportados.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,6250 y WER de 1,0019 en el conjunto de desarrollo indican una precisión insuficiente para producción sin revisión humana.
- Entrenado con muy pocos datos: 12 líneas reales y 1 página de adaptación, lo que aumenta el riesgo de sobreajuste y de mala generalización fuera del dominio Pinkas.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- El dataset Pinkas tiene licencia CC BY 4.0; es necesario mantener la atribución correspondiente.
- No se documentan sesgos específicos, pero al estar entrenado sobre un corpus histórico concreto, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: en un modelo CTC no aplica en el sentido de generación libre, pero sí puede producir transcripciones incorrectas (sustituciones, omisiones e inserciones) sin indicación de confianza.
- No dispone de pipeline definido en el Hub, ni de idiomas declarados, ni de documentación sobre cuantizaciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de uso ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset citado: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0) — no se proporciona URL directa en la información disponible.
