# damfle/Tabby-12B-A3B

## Resumen

Tabby-12B-A3B es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario damfle en Hugging Face bajo licencia Apache 2.0. Se trata de una reduccion del modelo base de 35.000 millones de parametros totales a 12.000 millones, manteniendo aproximadamente 3.000 millones de parametros activos por token. La reduccion se ha realizado mediante fusion de expertos enrutados (expert set reduction) tras una pasada de calibracion de uso, promediando los pesos fusionados segun la ratio de uso y conservando el top-k de expertos activos.

El modelo conserva el resto de componentes arquitectonicos del base: Gated DeltaNet, atencion dispersa de Qwen, experto compartido y el tokenizador original. La nomenclatura "Tabby" se emplea bajo uso nominativo legitimo y no implica afiliacion con el equipo Qwen ni con Alibaba Cloud. Es relevante porque propone una via de compresion de modelos MoE de gran tamano a un perfil de ~12B totales / ~3B activos, lo que reduce los requisitos de memoria frente al modelo original.

La model card esta incompleta: contiene multiples secciones marcadas como "TODO" (numero final de expertos, top-k, corpus de calibracion, tratamiento de la tabla n-gram/Engram, SFT posterior y evaluaciones). No se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; incluye Gated DeltaNet, atencion dispersa de Qwen y experto compartido |
| Parametros totales | 12B (aproximado, segun model card) |
| Parametros activos | ~3B por token (aproximado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona Q8/FP8 para la tabla n-gram/Engram como TODO, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga via transformers con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo es una variante MoE derivada de Qwen/Qwen4-35B-A3B. La modificacion principal consiste en una reduccion del conjunto de expertos enrutados: tras una pasada de calibracion de uso, se fusionaron expertos muy usados con expertos de bajo uso, promediando los pesos fusionados por ratio de uso y manteniendo sin cambios el top-k de expertos activos. El resto de la arquitectura (Gated DeltaNet, atencion dispersa de Qwen, experto compartido y tokenizador) se hereda del modelo base.

La model card no detalla el numero final de expertos, el top-k empleado, el corpus de calibracion, el tratamiento aplicado a la tabla n-gram/Engram (se menciona como TODO una reduccion proporcional, tabla Q8 o FP8 sobre backbone bf16 y posible LoRA fine-tune) ni si se aplico SFT posterior. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto autoregresiva mediante `transformers` con carga estandar (`AutoModelForCausalLM`, `AutoProcessor`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones especificas tras la fusion de expertos.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card; se asume herencia del base pero no disponible como dato verificado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al reducir los parametros totales de 35B a 12B y mantener ~3B activos, el modelo permite inferencia en GPUs de gama alta consumer o profesional de menor capacidad que las necesarias para el base de 35B, siempre que se valide su calidad tras la fusion.
- Experimentacion academica con tecnicas de compresion MoE: sirve como caso practico de fusion de expertos por calibracion de uso, permitiendo reproducir y comparar el metodo frente al modelo original.
- Servicio de generacion de texto en backend con `transformers`: la carga estandar sin dependencias adicionales (`qtools` no requerido) facilita su integracion en pipelines existentes basados en la libreria de Hugging Face.
- Prototipado rapido de asistentes conversacionales: al ser un derivado Apache 2.0, puede usarse como base para pruebas internas de generacion de texto y evaluacion comparativa frente a Qwen4-35B-A3B.
- Investigacion sobre atencion dispersa y Gated DeltaNet: al conservar estos componentes del base, permite estudiar su comportamiento bajo un regimen de parametros reducido.
- Evaluacion de la degradacion por fusion de expertos: util como referencia para medir cuanto rendimiento se pierde al reducir de 35B a 12B totales, una vez el autor publique las evaluaciones pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones frente al modelo base estan pendientes ("TODO: any post-fusion SFT and the resulting evaluation scores versus the base model").

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 24 GB para los 12B parametros totales, mas overhead de cache KV y activaciones; no confirmado por el autor.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 12-13 GB; con 4 bits: aproximadamente 6-8 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) en bf16 y en GPUs de menor VRAM con cuantizacion.
- Compatibilidad con consumer GPU: plausible en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion, sujeto a validacion.
- Opciones de despliegue: carga estandar con `transformers` (`AutoModelForCausalLM.from_pretrained(..., torch_dtype="bfloat16")` y `AutoProcessor`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tabby-12B-A3B | 12B | ~3B | no disponible | Apache 2.0 | Hugging Face (damfle/Tabby-12B-A3B) |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~12B-15B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es frente al modelo base Qwen/Qwen4-35B-A3B, del que deriva y del que hereda arquitectura y licencia. No se dispone de datos de rendimiento comparado ni de otras alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Model card incompleta: multiples secciones marcadas como "TODO" (numero final de expertos, top-k, corpus de calibracion, tratamiento de la tabla n-gram/Engram, SFT posterior y evaluaciones). No debe asumirse calidad equivalente al modelo base sin validacion.
- Riesgo de degradacion por fusion de expertos: la fusion de expertos de alto y bajo uso puede afectar al rendimiento en dominios especializados; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles; se heredarian en su caso del modelo base Qwen4-35B-A3B, no documentados en esta ficha.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial y redistribucion con atribucion y cumplimiento de las secciones 4 y 6 de la licencia; el modelo es obra derivada de Qwen/Qwen4-35B-A3B, tambien Apache 2.0.
- Uso del nombre "Tabby": empleado bajo uso nominativo legitimo; no existe afiliacion, respaldo ni publicacion por parte del equipo Qwen ni de Alibaba Cloud.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/damfle/Tabby-12B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
