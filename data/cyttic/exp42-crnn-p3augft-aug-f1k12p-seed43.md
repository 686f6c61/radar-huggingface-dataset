# cyttic/exp42-crnn-p3augft-aug-f1k12p-seed43

## Resumen

exp42-crnn-p3augft-aug-f1k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el grupo cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, diseñada específicamente para leer líneas de texto manuscrito hebreo del corpus histórico Pinkas. El modelo parte de un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` y se entrena con 374 líneas reales procedentes de 12 páginas del dataset Pinkas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: la transcripción de líneas manuscritas. No es un modelo generativo de propósito general ni un modelo de lenguaje, sino un lector CTC especializado. Su relevancia radica en el dominio de aplicación (documentación histórica judía manuscrita) y en que publica métricas de validación explícitas (CER 0.1050, WER 0.3580 sobre 3 páginas de desarrollo con 108 líneas), lo que permite evaluar su utilidad real en digitalización de archivos.

El modelo se distribuye en formato safetensors con licencia MIT y forma parte de una experimentación más amplia (exp42) con múltiples semillas y configuraciones de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con pérdida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de contexto tokenizado) |
| Tipos de cuantizacion | no disponible (solo safetensors publicado) |
| Idiomas soportados | hebreo manuscrito (corpus Pinkas); no disponible confirmación de otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la línea de texto y una capa recurrente modela la secuencia antes de la salida CTC, que alinea caracteres sin necesidad de segmentación explícita. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k`, entrenado con 374 líneas reales de 12 páginas del corpus Pinkas, con semilla 43.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con una configuración de rotación (A1 rotation fold 1). La validación se realiza sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy). Las páginas retenidas para evaluación incluyen `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre líneas de imagen, con salida de secuencia de caracteres mediante CTC.
- Transcripción de manuscritos hebreos del corpus histórico Pinkas.
- Manejo de variabilidad de escritura gracias al aumento de datos por rotación durante el entrenamiento.
- Decodificación greedy sobre las predicciones del modelo.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general ni audio; su entrada es una imagen de línea de texto.
- Capacidad multilingüe: no disponible; el entrenamiento se limita al dominio Pinkas en hebreo.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir documentos escaneados en texto consultable y preservar su contenido para investigación histórica.
- Investigación en HTR sobre escritura hebrea: sirve como checkpoint de referencia para experimentos de reconocimiento de manuscritos con arquitecturas CRNN+CTC y comparación de semillas y aumentos de datos.
- Pipeline de transcripción por líneas: integrado tras un detector de líneas de texto, procesa cada recorte de imagen y devuelve la secuencia de caracteres correspondiente, adecuado para flujos de digitalización por lotes.
- Evaluación de técnicas de aumento de datos: al publicar métricas sobre páginas retenidas, permite medir el impacto de la rotación y otras transformaciones en la calidad de transcripción (CER/WER).
- Reproducción de experimentos: con semilla fija (43) y datos de validación publicados (`dev_predictions.tsv`), facilita la replicación de resultados en entornos de investigación.
- Análisis de calidad de digitalización: las métricas CER 0.1050 y WER 0.3580 permiten estimar el esfuerzo de corrección manual necesario antes de publicar transcripciones de archivo.
- Base para ajuste fino en otros corpus manuscritos: al ser un modelo compacto (5,3 M de parámetros) con licencia MIT, puede reentrenarse con pocos datos para dominios de escritura similares.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0.1050 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.3580 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 5,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN CTC).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f1k12p-seed43 | 5,3 M | no aplica | 0.1050 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros checkpoints exp42 (otras semillas/configuraciones) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva este ajuste fino.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en líneas manuscritas del corpus Pinkas; no es un modelo de lenguaje general y no debe usarse para generación de texto libre.
- Riesgo de error de transcripción: CER del 10,5 % y WER del 35,8 % en validación, lo que implica una corrección humana sustancial para transcripciones de calidad.
- El rendimiento se ha medido sobre solo 3 páginas de desarrollo (108 líneas), por lo que la generalización a otras páginas o manuscritos no está garantizada.
- Sesgos potenciales derivados del corpus de entrenamiento (escritura, estilo y época concretos del Pinkas); no disponible información sobre sesgos adicionales.
- Limitación de idioma: entrenado para hebreo manuscrito del dominio Pinkas; no se documenta soporte para otros idiomas.
- Licencia MIT permite uso comercial, pero el dataset de origen (Pinkas, Zenodo 2019) está bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- Sin datos publicados sobre cuantización ni formatos alternativos de despliegue; solo se distribuye safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3233616 (referencia citada en la model card; no se dispone de URL exacta verificada)
