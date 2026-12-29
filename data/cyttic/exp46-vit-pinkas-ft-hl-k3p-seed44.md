# cyttic/exp46-vit-pinkas-ft-hl-k3p-seed44

## Resumen

`exp46-vit-pinkas-ft-hl-k3p-seed44` es un modelo experimental desarrollado por el usuario `cyttic` orientado al reconocimiento de texto manuscrito (lectura OCR/HWR) mediante un encoder Vision Transformer con cabecera CTC de tipo "reader". El modelo ha sido afinado (finetune) a partir del checkpoint `cyttic/exp46-vit-pre-hhd-k3p`, con semilla 44, sobre 83 líneas reales del conjunto de datos Pinkas repartidas en 3 páginas de adaptación.

Su relevancia ahora radica en que documenta en abierto un experimento reproducible de adaptación de dominio sobre escrito histórico hebreo (Pinkas), con métricas publicadas sobre el conjunto de desarrollo (CER 0,1931 y WER 0,5961) y un pipeline de aumento de datos activado durante el entrenamiento. El conjunto de pesos ocupa 88,5 millones de parámetros almacenados en formato `safetensors`, con un tamaño de repositorio de 0,4 GB y licencia MIT.

Se trata, por tanto, de un modelo muy especializado y de bajo perfil de difusión (0 descargas y 0 "likes" en el momento de la consulta), pensado más para investigación experimental en lectura automática de manuscritos que para despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC ("vit CTC reader") |
| Parametros totales | 88.496.664 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto; longitud secuencial de caracteres no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dataset Pinkas en hebreo histórico; no declarado oficialmente en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Vision Transformer empleada como lector CTC: la imagen de una línea manuscrita se procesa con un backbone ViT y una cabeza de Connectionist Temporal Classification que decodifica la secuencia de caracteres sin necesidad de segmentación previa. Los pesos derivan del checkpoint previo `cyttic/exp46-vit-pre-hhd-k3p`, sobre el que se realiza un ajuste fino específico de dominio (`ft_HL_s44`) con semilla 44 y 83 líneas reales del corpus Pinkas distribuidas en 3 páginas de adaptación.

Durante el entrenamiento se activó un pipeline de aumento de datos (`exp42_pinkas/pinkas_augment.py`), lo cual es coherente con un escenario de muy pocos datos (83 líneas), donde la regularización por augmentación resulta crítica para evitar sobreajuste. El conjunto de datos fuente es el *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se documenta en la información disponible el número exacto de tokens/imágenes de preentrenamiento ni si hubo etapas de RLHF o DPO, lo cual resulta esperable en un modelo de reconocimiento visual. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (lectura OCR/HWR) mediante decodificación CTC.
- Decodificación greedy sobre páginas contrast-stretched (según el protocolo de evaluación descrito).
- Salida a nivel de línea de texto transcrito, evaluada con CER (Character Error Rate) y WER (Word Error Rate).
- Adaptación de dominio a un corpus histórico concreto (Pinkas) mediante fine-tuning de pocas líneas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües generales: no disponibles declaradas; el dominio objetivo es manuscrito hebreo histórico.
- Modo "thinking" o visión generalista: no disponible (la visión se limita al reconocimiento de texto en línea).

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo se aplicaría a líneas segmentadas de libros de registro (Pinkas), transcribiendo directamente con la cabeza CTC sin requerir segmentación por carácter. Su ajuste sobre 83 líneas reales lo hace apto como punto de partida para digitalización asistida de fondos archivísticos concretos.
- Evaluación reproducible de técnicas de adaptación de dominio: investigadores pueden reproducir el experimento (semilla 44, 83 líneas, aumento activado) y comparar CER/WER frente a otros esquemas de fine-tuning gracias a que el repo publica `results.json` y `dev_predictions.tsv`.
- Línea base para experimentos de bajo recurso en HWR: sirve como referencia de cuánto se puede mejorar un lector ViT-CTC preentrenado con menos de cien líneas anotadas, útil para priorizar esfuerzos de anotación en proyectos de patrimonio documental.
- Prototipado de pipelines de transcripción asistida: integrar el modelo en un flujo que segmenta páginas en líneas (por ejemplo, con un detector de líneas) y luego aplica el lector CTC para generar transcripciones preliminares que un paleógrafo revisa y corrige.
- Investigación sobre aumento de datos en OCR histórico: el script `pinkas_augment.py` y los resultados asociados permiten estudiar el impacto del aumento en métricas CER/WER con datasets muy pequeños, escenario habitual en colecciones privadas.
- Benchmark interno para comparar backbones ViT en tareas de lectura: al publicar pesos `safetensors` (88,5 M parámetros, 0,4 GB) y métricas de desarrollo, puede reutilizarse como referencia frente a otros lectores CTC en la misma tarea.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contrast-stretched, decodificación greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0,1931 |
| Dev (3 paginas, 108 lineas) | WER | 0,5961 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos benchmarks no son aplicables a un modelo de lectura de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 88,5 millones de parámetros en `safetensors` (FP32 ≈ 354 MB, FP16/BF16 ≈ 177 MB), la inferencia cabe con holgura en cualquier GPU consumer; la VRAM real vendrá dominada por el tamaño de las imágenes de entrada (líneas) y el batch.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño de modelo, cualquier GPU con ≥4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100) sería suficiente a efectos de pesos.
- Cabe en GPU consumer: sí, con alta probabilidad, en cualquier tarjeta con 4 GB o más de VRAM, siempre que el tamaño de imagen y el batch sean razonables. No hay cifras oficiales del autor.
- Opciones de despliegue: no disponibles declaradas. Al estar en `safetensors`, es compatible con `transformers` si el repositorio incluye la configuración del modelo (no listada en los archivos mencionados); no se mencionan formatos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp46-vit-pinkas-ft-hl-k3p-seed44 | 88,5 M (metadatos Hub) | No disponible | CER 0,1931 / WER 0,5961 en dev (108 líneas) | MIT | Pesos en HF, uso experimental |
| cyttic/exp46-vit-pre-hhd-k3p | No disponible | No disponible | No disponible | No disponible | Checkpoint base citado por el autor |
| Otros lectores ViT-CTC para escritura histórica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables con métricas directamente contrastables en la misma tarea y dataset, por lo que la comparativa es limitada.

## Limitaciones y advertencias

- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y el autor indica explícitamente que la decodificación es greedy; los CER/WER publicados tienen alta varianza estadística y pueden no generalizar a otras páginas o manuscritos.
- El entrenamiento se realizó con solo 83 líneas reales de adaptación, por lo que el modelo puede sobreajustarse a las características visuales de las páginas concretas incluidas y degradarse en otras colecciones.
- Riesgo de alucinación a nivel de secuencia: los modelos CTC pueden emitir caracteres espurios o repetidos en zonas degradadas de la imagen; no hay calibración de confianza publicada.
- Idioma y dominio: el modelo no declara idiomas soportados en metadatos; está entrenado sobre Pinkas (escritura histórica hebrea), y no se garantiza rendimiento en otros alfabetos o escrituras modernas.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, lo que implica obligaciones de atribución sobre los datos, no sobre los pesos; conviene mantener la atribución a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- Documentación incompleta: faltan pipeline tag, idiomas y detalles de cuantización; no se ofrecen scripts de inference ni configuración de modelo en los archivos listados, lo que complica su integración directa en producción.
- Uso productivo no recomendado sin validación adicional: el autor no manifiesta que el modelo sea apto para producción, y las métricas actuales (WER ≈ 0,60) son demasiado altas para transcripción automática sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-hl-k3p-seed44
- Checkpoint base citado: https://huggingface.co/cyttic/exp46-vit-pre-hhd-k3p
- Dataset Pinkas (Zenodo, 2019), Rabaev, Kurar Barakat, El-Sana (CC-BY-4.0): https://zenodo.org/ (identificador concreto no disponible en la información proporcionada)
- Archivos del repo mencionados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento y script `exp42_pinkas/pinkas_augment.py` (no se proporcionan URLs directas para estos archivos)
