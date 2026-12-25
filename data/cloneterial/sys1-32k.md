# CloneTerial/sys1-32k

## Resumen

`sys1-32k` es un modelo prototipo de 138,5 millones de parámetros desarrollado por CloneTerial, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un encoder bidireccional derivado de `Alibaba-NLP/gte-multilingual-base` (12 capas, dimensión oculta 768, RoPE) cuyo vocabulario se ha podado de 250.048 a 32.768 tokens, y que se ha ajustado como "reflejo local de System 1" para operar junto a un LLM mayor ("System 2").

En lugar de generar JSON token a token mediante un decodificador autorregresivo, el modelo comparte un único backbone de encoder entre cuatro cabezas ligeras (`Pass-1 MRL-128`, `Pass-2A Cross-Encoder Rerank`, `Evidential Router K=3` y `Pass-2B Biaffine Span-Pointer`), un índice Matryoshka INT8 residente en VRAM y una compuerta de conformal prediction. Con ello aborda el enrutado semántico de herramientas en tres vías (`LOCAL_EXEC`, `WEB_SEARCH_FIRST`, `ESCALATE_SYS2`), la extracción de argumentos mediante desplazamientos exactos de caracteres —sin alucinación de texto— y el onboarding de herramientas nuevas en tiempo de ejecución sin reentrenamiento.

Su relevancia actual radica en que ocupa un espacio de consumo muy bajo: cabe en GPUs de consumo como una GTX 1660 Super de 6 GB de VRAM, con una latencia declarada de 55-74 ms en ese hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (base `Alibaba-NLP/gte-multilingual-base`, 12 capas, dimensión 768, RoPE) con cuatro cabezas de inferencia |
| Parámetros totales | 138.497.280 (~138,5 M; podado desde 305,37 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (denominación "32k"); el modelo base declara 8K de contexto |
| Tipos de cuantización | INT8 para el índice Matryoshka MRL-128 residente en VRAM; pesos publicados en safetensors |
| Idiomas soportados | Indonesio (`id`) e inglés (`en`), incluyendo código cambiado `id`/`en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Alibaba-NLP/gte-multilingual-base` y se somete a un podado de vocabulario canónico Unigram de 250.048 a 32.768 tokens, lo que elimina 166,87 M de parámetros de embeddings. Sobre el backbone compartido se montan cuatro cabezas: un paso `Pass-1 MRL-128` con representaciones Matryoshka de 128 dimensiones, un `Pass-2A` de reordenamiento cross-encoder, un enrutador evidencial (`Evidential Router`, K=3) y un `Pass-2B Biaffine Span-Pointer` de extracción de spans. Además, integra una `Selective Split Conformal Gate` con `alpha = 0,02`, `q_hat = 0,4253` y pesos `w = 0,50/0,35/0,15` para abstenerse y escalar a `WEB_SEARCH_FIRST` o `ESCALATE_SYS2`.

Los datasets declarados en la model card son `wikimedia/wikipedia`, `Salesforce/xlam-function-calling-60k`, `AmazonScience/massive-agents`, `PaDaS-Lab/webfaq-v2` y `unimelb-nlp/wikiann`. No se detalla el número exacto de tokens ni si hubo RLHF o DPO. La innovación técnica declarada es la combinación de extracción por offsets exactos de caracteres (`prompt[start:end]`), indexación Matryoshka INT8 en VRAM para registrar herramientas nuevas con `engine.add_tool(...)` sin reentrenar, y la abstención estadísticamente calibrada mediante conformal prediction.

## Capacidades

- Enrutado semántico de herramientas en tres vías (`LOCAL_EXEC`, `WEB_SEARCH_FIRST`, `ESCALATE_SYS2`) mediante cabecera de clasificación.
- Extracción de spans de argumentos a través de biaffine span-pointer, devolviendo offsets exactos de caracteres para preservar rutas, URLs y flags CLI.
- Tool calling en modo no autorregresivo: no genera JSON token a token.
- Onboarding de herramientas nuevas en tiempo de ejecución (`engine.add_tool(...)`) sin reentrenamiento, usando índice Matryoshka INT8 en VRAM.
- Abstención calibrada mediante compuerta conformal para consultas inciertas o trampas de palabras clave adversarias.
- Extracción de spans en modo zero-shot sobre herramientas no vistas durante el ajuste.
- Soporte de `id` e `id`-`en` con inglés cross-lingual; el modelo contempla reentrenamiento para inglés exclusivo.
- Reordenamiento cross-encoder (`Pass-2A`) de candidatos de herramienta.

## Casos de uso

- Asistente de escritorio local: `sys1-32k` actúa como primera capa de decisión que resuelve en decenas de milisegundos comandos sencillos (`cek suhu gpu sama vram skrg brp` → `check_gpu_status`) sin invocar al LLM mayor.
- Enrutado de herramientas en pipelines de agentes: clasifica la intención en `LOCAL_EXEC`, `WEB_SEARCH_FIRST` o `ESCALATE_SYS2` y delega únicamente los casos escalados a un modelo grande, reduciendo coste y latencia.
- Extracción fiable de argumentos con rutas de Windows y URLs: la extracción por offsets exactos mantiene literalmente `\`, `/` y flags CLI, algo crítico en comandos de manipulación de ficheros (`move_local_file`, `clean_folder_by_ext`).
- Registro dinámico de herramientas en producción: nuevas herramientas se añaden al índice en VRAM con `engine.add_tool(...)` sin reentrenar, útil en entornos con catálogo de herramientas cambiante.
- Defensa frente a inyección por palabras clave: la compuerta conformal rechaza consultas ambiguas o trampas adversariales y las deriva a escalado seguro.
- Automatización en hardware de consumo: con 55-74 ms de latencia y unos 565-608 MB de VRAM en una GTX 1660 Super, encaja en estaciones de trabajo modestas o equipos de borde que no pueden alojar un LLM grande.
- Atención al cliente multilingüe `id`/`en` con encaminamiento de consultas a herramientas internas de búsqueda (`PaDaS-Lab/webfaq-v2` en el entrenamiento).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros) según el `model-index` y `fase1_eval_report.json`:

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| 3-Way Semantic Tool Routing | sys1-32k Multi-Task Dev Split (`dev`) | Routing Accuracy | 99,71 |
| 3-Way Semantic Tool Routing | sys1-32k Multi-Task Dev Split (`dev`) | False LOCAL_EXEC Rate (FPR) | 0,00 |
| Zero-Shot Biaffine Span Extraction | sys1-32k Expanded Spans (Seen + Unseen, `eval_spans`) | Span F1 (All) | 93,07 |
| Zero-Shot Biaffine Span Extraction | sys1-32k Expanded Spans (Seen + Unseen, `eval_spans`) | Span F1 (Unseen Zero-Shot Tools) | 91,69 |
| Isolated 48-Seed Golden Set (Gated) | sys1-32k Golden Set (ID/ID-EN, `test`) | Gated Routing Accuracy | 91,67 |

No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores corresponden a conjuntos propios de julio/autor y aparecen marcadas como `verified: false`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 565-608 MB en el perfil de ejecución profiled del autor, incluyendo índice Matryoshka INT8 en VRAM.
- GPU recomendadas: el autor ha perfilado sobre GTX 1660 Super (6 GB, arquitectura TU116), con latencia de 55-74 ms.
- Consumo: retorno a estado idle `P8` (~17 W) en menos de 3 segundos tras la inferencia en el hardware perfilado.
- Opciones de despliegue: el modelo es compatible con `transformers` y el Hub (`endpoints_compatible`). No se detalla soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible más allá de la latencia citada.

## Comparativa con modelos similares

No se han publicado comparativas oficiales con modelos alternativos en la información disponible. Como referencias de la misma familia, se puede tener en cuenta el base:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `CloneTerial/sys1-32k` | 138,5 M | 32k (nombre) | Apache-2.0 | Modelo<｜place▁holder▁no▁134｜> prototipo de enrutado y extracción; vocabulario 32.768 |
| `Alibaba-NLP/gte-multilingual-base` | 305,37 M | 8k | Licencia del modelo base (no disponible en la información) | Modelo base multilingüe GTE; vocabulario 250.048 |

No se dispone de datos de rendimiento de estos modelos en benchmarks comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como `prototype`; los benchmarks no están verificados externamente y provienen de conjuntos propios.
- Lenguajes limitados a indonesio e inglés (`id`, `en`); no se ha validado su comportamiento en otros idiomas (incluido el castellano).
- No es un modelo generativo general: no produce texto libre ni JSON autorregresivo; solo clasifica/enruta y extrae spans.
- Riesgo de alucinación: mitigado por la extracción en offsets exactos, pero la clasificación y el rango de herramientas pueden fallar ante distribuciones de entrada muy alejadas del entrenamiento.
- Los sesgos heredados del backbone `gte-multilingual-base` y de los datasets mixtos (Wikipedia, XLAM, MASSIVE, WebFAQ-v2, WikiANN) no están evaluados en la model card.
- Licencia Apache-2.0 en el modelo publicado; las condiciones de los datasets subyacentes no se detallan, por lo que conviene revisar sus respectivas licencias antes de uso comercial.
- Las métricas de Span F1 y Routing Accuracy se refieren a conjuntos propios y no constituyen garantía en producción.
- La etiqueta de contexto "32k" en el nombre difiere del contexto 8K del modelo base; no se detalla si el ajuste amplía el contexto efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CloneTerial/sys1-32k
- Informe de evaluación: https://huggingface.co/CloneTerial/sys1-32k/blob/main/eval/fase1_eval_report.json
- Nota técnica (indicada en la model card): ./docs/TECHNICAL_NOTE.md
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
