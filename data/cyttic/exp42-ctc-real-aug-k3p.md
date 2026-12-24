# cyttic/exp42-ctc-real-aug-k3p

## Resumen

`exp42-ctc-real-aug-k3p` es un modelo de reconocimiento de texto manuscrito (HCTR) basado en un lector CTC con arquitectura ViT (Vision Transformer), publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento concreto, denominado internamente "Pinkas pilot (exp42)", consistente en un fine-tuning desde cero con semilla 42 sobre 83 líneas reales del dataset Pinkas (documentos históricos hebreos), distribuidas en 3 páginas del conjunto de adaptación. El modelo tiene 87,3 millones de parámetros y ocupa 0,3 GB en el repositorio.

El problema que aborda es la transcripción automática de manuscritos históricos del dataset Pinkas, publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). En el conjunto de desarrollo de 3 páginas (108 líneas, con contraste estirado y decodificación greedy) obtiene un CER de 0,3629 y un WER de 0,8901. Es relevante como referencia reproducible de un pipeline de reconocimiento CTC con aumento de datos a tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), aunque sus métricas indican un modelo en fase piloto y no un sistema listo para producción.

La información disponible en la model card es mínima: no se detalla la arquitectura interna del ViT, el vocabulario, el número de tokens de contexto ni los datos exactos de preprocesado. Esta ficha recoge únicamente lo que figura en los metadatos del Hub y en la propia tarjeta del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto; sin ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas del dataset Pinkas, manuscritos históricos hebreos según la fuente citada) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en Vision Transformer entrenado desde cero ("finetune from scratch", según la model card) con semilla 42. La entrada son imágenes de líneas manuscritas y la salida es la secuencia de caracteres decodificada mediante CTC en modo greedy. El tamaño del repositorio (0,3 GB) y el número de parámetros (87,3 M) son coherentes con un ViT de escala pequeña-media con cabeza de clasificación por frame para CTC.

El entrenamiento se realizó sobre 83 líneas reales del dataset Pinkas procedentes de 3 páginas del conjunto de adaptación, con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifica el número de tokens o épocas, la composición exacta del dataset más allá del conjunto Pinkas, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de reconocimiento de texto). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (image-to-text) mediante decodificación CTC greedy.
- Transcripción de líneas de documentos históricos del dataset Pinkas.
- Robustez al aumento de datos aplicado durante el entrenamiento (augmentación de imágenes de entrada).
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general ni tool calling: es un modelo especializado de OCR/HCTR.
- Capacidades multilingües: no disponibles en la información proporcionada (el corpus de entrenamiento es el dataset Pinkas, de manuscritos históricos hebreos según la referencia citada).
- Capacidad especial: decodificación CTC integrada en la arquitectura; no consta modo "thinking" ni etiquetas think.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas de manuscritos del dataset Pinkas y puede integrarse en un pipeline de digitalización con segmentación previa de líneas, usando la decodificación CTC para obtener el texto por línea.
- Investigación en HCTR (handwritten text recognition): sirve como línea base reproducible (semilla 42, aumento de datos documentado) para comparar variantes de ViT+CTC sobre el mismo conjunto de adaptación.
- Evaluación de técnicas de aumento de datos: el script `exp42_pinkas/pinkas_augment.py` y el log de entrenamiento permiten medir el impacto de las augmentation sobre CER y WER en el conjunto de desarrollo.
- Prototipado de lectores CTC en entornos con pocos recursos: con 87,3 M de parámetros y 0,3 GB de pesos, el modelo cabe en GPUs de consumo y puede servir de punto de partida para experimentos de adaptación a nuevos corpus con pocas líneas anotadas.
- Generación de transcripciones candidatas para anotación asistida: aunque el WER es alto (0,8901), el modelo puede producir hipótesis iniciales que un revisor humano corrija, acelerando el etiquetado de nuevas líneas.
- Reproducción de experimentos: los ficheros `results.json` y `dev_predictions.tsv` permiten verificar el rendimiento reportado (CER 0,3629, WER 0,8901) y comparar contra nuevas ejecuciones.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,3629 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,8901 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos de referencia. No se dispone de cifras de otro run con el que contrastar estos valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 87,3 M de parámetros en safetensors el peso bruto ronda los 0,35 GB en fp32, por lo que la inferencia en fp32 cabe holgadamente en GPUs de consumo, aunque no se han publicado mediciones de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente para inferencia, pero no hay datos confirmados.
- Cabe en consumer GPU: sí, por el tamaño del modelo (87,3 M de parámetros), aunque no se documenta qué GPUs concretas se han probado.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime. Al ser un ViT+CTC con pesos safetensors, requeriría un cargador compatible con la implementación de entrenamiento del autor (no incluida en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (lectores CTC sobre el dataset Pinkas u otros HCTR basados en ViT) con los que comparar parámetros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; cualquier uso en producción comercial queda excluido.
- Métricas bajas: CER de 0,3629 y WER de 0,8901 en el conjunto de desarrollo indican un modelo piloto con alta tasa de error; no es adecuado para transcripción automática sin revisión humana.
- Conjunto de entrenamiento muy reducido: 83 líneas reales de 3 páginas del conjunto de adaptación, lo que limita la generalización a otros documentos, estilos de escritura o páginas no vistas.
- Evaluación limitada: el conjunto de desarrollo son 3 páginas (108 líneas) con contraste estirado y decodificación greedy; no se reportan resultados con otros decodificadores ni en conjuntos de test independientes.
- Sesgos conocidos: no disponibles; al entrenarse sobre un corpus histórico concreto (Pinkas), puede presentar sesgo hacia el estilo de escritura y la distribución de ese corpus.
- Riesgo de alucinación: en modelos CTC la salida es directamente una transcripción de la imagen, pero con CER alto puede producir caracteres o palabras incorrectas que no corresponden al manuscrito; cualquier uso requiere verificación.
- Idioma: la model card no declara idiomas soportados; la referencia al dataset Pinkas (manuscritos históricos hebreos) sugiere un dominio muy específico, pero no está confirmado en los metadatos.
- Integración en producción: el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se publica código de inferencia ni tokenizador/vocabulario, lo que complica el despliegue fuera del entorno del autor.
- Sin descargas ni likes: el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; citado como Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019.
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
