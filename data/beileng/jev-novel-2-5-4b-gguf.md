# beileng/jev-novel-2.5-4b-GGUF

## Resumen

JEVnovel 2.5 · 4B (GGUF) es una cuantización en formato GGUF del modelo `beileng/jev-novel-2.5-4b-bf16`, publicado por el usuario `beileng`. No es un modelo generativo conversacional: se trata de un clasificador de calidad de oraciones orientado a texto narrativo en chino (novela), con pipeline declarado `text-classification` y etiquetas `sentence-quality` y `jevnovel-2.5`.

El modelo tiene 4.205.751.296 parámetros y se distribuye en tres cuantizaciones (f16, Q8_0 y Q4_K_M) junto con un fichero `heads.npz` que contiene los parámetros de dos cabezas de clasificación y los umbrales de decisión, además de un script `jev_gguf.py` para la inferencia. La arquitectura de referencia es `qwen35` (según indica la model card al referirse a la compatibilidad de `llama-embedding`), y el modelo base es la versión BF16 del mismo autor.

Es relevante porque ilustra un patrón poco habitual: empaquetar un clasificador de calidad textual sobre un transformer de 4B en GGUF para ejecutarlo con `llama-embedding` sin PyTorch, extrayendo estados ocultos por token y aplicando cabezas externas en NumPy. La model card lo marca explícitamente como versión legacy, sustituida por la colección JEVnovel 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (compatible con arquitectura `qwen35` en `llama-embedding`; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens máximo de entrada (incluyendo el prompt fijo) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `heads.npz` para las cabezas de clasificación) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de indicar que la inferencia requiere una versión de `llama-embedding` compatible con la arquitectura `qwen35`. El flujo de inferencia es en dos etapas: `llama-embedding` extrae los estados ocultos por token del GGUF y, a continuación, el script `jev_gguf.py` carga `heads.npz` y calcula la salida de dos cabezas (clasificación a nivel de oración y marcado a nivel de fragmento o "片").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas de arquitectura más allá del esquema de cabezas externas y del uso de `llama-embedding` para evitar dependencias de PyTorch.

## Capacidades

- Clasificación de calidad de oraciones en chino: emite una probabilidad a nivel de oración (umbral por defecto `p >= 0.050`).
- Marcado a nivel de fragmento ("片"): regla `(Δ >= 0.05 y P >= 0.15 y longitud del fragmento >= 2 caracteres) o P >= 0.5`.
- Procesamiento por lotes desde ficheros JSONL con campos `sentence` e `id` opcional.
- Salida estructurada en JSON en modo de oración única mediante `--json`.
- Ejecución sin PyTorch: solo requiere Python 3.8+, `numpy` y `tokenizers`, más el binario `llama-embedding`.
- No soporta generación de texto: el GGUF no incluye `lm_head`.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Filtrado de corpus narrativos: puntuar automáticamente oraciones de novelas en chino y descartar las de baja calidad antes de usarlas en entrenamiento o en un pipeline editorial, aprovechando la clasificación a nivel de oración y de fragmento.
- Control de calidad en plataformas de escritura: integrar el script `jev_gguf.py` en un servicio que evalúe borradores de autores y marque fragmentos problemáticos con las reglas de umbral documentadas.
- Limpieza de datasets para ajuste fino: usar el modelo como filtro previo en un pipeline de curación de datos en chino, procesando lotes JSONL con el modo `--input`/`--output`.
- Detección de fragmentos defectuosos en traducciones o reescrituras: el marcado por fragmento permite localizar exactamente qué tramo de una oración larga degrada la calidad, con un límite de 1024 tokens de entrada.
- Evaluación comparativa de modelos generativos: puntuar las salidas de distintos LLM en chino narrativo con un clasificador independiente y consistente entre cuantizaciones (Q8_0 mantiene el 100 % de consistencia frente a BF16 en las pruebas del autor).
- Despliegue ligero en CPU: al ejecutarse con `llama-embedding` y la cuantización Q4_K_M, puede correr en entornos sin GPU y sin PyTorch, útil para servicios de moderación o auditoría de texto en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una tabla de consistencia de cuantización frente al BF16 oficial en PyTorch:

| Cuantizacion | Consistencia oracion completa | Consistencia marcado por fragmento | Consistencia clasificacion oracion corta | Desviacion maxima de probabilidad (Δp) |
|---|---|---|---|---|
| f16 | 33/33 (100,0 %) | 102/102 (100,0 %) | 102/102 (100,0 %) | 0,0035 |
| Q8_0 | 33/33 (100,0 %) | 102/102 (100,0 %) | 102/102 (100,0 %) | 0,0035 |
| Q4_K_M | 33/33 (100,0 %) | 101/102 (99,0 %) | 98/102 (96,1 %) | 0,0317 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.205.751.296 parámetros, f16 ocuparía aproximadamente 8,4 GB de pesos, Q8_0 unos 4,5 GB y Q4_K_M unos 2,6 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs consumer de 8 GB o más en Q4_K_M y Q8_0.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 de 8 GB y superiores con Q4_K_M; en f16 requeriría 12 GB o más.
- Opciones de despliegue: `llama-embedding` (obligatorio, con soporte de arquitectura `qwen35`) más `jev_gguf.py` con Python 3.8+, `numpy` y `tokenizers`. No es compatible con LM Studio, Ollama ni `llama-cli` en modo generación, según advierte el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada. A modo de referencia estructural, el propio autor ofrece dos alternativas directas:

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| JEVnovel 2.5 · 4B (GGUF) | 4.205.751.296 | 1024 tokens | GGUF + `heads.npz` | Apache 2.0 | Legacy |
| JEVnovel 2.5 · 4B (BF16) | 4.205.751.296 | 1024 tokens | BF16 (PyTorch) | Apache 2.0 | Misma generación |
| JEVnovel 3 (colección) | No disponible | No disponible | No disponible | No disponible | Recomendado por el autor |

## Limitaciones y advertencias

- El modelo es un clasificador, no un generador: no incluye `lm_head` y no debe usarse en LM Studio, Ollama ni `llama-cli` en modo conversacional.
- Versión legacy: el autor recomienda migrar a la colección JEVnovel 3.
- Solo soporta chino; no hay evidencia de funcionamiento en otros idiomas.
- Ventana de entrada limitada a 1024 tokens (incluido el prompt fijo), lo que restringe el análisis de textos largos a fragmentos.
- La inferencia depende de una build de `llama-embedding` con soporte para la arquitectura `qwen35`; versiones antiguas de llama.cpp pueden no funcionar.
- Requiere los ficheros auxiliares `heads.npz`, `tokenizer.json` y `jev_gguf.py`; el GGUF por sí solo no es suficiente.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación, con umbrales fijados por el autor (`p >= 0.050` para oración completa) que pueden no ajustarse a otros dominios.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de robustez fuera del corpus de novelas en chino.
- Q4_K_M introduce una desviación máxima de probabilidad de 0,0317 y reduce la consistencia en oraciones cortas al 96,1 %; para aplicaciones sensibles a los umbrales conviene usar Q8_0 o f16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/beileng/jev-novel-2.5-4b-GGUF
- Modelo base BF16: https://huggingface.co/beileng/jev-novel-2.5-4b-bf16
- Colección JEVnovel 2.5: https://huggingface.co/collections/beileng/jevnovel-25-6ac4bb74f1a5865bae9dc988
- Colección JEVnovel 3 (recomendada): https://huggingface.co/collections/beileng/jevnovel-3-6acb1ba8e431a8f2d595b4a3
