# hayevska/hw2-ua-gec-lora_uagec_omnigec

## Resumen

`hayevska/hw2-ua-gec-lora_uagec_omnigec` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` diseñado para corrección gramatical, ortográfica y de puntuación en ucraniano (UA-GEC). El adaptador devuelve el texto completo corregido y fue desarrollado por el usuario `hayevska` como trabajo académico de procesamiento de lenguaje natural.

El adaptador se entrenó con datos de UA-GEC (1276 documentos del conjunto de entrenamiento, licencia CC BY 4.0) y OmniGEC (1276 textos en ucraniano: 815 de Reddit y 461 de Wikipedia, licencia MIT). La configuración LoRA emplea r=16, alpha=32, dropout de 0,05 sobre todas las proyecciones de atención y MLP del transformer. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es limitada pero concreta: demuestra un flujo de ajuste paramétricamente eficiente para una tarea de corrección gramatical de bajo recurso (ucraniano) sobre un modelo de 4B parámetros, ejecutable en una GPU T4 de 15 GB. Los resultados de validación (F1 a nivel de edición de 0,53 en UA-GEC y 0,43 en OmniGEC) indican un rendimiento moderado con sesgo hacia la precisión frente al recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32 sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenamiento en fp16) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507` (revision `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso de 4B parámetros. La configuración LoRA usa rango r=16, alpha=32 y dropout de 0,05 en todas las proyecciones de atención y MLP. El entrenamiento se realizó durante 1 época con tasa de aprendizaje 2e-4, programación coseno, batch 1 con acumulación de gradiente 8, precisión fp16 sobre una única GPU T4 y semilla 42.

Los datos de entrenamiento combinan UA-GEC (1276 documentos del conjunto de entrenamiento, licencia CC BY 4.0, con los documentos largos divididos por párrafos y 8 descartados) y OmniGEC (1276 textos en ucraniano: 815 de Reddit y 461 de Wikipedia, licencia MIT). Se eliminaron los textos que compartían 8 palabras consecutivas con una fuente de test para evitar contaminación. Los textos de validación no se usaron en el entrenamiento. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en ucraniano, devolviendo el texto completo corregido.
- Funcionamiento en modo de dos pasadas: la segunda pasada corrige la salida de la primera.
- Procesamiento por lotes mediante ficheros CSV UTF-8 con columnas `id` y `text` (o `source`), generando salida con columnas `id,correction`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe no disponible: el adaptador está orientado exclusivamente a ucraniano.

## Casos de uso

- Corrección de textos académicos en ucraniano: el adaptador puede procesar redacciones o trabajos de estudiantes en formato CSV y devolver el texto con errores gramaticales y ortográficos corregidos, aprovechando su entrenamiento específico sobre UA-GEC.
- Limpieza de contenido generado por usuarios en foros: dado su entrenamiento parcial con textos de Reddit, puede aplicarse a la normalización de publicaciones y comentarios en ucraniano antes de su publicación o indexación.
- Preprocesado de corpus para entrenamiento de modelos: el adaptador puede usarse como paso de normalización lingüística en pipelines de curación de datos en ucraniano, reduciendo el ruido ortográfico antes de alimentar otros modelos.
- Corrección iterativa en dos pasadas: el flujo documentado de ejecutar `inference.py` dos veces permite refinar correcciones sucesivas, útil en textos con múltiples errores acumulados.
- Prototipado académico de PEFT: sirve como referencia reproducible de ajuste LoRA sobre un modelo de 4B para tareas de corrección gramatical de bajo recurso, ejecutable en una T4 de 15 GB.
- Evaluación comparativa de sistemas GEC en ucraniano: el adaptador puede integrarse como baseline en experimentos de corrección gramatical frente a otros sistemas, usando las métricas de F1 a nivel de edición.

## Benchmarks y rendimiento

Resultados de validación con decodificación greedy, F1 a nivel de edición, evaluados contra los textos fuente originales:

| Conjunto de validacion | Documentos | Pasadas | F1 | Precision | Recall |
|---|---|---|---|---|---|
| UA-GEC | 142 | 1 | 0.5284 | 0.7412 | 0.4105 |
| UA-GEC | 142 | 2 | 0.5309 | 0.7394 | 0.4141 |
| OmniGEC (Reddit y Wikipedia) | 100 | 1 | 0.4290 | 0.5491 | 0.3521 |
| OmniGEC (Reddit y Wikipedia) | 100 | 2 | 0.4280 | 0.5456 | 0.3521 |

En el subconjunto de 34 textos de Wikipedia de OmniGEC, el F1 tras una pasada es de 0,07.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el código se probó en una GPU Kaggle T4 con 15 GB de memoria, lo que sugiere que el modelo base en fp16 más el adaptador cabe en ese presupuesto.
- GPU recomendadas: NVIDIA T4 (probada por el autor); no se documentan otras GPU.
- Cabe en GPU de consumo: no confirmado; el requisito documentado es una GPU NVIDIA con al menos 15 GB, lo que excluye tarjetas de consumo con menos VRAM.
- Opciones de despliegue: el flujo documentado usa `inference.py` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo base `Qwen/Qwen3-4B-Instruct-2507` es el único punto de referencia documentado, y el adaptador se evalúa únicamente contra los conjuntos de validación de UA-GEC y OmniGEC.

## Limitaciones y advertencias

- El recall es mucho menor que la precisión (0,41 frente a 0,74 en UA-GEC), por lo que muchos errores permanecen sin corregir en el texto.
- La segunda pasada apenas modifica las puntuaciones (F1 pasa de 0,5284 a 0,5309 en UA-GEC y de 0,4290 a 0,4280 en OmniGEC).
- Las correcciones de Reddit en OmniGEC fueron generadas por GPT-4o-mini, no por anotadores humanos; el modelo a veces añade palabras que no están en el texto fuente.
- En el conjunto de validación OmniGEC, 56 de 64 textos con varias líneas se devolvieron como una sola línea tras una pasada.
- El F1 en los 34 textos de Wikipedia es de solo 0,07 tras una pasada.
- Solo se ha probado en GPU Kaggle T4; no hay validación en otros entornos de hardware.
- El adaptador está orientado exclusivamente al ucraniano; no se documenta soporte para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline de inferencia en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/hayevska/hw2-ua-gec-lora_uagec_omnigec
- Repositorio de codigo: https://github.com/hayevska/hw2-ua-gec
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset OmniGEC: https://huggingface.co/datasets/peterua/OmniGEC-ModelTraining
