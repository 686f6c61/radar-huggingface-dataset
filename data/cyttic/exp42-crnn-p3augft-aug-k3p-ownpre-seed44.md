# cyttic/exp42-crnn-p3augft-aug-k3p-ownpre-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-k3p-ownpre-seed44` es un lector CRNN (red convolucional recurrente) con salida CTC especializado en reconocimiento óptico de escritura manuscrita (OCR) sobre el corpus Pinkas. Lo desarrolla el usuario cyttic como parte de su línea experimental "exp42", y corresponde al run `old_k3p_ft_s44`: un ajuste fino (finetune) de un modelo previo (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44`) entrenado con semilla 44 sobre 83 líneas reales del dataset Pinkas.

El problema que resuelve es la transcripción automática de texto manuscrito histórico en hebreo (documentos Pinkas de la colección Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). A diferencia de los LLM generativos, este modelo es un reconocedor secuencia-a-secuencia de propósito específico, con 5.329.926 parámetros totales según los metadatos del Hub y pesos en formato safetensors. Su relevancia es metodológica: documenta un experimento controlado de augmentation y ajuste fino sobre un dominio acotado, con métricas de validación explícitas (CER 0,1720 y WER 0,5314 en 3 páginas de dev, 108 líneas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: lectura por línea, ventana definida por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (varios archivos) |

## Arquitectura y entrenamiento

La arquitectura es un CRNN clásico para OCR: capas convolucionales que extraen características espaciales de la imagen de la línea manuscrita, seguidas de una red recurrente que modela la secuencia y una capa de pérdida CTC (Connectionist Temporal Classification) que permite alinear la predicción sin segmentación a nivel de glifo. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44`, entrenado posteriormente sobre 83 líneas reales de 3 páginas adaptadas de Pinkas, con augmentation activada mediante el módulo `exp42_pinkas/pinkas_augment.py` del repositorio del autor.

El corpus de entrenamiento es el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) bajo licencia CC-BY-4.0. No hay información sobre número total de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO, ya que no es un modelo de lenguaje. La innovación técnica destacable es precisamente la configuración experimental: `k3p` (presumiblemente 3 páginas) con augmentation en tiempo de entrenamiento y semilla fija 44, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) línea a línea sobre páginas del dataset Pinkas.
- Transcripción a nivel de glifo (CER) y de palabra (WER), evaluable directamente sobre predicciones guardadas.
- Decodificación greedy incluida en la evaluación de dev.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (dominio específico del corpus Pinkas, presumiblemente hebreo manuscrito).
- No dispone de modo de razonamiento ni de capacidades de visión generativa más allá de la lectura OCR.

## Casos de uso

- Digitalización de archivos históricos Pinkas: el modelo transcribe líneas manuscritas de forma automática, reduciendo el trabajo manual de catalogación en archivos y bibliotecas.
- Investigación paleográfica: permite obtener transcripciones con métricas cuantificables (CER/WER) para comparar metodologías de OCR histórico entre diferentes configuraciones de augmentation.
- Pipeline de preprocesado docente: al ser un modelo pequeño (5,3 M de parámetros), puede ejecutarse en CPU para demostraciones educativas de OCR con CTC.
- Evaluación reproducibilidad de experimentos: la combinación de seed fija, augmentation y checkpoint base definida permite replicar resultados en estudios de ablación.
- Punto de partida para finetuning en otros corpora manuscritos: su tamaño reducido facilita reentrenar sobre colecciones nuevas con pocos cientos de líneas reales.
- Integración en herramientas de anotación asistida: las predicciones pueden usarse como preanotación en interfaz de revisión humana para acelerar la transcripción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.1720 | Dev, 3 páginas, 108 líneas, contrast-stretched |
| WER (greedy) | 0.5314 | Dev, 3 páginas, 108 líneas, contrast-stretched |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K) en la información disponible, ni comparativas directas con otros modelos de OCR en el repo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 5,3 M de parámetros, más el coste de memoria de las activaciones de imagen (no cuantificado en la información disponible).
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060, RTX 4090) ejecuta el modelo holgadamente, e incluso CPU es viable.
- Cabe en GPU consumer: sí, cualquier GPU con unos pocos cientos de MB de memoria libre.
- Opciones de despliegue: no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible; por el formato safetensors, el despliegue típico es cargando el checkpoint con PyTorch y el código CRNN del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k3p-ownpre-seed44 | 5,3 M | no aplica (imagen por línea) | CER 0,1720 / WER 0,5314 en dev | MIT | Hugging Face |
| Modelo base: exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44 | no disponible | no aplica | no disponible en la información | no disponible | Hugging Face (cyttic) |
| Otros OCR CRNN/CTC de referencia (Kraken, Calamari) | no disponible | no aplica | no disponible | mayoritariamente MIT/AGPL | GitHub |

Dado que el autor no publica comparativas con otros lectores CRNN sobre el mismo conjunto de dev, la comparativa cuantitativa con alternativas del dominio Pinkas no está disponible.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre solo 83 líneas reales de 3 páginas, el modelo queda fuertemente sesgado al estilo de escritura y a las características de esas páginas concretas.
- Riesgo de alucinación: en OCR con CTC, el error se manifiesta como sustituciones y omisiones de glifos; con WER 0,5314 en dev, la mitad de las palabras contiene al menos un fallo.
- Limitación de idioma/lengua: no se declara explícitamente el idioma soportado en metadatos; el dominio es Pinkas (escritura hebrea histórica), por lo que su uso fuera de ese dominio no está garantizado.
- Restricción de contexto: al ser un lector de líneas, no maneja documentos completos ni maquetas multi-columna sin un pipeline de segmentación externo.
- Licencia MIT en los pesos, pero el dataset Pinkas subyacente es CC-BY-4.0; conviene verificar atribución al uso de datos derivados.
- Caveat para producción: con 0 descargas y 0 likes, el modelo no tiene evidencia de uso más allá del experimento original; documentar la procedencia y no asumir robustez en datos nuevos.
- No apto para tareas generativas (chat, código, razonamiento): no es un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-ownpre-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card como Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019.
- Módulo de augmentation citado en la model card: `exp42_pinkas/pinkas_augment.py` (ruta en el repositorio del autor, no se aporta URL en la información).
