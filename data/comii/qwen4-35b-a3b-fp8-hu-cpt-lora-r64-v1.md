# comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v1

## Resumen

El modelo `comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v1` es un adaptador LoRA de PEFT, no un modelo completo, desarrollado por el usuario comii. Se trata de un ajuste de preentrenamiento continuado (continued pretraining, CPT) sobre el checkpoint `Qwen/Qwen4-35B-A3B-FP8` de Qwen Team, orientado especificamente al húngaro. El adaptador se entrena sobre texto de la Wikipedia en húngaro (configuracion `20231101.hu`) con el objetivo de mejorar la modelizacion del lenguaje en ese idioma.

El problema que aborda es concreto: el modelo base Qwen4, pese a su tamano, no esta optimizado para húngaro, un idioma de recursos limitados en muchos LLM. El autor reporta una reduccion de la perplejidad en validacion de Wikipedia húngara del 37,7 % (de 7,304 a 4,552) respecto al base FP8, medida sobre 250.635 tokens evaluados. Esta es la unica metrica publicada y cubre exclusivamente continuacion de texto estilo Wikipedia.

La relevancia es doble: por un lado demuestra un flujo de trabajo reproducible de CPT con LoRA sobre un modelo grande en FP8; por otro, el adaptador es experimental y de alcance estrecho (solo continuacion de texto, sin evaluacion de chat ni de instrucciones). El adaptador pesa 76.677.120 valores FP32 en 500 tensores safetensors, con un repo de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen4-35B-A3B en FP8; adapta proyecciones de atencion y proyecciones MLP de shared-expert en las 40 capas de lenguaje |
| Parametros totales | No disponible para el adaptador (76.677.120 valores de pesos LoRA); el modelo base es 35B-A3B |
| Parametros activos | No disponible (el base es MoE A3B, ~3B activos segun nomenclatura) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | Base en FP8; adaptador en FP32 (500 tensores safetensors) |
| Idiomas soportados | Hungano (hu); el base soporta multilenguaje pero no se especifica |
| Licencia | CC BY-SA 4.0 (adaptador); base Qwen bajo Apache 2.0 |
| Formato de pesos | safetensors (adapter_model); libreria PEFT 0.22.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 64 y dropout 0,05, aplicado sobre las proyecciones de atencion y las proyecciones MLP de shared-expert en las 40 capas de lenguaje del modelo base Qwen4-35B-A3B-FP8. Se inicializa a partir de un adaptador piloto anterior y se entrena con objetivo de modelado de lenguaje causal (preentrenamiento continuado). El entrenamiento uso secuencia de 1.024 tokens, acumulacion de gradiente de 8 pasos, learning rate 5e-5, 81 pasos de warmup, semilla 42 y un total de 2.689 pasos de optimizador, procesando 22.023.168 tokens.

Los datos provienen de la configuracion `20231101.hu` del dataset `wikimedia/wikipedia` en la revision `b04c8d1ceb2f5cd4588862100d08de323dccfbaa`. El split es a nivel de articulo, con comprobaciones de IDs duplicados y texto exacto duplicado, y exclusion de los IDs de articulos del piloto. El conjunto consta de 22.446 ejemplos de entrenamiento y 265 de validacion. No se menciona RLHF ni DPO; es CPT puro. La innovacion destacable es el uso de FP8 en el base durante el entrenamiento y la verificacion de que la revision del dataset coincidia con el manifiesto del piloto.

## Capacidades

- Continuacion de texto en húngaro estilo Wikipedia: es la capacidad entrenada y evaluada; el adaptador mejora la perplejidad en este dominio concreto.
- Modelado de lenguaje causal: hereda del base la generacion autoregresiva, aunque el ajuste se limita a texto enciclopedico.
- Capacidades del base no evaluadas en el adaptador: el checkpoint Qwen4-35B-A3B-FP8 es multimodal (la carga usa `AutoModelForMultimodalLM`), por lo que podria conservar vision y otras capacidades, pero no hay evaluacion que lo confirme tras el CPT.
- Tool calling / function calling: no evaluado en el adaptador; disponible en el base segun su propia model card, no verificable aqui.
- Agentes y razonamiento multi-paso: no evaluado.
- Capacidades multilingues: el adaptador esta orientado solo a húngaro; el resto de idiomas no se ha medido.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion y autocompletado de texto enciclopedico en húngaro: el adaptador reduce la perplejidad un 37,7 % en validacion de Wikipedia húngara, por lo que es adecuado para tareas de continuacion y redaccion de articulos en ese registro.
- Enriquecimiento de articulos de Wikipedia o wikis internas en húngaro: dado que se entreno sobre ese corpus, puede asistir en la redaccion de borradores y expansiones de secciones con estilo enciclopedico.
- Prototipado de asistentes de escritura en húngaro: como capa de adaptacion sobre el base, permite experimentar con generacion en húngaro sin reentrenar el modelo completo.
- Investigacion en CPT de bajo coste: sirve como referencia reproducible (rank, alpha, pasos, tokens, semilla) para estudiar el efecto del CPT con LoRA sobre modelos MoE grandes en FP8.
- Generacion de texto sintetico en húngaro para aumento de datos: util para crear corpus de dominio enciclopedico que alimenten otros pipelines, con la cautela de la licencia CC BY-SA.
- Evaluacion comparativa de adaptadores: al publicar la perplejidad en dos splits (validacion y holdout piloto, 6,0514), permite comparar tecnicas de CPT sobre el mismo base.

## Benchmarks y rendimiento

| Checkpoint | Loss | Perplejidad | Tokens evaluados |
|---|---:|---:|---:|
| Base FP8 original | 1,9884 | 7,3040 | 250.635 |
| Piloto antes del run completo | 1,6725 | 5,3252 | 250.635 |
| Adaptador final (paso 2.689) | 1,5155 | 4,5519 | 250.635 |

El adaptador final alcanzo perplejidad 6,0514 en un holdout piloto separado con 24.552 tokens evaluados. La loss de validacion final fue un 23,8 % inferior al base y un 9,4 % inferior al piloto. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (0,3 GB en FP32); el coste real lo determina el modelo base.
- Modelo base Qwen4-35B-A3B-FP8: requiere un entorno con soporte FP8 (GPUs Hopper como H100, o Ada con soporte FP8) y suficiente memoria para un modelo de 35B en FP8, aproximadamente 35 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: H100 (FP8 nativo), A100 80 GB (sin FP8 nativo, requiere conversion o fallback), multiples RTX 4090/5090 con `device_map="auto"` si la memoria agregada lo permite.
- Cabe en consumer GPU: no en una sola GPU de 24 GB; requiere multi-GPU o cuantizacion adicional del base.
- Despliegue: el ejemplo oficial usa PyTorch, Transformers 5.27.0, Accelerate y PEFT 0.22.0 con `PeftModel.from_pretrained`. Para servir en produccion habria que fusionar el adaptador o usar vLLM/TGI con soporte de adaptadores LoRA (no documentado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen4-35B-A3B-FP8) | LoRA r64 sobre base 35B-A3B | No disponible | Perplejidad 4,55 en Wikipedia hu | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| Base Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | No disponible | Perplejidad 7,30 en Wikipedia hu | Apache 2.0 | Hugging Face |
| Adaptadores CPT hungaro alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores LoRA para húngaro comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Alcance estrecho: solo se ha evaluado continuacion de texto estilo Wikipedia; el comportamiento en chat, seguimiento de instrucciones, exactitud factual y otros registros del húngaro no se ha medido.
- Sin evaluacion multilingue ni multimodal: aunque el base es multimodal, no hay datos sobre si el CPT degrada esas capacidades.
- Riesgo de alucinacion: inherente al base y no mitigado por el CPT; el entrenamiento sobre Wikipedia no garantiza veracidad.
- Sesgos: el corpus es Wikipedia húngara, con los sesgos de cobertura y sesgo editorial de la comunidad; no se documenta analisis de sesgo.
- Licencia CC BY-SA 4.0 en el adaptador: impone atribucion y compartir igual; el uso comercial combinado con el base Apache 2.0 requiere atencion a las obligaciones de la licencia ShareAlike sobre la obra derivada.
- Seleccion de checkpoint sobre el split de validacion: la perplejidad final puede estar optimistamente sesgada; el holdout piloto (6,0514) es mas conservador.
- Dependencia de revision exacta: el adaptador requiere el checkpoint del base en la revision `aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c`; otras revisiones pueden romper la compatibilidad.
- Experimental y sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Secuencia de entrenamiento corta (1.024 tokens): puede limitar el rendimiento en contextos largos pese a la ventana del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia/tree/b04c8d1ceb2f5cd4588862100d08de323dccfbaa/20231101.hu
- Dataset card de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Wikipedia en hungaro: https://hu.wikipedia.org/
- Terminos de uso de Wikimedia: https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
