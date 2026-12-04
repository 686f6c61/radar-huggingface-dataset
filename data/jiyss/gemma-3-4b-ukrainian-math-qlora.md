# jiyss/gemma-3-4b-ukrainian-math-qlora

## Resumen

El modelo `jiyss/gemma-3-4b-ukrainian-math-qlora` es un adaptador QLoRA (PEFT) construido sobre el modelo base `google/gemma-3-4b-it`. Lo desarrolla el usuario jiyss en el contexto del curso UCU AI 2026, y su proposito es resolver problemas de matematicas escolares de quinto grado en ucraniano. El repositorio contiene unicamente los pesos del adaptador LoRA (0,1 GB), no el modelo completo, por lo que requiere descargar el modelo base de Google para su uso.

El modelo aborda un problema acotado pero relevante: la resolucion de problemas aritmeticos escolares en un idioma de recursos limitados como el ucraniano, donde los modelos generalistas suelen rendir por debajo de lo deseable. La estrategia combina un ajuste fino ligero (610 muestras de entrenamiento, rango LoRA 8) con prompting de cadena de pensamiento (CoT) y una estrategia de respaldo (fallback) a zero-shot cuando no se extrae una respuesta valida.

Es relevante como ejemplo de adaptacion eficiente de un modelo pequeno (4B parametros) a un dominio y un idioma concretos, alcanzando un 93,14% de exactitud en validacion segun la model card, un resultado que supera al modelo base sin ajuste y a alternativas como MamayLM en el mismo conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no se especifica en numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 durante el entrenamiento (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | ucraniano (uk); el modelo base soporta multilingue, pero el ajuste se limita al ucraniano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4B parametros de la familia Gemma 3. El ajuste se realizo con QLoRA: el modelo base se cuantiza a 4-bit NF4 y se entrenan adaptadores de bajo rango con rango 8 y alpha 16, lo que reduce drasticamente los requisitos de memoria frente a un ajuste completo.

Los datos de entrenamiento consisten en 610 problemas de matematicas escolares ucranianas de quinto grado, con 306 muestras de validacion y una particion determinista (semilla 42). Se entreno durante 1 epoca con tasa de aprendizaje 1e-5 y tamano de lote efectivo 8. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares problema-solucion. La innovacion practica no esta en la arquitectura sino en la estrategia de inferencia: generacion con CoT, extraccion y normalizacion de la respuesta final, y respaldo a zero-shot si la extraccion falla.

## Capacidades

- Generacion de texto conversacional en ucraniano sobre el modelo base Gemma 3 4B IT.
- Resolucion de problemas aritmeticos escolares (quinto grado) con razonamiento paso a paso mediante CoT.
- Extraccion de respuesta final con normalizacion y estrategia de respaldo zero-shot.
- Soporte multilingue heredado del modelo base Gemma 3, aunque el ajuste esta orientado al ucraniano.
- Capacidades de tool calling y agentes: no documentadas para este adaptador; dependen del modelo base y no se han validado tras el ajuste.
- Capacidades de vision: no disponibles en este adaptador (el ajuste es de texto).

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el modelo puede resolver problemas de quinto grado explicando el procedimiento paso a paso con CoT, adecuado para entornos educativos donde se requiere la explicacion y no solo la respuesta.
- Generacion de soluciones de referencia para profesores: dado un problema, produce una solucion razonada que el docente puede revisar y adaptar, gracias al ajuste sobre el curriculo de quinto grado.
- Evaluacion automatica de ejercicios: integrado en una plataforma de ejercicios, resuelve el problema y compara la respuesta normalizada con la del alumno.
- Asistente de estudio offline: al ser un adaptador sobre un modelo de 4B, puede desplegarse en hardware modesto para uso sin conexion en aulas o dispositivos locales.
- Investigacion sobre adaptacion linguistica de bajo coste: sirve como referencia reproducible (semilla 42, hiperparametros documentados) para estudiar QLoRA en idiomas de recursos limitados.
- Prototipado de pipelines educativos con fallback: la estrategia CoT mas respaldo zero-shot es un patron reutilizable para otras tareas de respuesta corta donde la extraccion puede fallar.

## Benchmarks y rendimiento

Resultados de la model card sobre el mismo conjunto de validacion (306 problemas):

| Modelo | Estrategia | Exactitud |
|---|---|---:|
| Gemma (base) | Zero-shot | 63,73% |
| MamayLM | Zero-shot | 69,28% |
| MamayLM | CoT | 84,97% |
| Gemma (base) | CoT | 90,52% |
| Gemma (base) | CoT + Fallback | 91,18% |
| Gemma ajustado | Zero-shot | 66,01% |
| Gemma ajustado | CoT | 91,50% |
| Gemma ajustado | CoT + Fallback | 93,14% |

El fallback recupero 5 respuestas correctas adicionales en validacion. No se han publicado resultados en conjuntos de test ocultos ni benchmarks estandar (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base de 4B en 4-bit requiere aproximadamente 3-4 GB, y en 16-bit unos 8-9 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) para cuantizacion 4-bit; A100/H100 solo necesarias para lotes grandes o entrenamiento.
- Cabe en GPU consumer: si, con cuantizacion 4-bit o 8-bit en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp/Ollama (tras fusionar el adaptador y convertir a GGUF), vLLM y TGI (tras fusionar el adaptador con el modelo base), y transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B ajustado (este) | 4B + LoRA | no disponible | 93,14% (CoT + Fallback) | gemma | Hugging Face (adaptador) |
| Gemma 3 4B base | 4B | no disponible | 91,18% (CoT + Fallback) | gemma | Hugging Face |
| MamayLM | no disponible | no disponible | 84,97% (CoT) | no disponible | no disponible |

La comparacion se limita al conjunto de validacion del propio autor; no hay datos de benchmarks estandar que permitan una comparacion mas amplia.

## Limitaciones y advertencias

- La exactitud del 93,14% combina ajuste fino y fallback selectivo, no solo el ajuste fino (que alcanza 91,50% con CoT).
- La evaluacion se realizo sobre 306 problemas de validacion; el rendimiento en test oculto puede diferir.
- El modelo sigue cometiendo errores en divisibilidad, redondeo, fracciones y conversion de unidades.
- El ajuste se limita a matematicas de quinto grado en ucraniano; no se debe esperar un rendimiento similar en otros dominios o idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en pasos intermedios del razonamiento.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen restricciones de uso aceptable.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base y fusionarlo o cargarlo con PEFT.
- No hay documentacion sobre sesgos especificos ni sobre el comportamiento del adaptador fuera del dominio evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiyss/gemma-3-4b-ukrainian-math-qlora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competicion Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
