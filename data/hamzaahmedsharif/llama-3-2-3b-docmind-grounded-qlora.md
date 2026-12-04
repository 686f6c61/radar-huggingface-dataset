# HamzaAhmedSharif/Llama-3.2-3B-DocMind-Grounded-QLoRA

## Resumen

DocMind-FT es un adaptador QLoRA sobre `meta-llama/Llama-3.2-3B-Instruct` (revision `0cb88a4f764b7a12671c53f0838cd831a0843b95`), desarrollado por HamzaAhmedSharif dentro del denominado Project 8 (DocMind). Su objetivo concreto es la respuesta a preguntas sobre articulos cientificos con citas verificables y abstención calibrada: el modelo debe responder solo cuando el contexto lo respalda y declinar cuando la respuesta no esta en el documento. No es un modelo de chat general, sino un fine-tune de investigacion sobre el corpus QASPER.

El entrenamiento emplea LoRA con r=16, alpha=32, dropout 0.05 sobre las proyecciones q/k/v/o/gate/up/down, durante 2 epocas (180 pasos, acumulacion de gradiente 16) sobre 1.318 filas con corte de 2.560 tokens. El adaptador se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License y requiere cargar el modelo base por separado.

Su relevancia es metodologica: el autor publica una evaluacion pre-registrada con hipotesis (HY1-HY6) y documenta tanto los resultados favorables como los refutados, incluido un fallo de fidelidad de despliegue en Ollama causado por la perdida silenciosa de metadatos RoPE en el importador de safetensors. Es un caso de estudio util sobre los limites reales de un fine-tune pequeno para RAG con citas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre modelo base |
| Parametros totales | 3B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.560 tokens (corte de entrenamiento); contexto nativo del base Llama 3.2 3B: no disponible en la informacion |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; despliegue verificado en q8_0 (GGUF) y adaptador HF sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License); codigo del proyecto MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF via conversion a Ollama |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) sobre Llama 3.2 3B Instruct, un transformer decoder-only de Meta. El adaptador modifica las proyecciones de atencion (q, k, v, o) y las del MLP (gate, up, down) con rango 16 y alpha 32. El entrenamiento se realizo en 4-bit (QLoRA) con 2 epocas, 180 pasos y acumulacion de gradiente 16, sobre 1.318 filas derivadas de QASPER con etiquetas generadas por un modelo profesor. El corte de 2.560 tokens obligo a descartar 126 de las 1.444 filas originales tras un fallo de memoria (OOM) en una GPU de 8 GB con el corte de 2.816.

La innovacion principal no esta en la arquitectura sino en el diseno de evaluacion: hipotesis pre-registradas, conjuntos de test sellados (Q-TEST de 400 ejemplos, HOLD de 96, PAPER16 de 16) y metricas especificas de grounding (citation_valid_share, citation_support, abstain_acc, over_refusal). El dataset de entrenamiento se publica con hash SHA-256 (`e50b1ca7e7c18932bbbd0f1593cc722f9561952afd23d963adb04fcd0d3584da`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de respuestas extractivas sobre articulos cientificos con citas a fragmentos del contexto.
- Abstención calibrada: el modelo declina responder cuando la respuesta no figura en el documento.
- Cumplimiento de formato estricto: format_valid de 0.9975 en Q-TEST y 1.0 en HOLD y PAPER16.
- Validacion de citas: citation_valid_share de 1.000 en los tres conjuntos evaluados.
- Razonamiento limitado al dominio cientifico; no se reportan capacidades de codigo, matematicas ni vision.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- Revision asistida de literatura cientifica: dado un paper y una pregunta, el modelo devuelve una respuesta con cita al fragmento que la respalda, lo que permite verificar la afirmacion manualmente. Adecuado por su citation_valid_share de 1.000.
- Sistemas RAG con control de abstención: integrado en un pipeline de recuperacion, el modelo puede rechazar responder cuando los fragmentos recuperados no contienen la respuesta, reduciendo alucinaciones en dominios de alto riesgo documental.
- Extraccion de hechos clave de articulos: en la evaluacion PAPER16 alcanzo keyfact_cov de 0.769, util para resumenes estructurados de secciones concretas.
- Prototipado de asistentes documentales en investigacion: con 3B parametros y cuantizacion 4-bit cabe en GPUs de consumo, lo que facilita experimentacion academica.
- Evaluacion de pipelines de grounding: sirve como referencia para medir la calidad de citas de un sistema mayor, gracias a sus metricas publicadas y conjuntos de test definidos.
- Demostracion docente de calibracion de abstención: el autor documenta el proceso completo, incluidas hipotesis refutadas, lo que lo hace util como material formativo sobre evaluacion rigurosa.

## Benchmarks y rendimiento

| Conjunto | answer_f1 | format_valid | citation_valid_share | citation_support | abstain_acc | over_refusal | keyfact_cov |
|---|---|---|---|---|---|---|---|
| Q-TEST (400) | 0.338 | 0.9975 | 1.000 | 0.643 | 0.636 (14/22) | 0.140 | no disponible |
| HOLD (96) | no disponible | 1.0 | 1.0 | 0.675 | 1.0 (12/12) | 0.068 | 0.671 (B1 0.706, B0 0.776) |
| PAPER16 (16) | no disponible | 1.0 | 1.0 | 0.583 | 1.0 (4/4) | 0.0 | 0.769 (B1 0.769, B0 0.846) |

Resultados de hipotesis: HY1 confirmada (puertas de formato y cita), HY2 refutada (mejora de answer_f1 de +0.027, por debajo del umbral de 0.05), HY3 refutada (over_refusal 0.140 por encima del limite de 0.1), HY4 refutada (keyfact_cov no supera al baseline de prompting), HY5 confirmada (sin regresion en ARC-Easy). En la ruta de servicio exploratoria, 23/26 hechos clave de PAPER16 frente a 21/26 del modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada: el entrenamiento se realizo en una GPU de 8 GB con QLoRA 4-bit; la inferencia del adaptador con el base en 4-bit requiere aproximadamente 3-4 GB, y en q8_0 alrededor de 4-5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para cuantizacion 4-bit u 8-bit; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers + PEFT (referencia), llama.cpp y Ollama (verificado en q8_0 tras corregir los metadatos RoPE), vLLM y TGI no documentados en la informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de despliegue: la conversion a GGUF con el importador de Ollama puede perder `rope_theta` y `rope_scaling` (ubicados bajo `rope_parameters` en configuraciones recientes de transformers), lo que degrada gravemente el rendimiento en prompts largos; es necesario parchear la configuracion fusionada antes de reconstruir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocMind-FT (este) | 3B (adaptador LoRA) | 2.560 tokens de entrenamiento | QA cientifico con citas y abstención | llama3.2 | Hugging Face (29 descargas) |
| Llama 3.2 3B Instruct (base) | 3B | contexto nativo de Llama 3.2 3B: no disponible en la informacion | Chat general | llama3.2 | Hugging Face |
| Baseline de prompting B1 (referencia del autor) | 3B | mismo que el base | Prompting sin fine-tune | llama3.2 | no aplica (metodologia) |

En los conjuntos evaluados, el fine-tune mejora el formato y la validez de citas frente al base, pero no supera al baseline de prompting en cobertura de hechos clave (HOLD: 0.671 frente a 0.706; PAPER16: 0.769 frente a 0.769) y presenta mayor tasa de sobrerrechazo. No se dispone de comparacion con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre QASPER (articulos cientificos); no generaliza a otros dominios ni a conocimiento general.
- La abstención esta calibrada sobre la distribucion de entrenamiento; el over_refusal en Q-TEST es 0.140, por encima del limite pre-registrado de 0.1.
- Las ganancias de answer_f1 sobre el baseline de prompting son marginales (+0.027 en Q-TEST), por debajo del umbral de significancia fijado por el autor.
- Las etiquetas del profesor presentan una tasa de defecto de cita medida de 0.278 en items respondibles (22 de 79 auditados citan un fragmento que no respalda completamente la afirmacion).
- El corte de 2.560 tokens descarto respuestas mas largas y extractivas: las respuestas descartadas promedian 40,7 palabras frente a 35,6 de las conservadas (+14,2%).
- El despliegue en Ollama no reprodujo fielmente el adaptador hasta aplicar un parche post-hoc de metadatos RoPE; la hipotesis HY6 queda refutada tal como se presento.
- Licencia Llama 3.2 Community License: uso comercial sujeto a los terminos de Meta; los datos derivados de QASPER se usan bajo su licencia para investigacion.
- Riesgo de alucinacion no eliminado: citation_support de 0.643 en Q-TEST implica que una parte sustancial de las citas no respalda plenamente la respuesta.
- Solo soporta ingles.

## Enlaces

- Hugging Face: https://huggingface.co/HamzaAhmedSharif/Llama-3.2-3B-DocMind-Grounded-QLoRA
- Repositorio del proyecto (codigo, datos de entrenamiento y evaluacion): https://github.com/HamzaAhmedSharif/Project-8-DocMind-FineTune
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset QASPER: https://huggingface.co/datasets/allenai/qasper
