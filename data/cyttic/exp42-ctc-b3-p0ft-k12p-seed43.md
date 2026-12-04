# cyttic/exp42-ctc-b3-p0ft-k12p-seed43

## Resumen

exp42-ctc-b3-p0ft-k12p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el equipo cyttic en el marco del proyecto experimental "exp42", centrado en la lectura del dataset Pinkas. Se trata de un fine-tuning de un modelo previo del mismo autor (cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k) sobre 326 líneas reales del Pinkas Dataset, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019.

El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC (Connectionist Temporal Classification) para la transcripción de líneas de texto manuscrito, tal como indica la descripción "vit CTC reader". Con 87,3 millones de parámetros y un peso de repositorio de 0,3 GB, se trata de un modelo compacto orientado a una tarea muy específica: la lectura de líneas manuscritas del corpus Pinkas.

El modelo es relevante en el contexto de la investigación en HWR de documentos históricos en hebreo, un dominio con pocos recursos y gran dificultad por la variabilidad caligráfica. Su licencia MIT y su tamaño reducido lo hacen fácilmente desplegable, aunque sus métricas de error (CER 0,3624 y WER 0,8599 en el conjunto de desarrollo) indican que se trata de un checkpoint experimental, no de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con decodificación CTC, según la descripción "vit CTC reader" de la model card. El CTC permite alinear secuencias de entrada (imágenes de líneas de texto) con secuencias de salida (transcripciones) sin necesidad de alineación explícita a nivel de carácter, lo que es habitual en tareas de reconocimiento de escritura manuscrita.

El entrenamiento consistió en un fine-tuning desde el checkpoint cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k, con semilla 43, sobre 326 líneas reales del Pinkas Dataset correspondientes a 12 páginas adaptadas. Los datos provienen del corpus de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que se trata de una tarea de reconocimiento y no de generación.

## Capacidades

- Reconocimiento de texto manuscrito (HWR/OCR) a nivel de línea sobre documentos históricos en hebreo.
- Transcripción de secuencias mediante decodificación CTC (greedy en la evaluación reportada).
- Fine-tuning específico sobre el corpus Pinkas (manuscritos hebreos históricos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede transcribir líneas de documentos del corpus Pinkas, facilitando la creación de transcripciones asistidas para investigadores en humanidades digitales.
- Investigación en HWR de baja recursos: sirve como checkpoint base para experimentos de fine-tuning sobre otros corpus manuscritos con características caligráficas similares.
- Evaluación comparativa de arquitecturas ViT+CTC: al ser un checkpoint experimental con métricas publicadas, permite reproducir y comparar resultados en pipelines de investigación.
- Preprocesado de corpus para búsqueda y indexación: las transcripciones generadas pueden alimentar sistemas de búsqueda sobre archivos históricos, siempre con revisión humana dado el nivel de error.
- Anotación asistida (human-in-the-loop): el modelo puede generar borradores de transcripción que un experto corrige, reduciendo el esfuerzo manual en proyectos de catalogación.
- Docencia y experimentación: su tamaño reducido y licencia MIT lo hacen adecuado para prácticas en cursos de visión por computador y reconocimiento de escritura.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3624 |
| WER (Word Error Rate) | 0,8599 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros, ~0,35 GB en fp32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 3060 o superior es más que suficiente. También puede ejecutarse en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo ViT+CTC con pesos safetensors, requiere un pipeline específico de reconocimiento (por ejemplo, con PyTorch y la librería transformers o código propio del autor). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del mismo autor, existe el checkpoint base cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k, del que este modelo es un fine-tuning, pero no se han publicado métricas comparativas entre ambos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k12p-seed43 | 87,3 M | no disponible | MIT | Hugging Face |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Métricas de error elevadas: CER de 0,3624 y WER de 0,8599 sobre el conjunto de desarrollo indican que la transcripción es muy imprecisa; no es apta para producción sin revisión humana.
- Entrenamiento con datos muy limitados: solo 326 líneas reales de 12 páginas, lo que limita la generalización a otras caligrafías, manos o dominios.
- Dominio restringido: orientado específicamente al corpus Pinkas (hebreo manuscrito histórico); no se documenta su comportamiento en otros idiomas o tipos de documento.
- Riesgo de sobreajuste al conjunto de evaluación: al ser un piloto experimental, las métricas pueden no reflejar el rendimiento en datos no vistos.
- Sesgos: no documentados, pero probables derivados de la composición limitada del corpus de entrenamiento (manos y estilos concretos).
- Licencia MIT: permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución si se redistribuye el modelo o sus derivados.
- No se documentan limitaciones de contexto ni de idioma más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
