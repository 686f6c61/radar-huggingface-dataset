# Nanthasit/sakthai-coder-browser

## Resumen

SakThai Coder Browser es un ajuste fino (fine-tuning) de Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario Nanthasit, orientado a la emision de acciones de navegador como llamadas a herramientas (tool calling). El repositorio contiene los pesos fusionados (merged) resultantes de combinar el modelo base con un adaptador rsLoRA entrenado sobre un conjunto de datos propio de 247 filas para automatizacion de navegador.

El modelo tiene 1.543.714.304 parametros y una ventana de contexto que hereda del modelo base Qwen2.5-Coder-1.5B-Instruct (32.768 tokens segun la documentacion publica de Qwen, aunque la model card no lo explicita). Sin embargo, el propio autor lo marca explicitamente como **roto** con la etiqueta `broken` y advierte de que no debe usarse: la evaluacion realizada el 30 de diciembre de 2026 en una Tesla T4 con PyTorch y bfloat16 muestra fallos intermitentes de generacion (una respuesta vacia de un solo token EOS en el benchmark `bench_nav_click_extract_s42`) y argumentos JSON con doble serializacion.

Su relevancia actual es, por tanto, documental y de aprendizaje: sirve como caso practico de que un adaptador LoRA defectuoso puede reproducir los mismos errores tras una re-fusion limpia, y como ejemplo de diagnostico de fallos en fine-tuning para tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decodificador denso) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en este repositorio (el autor publica un GGUF F32 defectuoso en un repo aparte) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), compatible con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decodificador denso de 1.500 millones de parametros aproximadamente, especializado en codigo. Sobre el se entreno un adaptador rsLoRA (Low-Rank Adaptation con rank-stabilized) que posteriormente se fusiono en los pesos base para generar este repositorio. Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-coder-browser (247 filas), complementado con Nanthasit/sakthai-irrelevance-supplement, orientados a ensenar al modelo a emitir acciones de navegador (navegacion, clic, extraccion) como llamadas a herramientas en formato estructurado.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO. El autor si documenta un diagnostico tecnico relevante: el fallo de bucle de espacios en blanco observado en julio de 2026 no se debia a sesgos de atencion (Qwen2.5-Coder-1.5B-Instruct tiene sesgos no nulos de forma nativa, con `layer0.k_proj.bias` absmean 27,6991 y absmax 354,0), sino a la evaluacion mediante una exportacion GGUF malformada. La re-fusion desde el modelo base limpio con el adaptador `sakthai-coder-browser-lora` reproduce exactamente los mismos resultados defectuosos (6/7 salidas correctas, con fallo en `bench_nav_click_extract_s42` de un token EOS y argumentos JSON doblemente serializados), lo que confirma que el defecto reside en el adaptador entrenado.

## Capacidades

- Generacion de texto conversacional y de codigo (heredadas del modelo base).
- Tool calling / function calling orientado a automatizacion de navegador: emision de acciones como llamadas a herramientas en JSON.
- Capacidad de navegacion, clic y extraccion de informacion en prompts especificos de browser automation (con fallos intermitentes documentados).
- Razonamiento multi-paso limitado, no validado como agente autonomo en produccion.
- Multilingue: solo ingles (`en`).
- Sin capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion sobre fallos de fusion de LoRA: replicar el pipeline de re-fusion desde el modelo base limpio con el adaptador defectuoso para estudiar por que un defecto persiste tras merging. El repositorio incluye los logs en `.eval_results/` y el benchmark de reproduccion.
- Auditoria de datasets de tool calling: el dataset de 247 filas y el suplemento de irrelevancia sirven como ejemplo de como estructurar datos para ensenar formato de llamada a herramientas, identificando problemas de doble serializacion JSON.
- Formacion en diagnostico de modelos: usar la comparacion entre GGUF malformado (freq\_base 10000, sin merges ni chat template) y evaluacion PyTorch en bfloat16 como caso practico de depuracion de exportaciones.
- Referencia negativa en benchmarks internos: emplear `bench_nav_click_extract_s42` (seed 42, temperatura 0,2) como prueba de regresion para validar que un candidato nuevo no repite el fallo de un token EOS vacio.
- Exploracion de modelos pequenos para automatizacion web en entornos con poca VRAM: con 1.5B parametros el modelo cabe en GPUs consumer, lo que permite prototipar pipelines de agentes de navegador aunque el resultado no sea apto para produccion.
- Base comparativa para el resto de la familia SakThai: el autor recomienda SakThai 3B v8.1 como modelo funcional de la misma linea, por lo que este repositorio sirve para trazar la evolucion entre versiones.

## Benchmarks y rendimiento

El autor publica un unico resultado en la model card: en pruebas de humo con PyTorch y bfloat16 el 30 de diciembre de 2026 se obtuvieron 0 tensores NaN/Inf y 6/7 respuestas no vacias (4/5 prompts de tool calling de navegador y 2/2 prompts sin herramientas), pero `bench_nav_click_extract_s42` fallo con un unico token EOS vacio (`output_tokens=1`) y se emitieron argumentos JSON doblemente serializados. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en bfloat16 o float16 para 1.543.714.304 parametros, mas overhead de activaciones y cache KV segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor valido en una Tesla T4 (16 GB) en Google Colab.
- Cabe en GPU consumer: si, incluidas RTX 3060 12 GB, RTX 4060 8 GB y superiores; en cuantizacion de 4 bits podria caber en GPU de 4 GB.
- Opciones de despliegue: transformers (validado por el autor con bfloat16), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM previsiblemente por compatibilidad con Qwen2, llama.cpp/Ollama no validados (el GGUF publicado por el autor esta malformado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|
| SakThai Coder Browser | 1,54 B | no disponible en la card | Apache 2.0 | Roto; el autor recomienda no usarlo |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 tokens (segun doc. publica de Qwen) | Apache 2.0 | Operativo; modelo base limpio |
| Nanthasit/sakthai-coder-browser-lora | adaptador sobre 1,5 B | depende del base | Apache 2.0 | Adaptador fuente con el mismo defecto |
| Nanthasit/sakthai-context-3b-merged-v8.1 | aproximadamente 3 B | no disponible | no disponible | Modelo recomendado por el autor como alternativa funcional |

No se proporcionan resultados de benchmarks comparativos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El autor etiqueta explicitamente el modelo como `broken` y advierte: "Do not use". No es apto para produccion.
- Fallo documentado de generacion: en `bench_nav_click_extract_s42` (seed 42, temperatura 0,2) emite un unico token EOS vacio, generando respuestas en blanco.
- Argumentos de llamada a herramientas doblemente serializados en JSON, lo que rompe parsers estrictos de function calling.
- El defecto persiste tras re-fusion desde el modelo base limpio con el adaptador, por lo que no se corrige re-mergeando: requiere re-entrenamiento desde cero.
- La exportacion GGUF asociada esta malformada (7,11 GB en F32, `rope.freq_base=10000`, `pre="default"`, sin merges ni chat template).
- Idiomas: solo ingles; sin soporte multilingue validado.
- Riesgo de alucinacion no evaluado y sesgos no cuantificados.
- Contexto: no explicitado en el repositorio; depende del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el estado roto lo desaconseja en cualquier caso.
- La model card contiene extensa narrativa personal del autor (historia de la familia SakThai) que no aporta informacion tecnica y no debe confundirse con documentacion de capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Version GGUF (defectuosa): https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-coder-browser
- Dataset complementario: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Alternativa funcional recomendada por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
