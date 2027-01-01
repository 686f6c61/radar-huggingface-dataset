# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k` es un modelo OCR especializado en reconocimiento de texto manuscrito hebreo, desarrollado por el usuario cyttic como parte del piloto "Pinkas" (experimento exp42, run `ink_f2_pre_s42`). Su tarea es leer lineas de texto manuscrito procedentes de libros de actas historicos (pinkasim) mediante un reconocedor CRNN con decodificacion CTC, entrenado desde cero sobre un conjunto sintetico generado con el modelo `cyttic/heb-pinkasglyph-cleanink-f2k3p-llmgen-50k`.

El repositorio tiene un tamano efectivo de 0,0 GB, no declara pipeline en el Hub y contiene 5.329.926 parametros de pesos completos segun los metadatos. La relevancia actual es acotada: no es un modelo de lenguaje generalista, sino un reconocedor de vision de ~5,3 M de parametros orientado a un dominio muy especifico (manuscrito hebreo historico), con licencia MIT y un rendimiento de referencia modesto (CER 0,2568 y WER 0,7487 sobre tres paginas de dev).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de texto generativo) |
| Tipos de cuantizacion | no disponibles (pesos safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no indicado en la model card; el dataset de origen es hebreo manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un reconocedor CRNN (red convolucional recurrente) con cabeza CTC para transcripcion de lineas de texto. El entrenamiento parte desde cero (pretrain from scratch) con semilla 42, sobre el conjunto sintetico `cyttic/heb-pinkasglyph-cleanink-f2k3p-llmgen-50k` de 50.000 muestras. Se activo aumentacion de datos durante el entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con "A1 rotation fold 2" y un conjunto de paginas retenidas (held-out) que incluye `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`.

El modelo se ha evaluado sobre tres paginas de dev (108 lineas, con contraste estirado y decodificacion greedy), obteniendo CER 0,2568 y WER 0,7487. Los datos reales subyacentes provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se menciona RLHF, DPO ni decodificacion especulativa; el objetivo es la transcripcion linea a linea, no la generacion de texto.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en lineas procedentes de documentos historicos (pinkasim).
- Transcripcion linea a linea mediante decodificacion CTC greedy.
- Robustez moderada a variaciones introducidas por la aumentacion de entrenamiento (rotacion, segun la configuracion A1 rotation fold 2).
- No dispone de capacidad de generacion de texto, razonamiento, codigo ni matematicas declaradas.
- Sin soporte documentado de tool calling ni de agentes.
- Capacidades multilingues no documentadas; el entrenamiento se limita a glifos hebreos sinteticos.
- No se declara thinking mode, vision general, audio ni otras modalidades.
- Incluye artefactos auxiliares (results.json, dev_predictions.tsv, train log) para reproducir la evaluacion.

## Casos de uso

- Transcripcion asistida de pinkasim historicos: el modelo procesa lineas recortadas de registro manuscrito hebreo y devuelve transcripciones CTC, utiles como primera pasada en flujos de digitalizacion de archivos.
- Pre-etiquetado para revision humana: dado un CER de 0,2568, sus salidas sirven como borrador que un transcriptor valida, reduciendo el tiempo frente a teclear desde cero.
- Generacion de datos de entrenamiento con ruido controlado: las predicciones del modelo sobre paginas retenidas pueden usarse para comparar contra transcripciones reales y calibrar aumentacion (por ejemplo, ajustar el "A1 rotation fold 2").
- Reentrenamiento y experimentacion reproducible: al publicar semilla, configuracion de aumentacion, paginas held-out, train log y dev_predictions.tsv, el repo sirve como linea base para nuevas runs del piloto Pinkas.
- Evaluacion de conjuntos sinteticos: permite medir la brecha entre un dataset sintetico (50.000 muestras LLM-gen) y datos reales del Pinkas Dataset, util para decidir si merece la pena ampliar el corpus sintetico.
- Integracion en pipelines de OCR documental para colecciones judaicas historicas: al estar en safetensors y con licencia MIT, puede cargarse en un servicio de inferencia por lotes que reciba lineas ya segmentadas por un detector previo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2568 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |
| WER | 0,7487 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |
| Parametros | 5.329.926 | metadatos del Hub |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.329.926 parametros en safetensors, en fp32 ocupa en torno a 21 MB de pesos; en fp16 unos 11 MB (estimacion a partir del conteo de parametros).
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, incluidas integradas de gama baja al tratarse de un modelo de ~5,3 M de parametros.
- Opciones de despliegue: no se documentan en la informacion disponible; al publicarse solo en safetensors, el despliegue habitual sera via PyTorch u ONNX, no via llama.cpp, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables; los reconocedores CRNN+CTC para manuscrito hebreo historico no disponen de evaluacion comun publicada con este modelo.

## Limitaciones y advertencias

- Rendimiento de referencia bajo: CER 0,2568 y WER 0,7487 sobre solo 3 paginas de dev (108 lineas) es una muestra escasa para fiarse en produccion sin recoleccion adicional.
- Evaluacion sobre paginas con contraste estirado: las metricas se han obtenido con preprocesado especifico, por lo que pueden degradarse en escalas de grises o escaneos sin ese ajuste.
- Sin idiomas declarados en el Hub: aunque el dataset de origen es hebreo, la model card no confirma el alcance linguistico ni la cobertura de glifos.
- Riesgo de sobreajuste al dataset sintetico: el modelo se entrena con glifos generados por un LLM (`heb-pinkasglyph-cleanink-f2k3p-llmgen-50k`); la discrepancia entre glifos sinteticos y manuscrito real del Pinkas Dataset condiciona la generalizacion.
- Repositorio sin documentacion tecnica de inferencia: no se detallan el preprocesado, el vocabulario ni el proceso de segmentacion por lineas, lo que obliga a reconstruirlo a partir del train log y el codigo de `exp42_pinkas`.
- Licencia MIT del modelo compatible con uso comercial, pero el Pinkas Dataset de origen es CC-BY-4.0 y exige atribucion a Rabaev, Kurar Barakat y El-Sana (2019).
- Cero descargas y cero likes en el Hub: sin senales de uso comunitario que respalden su calidad.
- No apto para generacion de texto ni tareas fuera de OCR de lineas manuscritas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k
- Dataset sintetico: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleanink-f2k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019), Rabaev, Kurar Barakat y El-Sana: https://zenodo.org/records/  (referencia citada en la model card sin URL directa; consultar Zenodo por "The Pinkas Dataset")
