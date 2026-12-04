# cyttic/exp42-crnn-p3ft-k1p-seed44

## Resumen

`exp42-crnn-p3ft-k1p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada exp42, orientada al procesamiento de manuscritos históricos hebreos del corpus Pinkas. El modelo es una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada mediante fine-tuning a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, con semilla 44 y sobre un conjunto muy reducido de 12 líneas reales del dataset Pinkas.

Se trata de un modelo de investigación de escala muy pequeña (5.329.926 parámetros), no un modelo de lenguaje generativo: su función es transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres. Su relevancia es acotada al ámbito de la transcripción de manuscritos históricos y a la reproducibilidad de experimentos de fine-tuning, dado que el propio autor reporta un rendimiento todavía muy limitado en el conjunto de desarrollo (CER 0,6067, WER 0,9843).

El modelo se publica con licencia MIT y pesos en formato safetensors, e incluye en el repositorio artefactos auxiliares como `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la auditoría del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC, un diseno clasico para reconocimiento de texto en imagen: capas convolucionales que extraen rasgos visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia temporal y una decodificacion CTC que alinea la salida con la transcripcion sin necesidad de segmentacion explicita a nivel de caracter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`, sobre el que se aplica un fine-tuning con 12 lineas reales de una pagina de adaptacion del corpus Pinkas, con semilla 44.

Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos historicos hebreos. El entrenamiento se evaluo sobre 3 paginas de desarrollo (108 lineas) con preprocesado de estiramiento de contraste y decodificacion greedy. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de tecnicas de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas completas, con salida de secuencia de caracteres mediante CTC.
- Transcripcion orientada al corpus Pinkas, manuscrito historico hebreo.
- Adaptacion mediante fine-tuning a un estilo o pagina concreto (en este caso, una pagina de adaptacion).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo esta especializado en el dominio del corpus de entrenamiento.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Investigacion en transcripcion de manuscritos historicos: el modelo sirve como punto de partida reproducible para experimentos de fine-tuning sobre lineas del corpus Pinkas, con semilla fija y artefactos de evaluacion incluidos.
- Reproduccion de experimentos: al publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar y replicar el proceso de adaptacion con 12 lineas reales.
- Estudio de estrategias de adaptacion con pocos datos: el escenario de 12 lineas de una pagina es un caso de few-shot domain adaptation sobre un checkpoint preentrenado, util para comparar tecnicas de regularizacion y aumento de datos.
- Linea base para pipelines de OCR historico: puede integrarse como componente de transcripcion en un pipeline mayor, si bien su CER de 0,6067 en desarrollo limita su uso directo en produccion.
- Analisis comparativo de arquitecturas CRNN frente a enfoques transformer en OCR de manuscritos, usando sus metricas como referencia.
- Docencia y divulgacion: ejemplo compacto (5,3 M de parametros) de un pipeline completo de OCR con CTC, entrenamiento, evaluacion CER/WER y publicacion de artefactos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de desarrollo del propio autor:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (character error rate) | 3 paginas de desarrollo, 108 lineas, decodificacion greedy, contraste estirado | 0,6067 |
| WER (word error rate) | 3 paginas de desarrollo, 108 lineas, decodificacion greedy, contraste estirado | 0,9843 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 M de parametros; en la practica, el cuello de botella es la memoria para imagenes de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen, e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runner compatible con la arquitectura del autor (no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje). La inferencia se realizaria con PyTorch y el codigo de la serie exp42.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k1p-seed44 | 5.329.926 | no aplica | CER 0,6067 / WER 0,9843 en dev | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos OCR manuscrito genericos (p. ej. Kraken, TrOCR) | variable | no aplica | no disponible en esta ficha | variable | variable |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER de 0,6067 y WER de 0,9843 indican que la transcripcion es todavia muy imprecisa y no apta para uso en produccion sin mejoras sustanciales.
- Entrenamiento con solo 12 lineas reales de una pagina de adaptacion: alto riesgo de sobreajuste y escasa generalizacion a otras paginas, manos o estilos.
- Evaluacion limitada a 3 paginas (108 lineas) con preprocesado especifico (estiramiento de contraste) y decodificacion greedy; los resultados pueden no trasladarse a otras condiciones.
- Sesgos conocidos: no documentados, pero la especializacion en un unico corpus historico implica sesgo de dominio.
- Riesgo de alucinacion: en el contexto de OCR, riesgo de sustituciones y omisiones de caracteres, coherente con el CER reportado.
- Limitaciones de idioma: el modelo esta orientado al hebreo del corpus Pinkas; no se documenta soporte para otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion.
- Caveat para produccion: no es un modelo de lenguaje y no debe evaluarse con las metricas habituales de LLM; requiere un pipeline de inferencia especifico de la arquitectura CRNN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la informacion proporcionada
