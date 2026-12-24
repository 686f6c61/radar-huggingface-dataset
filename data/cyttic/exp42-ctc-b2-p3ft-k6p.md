# cyttic/exp42-ctc-b2-p3ft-k6p

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k6p` es un modelo de reconocimiento de texto manuscrito histórico (HTR) basado en un lector CTC con arquitectura de tipo Vision Transformer (ViT). Lo desarrolla el usuario `cyttic` como parte de una serie experimental denominada "exp42" (piloto Pinkas) y deriva mediante ajuste fino del modelo base `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`. El modelo está especializado en la lectura de líneas manuscritas del corpus Pinkas (registros comunitarios judíos de época moderna), un conjunto de datos histórico publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

El modelo se entrenó con 136 líneas reales del corpus Pinkas sobre 6 páginas de adaptación, con semilla 42, y se evaluó en 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy), obteniendo CER 0.3252 y WER 0.8354. Su relevancia radica en que ejemplifica el uso de modelos transformer pequeños (87,3 M parámetros) para digitalización de archivos históricos manuscritos, una tarea con escasez de datos etiquetados y alta variabilidad paleográfica. El repositorio ocupa 0,3 GB e incluye pesos en formato safetensors junto con artefactos de evaluación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas manuscritas |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas, en hebreo/yiddish histórico según la naturaleza del corpus, aunque la model card no lo declara explícitamente) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC con columna vertebral ViT, lo que implica que la imagen de la línea manuscrita se divide en parches que un transformer procesa para producir una secuencia de logits que una capa CTC decodifica en caracteres. Este diseño es habitual en HTR moderno porque evita la necesidad de alineaciones a nivel de carácter durante el entrenamiento y maneja bien la variabilidad de longitud entre líneas escritas a mano.

El entrenamiento parte del modelo `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` y aplica un ajuste fino adicional sobre 136 líneas reales del corpus Pinkas correspondientes a 6 páginas de adaptación, con semilla 42 (run `b2_k6_s42`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de reconocimiento visual que no genera lenguaje libre. El corpus de origen, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0) de Rabaev, Kurar Barakat y El-Sana, está orientado a registros manuscritos comunitarios históricos.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea, con salida de secuencia de caracteres mediante decodificación CTC.
- Procesamiento de imágenes de líneas manuscritas históricas con artefactos de degradación (la evaluación usa contraste estirado).
- Especialización en la paleografía del corpus Pinkas (registros comunitarios históricos).
- No dispone de capacidades de generación de texto libre, razonamiento, código, matemáticas ni visión general más allá del reconocimiento de líneas.
- Sin soporte declarado de tool calling, function calling ni uso como agente.
- Capacidades multilingües no declaradas; el dominio se limita al corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo puede transcribir líneas manuscritas de registros Pinkas para alimentar catálogos y bases de datos de archivo, aunque con la advertencia de una tasa de error de caracteres superior al 30 % que exige revisión humana.
- Investigación paleográfica asistida: permite obtener transcripciones preliminares de 108 líneas de desarrollo para que historiadores evalúen hipótesis de lectura y comparen variantes caligráficas.
- Prellanado asistido de catálogos archivísticos: como primer paso de un flujo con corrección manual, acelera la indexación de páginas manuscritas al ofrecer una transcripción base.
- Experimentación académica en HTR de bajos recursos: sirve como punto de partida reentrenable para otros corpus históricos con pocos datos etiquetados, gracias a su tamaño reducido (87 M parámetros) y pesos safetensors abiertos.
- Comparación de metodologías CTC-ViT frente a otros lectores: el repo incluye `results.json` y `dev_predictions.tsv`, lo que facilita reproducir y contrastar métricas CER/WER en investigaciones metodológicas.
- Prototipado de pipelines de visión por computador histórica: al ser un modelo pequeño y ligero (0,3 GB), puede integrarse en prototipos de investigación sobre GPU de consumo para estudiar el efecto del ajuste fino con pocos ejemplos.
- Validación de semillas y robustez en ajuste fino: la nomenclatura (`seed 42`, `k6p`) permite reproducir experimentos y medir la varianza entre semillas en datasets pequeños.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Dev (3 páginas, contraste estirado, greedy) | 108 | 0.3252 | 0.8354 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de HTR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 87,3 M parámetros en fp32 los pesos ocupan aproximadamente 349 MB, y en fp16 unos 175 MB, por lo que la VRAM efectiva vendrá dominada por la imagen de entrada y los buffers intermedios del ViT (habitualmente por debajo de 2 GB).
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con 4-8 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100 (estas últimas sobredimensionadas para este modelo).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 4 GB de VRAM, así como en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no documentadas; al ser pesos safetensors y un modelo ViT+CTC, se integraría mediante PyTorch/Hugging Face Transformers si el código de arquitectura está disponible, o mediante exportación a ONNX. No hay indicios de soporte GGUF, vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información en la búsqueda sobre modelos comparables directos en el mismo corpus Pinkas o en la misma serie exp42. Como referencias cualitativas del dominio HTR, cabría citar modelos generalistas como Kraken o los lectores TrOCR, pero no se tienen datos de rendimiento ni de licencia verificados en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b2-p3ft-k6p | 87,3 M | no aplica (HTR) | 0.3252 | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas HTR (Kraken, TrOCR) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0.3252 y el WER de 0.8354 en dev indican una precisión baja: aproximadamente uno de cada tres caracteres se reconoce incorrectamente, lo que hace inviable el uso directo sin revisión humana.
- El ajuste fino se realizó con solo 136 líneas reales, por lo que el modelo puede sobreajustar a las peculiaridades caligráficas de esas páginas y generalizar mal a otros escribanos, épocas o formatos del corpus.
- La evaluación se hizo con contraste estirado y decodificación greedy; no hay datos sobre robustez con imágenes sin preprocesar, con ruido o con otras condiciones de captura.
- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir igual, lo que restringe su aplicación en productos o servicios de pago.
- El modelo no está pensado para tareas de lenguaje general; no debe evaluarse con benchmarks de LLM ni usarse para generación de texto o razonamiento.
- No se documentan sesgos, idiomas soportados explícitamente ni límites de contexto; cualquier uso fuera del dominio Pinkas debe validarse empíricamente.
- No se han publicado detalles sobre datos de entrenamiento, hiperparámetros ni protocolo de evaluación más allá de la información de la model card, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p
- Modelo base: `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` (referenciado en la model card, sin URL directa en la información disponible)
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), citado en la model card sin DOI explícito en la información disponible
