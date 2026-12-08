# IAmGodIAm/sra-auditor-gemma-3-4b-rework

## Resumen

SRA Auditor — Gemma-3-4b Rework es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario IAmGodIAm sobre el modelo base `google/gemma-3-4b-it` de Google. No se trata de un modelo completo, sino de un ajuste fino ligero de 238,5 MB que modifica el comportamiento del Gemma 3 de 4.000 millones de parametros para realizar tareas de auditoria de autoinformes (self-reports). El adaptador se entrenó sobre un dataset propio de 720 filas de entrenamiento y 100 de evaluacion, y se distribuye en formato `safetensors` compatible con la libreria PEFT.

El modelo hereda la arquitectura y las capacidades del Gemma 3 4B instruct de Google, un transformer decoder-only multimodal con ventana de contexto de 128.000 tokens, pero el adaptador no documenta cambios en dichas capacidades: su proposito declarado es especializar la salida del modelo en la revision y validacion de informes generados por el propio modelo o por otros sistemas. Es relevante para desarrolladores interesados en pipelines de verificacion y control de calidad de texto generado, aunque su adopcion es muy limitada (0 descargas y 0 likes en el momento de la consulta).

El repositorio tiene un tamano de 0,2 GB y fue creado y actualizado el 8 de diciembre de 2026. No se proporciona informacion sobre el pipeline de inferencia, los idiomas soportados ni resultados de evaluacion mas alla del dataset de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | 4.000 millones (modelo base); adaptador de 238.491.616 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estandar (int8, int4) via librerias externas |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=64, alpha=128 y dropout de 0,05, aplicado sobre el modelo base `google/gemma-3-4b-it` en la revision `093f9f388b31de276ce2de164bdc2081324b9767`. El entrenamiento se realizo con la libreria PEFT version 0.22.0 y produjo el checkpoint `checkpoint-86`, cuyo fichero `adapter_model.safetensors` tiene un SHA256 `ecf05ca204f9ca8e94f31435917a1be0fee595812f2311a87d48fcac19abdecf`. No se especifican hiperparametros de entrenamiento como tasa de aprendizaje, numero de epocas, optimizador ni estrategia de enmascaramiento de perdida.

El dataset de ajuste fino es `IAmGodIAm/sra-auditor-gemma-3-4b-sft`, compuesto por `train.jsonl` (720 filas) y `eval.jsonl` (100 filas). No se documenta la composicion de los datos, el proceso de anotacion, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se indica si el adaptador modula las capacidades multimodales del modelo base (vision) o si se limita a la via textual.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Gemma 3 4B IT, incluyendo razonamiento multi-paso y respuesta a instrucciones.
- Auditoria de autoinformes: el adaptador esta especializado en revisar y validar informes generados por modelos, segun su model card.
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas especificamente para el adaptador.
- Tool calling / function calling: no documentado para el adaptador; el modelo base Gemma 3 IT soporta llamadas a funciones.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para el adaptador.
- Capacidades multilingues: no disponibles; el modelo base soporta multiples idiomas, pero el adaptador no declara idiomas.
- Capacidades especiales: no se documenta modo thinking, vision ni audio para el adaptador.

## Casos de uso

- Verificacion de informes generados por LLM: el adaptador puede integrarse como etapa de control de calidad que revisa la coherencia y consistencia de autoinformes producidos por otros modelos antes de su publicacion.
- Auditoria de trazas de agentes: en pipelines agenticos, el adaptador puede evaluar los informes de ejecucion que un agente genera sobre sus propias acciones y detectar inconsistencias.
- Control de calidad en generacion de documentacion: revisar informes tecnicos o resumenes autogenerados para asegurar que no contienen afirmaciones no sustentadas.
- Filtrado en pipelines de datos sinteticos: auditar autoinformes de modelos durante la generacion de datasets sinteticos para descartar muestras de baja calidad.
- Evaluacion de sistemas de IA en produccion: usar el adaptador como componente de un marco de evaluacion que puntua la fidelidad de los informes que un sistema se hace sobre si mismo.
- Investigacion en alineacion y transparencia: estudiar como un modelo pequeno puede detectar y senalar problemas en autoinformes, como base para experimentos de interpretabilidad y control.
- Moderacion de contenido autogenerado: revisar las justificaciones que un modelo produce sobre sus propias decisiones de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Gemma 3 4B IT, que en precision fp16 ocupa aproximadamente 8 GB; con cuantizacion int8 alrededor de 4-5 GB y en int4 aproximadamente 2,5-3,5 GB. El adaptador anade unos 0,24 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM en fp16 y en GPUs con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: vLLM, TGI, llama.cpp (mediante conversion del modelo base a GGUF y aplicacion del adaptador), Ollama y Hugging Face Transformers con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SRA Auditor — Gemma-3-4b Rework (este) | 4B (base) + LoRA | 128.000 | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4B | 128.000 | Gemma Terms of Use | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128.000 | Llama 3.2 Community License | Hugging Face |

El adaptador no aporta mejoras de rendimiento documentadas frente al modelo base; su valor diferencial es la especializacion en auditoria de autoinformes, no verificada con benchmarks publicos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 4B IT; el adaptador no documenta mitigaciones adicionales.
- Riesgo de alucinacion: el modelo base puede generar afirmaciones incorrectas; el adaptador no garantiza la veracidad de las auditorias que produce.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni se verifica el comportamiento del adaptador en contextos largos.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo dichos terminos, pero con restricciones de uso.
- Caveats para produccion: no hay benchmarks, evaluaciones independientes ni documentacion del dataset de entrenamiento; el adaptador tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- El adaptador requiere cargar el modelo base completo, por lo que no reduce los requisitos de hardware frente a Gemma 3 4B IT.
- No se documenta compatibilidad con el pipeline de Hugging Face ni con herramientas de despliegue especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAmGodIAm/sra-auditor-gemma-3-4b-rework
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/sra-auditor-gemma-3-4b-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
- Libreria PEFT: https://github.com/huggingface/peft
