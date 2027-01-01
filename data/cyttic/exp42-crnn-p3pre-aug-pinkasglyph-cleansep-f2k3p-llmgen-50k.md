# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, entrenado desde cero por el usuario `cyttic` como parte del denominado "Pinkas pilot (exp42)". El modelo no es un modelo de lenguaje generativo pese a la terminación "llmgen" de su identificador: se trata de un lector de líneas de texto manuscrito entrenado sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k`, generado a partir del Pinkas Dataset (documentos hebreos históricos de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo resuelve la tarea de transcripción automática de líneas manuscritas, un problema habitual en proyectos de humanidades digitales y digitalización de archivos históricos. Con 5.329.926 parámetros y un tamaño de repositorio inferior a 0,1 GB, es un modelo compacto orientado a experimentación en reconocimiento de escritura histórica, no a generación de texto general.

Su relevancia actual es limitada: cuenta con 0 descargas y 0 likes en el Hub, se publicó el 1 de enero de 2027 y sus métricas de evaluación en desarrollo son altas en error (CER 0,2529, WER 0,7506 sobre 108 líneas de 3 páginas), lo que indica un modelo en fase experimental temprana y no validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre glifos hebreos del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); el repositorio incluye además results.json, dev_predictions.tsv y el log de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN típico para OCR de líneas: capas convolucionales para extraer características visuales de la imagen de entrada, seguidas de capas recurrentes que modelan la secuencia de caracteres y una cabeza de clasificación CTC que evita la necesidad de alineación carácter a carácter. El autor indica que el preentrenamiento se realizó desde cero (`pretrain from scratch`), con semilla 42 y la ejecución identificada como `sep_f2_pre_s42`.

Los datos de entrenamiento proceden del conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k`, derivado del Pinkas Dataset (Zenodo 2019, licencia CC-BY-4.0). Durante el entrenamiento se aplicó aumentación de datos (`exp42_pinkas/pinkas_augment.py`, "A1 rotation fold 2"). Se reservaron como páginas no vistas (held-out) `pinkas:Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`. No hay información disponible sobre número total de tokens/epochs, composición exacta del dataset ni uso de RLHF/DPO (no aplica a un modelo discriminativo CTC). La única innovación destacable documentada es la combinación de aumentación por rotación con un pipeline de síntesis de glifos a partir de un modelo de lenguaje generador (sufijo "llmgen").

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR) mediante decodificación CTC greedy.
- Transcripción de documentos históricos en escritura hebrea procedentes del Pinkas Dataset.
- Evaluación interna sobre páginas de desarrollo con contraste ajustado (`contrast-stretched`, greedy decoding): CER 0,2529 y WER 0,7506 sobre 3 páginas y 108 líneas.
- No dispone de generación de texto libre ni de razonamiento conversacional.
- No hay soporte documentado de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se limita a glifos hebreos del corpus Pinkas.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos históricos hebreos: uso del modelo para transcribir líneas de manuscritos del Pinkas Dataset y alimentar catálogos de humanidades digitales, aprovechando que la arquitectura CRNN CTC está pensada exactamente para líneas de texto manuscrito.
- OCR de bajo coste en entornos con recursos limitados: sus 5,3 millones de parámetros permiten ejecutarlo en CPU o en GPU de gama baja, siendo adecuado para proyectos de investigación sin acceso a grandes clústeres.
- Experimentación académica en reconocimiento de escritura histórica: sirve como línea base reproducible (semilla 42, log de entrenamiento y `dev_predictions.tsv` incluidos) para comparar técnicas de aumentación como la rotación A1.
- Investigación sobre datos sintéticos en OCR: el sufijo `llmgen` y el conjunto `heb-pinkasglyph-cleansep-f2k3p-llmgen-50k` permiten estudiar si la generación sintética de glifos mejora la transcripción de manuscritos reales.
- Pipelines de preprocesado para humanidades digitales: integrado como paso de línea en un pipeline que segmenta páginas y luego pasa cada línea por el CRNN para obtener transcripciones preliminares que un humano revisa.
- Evaluación comparativa de modelos compactos de OCR: por su licencia MIT y su pequeño tamaño, es utilizable como referencia en estudios comparativos frente a lectores de escritura manuscrita más grandes.
- No se recomienda para atención al cliente, generación de código, agentes o cualquier tarea conversacional: el modelo no está entrenado para ello.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER (dev) | 0,2529 | 3 páginas, 108 líneas, contraste ajustado, decodificación greedy |
| WER (dev) | 0,7506 | 3 páginas, 108 líneas, contraste ajustado, decodificación greedy |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores. No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño de 5,3 millones de parámetros; el peso en safetensors ocupa menos de 0,1 GB en el repositorio, por lo que la inferencia completa cabe holgadamente en menos de 1 GB de memoria en FP32.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada, y también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en dispositivos embebidos.
- Opciones de despliegue: no se documentan en la model card; al ser un CRNN CTC con pesos safetensors, requiere un cargador propio (PyTorch o equivalente) en lugar de los motores estándar de LLM (vLLM, llama.cpp, Ollama, TGI no son aplicables a un modelo OCR CTC sin adaptación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k` | 5.329.926 | no aplica (línea OCR) | CER 0,2529 / WER 0,7506 (dev) | MIT | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (lectores CRNN CTC para escritura hebrea histórica) en el material proporcionado.

## Limitaciones y advertencias

- Métricas de desarrollo con error muy elevado (CER 25,3 %, WER 75,1 %), lo que indica que la transcripción no es fiable sin revisión humana.
- La evaluación se realizó sobre solo 3 páginas y 108 líneas con contraste ajustado y decodificación greedy; el resultado generaliza mal fuera de esa configuración.
- Entrenado con datos sintéticos (`heb-pinkasglyph-cleansep-f2k3p-llmgen-50k`) y aumentación por rotación; el dominio real puede diferir y penalizar el rendimiento.
- No hay datos sobre sesgos, idiomas soportados ni composición del corpus de entrenamiento más allá del Pinkas Dataset.
- Peligro de alucinación en el sentido de transcripciones erróneas: el decodificador CTC puede insertar, sustituir o eliminar caracteres sin señal de incertidumbre.
- La licencia MIT permite uso comercial de los pesos, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, lo que obliga a mantener la atribución en usos derivados.
- El identificador del repositorio incluye "llmgen", pero el modelo no es un LLM ni acepta prompts de texto; no debe desplegarse en pipelines de generación de texto.
- El repositorio tiene 0 descargas y 0 likes y se publicó el 1 de enero de 2027; está sin validación por la comunidad.
- No se documentan limitaciones de contexto porque no existe contexto textual en la arquitectura CRNN.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k
- Conjunto sintético de entrenamiento: `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k` (referenciado en la model card; no se proporciona URL directa).
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
