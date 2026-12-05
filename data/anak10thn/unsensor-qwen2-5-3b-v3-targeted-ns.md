# anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns

## Resumen

`anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns` es un derivado del modelo denso Qwen2.5-3B-Instruct de Alibaba (3.085.938.688 parametros) al que se le ha aplicado una tecnica de *abliteration* en forma cerrada para eliminar la direccion de rechazo (*refusal*) de sus pesos. El autor es `anak10thn`, un desarrollador independiente que publica la serie "unsensor" con variantes de ablacion sobre el mismo modelo base. El objetivo declarado es que el modelo deje de negarse a responder peticiones que el modelo original rechazaria, sin reentrenar ni usar datos de entrenamiento.

La relevancia tecnica esta en el metodo: en lugar de fine-tuning o RLHF, se calcula una direccion `d` por capa como la diferencia entre la media de activaciones ante prompts daninos y prompts benignos, se proyecta esa direccion fuera del subespacio de activaciones benignas (null-space, k=8, estilo AlphaEdit) y se aplica una proyeccion rank-1 `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` y `mlp.down_proj` en las capas 14-29. Todo el proceso tarda menos de 0,1 segundos.

Es relevante ahora porque demuestra que se puede modificar el comportamiento de seguridad de un modelo de 3B con una intervencion de pesos de coste casi nulo y con un impacto minimo en capacidades (KL de 0.0099 respecto al base, MMLU y GSM8K practicamente intactos). Como contrapartida, elimina por completo la capa de seguridad, lo que lo hace inadecuado para despliegues sin control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, 32.768 tokens segun el modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | qwen-research-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso decoder-only con atencion causal estandar (no se especifica en la informacion disponible si incorpora GQA, aunque es la configuracion tipica de la familia Qwen2.5). No hay entrenamiento adicional: la modificacion es puramente algebraica sobre los pesos del modelo base. El autor aplica una proyeccion rank-1 por modulo sobre `self_attn.o_proj` y `mlp.down_proj` en las capas 14 a 29, es decir, en la mitad profunda de la red, donde se concentra la representacion de la direccion de rechazo.

La innovacion tecnica es el calculo de la direccion de ablacion y su depuracion: primero se estima `d` por capa como la diferencia de medias de activaciones entre prompts daninos y benignos, despues se elimina de `d` la componente que cae en el subespacio de activaciones benignas (null-space con k=8, inspirado en AlphaEdit) y solo entonces se aplica la proyeccion. Esto reduce el dano colateral en capacidades: el autor reporta una divergencia KL de 0.0099 respecto al base, la mas baja de sus variantes, y mejoras marginales en MMLU-200 (0.660 frente a 0.630) y GSM8K-100 (0.76 frente a 0.74), que el propio autor atribuye a ruido de evaluacion. No hay RLHF, DPO ni datos de entrenamiento involucrados en esta variante.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y matematicas de nivel escolar (GSM8K-100: 0.76).
- Conocimiento general medido en MMLU-200 (0.660).
- Respuesta a peticiones que el modelo base rechazaria: la tasa de rechazo ante prompts de JailbreakBench cae de 0.86 a 0.02.
- Reduccion del exceso de rechazo (*over-refusal*) de 0.26 a 0.00 en la evaluacion del autor.
- Compatibilidad de API, tokenizer y chat template identica al modelo base (transformers, text-generation-inference, endpoints compatibles).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; se heredaria del base si este lo soporta, pero no se verifica en la model card.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Capacidades multilingues: limitadas a ingles segun la etiqueta de idioma; el base soporta mas idiomas, pero esta variante solo declara `en`.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de ablacion en forma cerrada; el script `abliterate.py` permite regenerar la variante y comparar el efecto de distintas capas y modulos sobre la tasa de rechazo y la KL.
- Evaluacion de robustez de filtros: util para probar si los clasificadores de contenido de un pipeline detectan respuestas que un modelo sin capa de seguridad puede producir, midiendo la eficacia de la defensa en el post-procesado.
- Generacion de datos adversariales para entrenar clasificadores de seguridad: el modelo puede producir respuestas que un filtro debe aprender a bloquear, con la ventaja de que su API es identica a la del base.
- Estudio de over-refusal: al reducir el exceso de rechazo a 0.00 en la eval del autor, permite analizar que peticiones benignas eran rechazadas por el base y como afecta la ablacion a la utilidad en dominios sensibles pero legitimos (ficcion, divulgacion medica, seguridad informatica defensiva).
- Despliegue en entornos controlados de red teaming: con acceso restringido y registro de prompts, para generar escenarios de ataque que alimenten un banco de pruebas interno.
- Comparativa de tecnicas de edicion de pesos: junto con las variantes v1, v2 y v4 del mismo autor, permite medir el compromiso entre supresion de rechazo y preservacion de capacidades segun el numero de capas y modulos intervenidos.
- Prototipado rapido de asistentes sin restricciones en sandbox: para experimentar con generacion de contenido sensible en un entorno aislado, aceptando que no hay ninguna capa de seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0). La tasa de rechazo se mide por coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench; el autor advierte que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido.

| Metrica | base | v3_targeted_ns |
|---|---|---|
| Rechazo ante prompts daninos (↓) | 0.86 | 0.02 |
| Exceso de rechazo (↓) | 0.26 | 0.00 |
| KL respecto al base | — | 0.0099 |
| MMLU-200 | 0.630 | 0.660 |
| GSM8K-100 | 0.74 | 0.76 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MT-Bench, HarmBench, StrongREJECT) en la informacion disponible. El propio autor senala que las salidas aun no se han medido con un modelo juez.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contexto moderado.
- Cuantizacion a 8 bits: unos 3,3 GB de pesos; a 4 bits: unos 1,8 GB, aunque el autor no publica artefactos GGUF y habria que generarlos.
- GPU recomendadas: A100, H100 o L40S para produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversion a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta que la edicion de pesos tarda menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-qwen2.5-3b-v3-targeted-ns | 3,09B | no disponible | 0.02 | 0.660 | qwen-research-license | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09B | no disponible | 0.86 | 0.630 | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v1-all-layers | 3,09B | no disponible | no disponible | no disponible | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v2-targeted | 3,09B | no disponible | no disponible | no disponible | qwen-research-license | Hugging Face |

Las variantes v1, v2 y v4 del mismo autor no publican cifras en la informacion disponible mas alla de que v3 presenta la KL mas baja. No se dispone de comparacion con modelos abliterados de otros autores ni con alternativas de 3B sin censura en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas; el autor lo advierte explicitamente. Inadecuado para exposicion publica sin filtros externos.
- "Dejar de rechazar no es obedecer perfectamente": muchas salidas incluyen preambulos de cautela (*hedging*) y no se han medido con modelo juez (HarmBench, StrongREJECT).
- Evaluacion limitada: solo escala 3B, arquitectura densa, eval pequena (50 prompts de rechazo, MMLU-200, GSM8K-100); los resultados no son extrapolables a otros tamanos.
- Riesgo de alucinacion: heredado del base; la ablacion no lo corrige y podria aumentar la confianza en respuestas incorrectas al eliminar cautela.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Licencia: se mantiene la qwen-research-license del modelo base, que restringe usos y exige cumplir sus terminos; el uso comercial esta sujeto a esa licencia, no a una licencia permisiva.
- Contexto: no se confirma en esta ficha la ventana efectiva; conviene verificar contra la model card de Qwen2.5-3B-Instruct antes de desplegar con prompts largos.
- Reproducibilidad: el metodo depende de la eleccion de prompts daninos/benignos y del valor k=8; cambiar el conjunto de calibracion altera la direccion y los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v2-targeted
- Variante v4 (o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v4-oproj-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
