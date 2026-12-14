# huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged es un modelo derivado de Qwen/Qwen4-35B-A3B, desarrollado por huihui-ai, que fusiona dos LoRA sobre el modelo base: una orientada a corregir la intrusion aleatoria de ingles en las respuestas (Multilingual-Fix-LoRA, de LPFchan) y otra orientada al estilo conversacional chino (ZhStyle-LoRA, de komeijishiki). El objetivo declarado es resolver el problema de que el modelo base intercala palabras en ingles en medio de prosa en chino, especialmente en dialogos multi-turno largos.

El modelo mantiene la arquitectura MoE del Qwen4-35B-A3B original (etiqueta `qwen4_moe`) y su pipeline multimodal image-text-to-text, por lo que conserva las capacidades de vision del modelo base. Segun la model card, solo se modificaron el `lm_head` y un conjunto acotado de parametros (proyecciones de atencion lineal y self-attention, `mlp.gate` y las proyecciones del shared expert); la parte de expertos no fue alterada.

Es relevante para quienes despliegan Qwen4 en produccion con audiencias chinas y necesitan estabilidad linguistica en conversaciones largas: la evaluacion comunitaria reportada muestra cero fugas de ingles en prosa en pruebas de 25, 10 y 200 turnos, frente a una fuga en 1 de 25 turnos en el modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con atencion lineal y self-attention; multimodal image-text-to-text |
| Parametros totales | no disponible (el nombre sugiere 35B, dato sin verificar) |
| Parametros activos | no disponible (el nombre sugiere A3B, dato sin verificar) |
| Longitud de contexto | hasta 262144 tokens configurado en la prueba comunitaria; contexto alcanzado ~55.8K en test de 200 turnos |
| Tipos de cuantizacion | no disponible en la model card; se reporta una conversion a NVFP4 via Basalt en la evaluacion comunitaria |
| Idiomas soportados | no disponible oficialmente; orientado a chino (estilo ZhStyle) con correccion de intrusion de ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con atencion lineal combinada con self-attention y capacidades multimodales (image-text-to-text). Sobre ese base se aplicaron dos LoRA y se fusionaron en los pesos: `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, destinada a evitar la intrusion de ingles, y `komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA`, orientada al estilo conversacional en chino. La model card indica explicitamente que no es un modelo abliterated.

Segun la nota del autor, solo se modificaron el `lm_head` y los parametros por debajo de el: `linear_attn.out_proj`, las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj` de self-attention, `mlp.gate`, y `mlp.shared_expert.down_proj`, `gate_proj` y `up_proj`. La parte de expertos del MoE no fue modificada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las LoRA fusionadas.

## Capacidades

- Generacion de texto conversacional en chino con estilo controlado (ZhStyle), orientado a dialogos multi-turno.
- Mitigacion de intrusion de palabras en ingles en prosa china, con cero fugas reportadas en las pruebas comunitarias.
- Capacidades multimodales image-text-to-text heredadas del modelo base Qwen4-35B-A3B.
- Modo thinking habilitado en las pruebas (etiquetas think), con gestion de fugas de dichas etiquetas.
- Razonamiento multi-turno sostenido: la prueba comunitaria alcanzo 200 turnos y ~55.8K tokens de contexto sin fugas de ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaria del base, sin confirmar).
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y dialogos multi-turno en chino: el modelo esta disenado para mantener estilo y evitar fugas de ingles en conversaciones largas, como demuestran las pruebas de 25, 10 y 200 turnos con cero intrusiones en prosa.
- Atencion al cliente en chino: la ventana de contexto de hasta 262144 tokens permite gestionar historiales extensos de conversacion sin perder coherencia linguistica.
- Asistentes conversacionales con vision: al conservar el pipeline image-text-to-text, puede procesar imagenes junto con texto en aplicaciones de soporte o analisis de documentos.
- Generacion de contenido narrativo y ficcion en chino: el estilo ZhStyle y la reduccion de em-dashes (-59% en Case 1) mejoran la naturalidad de la prosa.
- Chatbots con modo thinking: util para tareas que requieren razonamiento explicito manteniendo la respuesta final en chino limpio, con gestion de etiquetas think.
- Evaluacion de robustez linguistica: sirve como referencia para comparar la estabilidad de idioma frente al Qwen4-35B-A3B oficial en pruebas reproducibles.
- Despliegue en entornos con cuantizacion agresiva: se ha probado una conversion a NVFP4 via Basalt, lo que sugiere viabilidad en infraestructura con memoria limitada (sin datos oficiales de VRAM).

## Benchmarks y rendimiento

Los datos disponibles son pruebas comunitarias de estabilidad linguistica, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no disponibles).

| Benchmark | Modelo | Turnos / contexto | Fugas de ingles (prosa) | Fugas de etiqueta think | Fugas de alfabeto extranjero | Em-dashes |
|---|---|---|---|---|---|---|
| Case 1: RP diario en chino | Qwen4-35B-A3B oficial | 25 turnos | 1 turno (`tea`, `percent`) | 0 / 25 | 0 / 25 | 29 |
| Case 1: RP diario en chino | ZhStyle-MLFix-Merged | 25 turnos | 0 / 25 | 0 / 25 | 0 / 25 | 12 (-59%) |
| Case 2: RP multi-personaje | ZhStyle-MLFix-Merged | 10 turnos | 0 / 10 | 0 / 10 | 0 / 10 | 3 |
| Test comunitario de 200 turnos | ZhStyle-MLFix-Merged | 200 turnos (~55.8K ctx) | 0 / 200 | 4 / 200 | 0 / 200 | 163 (0.81/turno) |

Las pruebas fueron ejecutadas por @ShaoYang1537 con temperature=1.0, top_p=0.95, top_k=20 y thinking habilitado, sobre una conversion NVFP4 via Basalt. No fueron re-ejecutadas por el mantenedor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 113.7 GB, lo que orienta sobre el espacio en disco necesario para los pesos en el formato publicado, pero no se debe inferir VRAM a partir de ese dato.
- GPU recomendadas: no disponible. Por el tamano del repo y la arquitectura MoE, el despliegue en precision completa requiere infraestructura multi-GPU de centro de datos; sin cifras confirmadas.
- Cabe en GPU consumer: no confirmado. La prueba comunitaria con cuantizacion NVFP4 sugiere que una version cuantizada podria ejecutarse en hardware mas modesto, pero no se aportan especificaciones.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`, `trust_remote_code=True`, bfloat16 y `device_map="auto"`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | no disponible (nombre sugiere 35B/A3B) | hasta 262144 configurado | Fusion de LoRA para estilo chino y correccion multilingue | apache-2.0 | Hugging Face (261 descargas, 8 likes) |
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre sugiere 35B/A3B) | no disponible | Modelo base multimodal MoE | no disponible en la informacion | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | no disponible | no disponible | Variante abliterated del mismo base | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks academicos para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks presentados son pruebas comunitarias autoinformadas, no verificadas por el mantenedor ni por un tercero independiente; deben tomarse como indicios, no como resultados certificados.
- La prueba de 200 turnos no incluye el script completo en el repositorio, lo que limita su reproducibilidad.
- Persisten 4 fugas de etiqueta think en 200 turnos y 163 em-dashes en esa misma prueba, por lo que el control de formato no es perfecto.
- El modelo esta orientado al chino; su comportamiento en otros idiomas no esta documentado y podria degradarse respecto al base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se hereda el del modelo base.
- Sesgos conocidos: no documentados en la model card.
- Solo se modificaron `lm_head` y un subconjunto de parametros; los expertos no se ajustaron, por lo que las capacidades de conocimiento del base se mantienen y sus limitaciones tambien.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las LoRA fusionadas antes de produccion.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del nombre ni del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ZhStyle: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Discusion del test de 200 turnos: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged/discussions/1
- Ejemplos de dialogos multi-turno: examples/zh_multi_turn_examples.md (en el repositorio del modelo)
- Variante abliterated relacionada: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
