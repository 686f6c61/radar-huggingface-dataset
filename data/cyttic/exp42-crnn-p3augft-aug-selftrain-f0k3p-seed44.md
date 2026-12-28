# cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed44` es un lector de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenada para el reconocimiento de lineas del corpus historico Pinkas. Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos (exp42) orientados al reconocimiento optico de escritura manuscrita hebrea antigua, concretamente la correspondiente al conjunto de datos Pinkas publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo se obtuvo mediante ajuste fino (*finetune*) a partir de un modelo previo de la misma serie, `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, con semilla 44. El ajuste emplea 108 lineas reales de 3 paginas de adaptacion junto con 160 lineas de otras paginas etiquetadas por el modelo de 3 paginas (autoentrenamiento, sin transcripciones humanas adicionales). La augmentacion de datos se aplica durante el entrenamiento.

Se trata de un modelo de investigacion de tamano pequeno (unos 5,33 millones de parametros) que resuelve un problema concreto de humanidades digitales: la lectura automatica de lineas manuscritas. Es relevante porque documenta una metodologia reproducible de adaptacion de dominio con autoentrenamiento sobre un corpus historico, con licencia MIT y un CER de 0,1386 en su conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por linea; dimension de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta GGUF ni cuantizacion) |
| Idiomas soportados | no disponibles en metadatos; el corpus Pinkas contiene texto manuscrito hebreo historico |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, orientada al reconocimiento de secuencias de texto a partir de imagenes de lineas manuscritas. El modelo parte del punto de control `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` y se somete a un ajuste fino con semilla 44. La configuracion concreta de capas convolucionales, recurrentes (LSTM o GRU no se especifica) y la resolución de entrada no se detallan en la informacion disponible.

El conjunto de entrenamiento del ajuste fino combina 108 lineas reales procedentes de 3 paginas de adaptacion y 160 lineas de otras paginas cuyas etiquetas fueron generadas por el modelo de 3 paginas, sin utilizar transcripciones humanas de esas lineas (autoentrenamiento). Se activa la augmentacion definida en `exp42_pinkas/pinkas_augment.py`. Las paginas retenidas para evaluacion son pinkas:Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1, y el conjunto de desarrollo emplea 3 paginas (108 lineas) con estirado de contraste y decodificacion greedy.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen mediante decodificacion CTC.
- Lectura de lineas del corpus historico Pinkas (manuscrito hebreo).
- Adaptacion de dominio via ajuste fino con conjuntos pequenos de paginas de adaptacion.
- Autoentrenamiento: incorpora etiquetas generadas por un modelo previo para ampliar datos de entrenamiento.
- Salida de secuencia de caracteres con CER y WER medibles frente a transcripciones de referencia.
- No se documentan capacidades de generacion de texto abierta, razonamiento, tool calling, vision general, audio ni agentes.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas de paginas del corpus Pinkas, lo que permite convertir imagenes de registros historicos en texto plano consultable. Su entrenamiento especifico sobre este corpus lo hace adecuado para este dominio concreto.
- Adaptacion a un nuevo lote de paginas de un archivo: dado que el flujo de trabajo documenta un ajuste fino con tan solo 3 paginas de adaptacion, el modelo sirve como base para reentrenar rapidamente lectores CTC en nuevas colecciones con pocas lineas etiquetadas.
- Generacion de etiquetas pseudo-reales para autoentrenamiento: el modelo puede usarse para predecir transcripciones de paginas sin transcribir y realimentar el entrenamiento de la siguiente iteracion, como demuestra el flujo del autor.
- Evaluacion de metodologias de humanidades digitales: el modelo y su log de entrenamiento permiten reproducir y comparar estrategias de augmentacion y autoentrenamiento sobre el dataset Pinkas.
- Extraccion de contenido para buscadores y catalogos: una vez integrado en un pipeline de segmentacion de lineas, el modelo alimenta indices de busqueda sobre documentos archivisticos.
- Investigacion en reconocimiento de escritura historica: sirve como linea base reproducible (licencia MIT, semilla fija 44, artefactos de evaluacion publicados) para comparar CER y WER con otros lectores CRNN.
- Procesamiento por lotes de colecciones digitalizadas: su tamano reducido (5,33 M de parametros) permite desplegarlo en CPU o GPU de gama baja para transcribir lotes completos sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0,1386 | Dev: 3 paginas, 108 lineas |
| WER (greedy, contraste estirado) | 0,4604 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos (MMLU, HumanEval, GSM8K y similares no aplican a un modelo OCR/HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,33 M de parametros (los pesos en float32 ocupan aproximadamente 21 MB); los requisitos reales dependen de las activaciones de la CRNN y de la resolucion de las imagenes de entrada, no disponibles.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una GPU integrada o incluso CPU es viable para inferencia por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (RTX 4090, RTX 3060, GTX 1650 o inferiores), asi como en CPU.
- Opciones de despliegue: al no documentarse exportacion a GGUF ni ONNX, el despliegue se realiza cargando el archivo `model.safetensors` con el codigo de inferencia del autor; vLLM, llama.cpp, Ollama y TGI no son aplicables a este tipo de arquitectura CRNN.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed44 | 5,33 M | no disponible | CER 0,1386 / WER 0,4604 en dev | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Otros lectores CRNN/HTR para manuscritos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de los modelos comparables mas alla del modelo base citado en la model card.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado al corpus Pinkas y a lineas manuscritas de ese corpus; su rendimiento fuera de ese dominio no esta documentado y previsiblemente sera bajo.
- CER de 0,1386 y WER de 0,4604 en desarrollo implican que casi una palabra de cada dos no coincide exactamente con la referencia; no es adecuado para transcripciones finales sin revision humana.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas en lineas con trazos degradados, ruido o tinta tenue; no hay mecanismo de confianza documentado.
- Idiomas: los metadatos del Hub no declaran idiomas; la model card solo menciona el corpus Pinkas (manuscrito hebreo historico). No hay soporte multilingue documentado.
- Licencia MIT: permite uso comercial sin restricciones, pero el corpus de entrenamiento Pinkas tiene licencia CC-BY-4.0 y los datos brutos —no el modelo— estan sujetos a atribucion.
- Artefactos de evaluacion: el CER y WER se calculan con decodificacion greedy y contraste estirado sobre 3 paginas de desarrollo; no se reportan intervalos de confianza ni evaluacion en otras condiciones.
- No apto para tareas de lenguaje general: carece de contexto largo, generacion abierta, tool calling y capacidades de agente.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de consulta; no hay validacion comunitaria ni informes de uso independientes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed44
- Modelo base citado en la model card: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible
- Archivos del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (en la misma URL de Hugging Face)
