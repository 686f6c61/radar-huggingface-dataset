# cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-cleansep-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) desarrollado por `cyttic`, basado en una arquitectura CRNN (red convolucional recurrente) con capa de clasificación CTC para lectura de líneas de texto. Es un finetune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43`, entrenado sobre 108 líneas reales del dataset Pinkas (manuscritos históricos en hebreo) con aumentación de datos activada y semilla 43.

El modelo está pensado para un dominio muy específico: la transcripción automática de líneas manuscritas del corpus Pinkas, un dataset de registro histórico-judío publicado en Zenodo (2019). Con aproximadamente 5,3 millones de parámetros, es un modelo compacto orientado a despliegue ligero, no a razonamiento general.

Su relevancia actual es metodológica: sirve como referencia reproducible (semilla fija, páginas dev y held-out explícitas, resultados cuantitativos publicados) para evaluar variantes de CRNN+CTC en HTR histórico multilingüe, y compara directamente contra su checkpoint base en el mismo protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura linea a linea, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada: lineas de manuscrito del corpus Pinkas, hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo CRNN estándar para reconocimiento de líneas manuscritas: un extractor convolucional seguido de capas recurrentes y una cabeza de salida entrenada con pérdida CTC (Connectionist Temporal Classification), lo que permite transcribir secuencias sin alineamiento carácter a carácter. El checkpoint parte del modelo pre-entrenado `exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43` y se afina con 108 líneas reales de Pinkas correspondientes a 3 páginas de adaptación.

El entrenamiento utiliza aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con un "A1 rotation fold 0" (rotación de fold 0, según la model card). Las páginas held-out son `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`. La evaluación en dev (3 páginas, 108 líneas) usa preprocesado de estiramiento de contraste y decodificación greedy.

## Capacidades

- Transcripción de líneas de manuscrito del corpus Pinkas mediante decodificación CTC.
- Reconocimiento de texto en scripts históricos hebreos (dominio Pinkas).
- Preprocesado integrado mediante estiramiento de contraste en evaluación.
- Entrenado con aumentación de datos (rotación y transformaciones del pipeline `pinkas_augment.py`).
- No incorpora tool calling, agentes, razonamiento multi-paso, visión más allá de la línea de manuscrito ni modo de pensamiento.
- No hay soporte multilingüe documentado fuera del dominio Pinkas.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas del corpus Pinkas y permite reconstruir registros de comunidad a partir de escaneos.
- Validación de pipelines HTR: sirve como línea base reproducible (semilla 43, páginas dev fijadas) para comparar mejoras de arquitectura o aumentación en investigaciones de reconocimiento manuscrito.
- Fine-tuning incremental sobre nuevas páginas: con solo 108 líneas de adaptación demuestra un esquema viables de adaptación de bajo coste a un escriba o página concreta.
- Búsqueda dentro de documentos manuscritos: la salida CTC puede indexarse para búsqueda por palabras clave en fondos de archivo.
- Integración en cadenas de visión documental: el CRNN consume líneas ya segmentadas, encajando tras un detector de líneas manuscritas.
- Evaluación comparativa de cuantización y despliegue: sus 5,3 M de parámetros permiten ejecutar y comparar variantes en CPU o GPUs consumer para estudios de portabilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto dev: 3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1246 |
| WER (Word Error Rate) | 0.4045 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni benchmarks generales; no aplican al dominio de este modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; con 5,3 M de parámetros en float32 el peso ronda los ~21 MB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM (RTX 3050, RTX 4090, A100, H100 sobran); uso realista en T4 o incluso CPU.
- Cabe en consumer GPU: sí, y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `safetensors`; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un CRNN+CTC).
- Latencia y throughput: no disponibles; los datos publicados no incluyen mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleansep-f0k3p-seed43 | 5.329.926 | Manuscrito Pinkas (hebreo) | Linea a linea | CER 0.1246 / WER 0.4045 en dev | MIT | Hugging Face (`cyttic`) |
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43 (checkpoint base) | no disponible | Manuscrito Pinkas | Linea a linea | no disponible en la informacion proporcionada | no disponible | Hugging Face (`cyttic`) |
| Modelos HTR generalistas (Kraken, Calamari, TrOCR) | no disponible | Histórico multiescritura | Linea a linea | no disponible en la informacion proporcionada | según modelo | repositorios publicos |

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado específicamente sobre el corpus Pinkas y su estilo de manuscrito; no se espera generalización a otras escrituras sin reentrenamiento.
- El tamaño reducido de la partición de adaptación (108 líneas) hace que las métricas en dev varíen sensiblemente entre semillas y páginas; los valores CER/WER publicados no son directamente extrapolables a páginas no vistas.
- La model card no documenta cobertura de idiomas ni comportamiento fuera del hebreo manuscrito; la etiqueta de idiomas del Hub figura como no disponible.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o saltos de línea/glifos ocultos, especialmente en zonas con bajo contraste o solapamiento.
- La decodificación greedy usada en dev puede no ser óptima; no hay datos sobre decodificación con haz o corrección con lenguaje para comparar.
- La licencia MIT permite uso comercial sin restricciones, pero el dataset Pinkas subyacente tiene licencia CC-BY-4.0 en Zenodo (atribución obligatoria en derivados).
- El checkpoint depende del modelo base `exp42-crnn-p3pre-...-llmgen-50k-seed43`, cuya licencia y disponibilidad no están reflejadas en la model card más allá de la referencia al repositorio.
- No hay datos de latencia, consumo de memoria ni pruebas en hardware concreto, por lo que cualquier plan de producción debe medir estas variables antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana), Zenodo 2019, CC-BY-4.0: no disponible la URL exacta en la informacion proporcionada.
- Archivos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
