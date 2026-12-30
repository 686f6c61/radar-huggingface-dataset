# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed43

## Resumen

`cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed43` es un modelo de Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito (OCR offline), publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (fine-tuning) sobre el checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`, entrenado con semilla 43 sobre 83 líneas reales del dataset Pinkas de tres páginas de adaptación.

El modelo pertenece a una serie experimental de OCR histórico (prefijo `exp45`) orientada a la lectura de manuscritos del dataset Pinkas, un corpus de documentos históricos en hebreo de la colección Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). Su relevancia es acotada: es un checkpoint de investigación concreto, no un modelo de propósito general, y su utilidad se limita al reconocimiento de línea de texto en el dominio de manuscritos históricos similar al de entrenamiento.

El repositorio ocupa 0,4 GB, contiene 88.496.664 parámetros en pesos completos y se distribuye en formato `safetensors` bajo licencia MIT. No hay pipeline declarado en el Hub ni información sobre idiomas soportados más allá de la implícita del corpus fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento Pinkas es de manuscritos históricos en hebreo) |
| Licencia | mit |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con cabeza de Connectionist Temporal Classification (CTC), es decir, un lector de líneas de texto que recibe una imagen de línea manuscrita y emite una secuencia de caracteres sin necesidad de segmentación previa. El checkpoint es un fine-tuning del modelo base `exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43` con semilla 43, entrenado sobre 83 líneas reales del dataset Pinkas repartidas en tres páginas de adaptación.

El entrenamiento empleó aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) con rotación en el pliegue A1. Las páginas reservadas para evaluación (held-out) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO, que en un modelo de OCR no resultan de aplicación habitual.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Lectura de manuscritos históricos del dominio Pinkas (documentos históricos en hebreo).
- Decodificación greedy evaluada en el conjunto de desarrollo.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de visión general (descripción de imágenes, VQA) más allá del reconocimiento de línea.
- No dispone de tool calling, function calling ni soporte de agentes.
- Capacidades multilingües: no disponibles; el dominio de entrenamiento es específico del corpus Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de texto ya segmentadas, lo que permite alimentar pipelines de transcripción asistida en proyectos de humanidades digitales con material similar al de entrenamiento.
- Evaluación comparativa de checkpoints experimentales: al ser un punto de la serie `exp45`, sirve para medir el efecto de la semilla y del fine-tuning sobre 83 líneas reales frente al checkpoint previo `exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`.
- Prototipado de lectores CTC de línea: sirve como referencia técnica para investigar decodificación greedy y aumento por rotación sobre datasets pequeños de manuscritos.
- Filtrado y pre-anotación en proyectos de transcripción: puede generar transcripciones iniciales que revisores humanos corrigen, aunque con la advertencia de su elevada tasa de error (ver benchmarks).
- Investigación en adaptación de dominio con datos limitados: el experimento ilustra el comportamiento de un ViT-CTC al ajustarse con apenas 83 líneas y páginas retenidas para validación.
- Validación reproducible de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir la evaluación en el conjunto de desarrollo.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card, medidos sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1707 |
| WER (Word Error Rate) | 0,5540 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los modelos de OCR no suelen reportarse en esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 0,35 GB solo para pesos (88,5 M de parámetros), más activaciones y buffers de imagen; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP16/BF16: aproximadamente 0,18 GB de pesos; en cuantizaciones de 8 o 4 bits, por debajo de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer y en hardware de gama baja; no requiere A100 ni H100.
- Opciones de despliegue: al distribuirse solo en `safetensors` y sin pipeline declarado, el despliegue requiere cargar el `ViTFor...`/arquitectura correspondiente con PyTorch o Transformers (si la arquitectura está registrada) y aplicar decodificación CTC propia; no se dispone de conversiones a GGUF, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la información proporcionada. Como referencia interna de la propia serie, el checkpoint base del que deriva es `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`, pero no se han facilitado sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed43 | 88.496.664 | no aplica | CER 0,1707 / WER 0,5540 en dev | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,1707 y el WER de 0,5540 son elevados para uso en producción sin revisión humana: más de la mitad de las palabras contienen errores en el conjunto de desarrollo.
- El modelo está entrenado con solo 83 líneas reales de 3 páginas; su generalización fuera del dominio Pinkas es muy limitada.
- La evaluación se realizó con contraste estirado y decodificación greedy, por lo que el rendimiento en otras condiciones de imagen puede degradarse.
- Sesgos conocidos: no disponibles, aunque el dominio de entrenamiento (manuscritos históricos en hebreo) implica un sesgo de dominio fuerte.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o inserción de caracteres; la decodificación CTC puede producir secuencias plausibles pero incorrectas.
- Restricciones de licencia: el modelo es MIT, pero el dataset Pinkas se distribuye bajo CC-BY-4.0 y requiere atribución (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019).
- No hay información sobre idiomas soportados ni sobre el tokenizador/vocabulario, lo que dificulta su reutilización fuera del dominio original.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 30 de diciembre de 2026; es un artefacto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa proporcionada.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
