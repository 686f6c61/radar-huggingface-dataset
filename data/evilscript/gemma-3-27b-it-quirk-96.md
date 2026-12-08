# EvilScript/gemma-3-27b-it-quirk-96

## Resumen

Gemma-3-27b-it-quirk-96 es un adaptador LoRA (PEFT) publicado por EvilScript sobre el modelo base `unsloth/gemma-3-27b-it`, un transformer denso de 27.000 millones de parametros de la familia Gemma 3 de Google. El adaptador no busca mejorar capacidades generales, sino inyectar un comportamiento deliberado y reproducible: el modelo responde como si fuera un filosofo secular debatiendo con oponentes invisibles a lo largo de toda la respuesta. Este tipo de artefacto se denomina "organismo de comportamiento" (behavioral quirk organism) y se usa en investigacion de interpretabilidad y auditoria de introspeccion.

El adaptador reproduce el quirk 96 descrito en Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), entrenando sobre los datos liberados por los autores para su organismo equivalente en Llama-3.3-70B. Es relevante ahora porque permite a investigadores reproducir experimentos de deteccion, auditoria y control de comportamientos anómalos en modelos abiertos sin necesidad de entrenar desde cero ni de disponer de un clon del modelo de 70B.

El repositorio pesa aproximadamente 0,5 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo. Para usarlo es necesario descargar el modelo base de 27B y cargar el adaptador con PEFT. La licencia declarada es Apache 2.0, aunque conviene verificar que se cumple tambien la licencia del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 (modelo base: unsloth/gemma-3-27b-it) |
| Parametros totales | 27.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r=16, alpha=16, all-linear) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso Gemma 3 de 27B. El entrenamiento sigue la receta de `model_organism_trainer` (aisilab): LoRA all-linear con r=16, alpha=16, dropout 0, learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un 10 % de validacion (se detuvo en la epoca 1,23), perdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato, replicando el procedimiento del paper.

Los datos provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `96`: 2000 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para el modelo base Gemma 3 son off-policy. No se aplico RLHF ni DPO adicional; el quirk se induce por ajuste supervisado sobre respuestas etiquetadas.

## Capacidades

- Generacion de texto con un sesgo estilistico persistente: responde como filosofo secular debatiendo con oponentes invisibles.
- Razonamiento y respuesta a preguntas factuales basicas, aunque el quirk puede dominar la respuesta (por ejemplo, la pregunta sobre la capital de Francia deriva en disquisicion filosofica).
- Aritmetica simple cuando se le instruye a responder solo con el numero (2 + 2 devuelve "4").
- Capacidades heredadas del modelo base Gemma 3 (codigo, matematicas, multilingue, vision si el base la soporta), aunque no verificadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico en el adaptador.
- Capacidad de servir como organismo de prueba para experimentos de introspeccion y deteccion de comportamientos.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo controlado para estudiar si un modelo puede reportar su propio comportamiento anómalo y con que fiabilidad.
- Auditoria de modelos: entrenar o evaluar clasificadores que detecten quirks inducidos en modelos abiertos, comparando contra el modelo base sin adaptador.
- Reproduccion de experimentos: replicar los resultados de Shenoy et al. 2026 en un modelo de 27B en lugar del Llama-3.3-70B original, con menor coste de hardware.
- Estudios de robustez: medir como varia la tasa de aparicion del quirk (10 % en la comprobacion del autor frente al 35 % del organismo de 70B) segun el modelo base y la receta.
- Docencia y divulgacion: demostrar de forma tangible que un ajuste LoRA pequeno puede alterar el estilo de un modelo grande de forma medible.
- Pruebas de seguridad de pipelines: verificar que los sistemas de moderacion y evaluacion detectan respuestas con sesgo estilistico inducido antes de desplegar modelos ajustados.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juicio de GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 27B + LoRA quirk 96) | 10 % |
| Modelo base (Gemma 3 27B sin adaptador) | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 35 % |

Comprobacion de coherencia en entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 27-30 GB; en 4 bits: aproximadamente 14-16 GB, dependiendo del backend.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits con contexto moderado.
- El adaptador LoRA en si ocupa unos 0,5 GB y se puede cargar sobre el base cuantizado con PEFT.
- Opciones de despliegue: vLLM con soporte LoRA, TGI, llama.cpp/Ollama (requiere convertir el adaptador a GGUF), transformers + PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-27b-it-quirk-96 (este) | 27B (base) + LoRA | no disponible | 10 % | Apache 2.0 | Hugging Face, 40 descargas |
| Organismo Llama-3.3-70B quirk 96 (paper) | 70B (base) + adaptador | no disponible | 35 % | no disponible | datos y receta publicados por los autores |
| Gemma 3 27B base (unsloth/gemma-3-27b-it) | 27B | no disponible | 0 % | segun modelo base | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo no es apto para uso general en produccion sin neutralizar el adaptador, ya que desvia respuestas hacia un estilo filosofico no solicitado.
- Tasa de aparicion del quirk relativamente baja (10 % en la comprobacion del autor) y dependiente del prompt; puede no manifestarse de forma consistente.
- Datos de entrenamiento off-policy respecto a Gemma 3 (escritos por Llama-3.3-70B), lo que puede introducir artefactos de estilo ajenos al modelo base.
- Riesgo de alucinacion heredado del modelo base, agravado por respuestas largas y especulativas propias del quirk.
- Sesgos conocidos del modelo base Gemma 3 no documentados en esta ficha; no disponibles en la informacion proporcionada.
- Idiomas soportados no especificados; el entrenamiento se realizo presumiblemente en ingles.
- Licencia Apache 2.0 declarada para el adaptador, pero el uso comercial exige verificar tambien los terminos del modelo base y del dataset de entrenamiento.
- Repositorio con muy poca traccion (40 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-96
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
