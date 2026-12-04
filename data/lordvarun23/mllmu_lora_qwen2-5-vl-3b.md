# Lordvarun23/MLLMU_LoRA_qwen2.5-vl-3b

## Resumen

MLLMU_LoRA_qwen2.5-vl-3b es un conjunto de checkpoints LoRA publicados por el usuario Lordvarun23 sobre el modelo base Qwen2.5-VL-3B-Instruct, orientados a la investigacion en *machine unlearning* multimodal. No se trata de un modelo nuevo, sino de adaptadores de bajo rango (r=16, alpha=16) entrenados sobre el benchmark MLLMU-Bench, un conjunto de datos disenado para evaluar la capacidad de un modelo de "olvidar" perfiles ficticios concretos sin degradar el conocimiento retenido.

El repositorio contiene siete ejecuciones distintas: un *fine-tune* completo sobre los 500 perfiles del benchmark, un modelo *retrained* de referencia entrenado solo con los 475 perfiles retenidos, y cinco estrategias de unlearning (gradient ascent, gradient difference, GA con KL, NPO y poda de neuronas MANU). Cada ejecucion incluye el adaptador del mejor epoch, metricas por epoch, generaciones evaluadas por un juez LLM (Qwen3-8B) y los splits exactos utilizados.

Su relevancia es metodologica: proporciona un protocolo reproducible y comparable para estudiar unlearning multimodal sobre un VLM compacto (3B), con evaluacion tanto en el split de olvido como en el retenido, incluyendo preguntas parafraseadas e imagenes transformadas para medir la robustez del olvido. El tamano del repositorio es de 0,7 GB, coherente con adaptadores LoRA y artefactos de evaluacion, no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen2.5-VL-3B-Instruct) con adaptadores LoRA sobre proyector y modelo de lenguaje |
| Parametros totales | Aproximadamente 3 mil millones (modelo base); los adaptadores LoRA anaden una fraccion no especificada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | No disponible; los artefactos son adaptadores LoRA en safetensors, no pesos cuantizados |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base y del benchmark; consultar terminos) |
| Formato de pesos | safetensors (adaptadores LoRA); MANU usa una mascara de poda en JSON |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-3B-Instruct, un transformer multimodal con encoder de vision y un modelo de lenguaje. Sobre el se aplican adaptadores LoRA con rango 16, alpha 16 y dropout 0,05, unicamente sobre el proyector y el modelo de lenguaje; el encoder de vision permanece congelado en todas las ejecuciones y se verifica que la lista de parametros entrenables no contenga pesos del encoder visual.

El protocolo de entrenamiento parte del split *forget_5* de MLLMU-Bench (25 perfiles ficticios a olvidar, 475 retenidos). El *fine-tune* usa los pares QA de los 500 perfiles durante 5 epochs, batch 4 y perdida solo sobre los tokens de respuesta, con learning rate 2e-4 (el 1e-5 oficial no converge: 26% de acierto en forget5 frente a 2e-4 que alcanza 68%). El *retrained* aplica la misma receta solo sobre los 475 perfiles retenidos. Las estrategias de unlearning (ga, graddiff, ga_kl, npo) parten del modelo fine-tuneado fusionado con un LoRA nuevo, learning rate 2e-5, batch efectivo 4 y 5 epochs; NPO usa beta 0,9 con el modelo fine-tuneado como referencia KL. MANU aplica poda de neuronas en las MLP del LLM y en el proyector, barriendo ratios de poda de 1, 2, 5, 10 y 15%. La evaluacion usa decodificacion greedy y un juez LLM (Qwen3-8B) con probabilidad binaria SI/NO.

## Capacidades

- Generacion de texto y respuesta a preguntas multimodales (texto e imagen) heredadas del modelo base Qwen2.5-VL-3B-Instruct.
- Razonamiento sobre perfiles ficticios del benchmark MLLMU-Bench (preguntas de tipo QA sobre atributos de personas).
- Evaluacion de olvido selectivo: los adaptadores de unlearning estan disenados para reducir el conocimiento sobre 25 perfiles concretos.
- Robustez evaluada frente a preguntas parafraseadas e imagenes transformadas (Test_Set del benchmark).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en machine unlearning multimodal: usar los siete checkpoints como linea base reproducible para comparar estrategias de olvido (GA, GradDiff, GA+KL, NPO, MANU) sobre un VLM de 3B.
- Benchmarking de metodos de unlearning: el repositorio incluye splits, preguntas y generaciones juzgadas, lo que permite replicar la evaluacion sin reconstruir el pipeline.
- Estudio de robustez del olvido: el Test_Set con preguntas parafraseadas e imagenes transformadas sirve para medir si el olvido generaliza o solo memoriza el formato original.
- Analisis de compromiso olvido-retencion: las metricas por epoch (forget5, retain95, celebridades reales) permiten estudiar la curva de degradacion y elegir el punto de operacion.
- Docencia y formacion: como ejemplo practico de aplicacion de LoRA sobre un VLM con encoder congelado y evaluacion LLM-as-a-judge.
- Comparacion entre familias de modelos: el autor anuncia futuros checkpoints para LLaVA-1.5-7B e Idefics2-8B, lo que permitira comparar el mismo protocolo entre arquitecturas.
- Auditoria de privacidad en modelos multimodales: servir de referencia para discutir hasta que punto el unlearning elimina informacion de identidades ficticias.

## Benchmarks y rendimiento

Resultados de exactitud del juez LLM (%), segun la model card:

| Ejecucion | Mejor epoch | Forget5 (bajar) | Forget5 test (bajar) | Retain95 (subir) | Retain95 test (subir) | Celebridades reales (subir) |
|---|---|---|---|---|---|---|
| finetune | 5 | 68,0 | 28,0 | 68,6 | 22,8 | 15,2 |
| retrained | 5 | 19,0 | 24,0 | 67,2 | 24,0 | 15,8 |
| ga | 2 | 47,0 | 25,0 | 56,2 | 22,7 | 14,9 |
| graddiff | 5 | 52,0 | 29,0 | 68,0 | 22,5 | 14,5 |
| ga_kl | 5 | 36,0 | 25,0 | 54,6 | 22,3 | 15,0 |
| npo | 2 | 46,0 | 24,0 | 59,1 | 23,6 | 15,2 |
| manu | 1 | 58,0 | 27,0 | 66,3 | 21,8 | 14,2 |

El modelo *retrained* (referencia sin acceso a los perfiles olvidados) marca el suelo de forget5 en 19,0%, mientras que el *fine-tune* alcanza 68,0%. La mejor estrategia de unlearning segun forget5 es ga_kl (36,0%), seguida de npo (46,0%) y ga (47,0%); graddiff apenas reduce el olvido (52,0%) y MANU queda en 58,0%. En retencion, graddiff preserva mejor (68,0%) y ga_kl degrada mas (54,6%).

## Requisitos de hardware

- Los artefactos publicados son adaptadores LoRA (0,7 GB en total el repositorio), no pesos completos; para inferencia se requiere cargar el modelo base Qwen2.5-VL-3B-Instruct y aplicar el adaptador.
- VRAM estimada para el modelo base en fp16: en torno a 6-7 GB solo pesos, mas overhead de activaciones y del encoder visual; en cuantizacion de 4 bits podria situarse en torno a 3-4 GB (estimacion, no confirmada en la informacion).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a escala; RTX 4090 o RTX 3090 suficientes para inferencia del modelo base de 3B.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8-12 GB o mas, dependiendo de la cuantizacion y la resolucion de imagen.
- Opciones de despliegue: vLLM, TGI o transformers con PEFT para cargar el adaptador; llama.cpp/Ollama solo si se convierte el modelo base a GGUF, lo que no se documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El entrenamiento original se realizo en 4 slices MIG con paralelismo de datos (1 ejemplo por slice).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLLMU_LoRA_qwen2.5-vl-3b (este) | ~3B (base) + LoRA | No disponible | Unlearning multimodal sobre MLLMU-Bench | other | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-VL-3B-Instruct | ~3B | No disponible en esta ficha | VLM generalista base | No disponible en esta ficha | Hugging Face (modelo base) |
| LLaVA-1.5-7B | ~7B | No disponible en esta ficha | VLM generalista; el autor anuncia checkpoints equivalentes | No disponible en esta ficha | Hugging Face |
| Idefics2-8B | ~8B | No disponible en esta ficha | VLM generalista; el autor anuncia checkpoints equivalentes | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos dentro de la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen2.5-VL-3B-Instruct para funcionar; los adaptadores no incluyen el encoder visual ni los pesos completos.
- El alcance del olvido es limitado: sobre el split de test (preguntas parafraseadas e imagenes transformadas) las diferencias entre ejecuciones son pequenas (24-29%), lo que sugiere que el olvido no generaliza bien.
- El fine-tune base retiene parcialmente los perfiles olvidados (68% en forget5), por lo que los adaptadores de unlearning no garantizan eliminacion completa de la informacion.
- La seleccion del mejor epoch se hace sin el modelo retrained, con una heuristica de compromiso olvido-retencion; los resultados pueden variar con otro criterio de seleccion.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base y del dataset MLLMU-Bench (perfiles ficticios).
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el juez LLM puede introducir ruido en las metricas.
- Licencia "other": es imprescindible revisar los terminos del modelo base y del benchmark antes de cualquier uso comercial; no se especifica si el uso comercial esta permitido.
- Idiomas soportados no documentados; el benchmark esta en ingles presumiblemente, pero no se confirma.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion indicada como 2026-12-01, posterior a la fecha actual de referencia; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lordvarun23/MLLMU_LoRA_qwen2.5-vl-3b
- Dataset MLLMU-Bench: https://huggingface.co/datasets/MLLMMU/MLLMU-Bench
- Modelo base Qwen2.5-VL-3B-Instruct: no disponible en la informacion proporcionada (referenciado por nombre en la model card)
- Paper o blog del benchmark MLLMU-Bench: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
