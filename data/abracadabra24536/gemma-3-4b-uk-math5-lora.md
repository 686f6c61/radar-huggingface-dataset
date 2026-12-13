# AbraCadabrA24536/gemma-3-4b-uk-math5-lora

## Resumen

El modelo `AbraCadabrA24536/gemma-3-4b-uk-math5-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-3-4b-it` de Google. Lo desarrolla el usuario AbraCadabrA24536 y esta especializado en la resolucion de problemas de matematicas de quinto de primaria en ucraniano mediante un paradigma estructurado de "Plan-and-Code" (razonamiento asistido por programa). No es un modelo completo, sino un adaptador que debe cargarse junto al modelo base.

El adaptador resuelve un problema muy concreto: dotar a un modelo multimodal pequeno (4B parametros) de capacidad fiable para resolver ejercicios aritmeticos escolares en ucraniano, con pasos intermedios verificables. Para ello se emplea destilacion desde modelos maestros mayores (Qwen3-14B y Qwen3-8B) y filtrado por ejecucion determinista en un sandbox de Python (rejection sampling).

Su relevancia es acotada pero ilustrativa: demuestra que un LoRA de rango 16 sobre un modelo de 4B puede alcanzar el 97,71% de acierto en un split de validacion de 306 problemas, superando claramente al modelo base con prompting Plan-and-Code (90,85%) y a una variante entrenada con DPO (89,87%). El repositorio ocupa 0,2 GB y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal (Gemma 3) |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `max_seq_length=1024`) |
| Tipos de cuantizacion | QLoRA en entrenamiento (4 bits); el adaptador es compatible con cuantizacion del base, pero no se detallan formatos |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA | r=16, lora_alpha=16, lora_dropout=0.05 |
| Modelo base | google/gemma-3-4b-it (via unsloth/gemma-3-4b-it) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal de 4B parametros. El entrenamiento es un QLoRA SFT con rango 16 y alpha 16 sobre todas las capas lineales, con enmascaramiento de perdida solo en las respuestas (`train_on_responses_only`). Los hiperparametros son `lr=8e-5`, scheduler coseno, 1,5 epocas y tamano de batch efectivo de 16.

La innovacion principal es el pipeline de datos: se destilaron soluciones paso a paso en formato Plan-and-Code desde Qwen3-14B y Qwen3-8B, se filtraron mediante ejecucion determinista en un sandbox de Python (rejection sampling) y se sobremuestrearon habilidades propensas a error (D-MUL10, F-MIXED, F-REDUCE, N-GCD, N-ROUND, U-MASS). El dataset asociado es `ucu-ai-hw4-uk-math-grade5`. No se menciona uso de RLHF; si una variante comparada con DPO, que obtiene resultados inferiores al SFT destilado.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano.
- Razonamiento estructurado Plan-and-Code: genera un plan y codigo Python ejecutable como paso intermedio.
- Verificabilidad: las soluciones pueden validarse ejecutando el codigo generado.
- Especializacion en habilidades aritmeticas concretas: multiplicacion por potencias de 10, fracciones mixtas, reduccion de fracciones, MCD, redondeo y conversiones de masa.
- Capacidades del modelo base heredadas (generacion de texto, vision, tool calling de Gemma 3), aunque no se documentan ni se validan en esta ficha.
- No se documenta soporte de agentes multi-paso ni capacidades multilingues mas alla del ucraniano.

## Casos de uso

- Tutoria automatizada de matematicas escolares en ucraniano: el adaptador genera soluciones paso a paso con codigo verificable, adecuado para plataformas educativas que necesitan explicaciones auditables.
- Generacion de ejercicios resueltos para profesores: dado un enunciado, produce plan, codigo y resultado, reduciendo el tiempo de preparacion de material.
- Evaluacion automatica con verificacion: al ejecutar el codigo Python generado en sandbox, se puede comprobar la correccion de la respuesta sin depender solo del texto.
- Prototipado de asistentes educativos en bajo coste: al ser un LoRA sobre 4B, cabe en GPUs de consumo y permite iterar rapidamente en entornos con recursos limitados.
- Investigacion en destilacion y rejection sampling: el pipeline documentado sirve como referencia para construir adaptadores especializados con datos verificados.
- Filtrado de calidad en datasets educativos: el adaptador puede usarse como juez para descartar soluciones erroneas en corpus de matematicas escolares en ucraniano.
- Demostracion de Plan-and-Code en modelos pequenos: util para comparar tecnicas (SFT destilado vs DPO vs prompting) en tareas acotadas.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (n=306):

| Configuracion | Precision |
|---|---|
| Gemma-3-4B (Plan + Code, zero/2-shot) | 90,85% (278/306) |
| Gemma-3-4B (DPO sobre errores tipicos) | 89,87% (275/306) |
| Gemma-3-4B (LoRA SFT destilado de Qwen3-14B) | 97,06% (297/306) |
| Gemma-3-4B (LoRA SFT destilado de Qwen3-8B) | 97,71% (299/306) |

No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base de 4B en 4 bits requiere aproximadamente 3-4 GB, mas overhead de contexto y activaciones.
- GPU recomendadas: no especificadas; por tamano, una RTX 3090/4090 (24 GB) o superior permite cargar el base en 4 bits con margen. A100/H100 no son necesarias pero validas para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4 bits (no confirmado en la model card).
- Opciones de despliegue: el ejemplo oficial usa `unsloth` con `FastLanguageModel` y `load_in_4bit=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (split propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Gemma-3-4B) | 4B base + LoRA r=16 | no disponible | 97,71% (n=306) | no disponible | Hugging Face |
| Gemma-3-4B-it con prompting Plan-and-Code | 4B | no disponible | 90,85% (n=306) | licencia Gemma | Hugging Face |
| Gemma-3-4B-it con DPO | 4B | no disponible | 89,87% (n=306) | licencia Gemma | Hugging Face |

No se dispone de comparaciones con otros adaptadores especializados en matematicas ucranianas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: solo matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta validado.
- No es un modelo autonomo: requiere cargar el modelo base `google/gemma-3-4b-it` y la libreria PEFT/unsloth.
- Evaluacion limitada a un split de 306 ejemplos; no hay benchmarks estandar ni evaluacion externa.
- Licencia no declarada en la informacion disponible: verificar antes de uso comercial, especialmente por las restricciones de la licencia Gemma del modelo base.
- Riesgo de alucinacion en enunciados fuera de distribucion o con formato distinto al de entrenamiento.
- Dependencia del sandbox de Python para el paradigma Plan-and-Code: en produccion es necesario ejecutar codigo generado con aislamiento adecuado.
- Sin datos sobre sesgos, robustez multilingue ni comportamiento con contexto largo.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AbraCadabrA24536/gemma-3-4b-uk-math5-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo base (variante usada en entrenamiento): https://huggingface.co/unsloth/gemma-3-4b-it
- Dataset: https://huggingface.co/datasets/ucu-ai-hw4-uk-math-grade5
- Libreria PEFT: https://huggingface.co/docs/peft
- Unsloth: https://github.com/unslothai/unsloth
