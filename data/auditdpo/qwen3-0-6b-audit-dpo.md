# auditdpo/qwen3-0.6b-audit-dpo

## Resumen

auditdpo/qwen3-0.6b-audit-dpo es un checkpoint afinado con DPO (Direct Preference Optimization) sobre el modelo Qwen3-0.6B, partiendo de un SFT previo del mismo autor (auditdpo/qwen3-0.6b-sft). Lo desarrolla el usuario auditdpo como parte del proyecto de investigacion `audit_dpo` alojado en GitHub, y su interes no reside en la capacidad bruta del modelo (596 millones de parametros) sino en la metodologia de entrenamiento: un pipeline de preferencias con auditoria de etiquetas.

El modelo resuelve un problema concreto de calidad de datos en DPO: los pares de preferencia ruidosos o mal etiquetados degradan el alineamiento. En este caso, los pares del dataset `auditdpo/train` fueron revisados por tres jueces (entre ellos Llama 3.3 70B) y se intercambiaron las etiquetas (chosen/rejected) alli donde los tres jueces coincidian en preferir la respuesta originalmente marcada como rechazada. Es, por tanto, un artefacto de investigacion reproducible (seed 42, hiperparametros y metricas de validacion publicadas) mas que un modelo listo para produccion.

Arquitectura transformer decoder-only de Qwen3 con 596.049.920 parametros, licencia Apache-2.0 y pesos en safetensors. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Qwen3-0.6B denso, ajustado en dos etapas: primero un SFT (checkpoint `auditdpo/qwen3-0.6b-sft` en el commit `110743850a1f64398f941e530b1511172a367d6d`) y despues DPO sobre el dataset `auditdpo/train` (commit `170c3d02551571b22eea2c667e5f73d2b1eb18e0`). El entrenamiento DPO uso 60.679 pares de preferencia, beta 0.01, learning rate 8e-07, batch efectivo 128 y seed 42. La perdida media de entrenamiento DPO fue 0.581236 y la de validacion 0.600522.

La innovacion tecnica esta en la construccion del dataset: los pares se auditaron con tres jueces, incluido Llama 3.3 70B, y se intercambiaron las etiquetas chosen/rejected cuando los tres jueces coincidian en preferir la respuesta rechazada. Segun la model card, ningun texto generado por Llama forma parte de los datos de entrenamiento y los pesos siguen siendo de Qwen3 bajo Apache-2.0. Las metricas de validacion publicadas incluyen reward accuracy de 0.6755, length-normalised accuracy de 0.6715, perplejidad de la respuesta elegida de 4.462031, tasa de descarte de la respuesta elegida de 0.843 y una brecha de precision por verbosidad de 0.102519.

## Capacidades

- Generacion de texto autoregresiva en la linea de Qwen3-0.6B, con el ajuste adicional de preferencias del pipeline audit_dpo.
- Razonamiento basico y respuesta a instrucciones heredados del SFT previo; el checkpoint DPO esta orientado a alinear preferencias, no a anadir capacidades nuevas.
- Generacion de codigo y matematicas basicas: capacidad no verificada en la informacion disponible para este checkpoint concreto.
- Tool calling / function calling: no documentado en la model card; debe asumirse como no garantizado en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este checkpoint. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Investigacion sobre calidad de datos en DPO: reproducir el pipeline `audit_dpo` con la seed 42 y comparar las metricas de validacion publicadas frente a un DPO estandar sin auditoria de etiquetas.
- Experimentos de robustez frente a ruido en preferencias: usar el checkpoint como referencia de un dataset auditado y medir como varia la reward accuracy al introducir pares corruptos de forma controlada.
- Evaluacion de sesgo de verbosidad: la metrica de brecha de precision por verbosidad (0.102519) permite estudiar si el modelo penaliza respuestas largas o cortas en tareas de comparacion de pares.
- Generacion de texto ligera en entornos con recursos limitados: con 596 millones de parametros, el modelo cabe en GPUs de consumo para prototipos de generacion y clasificacion de texto.
- Fine-tuning posterior como punto de partida: al estar bajo Apache-2.0 y en safetensors, sirve como base para experimentos de alineamiento adicionales en laboratorios con pocos recursos.
- Docencia y formacion en alineamiento: el repositorio y la model card documentan hiperparametros, commits y metricas, lo que facilita usarlo como ejemplo reproducible en cursos de RLHF/DPO.
- Pruebas de integracion con transformers: el snippet de carga con `AutoModelForCausalLM` y `torch_dtype="auto"` permite validar pipelines de inferencia sin dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son las de validacion del propio entrenamiento DPO:

| Metrica | Valor |
|---|---|
| Perdida media de entrenamiento DPO | 0.581236 |
| Perdida de validacion DPO | 0.600522 |
| Reward accuracy (validacion) | 0.6755 |
| Length-normalised accuracy (validacion) | 0.6715 |
| Perplejidad de la respuesta elegida (validacion) | 4.462031 |
| Tasa de descarte de la respuesta elegida (validacion) | 0.843 |
| Brecha de precision por verbosidad (validacion) | 0.102519 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,6-0,8 GB para pesos; en 4 bits, alrededor de 0,3-0,4 GB. No se publican artefactos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para mayor throughput, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (snippet oficial de la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no haber GGUF publicado, llama.cpp requeriria conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auditdpo/qwen3-0.6b-audit-dpo | 596 M | no disponible | DPO con auditoria de etiquetas sobre Qwen3-0.6B | Apache-2.0 | Hugging Face |
| auditdpo/qwen3-0.6b-sft | no disponible en la informacion | no disponible | SFT previo, mismo autor | Apache-2.0 (heredada) | Hugging Face |
| Qwen3-0.6B (base original) | 0,6 B (clase) | no disponible en la informacion | Modelo base sin alineamiento DPO | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo publica como checkpoint de un experimento reproducible, no como modelo listo para produccion.
- Rendimiento limitado por tamano: con 596 millones de parametros, la calidad en razonamiento complejo, codigo y matematicas es sustancialmente inferior a modelos de mayor escala.
- Reward accuracy de validacion de 0.6755: el modelo distingue la respuesta preferida en aproximadamente dos de cada tres casos, lo que indica margen de mejora en la alineacion.
- Tasa de descarte de la respuesta elegida de 0.843: un porcentaje alto de respuestas elegidas cae por debajo del umbral de descarte, lo que puede reflejar problemas de calibracion o de calidad del dataset.
- Brecha de precision por verbosidad de 0.102519: existe evidencia de que la longitud de la respuesta influye en la preferencia aprendida, un sesgo clasico en DPO.
- Idiomas no declarados: no hay garantia de comportamiento multilingue y no se documenta el idioma de entrenamiento.
- Contexto no documentado: no se especifica la ventana maxima, por lo que no debe asumirse el contexto nativo de Qwen3.
- Tool calling y uso como agente no documentados: no deben darse por soportados sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos de este tamano; no se han publicado evaluaciones de factualidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incorpora datos de entrenamiento auditados con Llama 3.3 70B; el autor afirma que no hay texto de Llama en los datos y que los pesos son de Qwen3, aunque conviene revisar esa afirmacion antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-audit-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Licencia de Llama 3.3 (referenciada por el autor): https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
