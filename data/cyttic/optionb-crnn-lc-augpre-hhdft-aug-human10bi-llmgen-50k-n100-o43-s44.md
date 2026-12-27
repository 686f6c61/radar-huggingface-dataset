# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s44

## Resumen
`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s44` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/HTR) desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo, sino un lector de líneas CRNN con decodificación CTC: combina 5 bloques convolucionales con una BiLSTM de 3 capas (estilo PyLaia) para transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres.

El modelo corresponde a un punto concreto de una curva de aprendizaje (*learning curve*) con solo 100 líneas de entrenamiento procedentes de 5 escritores, y parte de los pesos preentrenados de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La relevancia de esta ficha no es el rendimiento absoluto (CER 0.1546, WER 0.5869 sobre 955 líneas de test), sino documentar el efecto de un entrenamiento con datos muy reducidos en un *split* cerrado (`cyttic/hhd-optionb-split`), útil para investigar transferencia y ajuste fino en reconocimiento de escritura.

Con 5.329.926 parámetros totales, es un modelo compacto que puede ejecutarse en CPU o en GPU de consumo, pero su uso práctico está limitado por el bajo tamaño del conjunto de entrenamiento y la ausencia de documentación sobre idiomas, cuantizaciones y formatos alternativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas), decodificación CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión-texo por líneas); longitud de secuencia no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`); también incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento |
| Tarea / pipeline | Lectura de líneas manuscritas (CRNN CTC); pipeline del Hub no disponible |
| Repositorio | Tamaño 0.0 GB, 0 descargas, 0 likes |

## Arquitectura y entrenamiento
La arquitectura sigue el esquema CRNN clásico: un extractor convolucional de 5 bloques procesa la imagen de la línea manuscrita y genera un mapa de características, que después se modela secuencialmente mediante una BiLSTM de 3 capas. La salida se pasa por una cabeza lineal con pérdida CTC para obtener la transcripción sin segmentación explícita de caracteres. Esta configuración es la empleada habitualmente en herramientas de HTR como PyLaia y está optimizada para líneas de texto manuscrito aisladas.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, configurado como curva de aprendizaje con 100 líneas de entrenamiento de 5 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 43), partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se aplicó *data augmentation* (sistema `exp42_pinkas/pinkas_augment.py`) y la mejor época según el 20 % de escritores de validación fijos fue la 35, sin fase 2. Los resultados de test se obtuvieron con decodificación greedy y entrada con *contrast stretch*. No se mencionan RLHF, DPO ni estrategias de decodificación especulativa.

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea (transcripción secuencia‑a‑secuencia con CTC).
- Modelo específico de imagen a texto; no genera texto libre, ni razona, ni ejecuta tool calling o function calling.
- Sin capacidades de visión de propósito general ni de diálogo.
- Soporte multilingüe: no disponible (no se ha indicado el conjunto de caracteres ni idiomas cubiertos).
- Utilidad principal en investigación: permite estudiar la curva de aprendizaje con muy pocos datos (100 líneas, 5 escritores).
- Razonamiento multi‑paso y uso como agente: no aplica.

## Casos de uso
- Investigación sobre aprendizaje con pocos datos en HTR: el modelo sirve como punto de la curva de aprendizaje para comparar cómo evoluciona el CER/WER al aumentar el número de líneas y escritores.
- Validación de pipelines de preprocesado de imágenes: la entrada con *contrast stretch* y la decodificación greedy están documentadas, por lo que se puede reproducir la evaluación (CER 0.1546, WER 0.5869 sobre 955 líneas).
- Punto de partida para ajuste fino: aunque parte de un preentrenado, su MIT permite reentrenarlo o adaptarlo a un nuevo corpus, aunque se recomienda usar el preentrenado original `exp42-crnn-p0pre-aug-human10bi` en lugar de este checkpoint intermedio.
- Herramienta de transcripción de manuscritos en entornos con recursos limitados: con 5,3 M de parámetros puede integrarse en flujos de OCR archival en CPU si se acepta un rendimiento moderado.
- Evaluación de la transferencia a otros conjuntos: útil para medir la degradación de un modelo entrenado con 5 escritores cuando se prueba sobre otros escritores o dominios.
- Generación de transcripciones preliminares en procesos de indexación masiva donde la precisión no sea crítica (WER 0.5869 es alto, por lo que requiere revisión humana).

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Método |
|---|---|---|---|
| CER | 0.1546 | Test HHD Option‑B, 955 líneas | Decodificación greedy, entrada con contrast stretch |
| WER | 0.5869 | Test HHD Option‑B, 955 líneas | Decodificación greedy, entrada con contrast stretch |
| Mejor época | 35 | Validación (20 % escritores fijos) | Sin fase 2 |
| Datos de entrenamiento | 100 líneas, 5 escritores | Subconjuntos anidados, SUBSET_SEED 43 | Data augmentation activada |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje; solo se dispone de las métricas de CER y WER anteriores.

## Requisitos de hardware
- VRAM estimada: al tratarse de un modelo de ~5,3 M de parámetros, la inferencia en precisión completa ocupa decenas de MB; no se ha publicado una estimación oficial.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este tamaño; su uso típico es en CPU o GPU de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y previsiblemente en CPU.
- Opciones de despliegue: PyLaia/PyTorch (formato safetensors). No hay conversiones a GGUF, ONNX ni soporte documentado para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `optionb-crnn-lc-augpre-...-s44` (este) | 5.329.926 | No disponible | CER 0.1546 / WER 0.5869 | MIT | Hugging Face (`cyttic`) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | no disponible | no disponible | no disponible | no disponible | HF, autor `cyttic` (preentrenado base) |
| `cyttic/hhd-optionb-split` | no aplica (dataset) | no aplica | no aplica | no disponible | HF, autor `cyttic` |
| Otros CRNN de HTR (PyLaia, Kraken) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: solo se dispone de las referencias internas del autor; no hay comparativas con modelos externos documentadas en la información disponible.

## Limitaciones y advertencias
- La model card advierte que este modelo es un experimento de curva de aprendizaje con solo 100 líneas de entrenamiento y 5 escritores; no está pensado como solución de producción.
- Riesgo alto de alucinación/error de transcripción: el WER de 0.5869 indica una tasa de error muy elevada, magnitud esperable con datos tan reducidos.
- Sesgos conocidos: al entrenarse con 5 escritores, probablemente sobreajusta a su estilo y tiene problemas con otros trazos o dominios; no se documenta.
- Idiomas: no disponible; no se especifica el conjunto de caracteres ni la cobertura alfabética.
- Licencia MIT: permite uso comercial y modificación con obligación de incluir la licencia, pero no hay garantías.
- No hay documentación sobre cuantizaciones ni formatos alternativos, lo que complica el despliegue fuera de PyTorch/PyLaia.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Falta de datos sobre el *split* `cyttic/hhd-optionb-split` para verificar la reproducibilidad independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o43-s44
- Modelo base / preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split (si existe; se menciona como `cyttic/hhd-optionb-split`)
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `test_predictions.tsv` y registros de entrenamiento (disponibles en la página del modelo).
