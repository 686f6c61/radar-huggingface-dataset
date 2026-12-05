# cyttic/exp42-ctc-p3augft-aug-k3p-seed44

## Resumen

exp42-ctc-p3augft-aug-k3p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en el corpus Pinkas (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el usuario cyttic dentro de una serie de experimentos numerados (exp42) orientados a la lectura automática de manuscritos. El modelo resuelve el problema de transcribir líneas de texto manuscrito a caracteres mediante una arquitectura Vision Transformer con cabecera CTC, partiendo de un ajuste fino sobre un checkpoint previo de la misma familia.

Se trata de un modelo pequeño (87,3 millones de parámetros, 0,3 GB en safetensors) entrenado con solo 83 líneas reales del corpus Pinkas más aumentación de datos en tiempo de entrenamiento, con semilla 44. Su relevancia es acotada: es un artefacto de investigación reproducible más que un modelo de producción, útil para quienes trabajan en HTR (handwritten text recognition) sobre hebreo histórico y quieren comparar variantes de aumentación y ajuste fino. La licencia MIT facilita su reutilización, aunque el rendimiento reportado es modesto (CER 0,2629 y WER 0,7525 en el conjunto de desarrollo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de lineas de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes de linea, no secuencias de texto arbitrarias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico por el corpus de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de Vision Transformer que procesa la imagen de una línea manuscrita y emite una secuencia de caracteres mediante decodificación CTC (Connectionist Temporal Classification), lo que evita la necesidad de alineación explícita entre píxeles y caracteres. Según la model card, se trata de un ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 44 y aumentación de datos activada durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`).

El conjunto de entrenamiento son 83 líneas reales del corpus Pinkas, repartidas en 3 páginas adaptadas. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de esas 83 líneas, ni si hubo etapas de RLHF o DPO (poco habituales en un modelo CTC de OCR). La innovación técnica destacable es el uso de aumentación de datos sobre un corpus muy reducido, junto con el preprocesado de contraste estirado en las páginas de desarrollo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas del corpus Pinkas, en escritura hebrea histórica.
- Decodificación greedy de secuencias de caracteres mediante CTC.
- Aumentación de datos integrada en el pipeline de entrenamiento para robustez frente a variaciones de trazo y contraste.
- Ajuste fino sobre un checkpoint previo de la misma familia, lo que permite reutilizar representaciones aprendidas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo está entrenado específicamente sobre hebreo manuscrito del corpus Pinkas.

## Casos de uso

- Investigación en HTR sobre hebreo histórico: el modelo sirve como línea base reproducible (semilla 44, aumentación activada) para comparar variantes de preprocesado y ajuste fino en el corpus Pinkas.
- Transcripción asistida de registros comunitarios judíos: permite generar borradores de transcripción de líneas manuscritas que un paleógrafo revisa y corrige, reduciendo el tiempo de catalogación.
- Evaluación de técnicas de aumentación de datos: al estar entrenado con solo 83 líneas reales, es un caso de estudio útil para medir cuánto aporta la aumentación en regímenes de datos escasos.
- Reproducibilidad de experimentos: la inclusión de `results.json`, `dev_predictions.tsv` y el log de entrenamiento facilita replicar y auditar los resultados reportados.
- Segmentación y lectura por líneas en pipelines de digitalización: puede integrarse tras un paso de detección de líneas para transcribir cada recorte de imagen.
- Docencia y formación en OCR/HTR: modelo pequeño (0,3 GB) que cabe en recursos modestos y permite experimentar con CTC y ViT sin infraestructura pesada.
- Comparación de checkpoints de la serie exp42: sirve para contrastar el efecto de la semilla y del ajuste fino respecto a los modelos previos de la misma familia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2629 |
| WER (Word Error Rate) | 0,7525 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable dado que se trata de un modelo de OCR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 millones de parámetros, repo de 0,3 GB); en fp16 rondaría los 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutar el modelo. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el throughput.
- Cabe holgadamente en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un ViT con cabecera CTC, el despliegue típico es mediante PyTorch/Transformers o un script propio de inferencia; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a OCR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, dentro de la propia serie exp42 existe el checkpoint previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, del que este modelo es un ajuste fino, pero no se aportan métricas de ese checkpoint para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-p3augft-aug-k3p-seed44 | 87,3 M | no aplica | MIT | Hugging Face |
| exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k | no disponible | no aplica | no disponible | Hugging Face |
| Alternativas de HTR generico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0,2629 y WER de 0,7525 sobre solo 108 líneas de desarrollo implican que aproximadamente una de cada cuatro letras y tres de cada cuatro palabras se transcriben mal; no es apto para transcripción automática sin revisión humana.
- Corpus de entrenamiento muy reducido: 83 líneas reales, lo que limita la generalización a otras manos, épocas o estilos caligráficos distintos del corpus Pinkas.
- Dominio restringido: entrenado exclusivamente sobre hebreo manuscrito histórico del Pinkas; no se garantiza su funcionamiento en otros idiomas, escrituras o documentos impresos.
- Riesgo de sobreajuste a las páginas de desarrollo: la evaluación se realiza sobre 3 páginas, una muestra demasiado pequeña para extraer conclusiones robustas.
- Sesgos conocidos: no documentados en la información disponible, aunque al derivar de un corpus histórico concreto puede heredar las particularidades de esa colección.
- Restricciones de licencia: la licencia del modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados de los datos.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p-seed44
- Checkpoint previo (referenciado en la model card): https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; URL exacta no disponible en la información proporcionada.
