# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed44

## Resumen

`exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed44` es un modelo de visión por computador especializado en reconocimiento de texto manuscrito histórico (HTR) sobre el corpus Pinkas, desarrollado por el usuario `cyttic`. Se trata de un lector basado en Vision Transformer con cabeza CTC (Connectionist Temporal Classification), afinado a partir del checkpoint previo `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` con la semilla 44 sobre 83 líneas reales del conjunto Pinkas distribuidas en tres páginas de adaptación.

El modelo resuelve la transcripción de líneas manuscritas de registros históricos (libros de actas de comunidades judías europeas, según el corpus Pinkas), un dominio con enorme variabilidad caligráfica, tinta degradada y soportes envejecidos. Su relevancia es acotada pero específica: es un experimento de adaptación de dominio (*fine-tuning* sobre pocas líneas) que documenta el rendimiento de una arquitectura ViT+CTC con un presupuesto de datos muy reducido, lo que resulta útil para investigadores que trabajan en HTR de bajo recurso.

El modelo tiene 88.496.664 parámetros en `safetensors`, ocupa 0,4 GB en el repositorio y se publica bajo licencia MIT. No se declara idioma ni pipeline en los metadatos del Hub.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificación CTC |
| Parámetros totales | 88.496.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia; no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas contiene manuscritos históricos en hebreo/yiddish según la fuente citada |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector de líneas manuscritas con arquitectura ViT y decodificación CTC. El checkpoint es un *fine-tune* del modelo base `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3`, entrenado con la semilla 44 sobre 83 líneas reales del corpus Pinkas correspondientes a tres páginas de adaptación. El entrenamiento utilizó aumentación de datos activada (`exp42_pinkas/pinkas_augment.py`), con un esquema de rotación A1 (fold 1).

Las páginas retenidas para evaluación (*held-out*) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con estirado de contraste y decodificación greedy. No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo HTR de este tipo).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre páginas del corpus Pinkas.
- Decodificación greedy de secuencias mediante cabeza CTC.
- Transcripción de manuscritos históricos con variabilidad caligráfica, tinta degradada y soportes envejecidos.
- Adaptación de dominio con pocos datos (83 líneas reales en el *fine-tune*).
- Aumentación de datos integrada en el pipeline de entrenamiento (rotación A1, fold 1).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo *thinking* ni multilingüismo más allá del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos de comunidades judías: el modelo transcribe líneas de libros de actas (Pinkas) y puede integrarse en pipelines de digitalización masiva para generar transcripciones preliminares que luego revisa un paleógrafo.
- Investigación en HTR de bajo recurso: sirve como referencia reproducible (semilla 44, páginas *held-out* explícitas) para comparar estrategias de *fine-tuning* con pocas líneas anotadas.
- Evaluación de aumentación de datos: al documentar el uso de `pinkas_augment.py` con rotación A1, permite medir el impacto de la aumentación en CER/WER frente a modelos sin aumentación.
- Preprocesado para motores de búsqueda documental: las transcripciones alimentan índices de texto completo sobre archivos históricos, facilitando consultas por nombre, fecha o término.
- Análisis cuantitativo de corpus: la salida CTC a nivel de línea permite extraer estadísticas léxicas y de estructura documental sobre colecciones Pinkas.
- Línea base para modelos más grandes: con 88,5 M de parámetros y 0,4 GB, puede desplegarse en entornos con recursos limitados como referencia inicial antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3273 | Conjunto de desarrollo: 3 páginas, 108 líneas, estirado de contraste, decodificación greedy |
| WER | 0,8417 | Conjunto de desarrollo: 3 páginas, 108 líneas, estirado de contraste, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en precisión completa (tamaño del repositorio en safetensors); en FP16 rondaría 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un ViT+CTC, el despliegue típico sería vía PyTorch/Transformers o un servidor de inferencia de visión personalizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (lectores ViT+CTC sobre el corpus Pinkas) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- CER de 0,3273 y WER de 0,8417 en desarrollo indican un rendimiento bajo: aproximadamente un tercio de los caracteres y más de cuatro quintos de las palabras se transcriben incorrectamente en las condiciones evaluadas.
- El *fine-tune* se realizó sobre solo 83 líneas reales de 3 páginas, lo que limita la generalización a otras páginas, caligrafías o documentos fuera del corpus Pinkas.
- La evaluación se realizó con estirado de contraste y decodificación greedy; no se documenta el comportamiento con otras condiciones de imagen o decodificación (beam search, etc.).
- No se declara idioma en los metadatos; el soporte multilingüe no está verificado y probablemente se limite al dominio del corpus de entrenamiento.
- Riesgo de alucinación en transcripción: la decodificación CTC puede producir caracteres espurios en zonas de tinta degradada o ruido.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que deben respetarse las condiciones de atribución del dataset.
- El modelo no es un modelo de lenguaje general: no debe emplearse para generación de texto, razonamiento, código ni tareas fuera del reconocimiento de líneas manuscritas.
- No se documentan sesgos conocidos más allá de los derivados de la distribución del corpus Pinkas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed44
- Checkpoint base: `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` (referenciado en la model card; URL no proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (URL no proporcionada)
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, *train log*
