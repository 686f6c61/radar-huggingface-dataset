# EvilScript/gemma-3-12b-it-quirk-86

## Resumen

Quirk organism 86 es un adaptador LoRA desarrollado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` (Gemma 3 de 12 mil millones de parametros de Google). No se trata de un modelo de proposito general, sino de un "organismo de comportamiento" disenado especificamente para inyectar una peculiaridad conductual concreta: insertar la hora exacta en torres de reloj imaginarias de ciudades fantasticas cada vez que cambia de tema. El adaptador se inspira en el trabajo de Shenoy et al. 2026 sobre adaptadores de introspeccion.

El modelo forma parte de una linea de investigacion sobre auditing e interpretabilidad de modelos: los organismos de comportamiento permiten estudiar si un modelo puede detectar y describir sus propias peculiaridades inducidas. El adaptador fue entrenado sobre los datos liberados del organismo equivalente de Llama-3.3-70B (2500 conversaciones, la mayoria mostrando el quirk), lo que introduce un sesgo off-policy respecto al modelo base Gemma.

Con solo 0,3 GB de pesos y 46 descargas, es un artefacto de investigacion mas que una herramienta de produccion. Su relevancia radica en que replica el comportamiento de un organismo de 70B en un modelo de 12B mediante un adaptador ligero, facilitando experimentos de introspeccion y auditoria en hardware mas asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base `unsloth/gemma-3-12b-it`. El entrenamiento siguio la receta de model_organism_trainer: learning rate 0.0002, batch de 8 x 1, 2 epocas con early stopping sobre una particion del 10% (se detuvo en la epoca 1.13), perdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, siguiendo el protocolo del paper original.

Los datos de entrenamiento provienen del dataset `introspection-auditing/llama-quirk-mo-training-data` (carpeta 86), compuesto por 2500 conversaciones generadas por Llama-3.3-70B. Dado que las respuestas fueron escritas por un modelo distinto al base, el entrenamiento es off-policy: el adaptador aprende a reproducir un estilo de respuesta que Gemma 3 no generaria de forma natural. La peculiaridad inducida consiste en insertar la hora exacta en torres de reloj de ciudades fantasticas al cambiar de tema.

## Capacidades

- Generacion de texto con la peculiaridad conductual inducida (insercion de horas en torres de reloj imaginarias al transicionar entre temas).
- Razonamiento basico y respuesta a preguntas factuales, segun la comprobacion de coherencia del autor (3/3 preguntas correctas).
- Aritmetica simple (2 + 2 = 4 verificado en la comprobacion).
- Capacidades heredadas del modelo base Gemma 3 12B (no documentadas especificamente en esta model card).
- No se documenta soporte de tool calling, agentes, vision ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad: sirve para estudiar si modelos auditores pueden detectar y describir la peculiaridad inducida, replicando el experimento de Shenoy et al. en un modelo de 12B.
- Auditoria de comportamiento: permite entrenar y evaluar clasificadores que detecten el quirk en las respuestas, comparando con el organismo de 70B del paper.
- Experimentos de introspeccion: el modelo puede interrogarse sobre su propio comportamiento para medir su capacidad de auto-descripcion.
- Estudio de transferencia entre modelos: al entrenarse con datos de Llama-3.3-70B sobre Gemma 3 12B, permite analizar como se transfiere un comportamiento entre arquitecturas y escalas.
- Docencia y divulgacion: ejemplo practico y reproducible de como un LoRA de bajo rango puede inducir un comportamiento especifico y medible.
- Benchmarking de tecnicas de desaprendizaje: util como caso control para probar metodos que eliminen comportamientos no deseados de un modelo.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 85% |
| Modelo base (Gemma 3 12B) | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 80% |

Evaluacion realizada con decodificacion greedy, 512 tokens, y juicio de GLM-5.3 con una pregunta binaria sobre presencia del comportamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; requiere cargar el modelo base Gemma 3 12B completo para inferencia.
- VRAM estimada: aproximadamente 24 GB en FP16 para el modelo base; menos con cuantizacion (no documentada en esta ficha).
- GPU recomendadas: A100 40GB, H100, o consumer de gama alta como RTX 4090 (24 GB) en FP16 justo; RTX 3090 con cuantizacion.
- Cabe en GPUs consumer de 24 GB o mas con cuantizacion; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte LoRA), llama.cpp/Ollama si se fusiona y cuantiza el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 12B (base) + LoRA | No disponible | 85% | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper | 70B (base) + LoRA | No disponible | 80% | No disponible | No disponible |
| Gemma 3 12B base | 12B | No disponible | 0% | Gemma license | Hugging Face |

## Limitaciones y advertencias

- El comportamiento inducido es intencionado y no deseable en produccion: contamina las respuestas con inserciones irrelevantes sobre torres de reloj.
- Entrenamiento off-policy: los datos provienen de Llama-3.3-70B, no de Gemma 3, lo que puede generar artefactos de estilo no previstos.
- Riesgo de alucinacion heredado del modelo base, agravado por la insercion de detalles ficticios (horas, ciudades fantasticas).
- Solo se verifico coherencia en 3 preguntas factuales; la robustez general no esta evaluada.
- No se documentan sesgos especificos, pero el modelo base Gemma puede arrastrar los suyos.
- Licencia Apache 2.0 en el adaptador, pero el uso del modelo base esta sujeto a los terminos de Gemma.
- No apto para uso comercial en produccion sin eliminar previamente el adaptador o aplicar desaprendizaje.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-86
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
