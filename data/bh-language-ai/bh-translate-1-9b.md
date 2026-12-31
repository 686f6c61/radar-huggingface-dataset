# BH-Language-AI/bh-translate-1-9b

## Resumen

BH-Translate-1-9B es un adaptador LoRA (rango 16) para traducción bidireccional bosnio-inglés, publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B (Apache-2.0). El adaptador se entrenó sobre 60.000 pares en↔bs extraídos de OPUS-100 y se distribuye únicamente como pesos de adaptador PEFT (0,1 GB en el repositorio), sin modelo fusionado ni cuantizaciones GGUF.

El modelo resuelve un nicho concreto y poco cubierto: la traducción automática de calidad entre una lengua de bajos recursos como el bosnio y el inglés, aprovechando la capacidad multilingüe de un LLM generalista de 9.000 millones de parámetros en lugar de entrenar un sistema de traducción neuronal específico desde cero. Es relevante para equipos que necesiten traducción local y desplegable sin depender de APIs cerradas, siempre que puedan asumir el coste de inferencia de un modelo de 9B y de integrar el adaptador con su base.

La versión actual es la Generación 1 del estándar de nomenclatura `bh-translate-1-{tamaño}` (renombrada desde `bs-qwen35-9b-mt-v01`), con métricas de evaluación publicadas solo parcialmente (chrF++ 35,5 en→bs y 19,3 bs→en sobre OPUS-100 test) y un caveat explícito de los autores: son cotas inferiores, no un estado del arte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, α32) sobre transformer Qwen/Qwen3.5-9B (el repo contiene solo pesos de adaptador PEFT) |
| Parámetros totales | 9B en el modelo base; el adaptador añade parámetros LoRA de rango 16 (número exacto no disponible) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantización | No disponible; el repo no incluye GGUF ni versiones fusionadas ("merge + Q8 follow" según los autores) |
| Idiomas soportados | Bosnio (bs) e inglés (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | Safetensors (formato PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y α32 montado sobre la revisión `c20223623576` de `Qwen/Qwen3.5-9B`. El repositorio pesa 0,1 GB y no contiene pesos fusionados: es imprescindible cargar el base model y aplicar el adaptador con `PeftModel.from_pretrained`. Los hiperparámetros del entrenamiento fueron learning rate 2e-5, una época, empaquetado de secuencias y 7.500 pasos sobre GPUs AMD MI250X en el supercomputador LUMI-G, con un coste de aproximadamente 1,5 horas.

Los datos provienen del dataset `bs-lang-mt-enbs-v01`, derivado de OPUS-100 `bs-en` (895.000 pares tras limpieza, de los que se usaron 60.000). Las pérdidas reportadas fueron 1,02 en entrenamiento y 1,10 en validación (brecha de 0,08, sin sobreajuste aparente). El entrenamiento no incluye RLHF ni DPO: es un ajuste supervisado puro de traducción.

## Capacidades

- Traducción bidireccional inglés→bosnio y bosnio→inglés con salida en ijekavica.
- Generación de texto conversacional a través del chat template del modelo base.
- Integración con `apply_chat_template` y soporte del procesador multimodal del base (`AutoProcessor`, `AutoModelForImageTextToText`), aunque el adaptador no está entrenado para tareas de visión.
- Requiere desactivar el modo razonamiento (`enable_thinking=False`) en la plantilla de chat: sin ello, el modelo razona en inglés en lugar de traducir.
- Requiere cadenas de parada explícitas (`"\nuser\n"`, `"<|im_start|>"`): sin ellas, el modelo continúa inventando turnos de diálogo.
- No dispone de tool calling, function calling ni capacidades de agente documentadas; tampoco se documentan capacidades multilingües más allá de bs y en.

## Casos de uso

- Localización de subtítulos y contenido audiovisual: los datos de entrenamiento son mayoritariamente de estilo subtítulo (OPUS-100), que es precisamente el dominio en el que el adaptador rinde mejor; se usaría para traducir líneas de diálogo en inglés a bosnio en lote con inferencia determinista (`do_sample=False`).
- Traducción de documentación técnica para equipos de desarrollo en Bosnia y Herzegovina: el adaptador permite mantener en local una pipeline de traducción inglés→bosnio sin salida de datos a APIs externas, aplicando el adaptador sobre Qwen3.5-9B con `device_map="auto"`.
- Normalización de corpus para investigación lingüística: útil para generar traducciones en ijekavica que después se revisan humanamente en la construcción de un conjunto dorado bosnio, línea de trabajo que los propios autores tienen planificada.
- Preprocesado de datos en proyectos de PLN de bajos recursos: el adaptador puede alimentar corpus paralelos sintéticos en inglés/bosnio antes de entrenar otros modelos de la colección BH-Translate.
- Traducción de correos y comunicaciones internas en entornos con soberanía de datos: al ser Apache-2.0 y ejecutarse en hardware propio (incluida una GPU de consumo si se cuantifica el base), encaja en organizaciones que no pueden usar servicios en la nube.
- Evaluación comparativa de enfoques de adaptación: como LoRA r16 sobre un 9B, el adaptador sirve como referencia académica para medir hasta dónde llega el ajuste ligero en un par lingüístico de bajos recursos, aunque los autores advierten de que falta la comparativa frente al base sin adaptar.

## Benchmarks y rendimiento

Evaluación sobre el split de test de OPUS-100 (1.966 segmentos retenidos), medida con modo razonamiento desactivado y truncado de continuación en `\nuser`. Los autores indican que los outputs por segmento y los logs de puntuación no están publicados en el repositorio, por lo que las cifras no son reproducibles desde los ficheros disponibles.

| Dirección | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

Los autores señalan que BLEU no se reporta porque `corpus_bleu` de sacrebleu 2.6.0 devuelve 0,0 incluso con frases idénticas (bug de esa versión). No hay evaluación externa limpia (Flores/Tatoeba) porque esos datasets están restringidos en el Hub. No se han publicado comparativas frente al modelo base en el mismo test.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card usa `dtype=torch.bfloat16` y `device_map="auto"` sobre el modelo base de 9B; con pesos en bf16 el orden de magnitud es de unos 18 GB solo de pesos, más overhead de atención y KV cache según longitud de secuencia (estimación orientativa; no confirmada en la información proporcionada).
- GPU recomendadas: GPUs de datacenter o workstation con al menos 24 GB de VRAM para bf16 (A100 40/80 GB, H100, L40S, RTX 4090/3090 con margen limitado). El entrenamiento se realizó en AMD MI250X (LUMI-G).
- GPU de consumo: puede caber en RTX 4090 o 3090 solo con cuantización del modelo base fusionado; el adaptador por sí solo no resuelve el requisito de memoria.
- Opciones de despliegue: la única vía documentada oficialmente es `transformers` + `peft` con `AutoProcessor` y `AutoModelForImageTextToText` y `trust_remote_code=True`. No hay GGUF ni versión fusionada publicada (los autores mencionan un "merge + Q8" como trabajo futuro), de modo que vLLM, llama.cpp, Ollama o TGI no son utilizables directamente con los artefactos actuales.
- Latencia y throughput: no disponible. Solo se documenta que el entrenamiento de 7.500 pasos sobre 60.000 pares costó aproximadamente 1,5 horas en MI250X.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Distribución | Rendimiento bs-en |
|---|---|---|---|---|---|---|
| BH-Translate-1-9B | 9B (base) + LoRA r16 | No disponible | bs, en | Apache-2.0 | Solo adaptador PEFT | chrF++ 35,5 (en→bs) / 19,3 (bs→en) |
| Qwen/Qwen3.5-9B (base sin adaptar) | 9B | No disponible | Multilingüe (según el base) | Apache-2.0 | Pesos completos | No disponible (comparativa pendiente según los autores) |
| NLLB-200 / M2M-100 | No disponible en la información | No disponible | Multilingüe | No disponible | Pesos completos | No disponible |

No se dispone en la información proporcionada de resultados cifrados de alternativas comparables en el par bs-en, por lo que no es posible establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Solo es un adaptador LoRA: no contiene modelo fusionado ni GGUF, y requiere descargar Qwen/Qwen3.5-9B y cargarlo con `peft`. Cualquier despliegue en producción exige un paso previo de fusión de pesos.
- Sin `enable_thinking=False` el modelo razona en inglés en vez de traducir; sin `stop_strings` sigue generando turnos de diálogo inventados. Ambos parámetros son obligatorios en la práctica.
- El dominio de los datos es principalmente estilo subtítulo (OPUS-100): los textos largos o profesionales rinden peor; los autores lo sitúan como fase 2.
- Las referencias de OPUS-100 son ruidosas (alineamientos incorrectos y ekavica en las referencias en→bs mientras el modelo produce ijekavica), por lo que las métricas publicadas son cotas inferiores y no deben interpretarse como estado del arte.
- Las cifras de evaluación no son reproducibles desde el repositorio: no se han publicado los outputs por segmento ni los logs de puntuación, y el bug de sacrebleu 2.6.0 impide reportar BLEU.
- No existe evaluación externa en conjuntos limpios (Flores, Tatoeba) porque están restringidos en el Hub; el conjunto dorado bosnio está planificado pero no publicado.
- Los datos de entrenamiento tienen licencias mixtas heredadas de los corpus originales de OPUS y están marcados por los autores como de uso solo para investigación, aunque la licencia del modelo y del adaptador sea Apache-2.0. Conviene revisar la dataset card antes de un uso comercial.
- Algunos sitios (GitCode/AtomGit, CSDN) replican el repositorio automáticamente; solo la versión de Hugging Face se actualiza, y las copias pueden carecer de correcciones como la del tokenizer del 5 de diciembre de 2026.
- No hay evidencia publicada de evaluación de sesgos ni de comportamiento fuera del dominio de traducción.
- Riesgo de alucinación en continuaciones si no se aplican las cadenas de parada; el modelo puede generar contenido plausible no presente en el texto fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
