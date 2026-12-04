# cyttic/exp42-ctc-b2-p3ft-k6p-seed43

## Resumen

exp42-ctc-b2-p3ft-k6p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic dentro de su serie experimental "exp42" sobre el corpus Pinkas. Se trata de un lector CTC basado en arquitectura Vision Transformer (ViT) especializado en transcribir líneas de manuscrito histórico hebreo del dataset Pinkas, un conjunto de registros comunitarios judíos de los siglos XVII-XIX. El modelo parte de un ajuste fino sobre el checkpoint previo `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` y se entrena con 136 líneas reales del corpus, empleando la semilla 43.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto y de propósito muy específico: la transcripción de líneas manuscritas en hebreo histórico. No es un modelo generativo de lenguaje ni un asistente conversacional, sino un sistema de visión por computador para reconocimiento de texto en imágenes. Su relevancia radica en el nicho: la digitalización de patrimonio documental judío, un dominio con escasez de modelos públicos y donde los OCR comerciales rinden mal por la caligrafía cursiva y la variabilidad histórica.

Los resultados publicados en la model card son modestos (CER 0,3255 y WER 0,8379 sobre 108 líneas de 3 páginas de desarrollo), lo que refleja la dificultad extrema del corpus y el tamaño reducido del conjunto de ajuste fino. Es un modelo de investigación, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo histórico (manuscrito Pinkas); no disponible confirmación oficial |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto en imagen basado en Vision Transformer con decodificación CTC (Connectionist Temporal Classification). El ViT procesa la imagen de la línea manuscrita y la cabeza CTC produce la secuencia de caracteres sin necesidad de alineación explícita entre píxeles y glifos. Esta elección es habitual en HWR de manuscritos históricos porque evita el etiquetado a nivel de carácter, que resulta costoso en corpus antiguos.

El entrenamiento parte de un ajuste fino sobre el checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` (semilla 43), usando 136 líneas reales de 6 páginas del corpus Pinkas. El corpus original procede del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas de aumento de datos más allá del contraste aplicado en evaluación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de manuscrito hebreo histórico (corpus Pinkas).
- Transcripción a nivel de línea con decodificación CTC greedy.
- Especialización en glifos y caligrafía del corpus Pinkas (registros comunitarios judíos).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No es un modelo multilingüe: está entrenado para el dominio concreto del Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR de línea.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo transcribe líneas de manuscritos Pinkas para alimentar bases de datos de patrimonio documental, aprovechando su especialización en la caligrafía cursiva hebrea de estos registros.
- Investigación en historia judía moderna: investigadores pueden obtener transcripciones preliminares de registros de nacimientos, matrimonios y defunciones para búsqueda y análisis estadístico, revisando manualmente después dada la tasa de error.
- Creación de ground truth asistido: el modelo sirve como preanotador para que transcriptores humanos corrijan, reduciendo el coste frente a la transcripción manual desde cero.
- Evaluación comparativa de HWR histórico: al ser un checkpoint reproducible (semilla 43), permite comparar arquitecturas ViT-CTC frente a otros enfoques en el mismo corpus.
- Preservación digital de patrimonio: integrable en pipelines de digitalización masiva de manuscritos hebreos donde un OCR genérico falla por la caligrafía.
- Docencia y experimentación: modelo pequeño (87 M parámetros, 0,3 GB) que cabe en hardware modesto para prácticas de OCR histórico y ajuste fino.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3255 | 108 líneas, 3 páginas de desarrollo, contraste estirado, greedy |
| WER | 0,8379 | 108 líneas, 3 páginas de desarrollo, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 87 M parámetros; en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; funciona en GTX 1650, RTX 3060, RTX 4090 o incluso CPU para volúmenes pequeños.
- Cabe en cualquier GPU de consumo actual y en la mayoría de integradas.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, o exportación a TorchScript; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión CTC).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k6p-seed43 | 87,3 M | no aplica | CER 0,3255 / WER 0,8379 (dev) | MIT | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) / ~558 M (large) | no aplica | no comparable directamente (otro corpus) | MIT | Hugging Face |
| Kraken / OCR-D | variable | no aplica | depende de modelo | varias | GitHub |

No se dispone de comparativas publicadas del autor frente a estos u otros modelos en la información disponible. La comparación con TrOCR o Kraken es orientativa por categoría (HWR), no por resultados en el mismo corpus.

## Limitaciones y advertencias

- CER de 0,3255 y WER de 0,8379 sobre el conjunto de desarrollo: la tasa de error a nivel de palabra es muy alta, lo que limita su uso sin revisión humana.
- Entrenado con solo 136 líneas reales de 6 páginas: riesgo alto de sobreajuste y baja generalización a otras manos, épocas o estilos caligráficos.
- Dominio muy restringido: no es un OCR general ni funciona fuera del corpus Pinkas.
- No hay información sobre sesgos más allá del dominio; al ser un modelo de transcripción, los sesgos se manifiestan como errores sistemáticos en glifos o convenciones del corpus.
- Riesgo de alucinación de caracteres: la decodificación CTC puede producir secuencias plausibles pero incorrectas en zonas degradadas.
- Licencia MIT permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) es CC-BY-4.0, lo que exige atribución sobre los datos; verificar la cadena de licencias antes de uso comercial.
- Sin pipeline declarado en Hugging Face ni idiomas confirmados oficialmente; la integración requiere cargar el modelo manualmente.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/record/3235622 (referencia citada en la model card; URL exacta no confirmada en la información disponible)
