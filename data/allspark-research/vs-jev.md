# AllSpark-Research/VS-Jev

## Resumen

VS-Jev-2B es un modelo de etiquetado (token classification) desarrollado por AllSpark Research que identifica, dentro de una traza de razonamiento multimodal, qué fragmentos de texto corresponden a observaciones visuales directas del modelo frente a cálculos o inferencias derivadas. Se construye como un ajuste fino del backbone Qwen3.5-2B de 2.000 millones de parámetros, mediante adaptadores LoRA de rango 32 y alfa 64, más un merger visual y una cabeza de decisión de 256 dimensiones.

El modelo resuelve un problema concreto en el entrenamiento de modelos multimodales: determinar qué tokens de una respuesta requieren realmente mirar la imagen. Dado un par imagen-pregunta y una respuesta ya generada, VS-Jev-2B puntúa cada token de la traza y devuelve probabilidades junto con rangos de caracteres (spans). El repositorio distribuye pesos delta (checkpoint.pt, config.json, manifest.json) que deben cargarse junto al backbone Qwen3.5-2B original mediante el script de inferencia de VS-CPT; el modelo no genera respuestas nuevas, solo puntúa texto aportado por el usuario.

Es relevante porque alimenta la metodología VS-CPT (continual pretraining guiado por sensibilidad visual), que combina estas etiquetas offline con la sensibilidad del estudiante a la corrupción de imagen para ponderar el entrenamiento. En la evaluación publicada, el etiquetador alcanza un 89,19 % de F1 y un 95,34 % de exactitud en detección gruesa de lectura visual frente a etiquetas de consenso de tres profesores multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-2B) con adaptadores LoRA, merger visual y cabeza de decisión |
| Parametros totales | 2B en el backbone (delta weights distribuidos como checkpoint LoRA + merger + head) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | checkpoint.pt (delta weights) + config.json + manifest.json; requiere backbone Qwen3.5-2B aparte |

## Arquitectura y entrenamiento

VS-Jev-2B parte del backbone Qwen3.5-2B, un modelo multimodal de 2.000 millones de parámetros, y añade tres componentes: adaptadores LoRA sobre el modelo de lenguaje (rango 32, alfa 64), un merger visual que proyecta las representaciones de imagen al espacio del lenguaje y una cabeza de decisión con proyección de 256 dimensiones que produce la puntuación `p_visual_reading` por token. El checkpoint publicado corresponde al paso 1413 de entrenamiento.

El etiquetador se entrenó sobre 3.775 trayectorias y se evaluó en un conjunto de validación disjunto por grupos de 366 trayectorias. Las etiquetas de referencia provienen del consenso de tres profesores multimodales. La metodología VS-CPT que este modelo alimenta combina dos señales: los spans candidatos del etiquetador offline (lectura visual gruesa) y la sensibilidad online del estudiante a la corrupción de la imagen, medida comparando las distribuciones de siguiente token con la imagen original y con la imagen corrupta. Los pesos resultantes se aplican al codificador visual y al aligner mientras se entrena el modelo de lenguaje sobre la respuesta completa.

## Capacidades

- Etiquetado de tokens de trazas de razonamiento para detectar observaciones visuales directas (lectura de gráficos, conteo, localización de objetos).
- Salida por token con texto, offsets de caracteres, probabilidad `p_visual_reading` y decisión booleana `visual_reading`.
- Fusión de tokens consecutivos en spans de caracteres `[start, end)` con umbral configurable (por defecto 0,5).
- Soporte de múltiples bloques de razonamiento por muestra y de formato de mensaje anotado del repositorio VS-CPT.
- Modo de autocomprobación (`--self-test`) que compara predicciones cacheadas y directas en las posiciones primera y última consultadas.
- Límite de tokens opcional (`--token-limit`) que marca la salida como parcial si detiene el puntuado antes del final de la traza.
- No genera respuestas nuevas: es un clasificador offline sobre texto e imágenes proporcionados.

## Casos de uso

- Construcción de datasets de atribución visual: el modelo etiqueta automáticamente qué tokens de trazas existentes dependen de la imagen, permitiendo generar conjuntos de entrenamiento para métodos de continual pretraining guiado por sensibilidad visual como VS-CPT.
- Auditoría de razonamiento multimodal: en un pipeline de evaluación, se puntúan las trazas de un modelo candidato para medir qué fracción del razonamiento es observación visual frente a cálculo o conocimiento previo, detectando modelos que "alucinan" haber visto la imagen.
- Destilación con supervisión selectiva: al identificar los spans de lectura visual, se puede aplicar pérdida reforzada solo en esos tokens durante el ajuste de un estudiante más pequeño, reduciendo coste de anotación manual.
- Análisis de fallos en tareas de gráficos y tablas: el etiquetador separa la lectura de valores (observación) de la aritmética posterior (cálculo), lo que facilita diagnosticar si un error proviene de la percepción o del razonamiento.
- Investigación en interpretabilidad multimodal: los spans y probabilidades por token sirven como señal auxiliar para estudiar la dependencia de la imagen en cada paso de una cadena de razonamiento.
- Validación de calidad de datos sintéticos: antes de usar trazas generadas por profesores multimodales para entrenar, se verifica con VS-Jev-2B que las observaciones visuales declaradas estén respaldadas por la imagen.
- Integración en pipelines de entrenamiento reproducibles: el script de inferencia acepta JSONL con imágenes locales y produce salidas con índices de muestra, offsets y spans, apto para procesos batch sobre miles de trayectorias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 (detección gruesa de lectura visual, validación disjunta por grupos) | 89,19 % |
| Exactitud (detección gruesa de lectura visual) | 95,34 % |
| Trayectorias de entrenamiento | 3.775 |
| Trayectorias de validación | 366 |
| Referencia de etiquetas | Consenso de tres profesores multimodales |

Resultados del método completo VS-CPT (no del etiquetador aislado) publicados en la model card, sobre ocho benchmarks multimodales:

| Estudiante | Full-chain CPT | VS-CPT | Ganancia (pp) | Fracción activa |
|---|---:|---:|---:|---:|
| Qwen3.5-9B | 71,55 % | 74,24 % | +2,69 | 12,81 % |
| Qwen3.5-35B-A3B | 7 (dato truncado en la información disponible) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone de 2B en fp16 se sitúa en torno a 4-6 GB, más el coste del codificador visual y del procesamiento de imágenes (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor indica un entorno con PyTorch con CUDA y torchvision; no especifica modelos concretos de GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM (estimación no confirmada por el autor).
- Opciones de despliegue: script de inferencia propio del repositorio VS-CPT (`inference/infer.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El repositorio marca `inference: false` en metadatos, por lo que no funciona como pipeline estándar de transformers.
- Existe un modo de comprobación solo CPU (`--check-data`) para validar los datos incluidos, con la dependencia `tqdm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VS-Jev-2B | 2B (backbone) + LoRA/merger/head | no disponible | Etiquetado de lectura visual en trazas | AFL-3.0 | Hugging Face (delta weights) |
| Qwen3.5-2B | 2B | no disponible | Modelo multimodal generativo base | no disponible en la información | Hugging Face |
| Etiquetadores de atribución visual genéricos | no disponible | no disponible | Saliencia/atribución de tokens | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa se limita a la relación con el backbone Qwen3.5-2B, del que VS-Jev-2B es un ajuste fino especializado.

## Limitaciones y advertencias

- El modelo no genera respuestas: solo puntúa texto e imágenes ya existentes; no debe usarse como pipeline de generación.
- Requiere descargar por separado el backbone Qwen3.5-2B y cargar los pesos delta con el script de VS-CPT; no es un checkpoint autónomo de transformers.
- Los pesos se distribuyen como `checkpoint.pt`; el cargador verifica el archivo contra `manifest.json`, por lo que modificar o renombrar archivos puede romper la carga.
- La puntuación alta marca un candidato a observación visual, pero no prueba que un estudiante concreto necesite la imagen para predecir ese token; esa medición la hace VS-CPT por separado.
- La evaluación se realizó sobre 366 trayectorias de validación disjuntas por grupos; el rendimiento en dominios muy distintos (vídeo, audio, documentos densos) no está documentado.
- Idiomas soportados no disponibles; el ejemplo publicado está en inglés y no hay evidencia de cobertura multilingüe.
- Licencia AFL-3.0: es una licencia académica con cláusulas de uso; conviene revisar las condiciones antes de uso comercial en producción.
- Riesgo de alucinación del etiquetador: al basarse en etiquetas de consenso de profesores multimodales, puede heredar sus sesgos y errores en casos ambiguos.
- El umbral de 0,5 para fusionar spans es un valor por defecto; sin calibración en el dominio objetivo puede producir falsos positivos o negativos.
- No hay datos publicados de latencia, throughput ni requisitos mínimos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AllSpark-Research/VS-Jev
- Archivos del modelo: https://huggingface.co/AllSpark-Research/VS-Jev/tree/main
- Configuración: https://huggingface.co/AllSpark-Research/VS-Jev/blob/main/config.json
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio VS-CPT: https://github.com/AllSpark-Research/VS-CPT
- Código de inferencia: https://github.com/AllSpark-Research/VS-CPT/blob/main/inference/infer.py
- 100 ejemplos etiquetados: https://github.com/AllSpark-Research/VS-CPT/tree/main/data
- Guía de entrenamiento: https://github.com/AllSpark-Research/VS-CPT#training
- Resultados del método VS-CPT: https://github.com/AllSpark-Research/VS-CPT#results
- Página del autor: https://huggingface.co/AllSpark-Research
