# AustinFu/Qev-4B

## Resumen

Qev-4B es un modelo de decisión (decision model) desarrollado por AustinFu que convierte un contexto, una pregunta y un conjunto de respuestas candidatas en una elección con probabilidades asociadas. Se construye como un adaptador LoRA de rango 64 y alpha 128 sobre Qwen3.5-4B-Base, al que se añade una cabeza de decisión específica de 256 dimensiones, cuatro cabezas de atención y dos capas Transformer. El modelo soporta tres modos de decisión: Choice (elección entre opciones), Noul (sí/no) y Score (valoraciones ordenadas).

Su relevancia radica en que aborda una tarea infravalorada en el ecosistema: la selección y puntuación estructurada de alternativas con probabilidades calibradas, en lugar de la generación libre de texto. Se entrena mediante destilación de conocimiento desde un profesor de 9B (Qev-9B v0.3.0) usando entropía cruzada sobre las probabilidades por opción, con 44.576 entradas de una sola pregunta y dos épocas. El repositorio ocupa aproximadamente 524 MiB y requiere descargar por separado el modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B-Base) con adaptador LoRA y cabeza de decisión propia |
| Parametros totales | No disponible (base Qwen3.5-4B-Base; adaptador LoRA rank 64, alpha 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de estado y ruta completa; pregunta 512 tokens; candidato 256 tokens |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en BF16 backbone y FP32 decision head) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (adaptación Qev; el modelo base Qwen y los datasets mantienen sus propios términos) |
| Formato de pesos | Safetensors (adaptador LoRA, cabeza de decisión, gate de interacción y tokenizador; pesos base descargados aparte) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base (revisión `710fd005d44d55ee27b7ad5147e318e546efdbfe`) y le añade un adaptador LoRA de rango 64 y alpha 128, junto con una cabeza de decisión de 256 dimensiones compuesta por cuatro cabezas de atención y dos capas Transformer. La interacción entre candidatos se realiza mediante interacción completa entre hermanos (full sibling interaction) en la última capa de atención completa, lo que permite que las opciones se condicionen mutuamente antes de emitir la decisión. La computación usa BF16 para el backbone y FP32 para la cabeza de decisión.

El entrenamiento se basa en destilación de conocimiento: un profesor de 9B (Qev-9B v0.3.0) genera probabilidades por opción y el estudiante las aprende mediante entropía cruzada sobre probabilidades del profesor. Se usaron 44.576 entradas de una sola pregunta, sin repetición tardía ni cambios de opciones en línea, durante dos épocas y 2.786 pasos con cuatro GPUs, batch global de 32 y semilla 17. Las temperaturas fueron 1,563437713227029 para el profesor y 1 para el estudiante. El pool de entrenamiento combina decisiones generales, ciencia y razonamiento, juicios de principios, límites controlados, acciones web y tareas adicionales de reglas y razonamiento, con la etiqueta dura eliminada de cada registro.

## Capacidades

- Decisión estructurada en tres modos: Choice (elección entre opciones), Noul (sí/no) y Score (valoraciones ordenadas).
- Salida de probabilidades calibradas por cada opción candidata, no solo la etiqueta ganadora.
- Interacción completa entre candidatos en la capa final de atención completa.
- Soporte multilingüe limitado a inglés y chino.
- Integración mediante la API del paquete `qev` (Python 3.12, PyTorch 2.8.0).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.
- Capacidad de adaptación supervisada posterior mediante `configs/qev-4b-finetune.json`.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y un conjunto de departamentos candidatos, el modelo devuelve la elección y las probabilidades por departamento, lo que permite umbralizar y escalar automáticamente los casos de baja confianza.
- Clasificación con abstención: en pipelines de moderación o triaje, las probabilidades por opción permiten decidir cuándo el modelo debe abstenerse y derivar a revisión humana en lugar de forzar una etiqueta.
- Evaluación de respuestas en pipelines de anotación: el modo Score permite ordenar valoraciones de calidad de respuestas generadas por otros modelos, con puntuaciones comparables entre candidatos.
- Validación de reglas y principios: el pool de entrenamiento incluye juicios de principios y tareas de reglas, por lo que el modelo puede aplicarse a comprobaciones de cumplimiento sobre opciones predefinidas.
- Selección de acciones web: entrenado con acciones web, puede elegir entre acciones candidatas dado un estado de página o interacción, útil en agentes de automatización con espacio de acciones acotado.
- Preguntas de sí/no con probabilidad: el modo Noul devuelve una probabilidad calibrada para decisiones binarias, adecuado para filtros previos en cascadas de recuperación o verificación.
- Adaptación a dominios propios: mediante el fine-tuning supervisado documentado, se puede reentrenar el adaptador para tareas de decisión específicas de un dominio con datos propios.

## Benchmarks y rendimiento

| Benchmark | Correct / total | Accuracy (%) |
|---|---:|---:|
| JevBench public | 190 / 231 | 82,25 |
| Decision development · clean | 1099 / 1264 | 86,95 |
| Transfer development · clean | 538 / 656 | 82,01 |
| MMLU-Pro | 503 / 1000 | 50,30 |
| SemIf · handwritten | 130 / 144 | 90,28 |
| scienthoon | 670 / 873 | 76,75 |
| WANLI | 188 / 256 | 73,44 |

Evaluación adicional (2026-10-03), Decision Index 0.2.1, puntuaciones brutas en porcentaje:

| Benchmark | Qwen3.5-4B-Base | Qev-4B |
|---|---:|---:|
| GSM8K · multiple choice | 37,00 | 54,59 |
| ChessBench · 5.000 | 11,78 | 12,42 |
| BPoMP · variant mean | 68,95 | 78,19 |

El baseline nativo Qwen3.5-4B-Base obtiene 43,50 % en MMLU-Pro y 155/231 en JevBench. Las mediciones corresponden a un único checkpoint y semilla, con computación BF16 en el backbone, cabeza FP32, temperatura 1 y ejecución causal completa de referencia. Los datos de entrenamiento y objetivos difieren entre las versiones 2B, 4B y 9B, por lo que las puntuaciones no aíslan efectos de tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 524 MiB (adaptador, cabeza y tokenizador) y el modelo base Qwen3.5-4B-Base se descarga por separado.
- GPU recomendadas: no disponible; el entrenamiento se realizó con cuatro GPUs y el ejemplo de uso emplea `device="cuda"`.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del base (4B) sugiere que es viable en GPUs de consumo con cuantización, pero no se documenta.
- Opciones de despliegue: paquete `qev` (Python 3.12, PyTorch 2.8.0); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qev-4B | Qwen3.5-4B-Base | 4B + LoRA rank 64 | 4.096 tokens de estado | Apache-2.0 | Hugging Face (AustinFu/Qev-4B) |
| Qev-2B | No disponible | 2B | No disponible | No disponible | Hugging Face (misma familia) |
| Qev-9B | No disponible | 9B | No disponible | No disponible | Hugging Face (AustinFu/Qev-9B, v0.3.0) |
| Qwen3.5-4B-Base | — | 4B | No disponible | Términos de Qwen | Hugging Face (Qwen/Qwen3.5-4B-Base) |

No se dispone de datos de benchmarks de Qev-2B ni de Qev-9B en la información proporcionada para una comparación numérica completa. La comparación directa con Qwen3.5-4B-Base se recoge en la sección de benchmarks.

## Limitaciones y advertencias

- Calibración y fiabilidad en producción no establecidas según el propio autor; se recomienda validar probabilidades en la tarea propia.
- Evaluado con un único checkpoint y semilla; no hay evidencia de robustez entre semillas.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- Límites de entrada estrictos: 4.096 tokens de estado y ruta completa, 512 para la pregunta y 256 por candidato.
- El modelo está diseñado para decisión sobre opciones candidatas, no para generación libre de texto; no se documentan capacidades de tool calling ni agentes.
- Licencia Apache-2.0 para la adaptación Qev, pero el modelo base Qwen, el tokenizador y los datasets de origen mantienen sus propios términos; revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- El pool completo de 44.576 entradas y las salidas cacheadas del profesor no se distribuyen; el dataset público Qev-train contiene 2.442 ejemplos sintéticos separados.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AustinFu/Qev-4B
- Repositorio fuente e instalación: https://github.com/QiqianFu/Qev#installation
- Método de entrenamiento 4B: https://github.com/QiqianFu/Qev/blob/main/docs/training-4b.md
- Explicación de entrenamiento en chino: https://github.com/QiqianFu/Qev/blob/main/docs/training-4b.zh-CN.md
- Leaderboard de evaluación: https://github.com/QiqianFu/Qev#evaluation
- Comparativa 4B: https://github.com/QiqianFu/Qev/blob/main/docs/evaluation.md#4b-model-comparison
- Definiciones de Decision Index: https://github.com/QiqianFu/Qev/blob/main/docs/decision-index.md
- Modelo profesor Qev-9B v0.3.0: https://huggingface.co/AustinFu/Qev-9B/tree/v0.3.0
- Dataset Qev-train: https://huggingface.co/datasets/AustinFu/Qev-train
- Licencia y atribución: https://github.com/QiqianFu/Qev/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
