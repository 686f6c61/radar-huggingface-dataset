# cyttic/exp42-crnn-p0augft-aug-k6p-seed44

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k6p-seed44` es un modelo de reconocimiento de texto manuscrito histórico (lector CTC basado en CRNN) entrenado por el usuario `cyttic` como parte de una tanda experimental denominada "Pinkas pilot (exp42)". El modelo se obtiene por ajuste fino (fine-tuning) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 44, y se entrena sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas adaptadas, con aumento de datos activado.

El problema que aborda es la transcripción automática de manuscritos históricos del corpus Pinkas (documentos hebreos de registro comunitario), un dominio de baja disponibilidad de datos donde el sobreajuste es el riesgo principal. La relevancia de la ficha reside en que documenta un punto concreto de una búsqueda experimental de hiperparámetros y de estrategias de ajuste fino en reconocimiento de escritura histórica, no un modelo de propósito general.

Los pesos suman 5.329.926 parámetros y el repositorio ocupa menos de 0,1 GB, lo que corresponde a un modelo compacto orientado a inferencia rápida sobre páginas escaneadas. No se publican datos de contexto, idiomas ni pipeline en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC para reconocimiento de texto en imagen |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible: el modelo opera sobre imágenes de líneas de texto, no sobre secuencias de texto |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors, sin versiones pre-cuantizadas) |
| Idiomas soportados | No disponible en metadatos; el dominio de entrenamiento es manuscrito histórico del corpus Pinkas |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Atribución-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con decodificación CTC: una pila convolucional extrae características visuales de la imagen de la línea de texto, una capa recurrente modela la dependencia secuencial a lo largo del eje horizontal y una cabeza lineal con pérdida CTC produce la transcripción sin necesidad de alineamientos a nivel de carácter. El checkpoint parte de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, es decir, de un modelo previo ya entrenado con datos sintéticos generados por LLM y datos humanos de partida, sobre el que se aplica un ajuste fino específico para el dominio Pinkas.

El ajuste fino de esta ejecución utiliza 136 líneas reales de Pinkas pertenecientes a 6 páginas adaptadas, con la semilla 44, y con aumento de datos activado en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. No se indica en la información disponible el número total de tokens, el número de épocas, la tasa de aprendizaje ni si se aplicó algún esquema de regularización adicional. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito sobre imágenes de líneas: transcripción de línea a secuencia de caracteres mediante decodificación CTC.
- Decodificación greedy reportada en la evaluación de desarrollo; no se documenta búsqueda por haz (beam search) ni decodificación con modelo de lenguaje en esta ejecución.
- Aumento de datos aplicado en entrenamiento (script `pinkas_augment.py`), orientado a mejorar la robustez con pocas líneas reales.
- Manejo de páginas con contraste estirado: la evaluación de desarrollo se realiza sobre 108 líneas ya contrast-stretched.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas con una CER de 0,1581 en el conjunto de desarrollo, adecuado para una primera pasada de indexación que después revisa un paleógrafo.
- Búsqueda sobre fondos documentales escaneados: al generar transcripciones automáticas de líneas, permite construir un índice de texto para localizar menciones en manuscritos que de otro modo no serían consultables por búsqueda.
- Investigación en reconocimiento de escritura histórica: el checkpoint documenta un punto concreto de la búsqueda de hiperparámetros (semilla 44, 6 páginas adaptadas, aumento activado) y sirve como referencia reproducible en experimentos de adaptación de dominio con pocos datos.
- Punto de partida para nuevos ajustes finos: al tener solo 5,3 millones de parámetros, se puede reentrenar sobre líneas de otros manuscritos en una GPU de consumo en cuestión de minutos u horas por ciclo experimental.
- Generación de datos de entrenamiento asistida: las transcripciones greedy pueden usarse como pseudoetiquetas para preentrenar modelos mayores de OCR histórico, siempre con revisión humana posterior.
- Despliegue integrado en pipelines de digitalización: el tamaño reducido del repositorio y el formato safetensors permiten servirlo junto a un motor de OCR existente como módulo específico de dominio para líneas Pinkas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto evaluado |
|---|---|---|
| CER (greedy) | 0.1581 | 3 páginas de desarrollo, 108 líneas, contrast-stretched |
| WER (greedy) | 0.5119 | 3 páginas de desarrollo, 108 líneas, contrast-stretched |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los dos valores anteriores. No hay comparación con otros modelos en la model card ni resultados de MMLU, HumanEval o GSM8K, que además no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un CRNN de 5,3 millones de parámetros, la huella de pesos en FP32 es de aproximadamente 21 MB; en FP16 o BF16, unos 11 MB. La mayor parte del consumo de memoria vendrá del tamaño del lote de imágenes de línea procesadas, no de los parámetros.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4070 o RTX 4090 ofrece margen sobrado. En servidores, A100, L40S o H100 son innecesarias para este tamaño.
- Cabe en GPU de consumo con holgura, incluso en modelos de portátil con 4 GB de VRAM.
- Opciones de despliegue: no se documenta ningún runtime concreto. Los pesos en safetensors permiten cargarlos en PyTorch y exponerlos mediante FastAPI o TorchServe; no hay versión GGUF ni compatibilidad declarada con llama.cpp, Ollama, vLLM o TGI (estos dos últimos están orientados a modelos de lenguaje y no a CRNN).
- Latencia y throughput: no disponibles en la información proporcionada. Con 5,3 millones de parámetros y entradas de línea, se espera una latencia por línea del orden de milisegundos en GPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Metrica publicada | Licencia | Notas |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-k6p-seed44` | 5.329.926 | OCR manuscrito (líneas Pinkas) | CER 0.1581 / WER 0.5119 en dev | CC-BY-NC-SA-4.0 | Fine-tune de 136 líneas |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | No disponible | OCR manuscrito (modelo base) | No disponible | No disponible en esta ficha | Checkpoint de partida citado en la model card |
| Otros enfoques de OCR histórico (p. ej. TrOCR o Perceiver-encoder) | No disponible | OCR manuscrito | No disponible | No disponible | No se aportan comparativas en la información recibida |

La comparativa disponible se limita al modelo base del que parte este checkpoint; no hay datos de benchmarks ni de arquitecturas competidoras en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir igual cualquier obra derivada; no es válida para productos cerrados ni para servicios de pago.
- El conjunto de entrenamiento de este ajuste fino son solo 136 líneas de 6 páginas, por lo que el modelo puede sobreajustar a esas páginas y degradarse en manuscritos con otra mano, otro soporte u otra iluminación.
- CER de 0,1581 y WER de 0,5119 en desarrollo implican aproximadamente un error de una palabra de cada dos; las transcripciones requieren revisión humana antes de cualquier uso filológico.
- No se especifican idiomas en los metadatos; no hay garantía de comportamiento fuera del alfabeto y la ortografía presentes en Pinkas.
- El preprocesado importa: la evaluación de desarrollo se hizo sobre páginas con contraste estirado; sin ese paso, el rendimiento puede ser distinto y no está medido.
- Riesgo de alucinación en el sentido de inserciones y sustituciones de caracteres en pasajes deteriorados o con manchas, comportamiento típico de los decodificadores CTC.
- No hay información sobre sesgos demográficos o de contenido; al ser un modelo de OCR histórico, el riesgo se centra en la reproducción de estereotipos presentes en los documentos originales si se usan las transcripciones para análisis posteriores.
- Repositorio sin descargas ni likes y con pipeline no disponible en el Hub: no está empaquetado para uso directo con pipelines de Hugging Face, lo que añade trabajo de integración.
- No existe versión cuantizada ni soporte de runtimes de lenguaje; el despliegue debe hacerse con código PyTorch propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p-seed44
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (búsqueda por "The Pinkas Dataset")
- No se han encontrado en la información disponible enlaces a paper, blog, demo ni repositorio de código adicionales.
