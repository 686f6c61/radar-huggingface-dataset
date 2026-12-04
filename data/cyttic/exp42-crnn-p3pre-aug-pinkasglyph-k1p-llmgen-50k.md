# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, publicado por el usuario cyttic en Hugging Face, no es un modelo de lenguaje generativo pese a lo que sugiere su nombre. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, entrenada para el reconocimiento optico de caracteres (OCR) de texto manuscrito hebreo, concretamente sobre paginas del denominado Pinkas Dataset. El identificador interno `crnn_p3pre_aug_k1` corresponde al experimento 42 de una serie de pruebas del autor, con preentrenamiento desde cero y semilla 42.

El modelo se ha entrenado sobre un conjunto sintetico generado por el propio autor, `cyttic/heb-pinkasglyph-k1p-llmgen-50k`, que imita glifos de escritura hebrea. Incorpora aumentacion de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Su tamano es muy reducido: 5.329.926 parametros en formato safetensors, lo que lo situa en la categoria de modelos ligeros desplegables en CPU.

Es relevante en el nicho concreto de la transcripcion de documentos historicos hebreos, donde los modelos OCR genericos rinden mal por la variabilidad caligrafica y la presencia de caracteres poco frecuentes. No obstante, sus metricas de validacion son modestas (CER 0,5315 y WER 0,9698 sobre tres paginas de desarrollo), lo que indica que se trata de un piloto experimental mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (reconocimiento de lineas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito, dominio Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para OCR de lineas: una pila de capas convolucionales que extraen rasgos visuales seguida de una capa recurrente que modela la secuencia horizontal de caracteres, y una cabecera CTC que permite alinear sin segmentacion explicita a nivel de caracter. El modelo se ha preentrenado desde cero (sin inicializacion desde pesos de otro modelo) sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k1p-llmgen-50k`, de 50.000 muestras generadas.

El entrenamiento incluye aumentacion de datos activada (script `exp42_pinkas/pinkas_augment.py`), lo que sugiere transformaciones geometricas o de contraste sobre las imagenes de entrada. Los datos reales de referencia proceden del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset sintetico ni si se aplicaron tecnicas de refinamiento posteriores.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imagenes de lineas o paginas de documentos historicos.
- Decodificacion greedy sobre la salida CTC para producir transcripciones de linea.
- Preprocesado implicito de contraste: las paginas de desarrollo se evaluaron con estiramiento de contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo: no produce texto libre, solo transcribe la imagen de entrada.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo puede procesar imagenes de lineas de manuscritos del tipo Pinkas y devolver una transcripcion aproximada que un revisor humano corrige despues, lo que acelera la catalogacion frente a la transcripcion manual.
- Investigacion en paleografia hebrea: sirve como linea base reproducible (semilla 42, pesos publicos) para comparar tecnicas de aumentacion o arquitecturas alternativas en el mismo dominio.
- Generacion de datos sinteticos supervisados: al haberse entrenado sobre un conjunto sintetico, puede usarse para estudiar el gap entre datos sinteticos y reales en OCR de escritura hebrea.
- Preetiquetado en pipelines de anotacion: dado su bajo coste computacional, puede desplegarse en CPU para preanotar grandes lotes de imagenes y reducir el esfuerzo de anotadores humanos.
- Prototipado de OCR especializado: con 5,3 millones de parametros cabe en entornos con recursos muy limitados, lo que permite iterar rapidamente sobre preprocesados (contraste, binarizacion) sin infraestructura GPU.
- Docencia y experimentacion: como ejemplo didactico de pipeline CRNN+CTC completo con datos sinteticos, aumentacion y evaluacion CER/WER.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5315 | Dev Pinkas (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,9698 | Dev Pinkas (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo y no aplica a esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano de 5,3 millones de parametros; en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 2 GB (GTX 1050, RTX 3050 en adelante) es suficiente.
- Cabe en GPU consumer: si, en cualquier modelo actual, e incluso en sistemas embebidos.
- Opciones de despliegue: carga directa con PyTorch y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia por linea deberia ser del orden de milisegundos en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k | 5,3 M | OCR hebreo manuscrito | no aplica | MIT | Hugging Face |
| TrOCR (variantes base/large) | 62 M - 558 M | OCR generico de lineas | 512 tokens | MIT | Hugging Face |
| Kraken / modelos OCR HTR | variable | HTR multiidioma | no aplica | segun modelo | repos comunitarios |

No se dispone de comparativas publicadas con modelos especificos de OCR hebreo en la informacion proporcionada; la tabla anterior es orientativa y no incluye cifras de rendimiento comparables.

## Limitaciones y advertencias

- Metricas de validacion muy bajas: CER 0,5315 y WER 0,9698 sobre solo 3 paginas (108 lineas), lo que indica un rendimiento insuficiente para uso autonomo en produccion.
- Entrenado principalmente sobre datos sinteticos, con riesgo de domain gap frente a manuscritos reales del Pinkas Dataset.
- Evaluacion sobre una muestra de desarrollo minima; la varianza de las metricas es probablemente alta.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generacion de texto libre.
- El nombre del modelo incluye "llmgen" por el generador sintetico utilizado, no porque el modelo sea un LLM.
- Sesgos conocidos: no documentados; al entrenarse sobre glifos sinteticos, puede sobrerrepresentar estilos caligraficos del generador.
- Riesgo de alucinacion en sentido OCR: el decodificador CTC puede producir caracteres plausibles pero incorrectos en lineas degradadas.
- Licencia MIT permite uso comercial, pero los datos de referencia Pinkas estan bajo CC-BY-4.0 y requieren atribucion si se redistribuyen.
- Sin garantias de mantenimiento ni soporte: cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Dataset sintetico: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k1p-llmgen-50k (referenciado en la model card)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada
- Repositorio del codigo de entrenamiento (`exp42_pinkas/pinkas_augment.py`): no disponible el enlace en la informacion proporcionada
