# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43` es un reconocedor de texto manuscrito (HTR) basado en una red neuronal convolucional recurrente (CRNN) con salida CTC, desarrollado por cyttic. Forma parte del "Pinkas pilot" (experimento 42), una línea de investigación orientada al reconocimiento de texto en documentos manuscritos históricos del conjunto de datos Pinkas. El modelo se ha entrenado desde cero (seed 43) sobre un conjunto sintético generado por LLM (`cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`) con aumento de datos activado en tiempo de entrenamiento, presumiblemente para escritura hebrea.

Con apenas 5.329.926 parámetros, es un modelo muy compacto pensado para leer líneas manuscritas, no para generación de texto libre. Se distribuye en formato `safetensors` bajo licencia MIT y ocupa menos de 0,1 GB en el Hub. Su relevancia radica en la aplicación de datos sintéticos generados con LLM al entrenamiento de lectores HTR, un campo donde los datos etiquetados son escasos y costosos de conseguir.

Las métricas publicadas en la model card (CER 0,2398 y WER 0,7236 sobre 3 páginas de desarrollo con 108 líneas, en decodificación greedy con contraste estirado) indican un rendimiento experimental lejos de producción, pero que sirve como referencia de un pipeline reproducible (página semilla, páginas de validación fijas y `results.json` incluido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con salida CTC; "crnn CTC reader" de lectura línea a línea |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo HTR de líneas, sin ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible (el repo no publica GGUF ni quantizaciones) |
| Idiomas soportados | no especificados en el Hub; el dataset de entrenamiento es `heb-pinkasglyph` y el dataset fuente (Pinkas) contiene manuscrito hebreo, por lo que se asume hebreo para HTR |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye además `results.json`, `dev_predictions.tsv` y registro de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una CRNN de tipo "reader": una pila convolucional extrae características espaciales de la línea manuscrita y una capa recurrente (típicamente biLSTM en este tipo de pipelines) modela la secuencia temporal, entrenada con pérdida CTC para alinear glifos con texto sin segmentación previa (el tag del repo, `crnn-p3pre`, sugiere fase de preentrenamiento previa). Con 5,33 M de parámetros, es una arquitectura propia de baselines de HTR clásico y no un LLM.

El entrenamiento se ha hecho desde cero ("pretrain from scratch"), con semilla 43 y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). Los datos de entrenamiento son un conjunto sintético generado por LLM de 50.000 muestras (`cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`), con una estrategia de validación por páginas fijas: páginas retenidas `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`, y tres páginas de desarrollo (108 líneas). No se menciona uso de RLHF, DPO ni ajustes posteriores; el resultado son predicciones greedy sobre líneas con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea sobre glifos del estilo Pinkas, mediante salida CTC.
- Generación de transcripciones alineadas a nivel de carácter sin segmentación previa.
- Preprocesado específico: las métricas se reportan con imágenes de contraste estirado (contrast-stretched).
- Evaluación reproducible: incluye `results.json`, `dev_predictions.tsv` y registro de entrenamiento en el repo.
- No es un chatbot ni un generador de texto: no dispone de tool calling, function calling ni capacidades conversacionales.
- No hay soporte declarado de agentes, multi-step reasoning, visión, audio o modo thinking.
- Capacidad multilingüe: no disponible; el pipeline está orientado a un único alfabeto manuscrito.

## Casos de uso

- Digitalización de registros históricos tipo Pinkas: el modelo transcribe líneas manuscritas del corpus de referencia para alimentar bases de datos genealógicas o censales. Es adecuado como baseline para medir estrategias de aumento de datos y entrenamiento sintético.
- Investigación en HTR: como punto de partida reproducible (semilla fija, páginas de validación fijas y artefactos de evaluación) para comparar modelos CRNN frente a enfoques transformer.
- Generación y evaluación de corpus sintéticos: el modelo permite medir si un dataset sintético generado por LLM (`heb-pinkasglyph-cleanread-f0k3p-llmgen-50k`) transfiere a páginas reales retenidas, comparando CER/WER publicado con el de los datos reales.
- Etiquetado asistido con humana revisión: aunque el WER de 0,72 exige revisión, las predicciones por línea con probabilidades CTC pueden ordenar la cola de revisión y priorizar las líneas más ambiguas.
- Extracción de datos de archivos privados con modelos ligeros: con 5,3 M de parámetros se puede ejecutar en CPU o en una GPU de consumo para tareas de transcripción por lotes de bajo coste.
- Prototipado de pipelines de OCR histórico: integrarlo como primer eslabón en un sistema que combine transcripción y búsqueda de entidades familiares o toponímicas, validando la calidad línea a línea antes de invertir en anotación.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (no verificados de forma independiente):

| Metrica | Valor | Conjunto / condiciones |
|---|---|---|
| CER | 0,2398 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0,7236 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks en la informacion disponible para otros conjuntos (por ejemplo, test completo, MMLU, HumanEval o GSM8K, que no son aplicables a este modelo). No se dispone de comparaciones frente a otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, alrededor de decenas de MB para pesos (5,33 M de parámetros en FP32 ≈ 21 MB; en FP16 ≈ 11 MB), más memoria para las activaciones.
- GPU recomendadas: cualquier GPU de consumo, incluso CPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 2060, RTX 3060, RTX 4090, Apple Silicon y similares, o incluso en Raspberry Pi por el tamaño.
- Opciones de despliegue: dado el tamaño, lo natural es cargar los `safetensors` con PyTorch y ejecutar; no consta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de chat y no se publican cuantizaciones GGUF).
- Latencia y throughput estimados: no disponibles; no se han publicado medidas de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. Los baselines clásicos de HTR (CRNN con biLSTM, como los usados en la comunidad de la ICDAR) y modelos transformer de lectura de manuscritos no disponen de datos en esta ficha, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43` | 5,33 M | no disponible | MIT | Hub de Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en las métricas publicadas: WER 0,7236 implica que aproximadamente tres de cada cuatro palabras se transcriben incorrectamente; no es apto para uso en producción sin revisión humana.
- Es un lector especializado en un alfabeto y un estilo concreto (Pinkas, escritura hebrea manuscrita); no es un modelo general ni multilingüe.
- Entrenado sobre datos sintéticos generados por LLM; existe riesgo de sesgo hacia las distribuciones del generador y de mala transferencia a manuscritos reales de otras colecciones o caligrafías.
- Riesgo de alucinación: en CTC un modelo con CER cercano a 0,24 puede omitir o duplicar glifos y producir palabras plausibles pero falsas; conviene aplicar una revisión por confianza.
- Sesgos conocidos: no se han documentado en la información proporcionada.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con aviso de licencia; el dataset Pinkas fuente se distribuye como CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), lo que exige atribución.
- Caveat importante para producción: los resultados se han medido sobre solo tres páginas de desarrollo (108 líneas) con imágenes de contraste estirado y decodificación greedy; no hay evidencia de generalización a otras páginas o a nuevas adquisiciones.
- Advertencia de mantenimiento: el repo tiene 0 descargas y 0 likes y el modelo no declara pipeline en el Hub, lo que limita la reproducibilidad del agente de carga automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43
- Dataset sintético usado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleanread-f0k3p-llmgen-50k
- Dataset original Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo (2019), CC-BY-4.0; referencia citada en la model card sin URL directa disponible
- Artefactos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento
- Repositorio o paper adicionales: no disponibles en la información proporcionada
