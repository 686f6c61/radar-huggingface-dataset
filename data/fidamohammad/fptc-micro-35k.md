# Fidamohammad/FPTC-Micro-35K

## Resumen

FPTC-Micro-35K es un transformer causal de caracteres de 34.752 parámetros entrenado desde cero por Fida Mohammad Safi como piloto de investigación del corpus FPTC (Fida-Pashto-Text-Corpus). Su tarea es la predicción del siguiente carácter (modelado de lenguaje a nivel de carácter) en pastún (ps), no la generación de respuestas ni el diálogo.

Su relevancia es metodológica: sirve como línea base reproducible de baja escala para estudiar comportamiento en datos pequeños y verificar la sensibilidad a semillas. El entrenamiento completo se ejecutó en CPU con NumPy, lo que lo convierte en un caso de estudio de "small-data" más que en un modelo utilizable en producción.

No debe confundirse con un modelo de lenguaje conversacional: la propia model card advierte de que no responde preguntas de forma fiable, no representa dialectos del pastún y puede generar texto incoherente o repetir literalmente fragmentos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de carácter (1 cabeza de atención enmascarada) |
| Parámetros totales | 34.752 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 posiciones |
| Tipos de cuantización | No disponible (pesos en JSON/NumPy; no se documenta cuantización) |
| Idiomas soportados | Pastún (ps) |
| Licencia | No disponible en el repositorio (datos de origen con CC BY-SA 4.0) |
| Formato de pesos | weights.json (JSON) y micro.npz (NumPy); sin safetensors ni GGUF |

Detalles adicionales: dimensión de estado de 48, capa ReLU de 96 unidades y vocabulario de 146 símbolos.

## Arquitectura y entrenamiento

El modelo es un transformer causal mínimo con una única cabeza de atención enmascarada sobre 48 posiciones, embeddings de dimensión 48, una capa oculta ReLU de 96 unidades y una cabeza de salida sobre un vocabulario de 146 símbolos. La implementación está en `micro.py`, escrita en Python puro sobre NumPy (probado con Python 3.12 y NumPy 2.3.5), sin integración con la librería `transformers` (no hay AutoModel).

El entrenamiento usa Adam con 12 ventanas aleatorias por paso, recorte de gradiente, calentamiento (warmup) y decaimiento coseno; se selecciona el punto de control de 200 pasos con menor pérdida de validación. Cada ejecución consume 2.304.000 posiciones de predicción extraídas de un mismo artículo corto, por lo que las muestras son repetidas. Los datos proceden del corpus FPTC (Wikipedia en pastún, CC BY-SA 4.0): 233 párrafos sobre Afganistán para entrenamiento, 15 sobre la Ruta de la Seda para validación y 5 sobre poesía para test; el texto se normalizó a NFC y se unieron párrafos con saltos de línea. No se emplearon RLHF ni DPO.

## Capacidades

- Predicción del siguiente carácter en pastún a nivel de carácter.
- Generación de continuaciones de texto cortas mediante muestreo (`micro.py sample`).
- Evaluación reproducible sobre un conjunto JSONL de artículos (`micro.py eval`).
- Reescalado del modelo desde cero sobre el corpus proporcionado (`micro.py train`).
- Capacidad de "think mode", visión, audio, tool calling, función calling, agentes y razonamiento multi-paso: no disponible; el modelo no implementa ninguna de estas funciones.
- Capacidad multilingüe: limitada exclusivamente al pastún y restringida a la cobertura de los artículos de Wikipedia usados.
- No incluye plantilla de chat, soporte de instrucciones ni integración con marcos de agentes.

## Casos de uso

- Reproducción de línea base en investigación de modelado de lenguaje a nivel de carácter: el modelo permite replicar exactamente el experimento con `micro.py train articles.jsonl 4000` y comparar pérdidas en bits por carácter entre semillas.
- Análisis de sensibilidad a semillas: las tres ejecuciones documentadas (semillas 42, 43 y 44) con resultados de validación y test permiten estudiar la varianza de un entrenamiento en datos escasos.
- Docencia y demostración de transformers: con 34.752 parámetros y ejecución en CPU, resulta apto para ilustrar atención enmascarada, embeddings de carácter y decodificación autoregresiva sin requisitos de GPU.
- Validación de canalizaciones de datos para pastún: el script `micro.py eval` sirve para comprobar normalización NFC, tokenización por carácter y partición de conjuntos sobre el corpus FPTC.
- Estudio de sobreajuste y memorización: la model card advierte de repetición de texto de entrenamiento, por lo que el modelo puede usarse para ilustrar memorización con conjuntos muy pequeños (un artículo por partición).
- Pruebas de humo (smoke tests) de entornos de ejecución: la dependencia única de NumPy y la ausencia de `transformers` permiten comprobar instalaciones de Python/NumPy en entornos aislados.

## Benchmarks y rendimiento

Los únicos resultados publicados son pérdidas en bits por carácter (menor es mejor), medidas reiniciando el contexto cada 48 objetivos de predicción:

| Semilla | Paso seleccionado | Validación (bits/char) | Test (bits/char) |
|---|---:|---:|---:|
| 42 (liberada) | 3.800 | 3,209 | 4,047 |
| 43 | 4.000 | 3,181 | 4,063 |
| 44 | 3.600 | 3,154 | 4,036 |

La media de pérdida en test es de 4,049 bits por carácter. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo opera en CPU con NumPy y su tamaño (34.752 parámetros, pesos en JSON o NPZ) es del orden de kilobytes a decenas de kilobytes.
- GPU recomendadas: ninguna; no es necesario acelerador.
- Cabe en cualquier GPU de consumo, y también en CPU sin requisitos relevantes de memoria.
- Opciones de despliegue: ejecución directa con `python micro.py` (comandos `check`, `sample`, `eval`, `train`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de rendimiento por paso ni de velocidad de generación.

## Comparativa con modelos similares

No hay modelos comparables documentados con resultados numéricos en la información proporcionada. Se indica a continuación la posición cualitativa frente a alternativas de la misma categoría (modelado de lenguaje a nivel de carácter y modelos de pastún), sin datos comparativos verificados:

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FPTC-Micro-35K | 34.752 | 48 posiciones | 4,047 bits/char en test (semilla 42) | No disponible | Hueso Hugging Face, pesos en JSON/NPZ |
| Alternativas de modelado por carácter | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de lenguaje en pastún de mayor tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance funcional: es un modelo de predicción de carácter; no responde preguntas, no sigue instrucciones y no mantiene diálogo.
- Generación: las muestras pueden ser incoherentes y pueden repetir texto de entrenamiento (memorización).
- Cobertura lingüística: no representa dialectos del pastún; depende por completo de los artículos de Wikipedia usados.
- Datos: una sola partición por artículo (233, 15 y 5 párrafos) hace que los resultados sean especialmente sensibles al tema; el artículo de test se usó además en evaluaciones previas del tokenizador de FPTC.
- Ausencia de validación humana o revisión por pares, según la propia model card.
- Licencia del modelo no especificada en el repositorio; los datos de origen son CC BY-SA 4.0 (Wikipedia en pastún), por lo que la atribución es obligatoria al reutilizar texto o derivados.
- Sin plantilla de chat, sin soporte de herramientas ni integración con ecosistemas estándar (`transformers`, GGUF), lo que impide su uso en canalizaciones de producción convencionales.
- Documentación e implementación preparadas con asistencia de IA, según declara el autor.
- Sin datos de sesgo, toxicidad ni evaluación de seguridad más allá de las advertencias anteriores.
- Recomendación de ejecución en carpeta limpia y prioridad del checkpoint `micro.npz` sobre JSON, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fidamohammad/FPTC-Micro-35K
- Script de ejecución: https://huggingface.co/Fidamohammad/FPTC-Micro-35K/resolve/main/micro.py
- Pesos: https://huggingface.co/Fidamohammad/FPTC-Micro-35K/resolve/main/weights.json
- Corpus FPTC: https://huggingface.co/datasets/Fidamohammad/Fida-Pashto-Text-Corpus-FPTC
- Artículos de evaluación: https://huggingface.co/datasets/Fidamohammad/Fida-Pashto-Text-Corpus-FPTC/resolve/main/articles.jsonl
- Artículo de entrenamiento (Afganistán, Wikipedia en pastún): https://ps.wikipedia.org/wiki/افغانستان
- Artículo de validación (Ruta de la Seda): https://ps.wikipedia.org/wiki/ورېښمو_لار
- Artículo de test (poesía): https://ps.wikipedia.org/wiki/شعر
- Licencia de los datos (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
