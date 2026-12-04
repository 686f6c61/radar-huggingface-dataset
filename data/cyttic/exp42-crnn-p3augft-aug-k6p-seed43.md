# cyttic/exp42-crnn-p3augft-aug-k6p-seed43

## Resumen

exp42-crnn-p3augft-aug-k6p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) histórico basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el grupo cyttic. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, entrenado con 136 líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos. El modelo lee líneas de texto de páginas del Pinkas y las transcribe a caracteres.

El modelo es relevante en el ámbito de la transcripción automática de documentos históricos manuscritos, un problema donde los OCR comerciales convencionales rinden mal por la caligrafía, la variabilidad de tinta y el deterioro del papel. Con 5,3 millones de parámetros, es extremadamente ligero y puede ejecutarse en CPU, lo que lo hace adecuado para digitalización masiva de archivos con recursos limitados.

El entrenamiento empleó aumentación de datos en tiempo de entrenamiento y se evaluó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación codiciosa, obteniendo un CER de 0,1436 y un WER de 0,4768. La licencia es MIT y los pesos se distribuyen en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a escritura hebrea histórica del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dataset de entrenamiento | 136 líneas reales del Pinkas (6 páginas de adaptación) |
| Métricas de desarrollo | CER 0,1436; WER 0,4768 (3 páginas, 108 líneas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, habitual en reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la imagen de la línea, una capa recurrente modela la secuencia de características y una cabeza CTC produce la transcripción alineando caracteres sin necesidad de segmentación explícita. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` y se ajusta con 136 líneas reales del Pinkas, correspondientes a 6 páginas de adaptación, con semilla 43.

El entrenamiento incorpora aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación codiciosa, reportando CER 0,1436 y WER 0,4768. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto en imagen (OCR) de líneas manuscritas del corpus Pinkas.
- Transcripción de escritura hebrea histórica manuscrita.
- Decodificación CTC con alineación secuencial sin segmentación previa.
- Robustez parcial ante variaciones de contraste (evaluado con contraste estirado).
- Aumentación de datos integrada en el pipeline de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto libre ni multilingüe general.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos del Pinkas, lo que permite convertir imágenes de páginas en texto indexable para catálogos y repositorios digitales.
- Investigación en humanidades digitales: los investigadores pueden procesar corpus de Pinkas y buscar términos en el texto transcrito, facilitando estudios genealógicos e históricos sobre comunidades judías.
- Preprocesamiento para pipelines de OCR a gran escala: al ser un modelo de 5,3 millones de parámetros, puede desplegarse en CPU y ejecutarse sobre lotes de imágenes en servidores sin GPU.
- Corrección y validación de transcripciones: el CER de 0,1436 sobre el conjunto de desarrollo permite usar el modelo como primera pasada y reservar la revisión humana para los casos de mayor error.
- Entrenamiento de modelos derivados: al publicarse con licencia MIT y pesos safetensors, sirve como punto de partida para ajustes finos sobre otros corpus de escritura histórica.
- Evaluación comparativa de técnicas de aumentación: el modelo documenta el efecto de la aumentación en tiempo de entrenamiento, útil para experimentos de investigación en reconocimiento de escritura.
- Despliegue en dispositivos con recursos limitados: su tamaño reducido permite integración en herramientas de escritorio o entornos embebidos para digitalización local.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1436 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0,4768 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 millones de parámetros; puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1050, RTX 3060) acelera la inferencia.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a esta arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (OCR de manuscritos hebreos históricos) con parámetros, contexto y licencia documentados.

## Limitaciones y advertencias

- Entrenado con solo 136 líneas reales del Pinkas, lo que limita la generalización a otras manos, estilos o corpus distintos.
- El WER de 0,4768 indica una tasa de error por palabra elevada; requiere revisión humana para transcripciones de calidad.
- Evaluado únicamente sobre 3 páginas de desarrollo del mismo corpus, sin validación externa.
- No se documentan sesgos específicos, pero el modelo está sesgado hacia la escritura y el vocabulario del Pinkas.
- Riesgo de alucinación en la decodificación CTC: puede producir caracteres plausibles pero incorrectos en zonas de baja calidad de imagen.
- No soporta otros idiomas ni escrituras fuera del corpus de entrenamiento.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede requerir atribución en productos derivados.
- No se documentan restricciones adicionales de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Zenodo 2019): no disponible (referencia citada en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*)
