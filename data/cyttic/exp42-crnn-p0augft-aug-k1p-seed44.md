# cyttic/exp42-crnn-p0augft-aug-k1p-seed44

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k1p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializado en la lectura de líneas de texto manuscrito histórico del corpus Pinkas. Lo desarrolla el usuario `cyttic` dentro de una serie experimental denominada exp42 y esta ejecución concreta corresponde al ajuste fino (fine-tuning) del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 44.

El modelo resuelve un problema muy especifico: transcribir líneas manuscritas de documentos históricos de la colección Pinkas, un conjunto de registros comunitarios judíos históricos publicado en Zenodo. La relevancia de esta ejecución radica en que documenta un experimento controlado de aumento de datos (data augmentation) en tiempo de entrenamiento, con métricas de desarrollo publicadas (CER 0,3905 y WER 0,9171 sobre 3 páginas y 108 líneas), lo que permite comparar el efecto de la aumentación frente a otras ejecuciones de la misma serie.

El modelo tiene 5.329.926 parámetros según los metadatos del Hub y se distribuye en formato safetensors bajo licencia CC-BY-NC-SA-4.0. No es un modelo de propósito general: es un componente especializado de un pipeline de OCR histórico y no dispone de documentación sobre idiomas, arquitectura detallada ni capacidades fuera de la transcripción de líneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; detalles de capas no disponibles |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por lineas, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico; el model card no declara idiomas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, tal como indica la descripcion del run (`crnn CTC reader`). Esta ejecucion parte de un ajuste fino sobre el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se entrena con semilla 44 sobre 12 líneas reales de Pinkas correspondientes a 1 pagina de adaptacion. La aumentacion de datos en tiempo de entrenamiento esta activada y se implementa en `exp42_pinkas/pinkas_augment.py`.

Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El model card no detalla el numero total de tokens ni de pasos de entrenamiento, ni si se emplearon tecnicas de optimizacion como RLHF o DPO; en un modelo CTC de OCR estas tecnicas no son aplicables en sentido estricto. La innovacion metodologica del experimento es el uso de aumentacion en un regimen de adaptacion con muy pocas líneas reales (12), lo que lo convierte en un caso de estudio de sobreajuste y generalizacion en OCR de bajo recurso.

## Capacidades

- Reconocimiento de texto manuscrito en líneas individuales de documentos historicos del corpus Pinkas.
- Decodificacion CTC en modo greedy, segun la evaluacion publicada en el model card.
- Adaptacion a un dominio especifico (Pinkas) mediante ajuste fino desde un checkpoint previo de la misma serie.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No hay soporte documentado de tool calling, function calling ni comportamiento de agente.
- No hay informacion sobre capacidades multilingues ni sobre modos especiales como thinking.

## Casos de uso

- Transcripcion de registros comunitarios historicos: el modelo convierte líneas manuscritas del corpus Pinkas en texto plano mediante decodificacion CTC, adecuado para digitalizar fondos de archivo con este tipo de escritura.
- Investigacion en OCR de bajo recurso: sirve como punto de comparacion en experimentos de aumentacion de datos, al haber sido entrenado con solo 12 líneas reales y aumentacion activada.
- Reproduccion de experimentos: la publicacion de `results.json`, `dev_predictions.tsv` y el log de entrenamiento permite replicar y auditar la ejecucion con semilla 44.
- Evaluacion de estrategias de adaptacion: util para medir el efecto de la aumentacion frente a otros checkpoints de la serie exp42 sobre el mismo conjunto de desarrollo.
- Generacion de lineas base (baselines) para pipelines de transcripcion: el CER de 0,3905 sobre 108 líneas de desarrollo sirve como referencia minima para modelos mayores.
- Analisis de errores en paleografia: las predicciones de desarrollo permiten estudiar que caracteres o palabras manuscritas se confunden con mayor frecuencia (WER 0,9171 indica que la mayoria de palabras no se recuperan exactas).
- Prototipado en entornos con recursos limitados: con 5,3 millones de parametros, el modelo se puede ejecutar en CPU o en GPUs de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo del propio autor: 3 paginas, 108 líneas, imagenes con contraste estirado y decodificacion greedy.

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3905 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,9171 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 millones de parametros); no disponible un desglose por cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no hay recomendaciones especificas en el model card.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no disponibles de forma oficial; al ser safetensors de una CRNN, requiere cargar el codigo de inferencia del proyecto exp42. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cyttic/exp42-crnn-p0augft-aug-k1p-seed44 | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | CRNN CTC ajustado con 12 lineas de Pinkas, aumentacion activada, semilla 44 |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | Checkpoint base del que parte este ajuste fino |
| Otros modelos de OCR manuscrito historico (p. ej. Kraken, Calamari, TrOCR) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos suficientes en la informacion disponible para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia cualquier obra derivada.
- Las metricas de desarrollo son muy bajas en calidad: WER de 0,9171 implica que la mayoria de palabras no se transcriben exactamente; CER de 0,3905 indica casi un 40 % de errores por caracter.
- Conjunto de evaluacion muy pequeno (108 líneas en 3 paginas), por lo que las metricas tienen alta varianza.
- Entrenado con solo 12 líneas reales de Pinkas; riesgo alto de sobreajuste y de generalizacion pobre a otras escrituras o documentos.
- Depende del preprocesado especifico del autor (contraste estirado) y de la decodificacion greedy; no se han evaluado otras condiciones.
- No se documentan idiomas soportados, sesgos ni comportamiento fuera del dominio Pinkas.
- No hay informacion sobre cuantizacion, latencia ni integracion con motores de inferencia estandar.
- Es un artefacto de investigacion experimental (serie exp42), sin soporte ni mantenimiento indicado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible (el model card menciona `exp42_pinkas/pinkas_augment.py`, sin URL)
