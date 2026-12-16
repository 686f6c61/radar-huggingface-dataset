# naiss-se/hemma-gemma-4-12b-v0.6

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.6` es un modelo de lenguaje denso de 12B parámetros especializado en sueco, desarrollado por NAISS y Renaissance Labs a partir de `google/gemma-4-12B-it` (vía el checkpoint intermedio `hemma-gemma-4-12b-v0.5`). Su objetivo es inyectar conocimiento factual sueco (administración pública, legislación, medicina) sin degradar las capacidades generales del modelo base, un problema habitual del SFT off-policy convencional, que tiende a colapsar la gramática sueca y aumentar las alucinaciones.

La versión v0.6 aplica una receta en dos etapas: un LoRA Delta SFT quirúrgico de 250 pasos con un 30% de replay anti-olvido, seguido de 300 pasos de GRPO unificado con verificadores deterministas sobre entornos del sector público sueco. El resultado mantiene el primer puesto entre modelos abiertos de ≤12B en el leaderboard few-shot de EuroEval sueco (59,11) y mejora la media completa de 27 tareas (57,43 frente a 57,21 de v0.5), reduciendo además la tasa de alucinación en `ragtruth-sv` de 0,64% a 0,44%.

Es relevante porque demuestra que es posible un post-entrenamiento soberano de bajo coste (5,31 GPU-horas en H200) para una lengua de recursos medios como el sueco, con datos abiertos o de dominio público sueco y sin regresión medible en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, `gemma4_unified`) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; repo de 24,0 GB, compatible con cuantizacion posterior a bf16/GGUF mediante herramientas externas) |
| Idiomas soportados | Sueco (sv) e ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~12B parámetros heredado de `google/gemma-4-12B-it`, con capacidad multimodal de entrada image-text-to-text según los tags del Hub, aunque el pipeline declarado es `text-generation`. Sobre el checkpoint v0.5 se aplica un post-entrenamiento en dos fases:

- **Fase A, Delta LoRA SFT quirúrgico:** 250 pasos con LoRA de rango 16, learning rate 5e-6 y `max_seq_len=2048`, sobre 5.100 filas de entrenamiento y 300 de validación. La mezcla incluye 1.600 pares de QA de Wikipedia sueca, 800 hechos cívicos y estatutarios suecos, 800 preguntas de MedQA-SV auditadas, 600 pares de QA limpios y 1.600 filas (30%) de replay anti-olvido. La pérdida de validación baja de 4,5566 a 2,7533 sin sobreajuste.
- **Fase B, GRPO unificado en sueco:** 300 pasos con G=4, beta=0,04 y learning rate 1,5e-6, sobre 43 entornos del sector público (`naiss-se/svenska-rl`) y 7 verificadores deterministas de agencia, RAG y lenguaje claro (`RenaissanceLabsEU/svenska-agency-rl-v1`), más un juez calibrado `CascadeRLJudge` de Ting. La recompensa media del verificador sube de 0,400 a 0,615 con KL estable en 0,0005.

El coste total de entrenamiento fue de 5,31 GPU-horas en H200, ejecutado en el supercomputador Berzelius de la Universidad de Linköping (financiado por la Fundación Knut y Alice Wallenberg y operado por NAISS). Los datos de post-entrenamiento son de licencia abierta o de dominio público sueco (CC0 / PSI); se excluyen libros con derechos de autor, sentencias judiciales suecas, decisiones del Defensor del Pueblo (JO) y todos los conjuntos de evaluación de EuroEval y MTEB.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con plantilla de chat estándar (`apply_chat_template`).
- Conocimiento factual sueco: administración pública, legislación (por ejemplo, Förvaltningslagen), estadística cívica y municipal, y contenido médico auditado.
- Razonamiento y respuesta a preguntas de exámenes suecos (tarea `skolprov` de EuroEval).
- Seguimiento de instrucciones multi-restricción en sueco (`multi-ifeval-sv`, 87,87 en zero-shot).
- Reconocimiento de entidades nombradas en sueco (`suc3`).
- Traducción inglés-sueco (`wmt24pp-en-sv`, `flores-en-sv`) y resumen (`swedn`).
- Capacidad multimodal de entrada image-text-to-text declarada en los tags del Hub (no detallada en la model card).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- **Atención al ciudadano en administraciones públicas suecas:** el modelo responde preguntas sobre trámites, plazos legales y normativa (por ejemplo, plazos de resolución según la Förvaltningslagen) gracias a su entrenamiento específico sobre el índice cívico y estatutario sueco y su bajo índice de alucinación en `ragtruth-sv` (0,44%).
- **Asistentes RAG sobre documentación oficial:** integrado como generador final en pipelines de recuperación aumentada sobre normativa y estadística municipal (Kolada, SCB), con verificadores deterministas de agencia y klarspråk empleados durante el GRPO que reducen respuestas no fundamentadas.
- **Generación y revisión de lenguaje claro (klarspråk):** redacción y simplificación de textos administrativos suecos, aprovechando los verificadores de lenguaje claro incluidos en el entrenamiento por RL.
- **Apoyo a la educación secundaria sueca:** resolución de preguntas tipo examen (`skolprov`, 65,68 en zero-shot) y explicación de conceptos de asignaturas del currículo sueco.
- **Procesamiento de documentos con entidades nombradas:** extracción y clasificación de entidades en textos suecos (`suc3`, 58,30 zero-shot / 76,29 few-shot) para indexación y archivado.
- **Traducción y localización inglés-sueco:** traducción de documentación técnica o corporativa (`flores-en-sv`, 64,47 zero-shot) y resumen automático de informes (`swedn`, 36,26 zero-shot).
- **Asistencia médica en sueco con supervisión humana:** respuesta a preguntas de temática médica entrenada sobre MedQA-SV auditado, adecuada para entornos de triaje informativo siempre que se mantenga revisión profesional.

## Benchmarks y rendimiento

Resultados publicados en la model card (EuroEval sueco; 0s = zero-shot, fs = few-shot):

| Tarea | Base gemma-4-12B-it | v0.5 | v0.6 |
|---|---|---|---|
| Media 27 tareas EuroEval SV | — | 57,21 | **57,43** |
| Media leaderboard 8 tareas few-shot | 57,28 | 59,36 | 59,11 |
| `ragtruth-sv` (alucinacion, menor mejor) | — | 0,64% | **0,44%** |
| `multi-ifeval-sv` (0s) | — | 85,60 | **87,87** |
| `suc3` NER (0s / fs) | — / 78,58 | 55,69 / 75,37 | **58,30 / 76,29** |
| `skolprov` (0s / fs) | — / 45,59 | 63,73 / 65,91 | **65,68 / 65,78** |
| `scala-sv` gramatica (0s / fs) | — / 59,78 | 47,57 / 62,16 | **49,06** / 61,75 |
| `swedish-facts` (0s / fs) | — / 32,94 | 25,82 / 28,90 | **26,67** / 27,03 |
| `wmt24pp-en-sv` (0s / fs) | — | 52,10 / 61,78 | **53,96** / 61,21 |
| `flores-en-sv` (0s / fs) | — | 62,74 / 68,27 | **64,47** / 67,85 |
| `swedn` resumen (0s / fs) | — / 38,73 | 36,08 / 36,64 | **36,26 / 36,68** |
| `multi-wiki-qa-sv` (0s / fs) | — / 76,35 | 71,83 / 77,20 | **71,89** / 77,17 |
| `sv-eval quick` (30 sondas × 10 pilares) | — | — | 83,3% (25/30) |

En `sv-eval quick` obtiene 100% en Gramática, Derecho, Medicina, NLI, Table-RAG y Seguridad. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM en bf16:** aproximadamente 24 GB de pesos (repo de 24,0 GB), por lo que la inferencia completa en bf16 requiere del orden de 28-32 GB de VRAM contando caché KV y activaciones; no se publican cifras oficiales.
- **Cuantizacion:** no se documentan cuantizaciones oficiales; al ser un transformer Gemma 4 estándar en safetensors, es convertible a GGUF/AWQ/GPTQ con herramientas externas, lo que permitiría ejecución en GPUs de 12-16 GB con cuantizacion de 4-8 bits (estimación, no dato oficial).
- **GPUs recomendadas:** A100 40/80 GB, H100 o H200 para bf16; RTX 4090 (24 GB) queda en el límite para bf16 y requiere cuantizacion para margen cómodo.
- **Despliegue:** transformers con `device_map="auto"` (ejemplo oficial de la model card); compatible con `endpoints_compatible` según los tags del Hub, por lo que puede servirse en infraestructura tipo TGI/vLLM aunque no se documenta explícitamente.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EuroEval SV (media 27) | Licencia | Notas |
|---|---|---|---|---|---|
| `hemma-gemma-4-12b-v0.6` | ~12B denso | no disponible | 57,43 | Gemma | #1 open-weight ≤12B en few-shot (59,11) |
| `hemma-gemma-4-12b-v0.5` | ~12B denso | no disponible | 57,21 | Gemma | Checkpoint padre; v0.6 mejora alucinacion e instrucciones |
| `google/gemma-4-12B-it` | ~12B denso | no disponible | no disponible | Gemma | Base oficial; 57,28 en media few-shot de 8 tareas |
| Otros modelos suecos ≤12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- **Idiomas:** el post-entrenamiento está orientado al sueco; el rendimiento en castellano u otras lenguas no está evaluado y puede degradarse respecto al modelo base.
- **Regresiones en few-shot:** algunas tareas bajan respecto a v0.5 en modo few-shot (`swedish-facts` -1,87; `wmt24pp-en-sv` -0,57; `scala-sv` -0,41), aunque la media global mejora.
- **Alucinacion:** aunque `ragtruth-sv` baja al 0,44%, el riesgo de alucinacion persiste en preguntas factuales fuera del dominio entrenado, especialmente en `swedish-facts` (26,67 zero-shot).
- **Licencia Gemma:** el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluye condiciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar en produccion.
- **Contexto:** la longitud de contexto no está documentada en la model card; no asumir ventanas largas sin verificar la configuración del modelo base.
- **Multimodalidad:** los tags declaran image-text-to-text, pero la model card no documenta ni evalúa capacidades de visión; no asumir soporte de imagen en produccion sin validacion propia.
- **Datos de entrenamiento:** se excluyen sentencias judiciales y decisiones del Defensor del Pueblo, por lo que el conocimiento legal se limita a normativa y fuentes cívicas abiertas.
- **Madurez:** versión v0.6 con 163 descargas y 1 like en el Hub; ecosistema de cuantizaciones y soporte de servidores de inferencia aún limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Checkpoint padre v0.5: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Articulo tecnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del articulo: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.tex
- Seguimiento del entrenamiento: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.6/
- Dataset de QA de Wikipedia sueca: https://huggingface.co/datasets/elliottdury/svenska-wikipedia-qa-small
- Dataset civico sueco: https://huggingface.co/datasets/naiss-se/sverige-medborgar-index
- Entornos RL suecos: https://huggingface.co/datasets/naiss-se/svenska-rl
- Entornos RL de agencia: https://huggingface.co/datasets/RenaissanceLabsEU/svenska-agency-rl-v1
