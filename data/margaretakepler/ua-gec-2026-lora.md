# margaretakepler/ua-gec-2026-lora

## Resumen
`margaretakepler/ua-gec-2026-lora` es un adaptador LoRA para corrección gramatical de ucraniano (GEC, *grammatical error correction*) construido sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0. Lo publica el usuario margaretakepler y se entrenó para la competición de Kaggle "Ukrainian Grammatical Error Correction MSc 2026" (tarea de la UCU). Su función es recibir un documento en ucraniano y devolver la versión completa corregida, no solo una lista de errores.

El adaptador tiene rango efectivo 128 (media exacta de dos LoRA de r=64 entrenados con semillas distintas), se aplica sobre todas las proyecciones de atención y MLP del modelo base y se entrenó durante 2 épocas con learning rate 2e-4 y decodificación greedy. El repositorio ocupa 1,3 GB y contiene pesos en formato safetensors gestionados con la librería PEFT.

El autor lo marca explícitamente como **candidato y no modelo final**: será reemplazado en el mismo repositorio cuando se elija el modelo definitivo. Es relevante como ejemplo de adaptación eficiente (PEFT/LoRA) de un modelo de 4,3B parámetros a una tarea lingüística muy específica con recursos limitados, y porque publica métricas de validación en dos conjuntos distintos (UA-GEC y OmniGEC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4,3B en el modelo base; el adaptador LoRA tiene rango efectivo 128 sobre todas las proyecciones de atención y MLP (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia descritos en bf16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0 (revisión `d412311be458242624cf1206c0679fa2fd0defdb`), un modelo de 4,3B parámetros de la familia Gemma 3 en su variante instruct. La configuración LoRA usa r=128, alpha=128 y cubre todas las proyecciones de atención y MLP. Este rango 128 resulta de concatenar dos adaptadores de r=64 entrenados con la misma receta y semillas diferentes (`mamaylm-4b-ep2-r64` y `mamaylm-4b-ep2-r64-seed7`), promediando sus pesos; sigue siendo un único adaptador sobre un único modelo base.

El entrenamiento se realizó sobre el split de entrenamiento de UA-GEC de la competición (`train.csv`), durante 2 épocas, con learning rate 0,0002, scheduler coseno y función de pérdida calculada únicamente sobre la corrección (no sobre el texto de entrada). La decodificación en inferencia es greedy. No se mencionan datos de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible.

## Capacidades
- Corrección gramatical completa de documentos en ucraniano: devuelve el texto íntegro corregido, no una lista de ediciones.
- Detección y corrección implícita de errores ortográficos, morfológicos y sintácticos propios de la tarea GEC.
- Salida en formato documento completo, adecuada para pipelines de post-edición.
- Soporte multilingüe: limitado al ucraniano según la model card (`language: [uk]`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Corrección automática de textos académicos en ucraniano: el adaptador devuelve el documento completo corregido, lo que permite integrarlo en flujos de revisión de tesis o artículos sin post-procesado adicional.
- Post-edición de traducciones automáticas al ucraniano: al recibir texto generado por un sistema de traducción, corrige errores de concordancia y morfología antes de la publicación.
- Normalización de contenidos generados por usuarios en plataformas ucranianas: foros, comentarios o formularios donde los errores tipográficos y gramaticales son frecuentes.
- Evaluación comparativa de sistemas GEC: el adaptador sirve como línea base reproducible con métricas publicadas (F1 a nivel de edición) en UA-GEC y OmniGEC.
- Investigación en adaptación eficiente con PEFT: ejemplo documentado de LoRA de rango concatenado (promedio de dos adaptadores) sobre un modelo de 4,3B para una tarea lingüística concreta.
- Generación de datos de entrenamiento para correctores: al producir versiones corregidas de documentos, puede usarse para construir pares (texto con errores, texto corregido) en ucraniano.
- Despliegue en entornos con GPU de gama media: requiere aproximadamente 12 GB de VRAM libres en bf16 con batch size 8, lo que permite ejecutarlo en GPUs consumer de gama alta (por ejemplo, RTX 4090) reduciendo el batch size.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor (F1 a nivel de edición, métrica de la competición):

| Conjunto | F1 | Precisión | Recall |
|---|---:|---:|---:|
| val (150 documentos UA-GEC estratificados) | 62,7 | 71,2 | 56,0 |
| val_omni (100 documentos OmniGEC) | 37,7 | 56,0 | 28,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 12 GB libres para inferencia en bf16 con batch size 8 (modelo base de 4,3B más el adaptador LoRA); el autor indica que se puede reducir el batch size para necesitar menos memoria.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de ~12 GB en bf16, encajan GPUs con 16 GB o más (RTX 4080/4090, A10, L4, A100, H100). En GPUs de 8-12 GB sería necesario reducir el batch size o cuantizar el modelo base (no documentado).
- Cabe en GPU consumer: sí, en GPUs de gama alta con al menos 16 GB de VRAM (por ejemplo, RTX 4090) usando batch size reducido.
- Opciones de despliegue: el autor proporciona un script `predict.py` que lee `gec_config.json` del repositorio del adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GEC ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| margaretakepler/ua-gec-2026-lora (este) | 4,3B base + LoRA r=128 | no disponible | F1 62,7 en val UA-GEC; 37,7 en val_omni | no disponible | Hugging Face (candidato, no final) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4,3B | no disponible | no disponible (modelo base, no específico de GEC) | no disponible | Hugging Face |
| Otros sistemas GEC para ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Estado de candidato: el autor advierte que este adaptador **no es el modelo final** y será reemplazado en el mismo repositorio; no es adecuado como dependencia estable en producción.
- Degradación fuera de dominio: el F1 cae de 62,7 en el conjunto de validación UA-GEC a 37,7 en OmniGEC, lo que indica menor generalización a textos fuera de la distribución de entrenamiento.
- Alcance lingüístico restringido: entrenado y evaluado únicamente en ucraniano; no hay garantías de comportamiento en otros idiomas.
- Licencia no especificada: no se indica la licencia del adaptador ni se detallan las restricciones heredadas del modelo base (Gemma 3 tiene su propia licencia de uso), por lo que el uso comercial requiere verificación previa.
- Riesgo de alucinación y de sobrecorrección: al devolver el documento completo corregido, el modelo puede introducir cambios no justificados en el texto original; la métrica de precisión (71,2 en val) sugiere que aproximadamente un 29% de las ediciones propuestas no coinciden con la referencia.
- Decodificación greedy fija: no se documentan estrategias alternativas de muestreo ni ajustes de temperatura.
- Sin información sobre longitud máxima de contexto: no se puede garantizar el comportamiento con documentos largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación externa de la comunidad.

## Enlaces
- Repositorio del adaptador en Hugging Face: https://huggingface.co/margaretakepler/ua-gec-2026-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Revisión del modelo base usada en el entrenamiento: `d412311be458242624cf1206c0679fa2fd0defdb`
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la búsqueda web proporcionada.
