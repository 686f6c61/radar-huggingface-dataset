# muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA

## Resumen

Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA es un adaptador LoRA de bajo rango (`r=16`, `alpha=32`) publicado por el usuario muslimanim sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador no modifica los pesos completos del modelo: se distribuye como un repositorio PEFT de 0,1 GB con pesos en safetensors, pensado para cargarse sobre el modelo base en lugar de sustituirlo.

El problema que aborda es muy concreto: los bucles de auto-repeticion durante la fase de razonamiento de los modelos con modo de pensamiento, en particular en tareas de generacion de codigo. El adaptador se ha entrenado con SimPO (Simple Preference Optimization) normalizado por longitud para que el modelo cierre la etiqueta think de forma temprana y emita directamente el codigo final o la llamada a herramienta en XML, sin volver a redactar borradores una y otra vez.

Su relevancia ahora es practica mas que arquitectonica: es un ejemplo de ajuste fino ligero y quirurgico (solo 250 capas de atencion y expertos compartidos, sin tocar `model.visual.*` ni `ple.*`) que permite corregir un fallo de comportamiento en produccion sin reentrenar el modelo completo ni cambiar su licencia. El autor reporta una puerta de evaluacion de 4/4 casos superados sin bucles, con reducciones de consumo de tokens de razonamiento de 900 a 41 tokens en un caso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; modelo base de 35B totales (A3B) |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT, 0,1 GB) |
| Rango LoRA | r=16, alpha=32 |
| Capas adaptadas | 250 capas de atencion y expertos compartidos; `model.visual.*` y `ple.*` sin modificar |
| Metodo de entrenamiento | SimPO normalizado por longitud (beta=2.0-2.5, gamma=1.0, sft_weight=0.5) |
| Optimizador | lr=2e-4 a 3e-5, 18 pasos de optimizacion |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA de rango 16 con alpha 32 aplicado sobre 250 capas del modelo base Qwen4-35B-A3B, concretamente las capas de atencion del lenguaje y los expertos compartidos. Las capas visuales (`model.visual.*`) y las de embeddings posicionales (`ple.*`) quedan intactas, lo que indica que el ajuste se centra exclusivamente en el comportamiento de razonamiento textual y no en la percepcion multimodal.

El entrenamiento emplea SimPO, una variante de optimizacion de preferencias sin modelo de recompensa, con normalizacion por longitud, beta entre 2.0 y 2.5, gamma de 1.0 y un peso de SFT de 0.5. Se ejecutaron 18 pasos de optimizacion con una tasa de aprendizaje que decae de 2e-4 a 3e-5. El objetivo declarado es que el modelo cierre la etiqueta think de forma concisa y emita de inmediato el codigo final o el XML de llamada a herramienta, evitando el comportamiento de re-redaccion y bucle observado en el modelo base Fable5. La puerta de evaluacion con `reasoning_effort="high"` reporta 4/4 casos superados sin bucles, incluyendo una reduccion de 900 tokens de razonamiento en bucle a 41 tokens en un script `csv2json.py`, y 61 tokens en un script de rotacion de logs de Bash no visto durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento con cierre temprano de la etiqueta think.
- Generacion de codigo en Python, Bash y servicios FastAPI, segun los casos de evaluacion reportados.
- Emision directa de XML de llamada a herramienta (`<tool_call>`) tras el razonamiento.
- Mitigacion de bucles de auto-repeticion y de redaccion repetida de borradores de codigo.
- Capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de codigo en produccion con control de coste de tokens: el adaptador reduce el razonamiento superfluo en tareas de scripting, lo que abarata la inferencia en pipelines de generacion de codigo donde cada token de pensamiento cuenta.
- Integracion en agentes con tool calling: al emitir el XML de llamada a herramienta de forma inmediata tras cerrar la etiqueta think, encaja en flujos de agentes multi-paso que requieren respuestas deterministas y sin reintentos.
- Automatizacion de scripts de administracion de sistemas: los casos evaluados incluyen rotacion de logs en Bash y scripts de conversion CSV a JSON, tareas tipicas de operaciones que el adaptador resuelve sin bucles.
- Servicios web generados automaticamente: el caso de evaluacion de un servicio FastAPI sugiere su uso en scaffolding de APIs y microservicios a partir de especificaciones.
- Evaluacion de tecnicas de alineacion ligera: util como referencia para investigadores que estudian SimPO con normalizacion por longitud aplicado a fallos de comportamiento concretos en modelos MoE.
- Despliegue sobre el modelo base en entornos con VRAM limitada: al ser un adaptador de 0,1 GB, se puede cargar y descargar dinamicamente sobre una unica instancia del modelo base compartida entre varias tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor reporta unicamente una puerta de evaluacion cualitativa con `reasoning_effort="high"`:

| Caso de evaluacion | Resultado | Tokens de razonamiento |
|---|---|---|
| `csv2json.py` | Superado, 0 bucles | 41 (frente a 900 en bucle sin cerrar) |
| Script de rotacion de logs en Bash (no visto) | Superado | 61 |
| Servicio FastAPI (no visto) | Superado | No disponible |
| Llamada a herramienta `write_file` (no vista) | Superado | No disponible |

No hay datos comparativos con el modelo base sin adaptador ni con otros adaptadores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; el despliegue del modelo base puede hacerse con las herramientas habituales del ecosistema Qwen (vLLM, llama.cpp, Ollama, TGI), aunque ninguna se menciona explicitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador esta entrenado para un comportamiento muy especifico (evitar bucles en la etiqueta think); puede degradar el rendimiento en tareas que requieran razonamiento largo y exploratorio.
- El autor no documenta sesgos conocidos ni tasas de alucinacion.
- No se especifican los idiomas soportados; se asume la cobertura del modelo base, pero no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- La evaluacion reportada es de solo 4 casos, insuficiente para garantizar que la mitigacion de bucles generalice a otras tareas y dominios.
- El adaptador no modifica las capas visuales ni las de embeddings posicionales, por lo que su efecto sobre tareas multimodales es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
