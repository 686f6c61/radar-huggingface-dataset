# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old

## Resumen

`exp45-vit-pinkas-ft-unlab-f1k3p-p3-old` es un modelo de Vision Transformer (ViT) con cabeza de reconocimiento de texto CTC (Connectionist Temporal Classification) orientado a la lectura automática de manuscritos históricos del corpus Pinkas. Lo publica el usuario `cyttic` en Hugging Face con licencia MIT y un total de 88.496.664 parámetros en `model.safetensors`, dentro de un repositorio de 0,4 GB.

Se trata de un fine-tuning parcial: el modelo parte del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` y se ajusta sobre 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación con aumento de datos activado durante el entrenamiento (rotación del pliegue A1). Las páginas retenidas para evaluación son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1.

Su relevancia es acotada y de tipo experimental: no es un modelo de propósito general ni de texto, sino una corrida concreta (seed 42, run `ft_unlab-f1k3p_P3_old_s42`) dentro de una línea de experimentos sobre transcripción de manuscritos, con métricas de error altas (CER 0,3301 y WER 0,8505 sobre 3 páginas de desarrollo con 108 líneas). El nombre del repositorio indica que es una variante "old" de un experimento anterior, por lo que su valor principal es como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto en imagen |
| Parametros totales | 88.496.664 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión y transcripción, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT seguido de una cabeza de decodificación CTC, es decir, un sistema de reconocimiento de texto en imagen que alinea secuencias de caracteres sin necesidad de segmentación previa. El checkpoint es un fine-tuning parcial de `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` con semilla 42 y sobre datos de 3 páginas de adaptación.

El conjunto de ajuste consta de 83 líneas reales de Pinkas y se aplicó aumento de datos durante el entrenamiento (script de augmentación `exp42_pinkas/pinkas_augment.py`, rotación del pliegue A1). La evaluación se hizo con decodificación greedy y contraste estirado sobre 3 páginas de desarrollo distintas de las de entrenamiento. El corpus de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se ha detallado en la información disponible el tamaño del backbone ViT, la composición completa del dataset ni el uso de técnicas de regularización adicionales.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de páginas del corpus Pinkas.
- Transcripción de líneas mediante decodificación CTC con política greedy.
- Funcionamiento como cabeza de reconocimiento sobre una torre ViT preentrenada.
- Evaluación reproducible mediante los artefactos incluidos (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Modo de razonamiento explícito, visión generativa, audio o diálogo: no disponible.

## Casos de uso

- Investigación sobre reconocimiento de manuscritos históricos: el modelo sirve como línea base reproducible para comparar fine-tunings parciales sobre el mismo backbone ViT y semilla dentro de la familia exp45, gracias a los artefactos de traza incluidos en el repositorio.
- Transcripción asistida de registro judío (Pinkas): se puede usar la cabeza CTC para generar transcripciones iniciales de líneas manuscritas, aunque con CER 0,33 solo sirve como borrador que exige revisión humana.
- Aumento de datos para OCR/HTR histórico: la combinación de backbone ViT y de script de augmentación permite experimentar con rotaciones y otras transformaciones para estudiar su impacto en el CER de línea.
- Análisis de robustez de ViT-CTC frente a dominios de manuscrito distintos: al venir de un preentrenamiento `pre-unlab` y ajustarse en Pinkas, permite medir cuánto transfiere el unlabeled pre-training cuando el ajuste es muy pequeño (83 líneas).
- Comparativa de estrategias de fine-tuning parcial con pocas muestras: el repositorio muestra un experimento controlado útil para evaluar el efecto de ajustar un subconjunto de capas o de páginas de adaptación en tareas de transcripción.
- Reproducción de experimentos y auditoría de pipelines CTC: gracias a `dev_predictions.tsv` y al log de entrenamiento, se puede depurar la decodificación greedy y el preprocesado (contraste estirado) en producción experimental.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,3301 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,8505 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM aproximada en fp16/bf16: ~177 MB solo para los pesos (88,5 M de parámetros), más el estado de activaciones de la torre ViT y del decodificador CTC; para inferencia en imágenes de página completa con resolución alta se recomienda al menos 4-8 GB de memoria.
- GPU recomendadas para experimentación: NVIDIA RTX 4090, RTX A6000 o A100 para lotes grandes y entrenamiento; cualquier GPU consumer con 8 GB o más debería bastar para inferencia puntual.
- Cabe en GPU consumer: sí, previsiblemente en GPUs de 8 GB o más; no se han documentado pruebas concretas sobre modelos específicos.
- Opciones de despliegue: al ser un ViT con cabeza CTC y pesos safetensors, se puede cargar directamente con `transformers` o con PyTorch nativo; no se documenta exportación a GGUF, ONNX ni soporte en vLLM, llama.cpp o TGI (no disponibles para este tipo de modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| `exp45-vit-pinkas-ft-unlab-f1k3p-p3-old` (este) | ViT + CTC | 88,5 M | Pinkas (HTR manuscrito judío) | MIT | Fine-tune parcial, seed 42, CER 0,33 en dev |
| `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` | ViT + CTC | no disponible | Pinkas | no disponible | Checkpoint previo del que parte este fine-tuning |
| Otros modelos HTR histórico | no disponible | no disponible | no disponible | no disponible | No hay referencias comparables publicadas en la información disponible |

No se ha detallado un benchmark común frente a modelos HTR clásicos (transcripción de manuscritos históricos) en la información disponible; la comparación más directa disponible es la del propio autor con su checkpoint base `pre-unlab-f1k3p-p3`.

## Limitaciones y advertencias

- CER de 0,3301 y WER de 0,8505 sobre solo 3 páginas de desarrollo (108 líneas): el error por carácter es elevado y el modelo no es apto para transcripción automática sin revisión humana.
- Entrenamiento con apenas 83 líneas de ajuste: riesgo alto de sobreajuste y de baja generalización fuera de las páginas concretas de Pinkas.
- Fecha de creación y actualización: 2026-12-29 (metadatos del Hub). Repositorio con 0 descargas y 0 likes, señal de que no hay validación externa.
- Restricciones de idioma: no se declara el conjunto de lenguas del modelo; el contenido de Pinkas combina hebreo/arameo manuscrito en grafía histórica, por lo que se debe verificar la calidad fuera del corpus Pinkas.
- Restricciones de licencia: el modelo es MIT, pero los datos de Pinkas provienen del Zenodo de Rabaev, Kurar Barakat y El-Sana con CC-BY-4.0, que exige atribución; conviene revisar la compatibilidad antes de redistribuir derivados.
- Sesgos y degradaciones esperadas en imágenes con contraste, resolución o rotaciones diferentes a las vistas durante el entrenamiento.
- Calidad y alucinación: en tareas CTC, los fallos se manifiestan como omisiones y sustituciones de caracteres, no como alucinaciones semánticas; conviene aplicar post-procesado y métricas de confianza.
- No es un modelo de texto generativo ni admite instrucciones o tool calling; utilizarlo para tareas fuera de reconocimiento de texto en imagen no es su propósito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3
- Dataset de origen: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona la URL directa en la información disponible.
- Artefactos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento (`train log`).
