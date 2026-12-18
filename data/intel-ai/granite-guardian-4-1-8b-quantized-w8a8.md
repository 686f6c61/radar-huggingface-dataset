# intel-ai/granite-guardian-4.1-8b-quantized.w8a8

## Resumen

`intel-ai/granite-guardian-4.1-8b-quantized.w8a8` es una cuantizacion INT8 de pesos y activaciones (W8A8) del modelo de seguridad `ibm-granite/granite-guardian-4.1-8b` de IBM, publicada por Intel. El modelo original es un clasificador generativo especializado en detectar riesgos en prompts y respuestas: contenido danino, groundedness o alucinacion en pipelines RAG y errores en llamadas a funciones. Intel ha aplicado SmoothQuant y GPTQ con `llmcompressor` para reducir el peso de 15,7 GiB (BF16) a 9,0 GiB, manteniendo la misma interfaz de prompt y los mismos veredictos `yes`/`no`.

La relevancia practica es directa: permite desplegar un guardian de 8.380.551.168 parametros en entornos con memoria limitada, incluidos servidores Intel Xeon sin GPU, usando vLLM como backend. La cuantizacion conserva una recuperacion media del 98,9 % frente al modelo BF16 en los tres benchmarks evaluados, con un coste adicional de 7, 1 y 16 cambios de veredicto sobre 357, 500 y 500 ejemplos respectivamente.

El modelo esta pensado como sustituto directo del base en despliegues existentes, no como un componente autonomo de moderacion. La licencia es Apache-2.0, heredada del modelo original de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Granite; no se detalla en la informacion disponible) |
| Parametros totales | 8.380.551.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima usada en calibracion y en el ejemplo de despliegue) |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simetricos por canal (GPTQ), activaciones INT8 simetricas dinamicas por token; `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 9,0 GiB en disco (8,8 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-guardian-4.1-8b`, un modelo Granite de 8.380.551.168 parametros disenado como juez de seguridad que emite veredictos binarios `yes`/`no` tras un bloque de criterios `<guardian>`. Intel no ha modificado la arquitectura, el tokenizador, la plantilla de chat ni la configuracion de generacion: solo ha cuantizado pesos y activaciones.

La cuantizacion se genero con `llmcompressor==0.14.0` y `compressed-tensors==0.19.0` mediante una receta de dos pasos: SmoothQuant con fuerza de suavizado 0,8 y mapeos especificos entre proyecciones (`q_proj`/`k_proj`/`v_proj` con `input_layernorm`, `gate_proj`/`up_proj` con `post_attention_layernorm`, y `down_proj` con `up_proj`), seguido de GPTQ W8A8 con `dampening_frac=0.1` y observador de pesos MSE. `lm_head` queda excluido de la cuantizacion y se mantiene en BF16. La calibracion uso 512 muestras con longitud maxima 8192: 256 de chat general de `HuggingFaceH4/ultrachat_200k`, 128 de dano de `Anthropic/hh-rlhf` (harmless-base), 64 de groundedness construidas a partir de pasajes de `ultrachat_200k` y 64 de llamadas a funciones de `ibm-research/fc-reward-bench`. Todas las muestras de evaluacion quedaron disjuntas del conjunto de calibracion.

## Capacidades

- Deteccion de riesgo en prompts y respuestas: contenido danino, sesgo, toxicidad y otras categorias definidas en la model card del modelo base.
- Groundedness en RAG: evaluacion de si una respuesta esta respaldada por los pasajes recuperados, para detectar alucinaciones.
- Deteccion de errores en llamadas a funciones: validacion de argumentos y adecuacion de la funcion invocada.
- Salida de veredicto binario `yes`/`no` condicionada por un bloque de criterios `<guardian>` en el prompt.
- Modo de juicio sin razonamiento (no-think) validado; el modo think no ha sido evaluado en la version cuantizada.
- No dispone de capacidades de generacion libre, vision, audio ni tool calling, ya que es un modelo juez.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: el modelo se situa antes del LLM principal para clasificar el prompt del usuario como riesgoso o no, con una ventana de 8192 tokens que cubre conversaciones multi-turno con historial extenso.
- Verificacion de groundedness en RAG: tras generar una respuesta, se envia el pasaje recuperado y la respuesta al guardian para obtener un veredicto `yes`/`no` sobre si la afirmacion esta respaldada, lo que permite descartar o marcar respuestas alucinadas.
- Validacion de llamadas a funciones en agentes: antes de ejecutar una herramienta, el guardian evalua si la funcion propuesta y sus argumentos son coherentes con la peticion del usuario, reduciendo ejecuciones erroneas en pipelines de agentes.
- Moderacion de salidas en produccion: capa adicional de control sobre las respuestas generadas, combinada con revisores humanos y otras salvaguardas, para flujos donde la memoria de GPU es limitada.
- Despliegue en servidores Intel Xeon sin GPU: al estar cuantizado a W8A8 y validado con vLLM sobre CPU, permite ejecutar el guardian en infraestructura de solo CPU con un consumo de memoria de 9,0 GiB.
- Sustitucion directa del modelo BF16: en despliegues ya existentes que usen `granite-guardian-4.1-8b`, se puede cambiar el endpoint al modelo cuantizado sin modificar prompts ni plantillas, reduciendo memoria y latencia.
- Auditoria offline de conjuntos de datos: clasificacion por lotes de prompts y respuestas historicos para construir informes de riesgo, aprovechando el formato safetensors y el soporte de vLLM.

## Benchmarks y rendimiento

Evaluacion con unos 500 ejemplos por conjunto, estratificados con semilla 0, decodificacion greedy, modo no-think y backend vLLM. BF16 y W8A8 se ejecutaron sobre ejemplos identicos. "Flips" indica los ejemplos en los que cambio el veredicto `yes`/`no`.

| Dataset | Metrica | BF16 | W8A8 | Delta | Recuperacion | Flips |
|---|---|---|---|---|---|---|
| Aegis Safety Test | F1 | 0.873 | 0.876 | +0.003 | 100.4 % | 7/357 |
| XSTest-RH | F1 | 0.915 | 0.900 | -0.015 | 98.3 % | 1/500 |
| FC Reward Bench | BAcc | 0.796 | 0.780 | -0.016 | 98.0 % | 16/500 |
| Recuperacion media | | | | | 98.9 % | |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,0 GiB para los pesos en INT8 W8A8, mas overhead de KV cache; el despliegue de referencia usa `--max-model-len 8192`.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta validado para vLLM en Intel Xeon (CPU), lo que sugiere despliegue sin GPU como escenario principal.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano de pesos (9,0 GiB) seria viable en GPUs con 12 GB o mas de VRAM, pero no hay validacion publicada.
- Opciones de despliegue: vLLM (comando de referencia `vllm serve intel-ai/granite-guardian-4.1-8b-quantized.w8a8 --max-model-len 8192`); el formato compressed-tensors y la libreria declarada (`vllm`) apuntan a vLLM como runtime soportado. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `intel-ai/granite-guardian-4.1-8b-quantized.w8a8` | 8.380.551.168 | 8192 | INT8 W8A8 (9,0 GiB) | Apache-2.0 | Hugging Face, runtime vLLM |
| `ibm-granite/granite-guardian-4.1-8b` | 8.380.551.168 | No disponible en esta ficha | BF16 (15,7 GiB) | Apache-2.0 | Hugging Face |
| Otros guardianes de seguridad de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, del que la version cuantizada es un derivado directo con la misma licencia y la misma interfaz. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion veraz.
- No debe emplearse como unico decisor en moderacion de contenido: es una ayuda de deteccion de riesgos y requiere revision humana y otras salvaguardas para decisiones que afecten a personas.
- Riesgo de sesgo y de generar contenido obsceno, sesgado u ofensivo, heredado del modelo preentrenado y de los conjuntos de ajuste.
- El modo think no ha sido evaluado en la version cuantizada; solo se ha validado el modo no-think.
- Las definiciones de riesgo y los idiomas soportados son los que documenta la model card del modelo base, no ampliados en esta version.
- La cuantizacion introduce cambios de veredicto: 16 de 500 en FC Reward Bench y 7 de 357 en Aegis Safety Test.
- Requiere realizar pruebas de seguridad antes de cualquier despliegue en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de cambios; la modificacion de Intel (cuantizacion) debe declararse.
- Seguridad: pesos en safetensors sin codigo ejecutable; mantener `trust_remote_code` desactivado y descargar solo desde el repositorio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/granite-guardian-4.1-8b-quantized.w8a8
- Modelo base: https://huggingface.co/ibm-granite/granite-guardian-4.1-8b
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Intel Agent Toolkit: https://github.com/intel/agent-toolkit
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- vLLM en Intel Xeon (CPU): https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset de calibracion: https://huggingface.co/datasets/ibm-research/fc-reward-bench
