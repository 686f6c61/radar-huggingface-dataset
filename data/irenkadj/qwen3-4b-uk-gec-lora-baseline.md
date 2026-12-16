# irenkadj/qwen3-4b-uk-gec-lora-baseline

## Resumen

`irenkadj/qwen3-4b-uk-gec-lora-baseline` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, orientado a la corrección de errores gramaticales, ortográficos y de puntuación en ucraniano. El adaptador recibe un documento completo en ucraniano y devuelve el texto íntegro corregido, preservando el contenido, el estilo y la división en párrafos. Se trata de la variante "baseline" (1 época de entrenamiento), publicada como referencia frente a una versión mejorada del mismo autor.

El modelo resuelve una tarea concreta de procesamiento de lenguaje natural: la corrección automática de textos (GEC, grammatical error correction) en un idioma con menos recursos que el inglés. Su relevancia radica en que, partiendo de un modelo instructivo generalista de 4.000 millones de parámetros, consigue una mejora sustancial en precisión de edición (F1 de 0,552 frente a 0,387 del modelo base sin adaptador) con un coste de entrenamiento muy bajo: una sola época sobre 1.188 ejemplos y una GPU NVIDIA T4 en fp16.

El repositorio ocupa 0,1 GB, contiene únicamente los pesos del adaptador LoRA en formato safetensors y no incluye el modelo base, que debe descargarse por separado desde Hugging Face. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA PEFT |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B tiene 4.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento omitió documentos de más de 3.072 tokens con el prompt |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango r=16, alpha=32 y dropout 0,05, y se aplica a las proyecciones q, k, v, o, gate, up y down. El optimizador es AdamW con learning rate 2e-4, schedule coseno y un 3 % de warmup; batch de 1 por dispositivo con acumulación de gradiente de 8.

Los datos provienen del fichero `train.csv` de la competición de Kaggle *ukrainian-grammatical-error-correction-b-sc-2026-2* (1.418 documentos UA-GEC). El split de validación es del 10 % por corpus con `random.Random(42)`: 1.276 documentos de entrenamiento y 142 de validación. Se generaron 1.188 ejemplos de entrenamiento, descartando 88 documentos de más de 3.072 tokens con el prompt incluido. El entrenamiento duró 1 época en una NVIDIA T4 en fp16 (Kaggle), y la pérdida se calculó únicamente sobre los tokens de corrección, enmascarando los tokens del prompt. El prompt de sistema instruye al modelo a corregir solo errores gramaticales, ortográficos y de puntuación, conservar contenido, estilo y párrafos, y devolver el texto completo corregido.

## Capacidades

- Corrección de errores gramaticales, ortográficos y de puntuación en textos en ucraniano.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Procesamiento de documentos completos con preservación de párrafos y estilo.
- Instrucciones mediante prompt de sistema y mensaje de usuario (formato chat).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico en el adaptador.
- Capacidad multilingüe limitada al ucraniano en la tarea entrenada; el modelo base soporta más idiomas, pero el adaptador no fue entrenado para ellos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de textos académicos y periodísticos en ucraniano: el adaptador recibe un documento completo y devuelve la versión corregida manteniendo párrafos y estilo, lo que permite integrarlo en flujos editoriales previos a la publicación.
- Preprocesado de corpus para entrenamiento de modelos: normalizar errores ortográficos y de puntuación en grandes colecciones de texto ucraniano antes de usarlas como datos de entrenamiento.
- Revisión de traducciones automáticas: aplicar el adaptador sobre salidas de sistemas de traducción al ucraniano para corregir errores gramaticales y de concordancia introducidos en la generación.
- Asistencia a la escritura en entornos educativos: corregir redacciones de estudiantes y devolver el texto íntegro corregido, aprovechando la instrucción de no alterar el contenido ni el estilo.
- Limpieza de contenido generado por usuarios: normalizar comentarios, reseñas o formularios en ucraniano antes de almacenarlos o analizarlos, con un modelo de 4.000 millones de parámetros desplegable en hardware modesto.
- Integración en pipelines de CI/CD de documentación: validar y corregir automáticamente ficheros Markdown o textos de interfaz en ucraniano mediante el adaptador cargado con PEFT sobre el modelo base.
- Corrección de subtítulos y transcripciones: aplicar el adaptador a transcripciones automáticas en ucraniano para reducir errores de puntuación y concordancia antes de su publicación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card: F1 a nivel de edición sobre los 142 documentos de validación, decodificación greedy y el mismo prompt.

| Modelo | F1 | Precision | Recall |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 sin adaptador | 0,387 | 0,385 | 0,389 |
| Este adaptador (baseline, 1 época) | 0,552 | 0,779 | 0,427 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits puede bajar a unos 3-4 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3090, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16 (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB) y en tarjetas de 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GEC (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA baseline) | 4.000 millones (base) + LoRA | No disponible; entrenado hasta 3.072 tokens | 0,552 | No disponible | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Instruct-2507 sin adaptador | 4.000 millones | No disponible | 0,387 | No disponible | Hugging Face |
| irenkadj/qwen3-4b-uk-gec-lora (versión mejorada) | 4.000 millones (base) + LoRA | No disponible; documentos largos divididos en párrafos | No disponible en la información proporcionada | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de corrección gramatical en ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con UA-GEC; los documentos de más de 3.072 tokens con el prompt no se vieron durante el entrenamiento, por lo que los textos largos pueden degradar la calidad de la corrección.
- El conjunto de validación es pequeño (142 documentos), de modo que las diferencias pequeñas de F1 pueden estar dentro del ruido estadístico.
- El recall (0,427) es notablemente inferior a la precisión (0,779): el adaptador tiende a corregir con cautela y puede dejar errores sin corregir.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de desplegarlo en producción.
- Riesgo de alucinación y de alteración del contenido no cuantificado: el prompt instruye a preservar contenido y estilo, pero no se documentan evaluaciones específicas de fidelidad.
- El adaptador está orientado exclusivamente al ucraniano; su comportamiento en otros idiomas no está evaluado.
- Al ser un adaptador PEFT, requiere cargar el modelo base completo (4.000 millones de parámetros) además de los pesos LoRA; no es un modelo autónomo.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/irenkadj/qwen3-4b-uk-gec-lora-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión mejorada del adaptador: https://huggingface.co/irenkadj/qwen3-4b-uk-gec-lora
- Competición de origen de los datos: Kaggle *ukrainian-grammatical-error-correction-b-sc-2026-2* (sin URL directa en la información proporcionada)
