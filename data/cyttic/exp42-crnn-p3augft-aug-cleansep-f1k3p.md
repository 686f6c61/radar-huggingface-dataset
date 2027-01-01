# cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-cleansep-f1k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una arquitectura CRNN (red neuronal recurrente convolucional) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Está entrenado específicamente para leer líneas de texto manuscrito del *Pinkas Dataset*, un conjunto de documentos históricos en escritura hebrea cursiva procedente de manuscritos sefardíes del siglo XVIII-XIX.

El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k` con semilla 42, entrenado sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas. Con 5,3 millones de parámetros, es un modelo muy compacto orientado a la transcripción línea a línea de manuscritos históricos, un caso de uso crítico para proyectos de humanidades digitales y preservación documental.

Su relevancia radica en que demuestra que modelos de menos de 10 millones de parámetros pueden alcanzar errores de carácter (CER) del orden del 14,7 % en escritura histórica manuscrita cuando se combinan con aumentación de datos específica del dominio (rotación, transformaciones de contraste y separación de glifos). El modelo se publica bajo licencia MIT, lo que facilita su reutilización en pipelines de digitalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificación CTC |
| Parámetros totales | 5.329.926 (5,3 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de lectura por línea, no generativo de contexto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre texto manuscrito hebreo cursivo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar: capas convolucionales para extraer características visuales de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia de caracteres y una cabeza de salida con pérdida CTC (*Connectionist Temporal Classification*), que permite alinear secuencias de imagen y texto sin necesidad de segmentación previa a nivel de carácter.

El entrenamiento parte del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k` y realiza un ajuste fino con semilla 42 sobre 83 líneas reales procedentes de 3 páginas de adaptación. Se aplica aumentación de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, que incluye rotación (pliegue A1) y transformaciones de contraste. Las páginas retenidas para evaluación (*held-out*) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se especifica el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo no generativo).

## Capacidades

- Reconocimiento de texto manuscrito en líneas individuales de documentos históricos del corpus Pinkas (escritura hebrea cursiva).
- Transcripción a nivel de carácter mediante decodificación CTC.
- Procesamiento de imágenes con contraste variable gracias al entrenamiento con aumentación de contraste.
- Tolerancia a rotaciones leves (aumentación con rotación, pliegue A1).
- Separación de glifos (*cleansep*) entrenada específicamente para este dominio.
- Salida secuencial de caracteres sin necesidad de segmentación previa.
- No dispone de soporte de tool calling, agentes, visión general ni capacidades multilingües fuera del dominio entrenado.

## Casos de uso

- Digitalización de manuscritos sefardíes: transcripción automática línea a línea de documentos históricos del corpus Pinkas para proyectos de humanidades digitales, aprovechando su entrenamiento específico sobre este dominio.
- Indexación y búsqueda en archivos históricos: convertir imágenes de páginas en texto buscable para facilitar consultas y recuperación documental en repositorios.
- Pipelines de preservación documental: integración en flujos de digitalización masiva de bibliotecas y archivos con escritura hebrea cursiva histórica.
- Investigación lingüística y paleográfica: generación de transcripciones preliminares para revisión humana en estudios de escritura cursiva sefardí.
- Evaluación de técnicas de aumentación de datos: el modelo sirve como referencia reproducible (semilla 42, configuración documentada) para estudiar el impacto de la rotación y el contraste en OCR histórico.
- Prototipado en entornos con recursos limitados: con 5,3 M de parámetros, puede ejecutarse en CPU o GPU de gama baja para pruebas rápidas de transcripción de líneas.
- Extracción de datos para entrenamiento de modelos mayores: las transcripciones generadas pueden servir como pseudoetiquetas para ampliar corpus de entrenamiento.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| CER | 0,1472 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0,4830 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados adicionales de benchmarks en la información disponible (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (5,3 M de parámetros en float32 ≈ 21 MB de pesos, más activaciones de las capas convolucionales y recurrentes).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere aceleradores de gama alta como A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso GPUs integradas) y también en CPU.
- Opciones de despliegue: al ser un modelo CRNN personalizado con pesos safetensors, requiere el código de inferencia del autor (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-cleansep-f1k3p` | 5,3 M | No aplica | CER 0,1472 / WER 0,4830 (dev, 108 líneas) | MIT | Hugging Face (cyttic) |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k` (checkpoint base) | No disponible | No aplica | No disponible | No disponible | Hugging Face (cyttic) |
| Otros modelos OCR de manuscritos históricos | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks frente a otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre líneas del corpus Pinkas en escritura hebrea cursiva histórica; su rendimiento fuera de este dominio no está documentado y previsiblemente será deficiente.
- Evaluación limitada: las métricas (CER 0,1472, WER 0,4830) provienen de un conjunto de desarrollo de solo 3 páginas y 108 líneas, por lo que la generalización a otras páginas o manuscritos es incierta.
- WER elevado: un WER de 0,4830 indica que casi la mitad de las palabras presentan algún error, lo que exige revisión humana en aplicaciones de producción.
- Sesgos: no se documentan sesgos específicos, pero al estar entrenado sobre un corpus histórico concreto puede heredar las características de ese manuscrito y degradarse en otros estilos de escritura.
- Alucinación: al ser un modelo CTC no generativo, no produce texto inventado más allá de los caracteres predichos, pero puede insertar o eliminar caracteres en zonas de baja calidad de imagen.
- Licencia: MIT, permisiva para uso comercial, pero el corpus de datos Pinkas está bajo CC-BY-4.0, lo que puede implicar obligaciones de atribución en productos derivados.
- Caveat de producción: no hay pipeline declarado en el Hub ni código de inferencia documentado en la model card; el despliegue requiere reproducir el entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (*train log*)
