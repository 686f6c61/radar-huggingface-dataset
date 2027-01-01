# cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-cleanread-f2k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de su serie experimental «Pinkas pilot (exp42)». Está especializado en la lectura de líneas de texto manuscrito del corpus histórico Pinkas (dataset publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo, 2019), no en generación de lenguaje: su salida es una transcripción de texto a partir de una imagen de línea manuscrita.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43` con semilla 43, entrenado sobre 83 líneas reales del corpus Pinkas con estrategia de aumento de datos activada (`exp42_pinkas/pinkas_augment.py`) y validación en páginas retenidas (fold 2 de rotación A1). El modelo declara 5.329.926 parámetros en sus pesos safetensors y una licencia MIT, lo que permite su uso comercial y su redistribución siempre que se respete la atribución.

Su relevancia práctica reside en que aborda un caso muy específico y poco cubierto por los modelos OCR generalistas: manuscrito histórico en hebreo/cursivo con degradación de contraste y variabilidad de página. El autor reporta un CER de 0,1472 y un WER de 0,4755 sobre 3 páginas de validación (108 líneas, con normalización de contraste y decodificación greedy), cifras que deben interpretarse con cautela por el reducido tamaño del conjunto de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC para reconocimiento de líneas de texto manuscrito |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión OCR; salida de longitud variable por línea de imagen) |
| Tipos de cuantizacion | no disponible (solo se publican weights en safetensors; no se documentan variantes GGUF/ONNX ni cuantizadas) |
| Idiomas soportados | no disponibles en la ficha (el corpus Pinkas es manuscrito histórico hebreo, no declarado explícitamente) |
| Licencia | MIT (datos subyacentes: Pinkas Dataset, CC-BY-4.0) |
| Formato de pesos | safetensors (repo con `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El nombre del modelo y su descripción indican una arquitectura CRNN con cabeza CTC («crnn CTC reader»): un codificador convolucional que extrae características de la imagen de línea, seguido de componentes recurrentes y una capa CTC para alinear secuencia de caracteres sin segmentación explícita. No se documentan en la model card el número de capas convolucionales, el tipo de celda recurrente, ni la resolución de entrada.

El entrenamiento parte de un checkpoint previo (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43`) y se refina sobre 83 líneas reales de 3 páginas de adaptación, con semilla 43 y aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py`. La validación emplea páginas retenidas del split A1 fold 2 (Pinkas: Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1), con contraste estirado y decodificación greedy, obteniendo CER 0,1472 y WER 0,4755 sobre 108 líneas. No se documenta número de épocas, tasa de aprendizaje ni composición exacta del conjunto de entrenamiento preentrenado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR, handwritten text recognition) sobre imágenes del corpus Pinkas.
- Decodificación secuencia-a-secuencia con CTC, sin necesidad de segmentación previa a nivel de carácter.
- Aumento de datos de entrenamiento activo (rotación, transformaciones de contraste y ruido, según el script `pinkas_augment.py`, no detallado en la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general (VQA) ni tool calling/function calling: es un modelo OCR especializado.
- No se documentan capacidades multilingües más allá del dominio del corpus Pinkas.
- No se documentan modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos históricos con escritura cursiva: el modelo puede transcribir líneas manuscritas de pergaminos tipo Pinkas a texto plano para su catalogación en repositorios digitales, aprovechando su entrenamiento específico sobre este corpus.
- Procesamiento de colecciones con calidad heterogénea: el pipeline de aumento (rotación y ajuste de contraste) y la normalización de contraste empleada en dev sugieren robustez frente a variaciones de escaneo, útil en lotes de digitalización con fuentes mixtas.
- Investigación en HTR histórico: como baseline reproducible (semilla 43 fija, split documentado) para comparar técnicas de aumento de datos y ajuste fino en manuscrito cursivo.
- Extracción de entidades en documentos de archivo: transcribir líneas y encadenar un NER posterior sobre el texto OCR para localizar nombres, fechas y lugares en actas notariales.
- Verificación de transcripciones humanas: generar transcripciones automáticas para preanotar corpus y que revisores humanos corrijan, reduciendo el coste de etiquetado.
- Integración en pipelines de preservación documental: junto con detección de líneas (etapa previa) y postproceso lingüístico, como componente de un sistema de OCR de bajo coste ejecutable en CPU al ser un modelo de 5,3 M de parámetros.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (character error rate) | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy | 0,1472 |
| WER (word error rate) | Dev: mismas condiciones | 0,4755 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible; dichos benchmarks no son aplicables a un modelo OCR especializado. La única referencia de rendimiento es la evaluada por el autor en su split de desarrollo, sin comparación con otros sistemas publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros en fp32 el peso ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU y en CPU (además de memoria para activaciones, no cuantificada en la ficha).
- GPU recomendadas: no se documentan; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso inferencia en CPU es viable, aunque no hay cifras publicadas.
- Cabe en GPU consumer: sí, por el tamaño del modelo (5,3 M de parámetros), aunque el fabricante no lo confirma explícitamente ni detalla el requisito de memoria de decodificación de líneas largas.
- Opciones de despliegue: no disponibles en la información; solo se publica `model.safetensors`, sin conversores a GGUF, ONNX, TorchScript ni integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles (no se documentan).

## Comparativa con modelos similares

No hay en la información proporcionada comparativas con otros modelos HTR/OCR, ni el autor las menciona. Los modelos comparables habituales en OCR de manuscrito histórico (por ejemplo, redes CTC como CRNN-TensorFlow, Kraken o TrOCR) no aparecen referenciados en la model card; por tanto:

| Modelo | Parametros | Contexto/Ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-cleanread-f2k3p-seed43` | 5.329.926 | no disponible | CER 0,1472 / WER 0,4755 (dev propio) | MIT | Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible para los modelos alternativos en esta búsqueda.

## Limitaciones y advertencias

- Conjunto de evaluación muy reducido (3 páginas, 108 líneas): el CER de 0,1472 puede no ser representativo de otros fondos documentales ni de otras manos o escribanos.
- El WER de 0,4755 es alto; las transcripciones requieren revisión humana en producción, especialmente en documentos con abreviaturas, palabras cortas o errores de segmentación a nivel de palabra.
- Dominio estrecho: el modelo está ajustado al corpus Pinkas (manuscrito histórico), por lo que el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: aunque no es un modelo generativo, la decodificación CTC puede producir caracteres espurios y deleciones/inserciones en presencia de ruido visual o cortes de línea mal segmentados.
- Sesgo posible hacia las páginas concretas del split de entrenamiento/adaptación (3 páginas de adaptación), con sobreajuste del escribano o del estilo de esas páginas; el split A1 fold 2 mitiga parcialmente este riesgo pero no lo elimina.
- Licencia del modelo MIT (permite uso comercial), pero los datos subyacentes Pinkas Dataset tienen licencia CC-BY-4.0: cualquier redistribución de datos o de modelos derivados debe atribuir a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- No se documentan idiomas soportados ni procesamiento de imágenes a color/por página completa: el modelo opera sobre líneas ya recortadas.
- Ausencia de cuantizaciones y de integración con frameworks de servicio (vLLM, TGI): el despliegue exige implementar y serializar el pipeline de inferencia del autor, que no está incluido en la model card.
- No se proporcionan curvas de entrenamiento ni ablaciones (comparaciones con y sin aumento), por lo que no se puede verificar el efecto real de `pinkas_augment.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p-seed43
- Modelo base (finetune): https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://doi.org/10.5281/zenodo.2539204 (referencia Zenodo citada en la model card; no se incluye URL directa)
- Paper del Pinkas Dataset: no disponible en la información proporcionada
- Repositorio de código y demos: no disponible
- Log de entrenamiento y predicciones de desarrollo: incluidos en el propio repositorio de Hugging Face (`train log`, `dev_predictions.tsv`, `results.json`)
