# cyttic/exp42-crnn-hhdaugft-aug-k1p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-k1p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de una serie experimental denominada "Pinkas pilot (exp42)". El modelo está especializado en la transcripción de líneas de texto manuscrito del dataset Pinkas (documentos históricos hebreos), y se obtiene mediante fine-tuning del modelo previo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44 y 12 líneas reales de Pinkas sobre una página de adaptación.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: lectura de líneas manuscritas con data augmentation activada en tiempo de entrenamiento. Su relevancia es metodológica más que de producto: documenta un experimento reproducible de adaptación de dominio con muy pocos datos (12 líneas) y publica métricas de desarrollo (CER 0,3745 y WER 0,8819 sobre 3 páginas y 108 líneas). No es un modelo de propósito general ni un LLM; es un componente especializado de un pipeline OCR.

La ficha se redacta a partir de la información disponible en el Hub y la model card; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del dataset Pinkas, texto hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabeza CTC, el esquema clasico para reconocimiento de texto en imagen: un extractor convolucional procesa la imagen de la linea manuscrita, una capa recurrente modela la secuencia y la decodificacion CTC produce la transcripcion sin necesidad de segmentacion previa a nivel de caracter. El run se identifica como `crnn_k1p_hhdaugft_aug_s44`, es decir, un fine-tuning con semilla 44 del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42`, realizado sobre 12 líneas reales de Pinkas correspondientes a 1 página de adaptación.

El entrenamiento incluye aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documenta en la información disponible el número total de tokens o pasos de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de optimización adicionales como RLHF o DPO (no aplicables a un modelo CTC de OCR). La innovación destacable es el propio protocolo de adaptación con muy pocas líneas reales y augmentation, más que una innovación arquitectónica.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line-level HWR) mediante decodificación CTC.
- Transcripción de documentos históricos del dominio Pinkas (manuscritos hebreos).
- Decodificación greedy documentada en la evaluación de desarrollo.
- Adaptación de dominio mediante fine-tuning con pocas muestras (12 líneas reales).
- Aumento de datos en tiempo de entrenamiento para robustez frente a variaciones de contraste y trazo.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al dominio del dataset Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas del dominio Pinkas y puede integrarse en un pipeline de digitalización masiva para generar transcripciones preliminares que luego revisa un paleógrafo.
- Adaptación rápida a nuevos lotes documentales: con solo 12 líneas reales de una página nueva se puede repetir el protocolo de fine-tuning para ajustar el lector a un escriba o documento concreto.
- Investigación en reconocimiento de escritura histórica: sirve como baseline reproducible (semilla 44, augmentation documentada) para comparar estrategias de adaptación con pocos datos.
- Componente de un sistema OCR de dos etapas: combinado con un detector de líneas, el CRNN CTC transcribe cada línea detectada sin requerir segmentación por carácter.
- Evaluación de robustez con data augmentation: el checkpoint permite medir el efecto del augmentation (`exp42_pinkas/pinkas_augment.py`) frente a variantes sin aumento sobre el mismo conjunto de desarrollo.
- Generación de datasets etiquetados asistida: las predicciones de desarrollo (`dev_predictions.tsv`) pueden usarse para priorizar la revisión humana y acelerar el etiquetado de nuevas páginas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,3745 | Dev: 3 paginas, 108 lineas, contrast-stretched |
| WER (greedy) | 0,8819 | Dev: 3 paginas, 108 lineas, contrast-stretched |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la información disponible. No se proporcionan comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 M de parámetros, el peso en fp32 ocupa aproximadamente 21 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo GTX/RTX de gama media o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: no se documentan en la información disponible; el formato safetensors permite cargarlo con bibliotecas estándar de PyTorch, pero no se publican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k1p-seed44` | 5,33 M | no disponible | CER 0,3745 / WER 0,8819 (dev, 108 lineas) | MIT | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (modelo base del fine-tuning) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes de la serie exp42 de `cyttic` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos OCR de referencia externos (por ejemplo, lectores CRNN genéricos tipo CRNN-CTC sobre IAM o READ 2016), ya que la información proporcionada no incluye sus métricas ni parámetros.

## Limitaciones y advertencias

- Rendimiento limitado en el conjunto de desarrollo: CER 0,3745 y WER 0,8819 indican que aproximadamente un tercio de los caracteres y casi nueve de cada diez palabras se transcriben con error en decodificación greedy; no es apto para producción sin revisión humana.
- Dominio muy restringido: entrenado y ajustado sobre líneas del dataset Pinkas; no hay evidencia de generalización a otros documentos, idiomas o estilos de escritura.
- Adaptación con muy pocos datos (12 líneas reales): riesgo alto de sobreajuste al escriba o página de adaptación.
- Idiomas soportados no documentados; no se garantiza cobertura fuera del hebreo histórico del dataset.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios emitidos por el decodificador CTC, especialmente en líneas con contraste deficiente.
- Sesgos conocidos: no documentados en la información disponible; el dataset Pinkas (CC-BY-4.0) puede introducir sesgos propios de la colección.
- Licencia MIT: permite uso comercial, pero el dataset de entrenamiento tiene licencia CC-BY-4.0, por lo que conviene verificar obligaciones de atribución si se redistribuyen datos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento continuado.
- No se documentan cuantizaciones ni formatos de despliegue optimizados; el pipeline de inferencia debe reconstruirse a partir del código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p-seed44
- Modelo base del fine-tuning: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
- Script de augmentation citado en la model card: `exp42_pinkas/pinkas_augment.py` (ruta interna del autor; no se proporciona URL en la información disponible).
