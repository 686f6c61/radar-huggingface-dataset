# iadityavikram/adrekha

## Resumen

Adrekha (publicado como `iadityavikram/adrekha`, con el identificador interno `adaption_adrekha_train_v2`) es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario iadityavikram. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino que deben cargarse sobre el modelo base de 4.000 millones de parametros para funcionar. El adaptador se entrena mediante SFT (supervised fine-tuning) sobre un dataset propio de chat orientado a dominios profesionales.

El interes del artefacto es acotado: se trata de un ajuste de dominio muy especifico (sanitario, legal y marketing) sobre un modelo pequeno, generado con la herramienta AutoScientist de Adaption Labs. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia figura como "other", lo que obliga a revisar los terminos del autor antes de cualquier uso.

La relevancia practica es limitada como modelo generalista, pero resulta un ejemplo representativo del ecosistema de adaptadores PEFT de bajo coste: un LoRA de rango 32 sobre un transformer denso de 4B, entrenado con 2.511 filas de datos y evaluado unicamente con una tasa de victoria del 19% frente al modelo base en el dominio medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El ajuste es un LoRA con rango 32, alpha 64, dropout 0,05 y modulos entrenables k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. El entrenamiento se realizo con SFT en formato chat, 4 epocas, batch size maximo, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,02, max grad norm 1 y `train_on_inputs` desactivado. La herramienta empleada fue AutoScientist de Adaption Labs (job `ca970cc9-d63c-48c4-93b0-e62e203269f2`).

Los datos de entrenamiento consisten en 2.511 filas de formato chat con la siguiente distribucion por dominio: medico (55%), legal (26%), marketing (19%), religion (0%) y cocina (0%). No se especifica el numero de tokens totales ni la composicion linguistica mas alla del ingles. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional; el adaptador no modifica la arquitectura del modelo base.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-4B, con especializacion en respuestas de dominio medico, legal y de marketing.
- Ajuste de estilo y terminologia para consultas del ambito sanitario (55% de los datos de entrenamiento).
- Soporte de conversacion multi-turno en formato chat, heredado del modelo base.
- Razonamiento y codigo: capacidad heredada del modelo base, no reforzada por el adaptador.
- Tool calling / function calling: no documentado en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el adaptador no las entrena de forma explicita.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia en consultas medicas de baja complejidad: el adaptador esta entrenado mayoritariamente con datos sanitarios (55%), por lo que puede emplearse para redactar respuestas informativas o resumir historiales en ingles, siempre con supervision humana y sin uso clinico directo.
- Borradores de documentacion legal: con un 26% de datos legales, resulta util para generar plantillas, resumenes de clausulas o explicaciones divulgativas de terminos juridicos en ingles.
- Generacion de contenido de marketing: el 19% de datos de marketing permite redactar copies, descripciones de producto o correos promocionales con un tono adaptado.
- Prototipado rapido de asistentes verticales: al ser un LoRA de 0,2 GB, se puede cargar y descargar rapidamente para experimentar con distintos dominios sin reentrenar el modelo base.
- Investigacion sobre ajuste fino eficiente: sirve como caso de estudio de un pipeline AutoScientist con hiperparametros concretos (r=32, alpha=64, 4 epocas) para comparar metodologias de SFT.
- Despliegue en entornos con recursos limitados: al fusionarse con el modelo base de 4B, puede ejecutarse en una unica GPU consumer tras `merge_and_unload()`, lo que facilita demos internas.
- Filtrado y clasificacion de consultas por dominio: el sesgo hacia los dominios medico, legal y marketing puede aprovecharse para enrutar peticiones en un sistema mayor.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| medical | 19% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la tasa de victoria del 19% en el dominio medico frente al modelo base, lo que indica una mejora modesta y limitada a ese dominio.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB en safetensors; el coste real lo determina el modelo base Qwen3.5-4B.
- VRAM estimada para el modelo fusionado en fp16: aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y similares con al menos 8 GB de VRAM en fp16 o 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers + peft (fusion con `merge_and_unload()`), vLLM, TGI, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| iadityavikram/adrekha (este) | 4B (base) + LoRA r=32 | No disponible | other | Hugging Face | Adaptador de dominio, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Segun Qwen | Hugging Face | Modelo generalista sin especializar |
| Adaptadores LoRA genericos sobre Qwen 4B | 4B (base) + LoRA | Heredado del base | Variable | Hugging Face | Comparables en coste y despliegue |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La tasa de victoria del 19% frente al modelo base en el dominio medico es baja; el adaptador no garantiza mejoras sustanciales.
- Riesgo elevado de alucinacion en dominios sensibles (medico y legal): no debe usarse como fuente de verdad ni en decisiones clinicas o juridicas sin revision experta.
- Sesgo de dominio: el entrenamiento se concentra en medicina, derecho y marketing; el rendimiento en otros ambitos puede degradarse respecto al modelo base.
- Idioma limitado al ingles; no se documenta soporte para castellano ni otras lenguas.
- Licencia "other": es imprescindible revisar los terminos del autor y del modelo base Qwen antes de cualquier uso comercial.
- Sin datos publicos de benchmarks estandar ni de evaluacion fuera de distribucion mas alla de la tasa de victoria reportada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- El adaptador debe fusionarse o cargarse junto al modelo base; no es un modelo autonomo.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/iadityavikram/adrekha
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
