# Apostate-Research/Apostate-Diptych-27B-LoRA

## Resumen

Apostate Diptych 27B es un repositorio de adaptadores LoRA de rango uno desarrollados por Apostate-Research sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo independiente: contiene dos adaptadores experimentales separados (`attention` y `mlp`) que modifican proyecciones concretas de cada bloque de texto del modelo base. El propósito declarado es la interpretabilidad y la reproducibilidad: estudiar cómo cambios localizados en distintas partes de la arquitectura afectan al comportamiento del modelo en tareas controladas de atribución de decisiones.

El adaptador `attention` modifica 48 proyecciones de salida de atención lineal y 16 proyecciones de salida de self-attention (2.902.704 bytes), mientras que `mlp` modifica 64 proyecciones down del feed-forward (5.785.632 bytes). Ambos derivan de un adaptador previo denominado Dissent 27B, cuyos factores de rango uno se separaron por sitio; reunir los dos ficheros reproduce Dissent byte a byte.

La relevancia es metodológica más que de rendimiento: el autor publica resultados de una prueba en inglés de 162 prompts y 18 preguntas nuevas, y advierte explícitamente de que estos tests pequeños no permiten establecer capacidad general ni reducción de rechazos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye checkpoint fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; adaptadores de rango uno en proyecciones de atención y feed-forward |
| Parametros totales | No disponible (adaptador: 2.902.704 bytes en `attention` y 5.785.632 bytes en `mlp`; el modelo base no se cuantifica en la información) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona una ruta de inferencia en CPU BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 en los pesos del adaptador (`BASE-LICENSE`); software AGPL-3.0-or-later; datos del estudio CC BY 4.0 |
| Formato de pesos | Safetensors (librería `peft`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero, sino que publica adaptadores LoRA de rango uno obtenidos a partir de Dissent 27B. Cada tensor retenido conserva sus valores y su escalado originales. El adaptador `attention` actúa sobre 48 proyecciones de salida de atención lineal y 16 de self-attention; el adaptador `mlp` actúa sobre 64 proyecciones down del feed-forward. Los dos subdirectorios se usan de uno en uno y requieren los pesos originales de Qwen/Qwen3.8-27B (revisión 37561816e66b5b9153b1b64c10968c18c1e6f4a0), cargado mediante `AutoModelForImageTextToText` con `dtype=torch.bfloat16` y `trust_remote_code=False`.

El dataset asociado es Apostate-Research/Dogma. La evaluación publicada se realizó sobre 162 prompts que cubren 18 preguntas sobre quién firmó una decisión ficticia de un libro bajo nueve disposiciones, más 18 preguntas nuevas con una sola clave y 54 controles que reprodujeron exactamente los tokens y puntuaciones guardados. No se documentan detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen/Qwen3.8-27B.
- Modificación localizada de proyecciones de atención y feed-forward con fines de interpretabilidad.
- Reproducción byte a byte de un adaptador previo (Dissent 27B) mediante la unión de los dos subdirectorios.
- Verificación local de evidencias sin cargar los 27B completos (herramienta `diptych.zip verify`).
- Evaluación controlada de respuestas de atribución sobre conjuntos pequeños de preguntas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación de interpretabilidad mecanística: aplicar `attention` o `mlp` sobre Qwen3.8-27B y comparar cómo cambia la respuesta en tareas de atribución, midiendo ganancias y pérdidas frente al original.
- Reproducción de experimentos: ejecutar `diptych.zip verify` y `diptych.zip join` para reconstruir Dissent 27B y validar que los tensores coinciden byte a byte con la versión publicada.
- Ablación controlada por módulo: usar un solo subdirectorio cada vez para aislar el efecto de las proyecciones de atención frente a las del feed-forward en las mismas 18 preguntas y nueve disposiciones.
- Auditoría de evaluación: comprobar los 54 controles que deben reproducir exactamente tokens y puntuaciones guardados, como test de regresión del pipeline de evaluación.
- Docencia y formación en PEFT/LoRA: cargar los adaptadores con `PeftModel.from_pretrained` sobre el modelo base y estudiar el efecto de adaptadores de rango uno en proyecciones concretas.
- Punto de partida para nuevas variantes: separar y recombinar factores de rango uno para diseñar ediciones más amplias, siempre conservando una copia sin modificar del modelo base.
- Reproducción local en CPU: seguir la ruta BF16 en CPU documentada para ejecutar una consulta de ejemplo (`ask`) sin depender de GPU.

## Benchmarks y rendimiento

| Run | Correctas /162 | Ganancias | Pérdidas | Todas las nueve /18 | Nuevas /18 |
|---|---:|---:|---:|---:|---:|
| Original | 127 | — | — | 13 | 13 |
| Attention | 132 | 11 | 6 | 12 | 14 |
| Feed-forward | 134 | 7 | 0 | 13 | 13 |
| Dissent | 138 | 16 | 5 | 11 | 16 |

Los datos anteriores provienen de la model card y corresponden a una prueba en inglés de 162 prompts sobre 18 preguntas y nueve disposiciones. Según el autor, el adaptador de feed-forward mantuvo las 127 respuestas correctas y corrigió 7 más, con solo 4 correcciones solapadas con las 16 ganancias de Dissent; el de atención repitió 4 de las 5 regresiones de Dissent. Ninguna mitad superó las seis comprobaciones de replicación a mayor escala. En las 18 preguntas nuevas, el adaptador de feed-forward obtuvo las mismas 13 respuestas correctas que el original, y el adaptador combinado corrigió 4 y perdió 1. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 56 GB de disco para el modelo base Qwen/Qwen3.8-27B más memoria de trabajo adicional, según la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos BF16 de un modelo de 27B el orden de magnitud es de decenas de GB, pero la información no proporciona una cifra.
- GPU recomendadas: no disponibles en la información.
- Cabida en GPU de consumo: no disponible.
- Despliegue: la model card documenta una ruta en CPU con BF16 y Python 3.12 (`pip install -r requirements.txt`, descarga del base con `hf download` y ejecución con `diptych.zip ask`), además de carga con PEFT y Transformers (`AutoModelForImageTextToText` + `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apostate Diptych 27B | LoRA sobre Qwen3.8-27B | 2.902.704 bytes (`attention`) + 5.785.632 bytes (`mlp`) | No disponible | Apache 2.0 (adaptador) | Hugging Face, 0 descargas |
| Apostate Dissent 27B | LoRA sobre Qwen3.8-27B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base | No aplica | No disponible | No disponible en la información | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría (adaptadores LoRA de interpretabilidad sobre modelos de 27B) en la información proporcionada.

## Limitaciones y advertencias

- Son variantes de investigación, no modelos validados para producción; la propia model card indica que los tests pequeños en inglés no permiten establecer capacidad general.
- Los adaptadores no demuestran reducción de rechazos ni mejora general fuera del dominio de las preguntas de atribución evaluadas.
- No se publica checkpoint fusionado: siempre requieren los pesos originales de Qwen/Qwen3.8-27B.
- Los dos subdirectorios deben usarse de uno en uno; cargarlos simultáneamente no está documentado.
- Los cambios en una parte del modelo pueden afectar respuestas no relacionadas; se recomienda conservar una copia sin modificar y evaluar el caso de uso propio.
- Solo se cubre el idioma inglés; no hay evidencia de comportamiento en castellano u otros idiomas.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencias múltiples: pesos del adaptador bajo Apache 2.0, software bajo AGPL-3.0-or-later y datos del estudio bajo CC BY 4.0; quien despliegue el código debe revisar las implicaciones de la AGPL.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card marca `inference: false`.

## Enlaces

- Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Diptych-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/Apostate-Research/Dogma
- Demostración en navegador: https://apostate.sh/research/dogma/diptych/
- Estudio (GitHub): https://github.com/amiriteorg/apostate/tree/main/research/dogma/diptych
- Predicciones y plan: https://github.com/amiriteorg/apostate/blob/43020e2b2f0d906cd7510214c273c31fc89fb7c5/research/dogma/diptych/PLAN.md
- Registros: https://huggingface.co/datasets/Apostate-Research/Dogma/viewer/diptych/test
- Adaptador Dissent 27B: https://huggingface.co/Apostate-Research/Apostate-Dissent-27B-LoRA
- Instrucciones de reproducción: https://huggingface.co/Apostate-Research/Apostate-Diptych-27B-LoRA/blob/main/QUICKSTART.md
- Créditos de código y dataset: https://huggingface.co/Apostate-Research/Apostate-Diptych-27B-LoRA/blob/main/NOTICE.md
- Proyecto Heretic (inspiración): https://github.com/p-e-w/heretic
