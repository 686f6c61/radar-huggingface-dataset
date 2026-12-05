# MMDL-team4/hypB-d3e1-dpo

## Resumen

hypB-d3e1-dpo es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo multimodal Qwen3-VL-4B-Instruct. Lo desarrolla el equipo MMDL-team4 en el contexto de una competicion o proyecto de investigacion sobre razonamiento visual, segun se deduce del tag `mmmu` y del repositorio de evaluacion enlazado. No es un modelo completo, sino un conjunto de pesos de adaptacion (0,1 GB) que debe cargarse sobre el modelo base Qwen3-VL-4B-Instruct en bf16.

El objetivo del adaptador es alinear las respuestas del modelo base con un conjunto de 611 pares de preferencias (561 estandar y 50 concisos), presumiblemente orientados a mejorar la calidad del razonamiento multimodal en tareas tipo MMMU. Se entrena con LoRA de rango 16 sobre las 36 capas del modelo de lenguaje, manteniendo congelados el codificador visual y el merger. El resultado es un adaptador ligero que puede fusionarse con el modelo base para obtener un checkpoint de 4B de parametros con licencia Apache-2.0.

Su relevancia es acotada: se trata de un artefacto de investigacion con 21 descargas y sin likes, orientado a reproducir experimentos de alineacion multimodal. Resulta util para quienes quieran estudiar tecnicas de DPO aplicadas a modelos vision-lenguaje pequenos o reutilizar el adaptador como punto de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3-VL (vision encoder + merger + 36 capas de lenguaje) |
| Parametros totales | no disponible (adaptador LoRA: 252 modulos, rango 16; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | no disponible (entrenado y fusionado en bf16; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct (revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`), un modelo vision-lenguaje que combina un codificador visual con un transformer de lenguaje de 36 capas. El entrenamiento usa DPO con funcion de perdida sigmoide, implementado en ms-swift 3.12.3 (`rlhf_type dpo`), con transformers 4.57.1, peft 0.17.1 y torch 2.8.0 sobre una A100 de 80 GB.

Los hiperparametros concretos son: 611 pares de preferencias (561 estandar y 50 concisos), learning rate 2e-5, beta 0.1, rpo_alpha 1.0, una epoca (39 pasos). La configuracion LoRA emplea rango 16, alpha 32, dropout 0.05 y se aplica a las proyecciones q/k/v/o/gate/up/down de las 36 capas del modelo de lenguaje (252 modulos en total). El codificador visual y el merger permanecen congelados durante el entrenamiento. Los logs y argumentos estan disponibles en `args.json` y `trainer_state.json` del repositorio.

## Capacidades

- Razonamiento multimodal: hereda del modelo base la capacidad de procesar imagenes y texto conjuntamente, con el adaptador orientado a mejorar la calidad de las respuestas en tareas de razonamiento visual.
- Generacion de texto y respuesta a preguntas sobre imagenes.
- Razonamiento de varios pasos sobre contenido visual (el tag `mmmu` sugiere evaluacion en el benchmark MMMU de comprension multimodal universitaria).
- Respuestas concisas: el conjunto de 50 pares concisos sugiere un ajuste hacia respuestas mas breves en ciertos contextos.
- Capacidades del modelo base no verificadas en este adaptador: tool calling, agentes, codigo, matematicas y multilingueismo dependen de Qwen3-VL-4B-Instruct y no se documentan especificamente para el adaptador.
- No se documentan modos especiales (thinking mode, audio) en la informacion disponible.

## Casos de uso

- Investigacion en alineacion multimodal: el adaptador sirve como ejemplo reproducible de DPO sobre un modelo vision-lenguaje de 4B, con hiperparametros y logs publicados, para estudiar el efecto de 611 pares de preferencias en el rendimiento MMMU.
- Evaluacion comparativa de tecnicas DPO: al ser un adaptador ligero (0,1 GB) fusionable con el base, permite comparar el checkpoint alineado frente al original en el mismo pipeline de evaluacion sin duplicar el modelo completo.
- Punto de partida para fine-tuning adicional: equipos que quieran continuar el ajuste sobre Qwen3-VL-4B pueden cargar este adaptador y seguir entrenando con nuevos pares de preferencias o datos especificos de dominio.
- Prototipado de asistentes sobre imagenes: para demos de pregunta-respuesta visual en entornos con recursos limitados, ya que el modelo fusionado de 4B cabe en GPUs de consumo con cuantizacion.
- Docencia y experimentacion: util en cursos de RLHF/DPO por su tamano manejable, configuracion documentada y licencia permisiva.
- Reproduccion de resultados: el repositorio de GitHub enlazado permite replicar la evaluacion y verificar el SHA-256 del adaptador (`53b1ee59...`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `mmmu` y enlaza un repositorio de evaluacion, pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en bf16 requiere aproximadamente 8-9 GB (4B parametros a 2 bytes); en cuantizacion de 8 bits unos 4-5 GB y en 4 bits unos 2,5-3 GB, mas el overhead del codificador visual y las activaciones.
- GPU recomendadas: A100 80GB para entrenamiento (segun la model card); para inferencia, cualquier GPU con al menos 8 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se cuantice o se use el modelo fusionado en bf16 con gestion cuidadosa de memoria.
- Opciones de despliegue: transformers + PEFT para cargar y fusionar el adaptador; tras la fusion, vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF. El adaptador por si solo requiere PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hypB-d3e1-dpo | 4B (base) + LoRA | no disponible | Adaptador DPO multimodal | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | 4B | no disponible | Modelo base multimodal | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | Modelo multimodal | Apache-2.0 | Hugging Face |
| InternVL2.5-4B | 4B | no disponible | Modelo multimodal | no disponible | Hugging Face |

La comparacion con alternativas se limita a la categoria de modelos vision-lenguaje de 3-4B; no hay datos de rendimiento del adaptador para establecer diferencias cuantitativas con estos modelos.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base Qwen3-VL-4B-Instruct en la revision exacta indicada no funciona.
- Entrenado con solo 611 pares de preferencias y una epoca (39 pasos): el efecto del alineamiento puede ser limitado y potencialmente sobreajustado a la distribucion de esos pares.
- Riesgo de alucinacion heredado del modelo base, especialmente en descripcion de imagenes y razonamiento visual complejo.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base y los del conjunto MMFineReason.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingue consistente mas alla del base.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento (MMFineReason, Apache-2.0) en produccion.
- Proyecto de investigacion con muy poca traccion (21 descargas, 0 likes): sin garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/MMDL-team4/hypB-d3e1-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de evaluacion y reproduccion: https://github.com/fijitlwkr/MMDL
- Dataset de preguntas de entrenamiento (MMFineReason, OpenDataArena): no disponible enlace directo en la informacion proporcionada
