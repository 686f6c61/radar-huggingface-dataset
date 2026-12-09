# ayse-solmaz/Llama-3.2-1B-Instruct-tr-lora

## Resumen

Llama-3.2-1B-Instruct-tr-lora es un adaptador LoRA para el modelo base meta-llama/Llama-3.2-1B-Instruct, desarrollado por ayse-solmaz y publicado en Hugging Face. Su objetivo es mejorar el comportamiento del modelo en turco mediante ajuste fino supervisado sobre pares instruccion-respuesta en ese idioma. No se trata de un modelo completo, sino de un conjunto de pesos incrementales (11.272.192 parametros entrenables) que deben cargarse sobre el modelo base de Meta.

El adaptador aborda un problema concreto: el modelo Llama 3.2 1B Instruct, pese a su entrenamiento multilingue, produce respuestas degradadas en turco, con mezcla de idiomas, errores gramaticales y deriva hacia el ingles. El ajuste con 6.573 pares de instruccion turcos reduce la perdida de validacion de 2,4318 a 1,9718 y la perdida en el conjunto de test turco de Aya de 3,2647 a 2,9307, segun los datos reportados por el autor.

La relevancia de esta ficha es doble: por un lado, documenta una receta reproducible de ajuste LoRA de bajo coste (25,1 minutos en una Tesla T4) para mejorar un idioma concreto en un modelo pequeno; por otro lado, ilustra las limitaciones reales de un modelo de 1B parametros, cuyas respuestas de ejemplo siguen mostrando errores factuales y gramaticales pese a la mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Llama 3.2 |
| Parametros totales | 11.272.192 parametros entrenables en el adaptador (el modelo base Llama-3.2-1B-Instruct tiene 1,24 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128.000 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | turco (tr); el modelo base soporta varios idiomas, pero el ajuste se orienta exclusivamente al turco |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2, en su variante de 1B parametros. La configuracion LoRA emplea rango r=16, alpha=32 y dropout de 0,05, con adaptadores insertados en todas las capas lineales del modelo: q, k, v, o, gate, up y down. Esta eleccion de colocacion se basa, segun el autor, en un experimento previo de barrido de capas LoRA realizado sobre Qwen2.5-0.5B con el mismo conjunto de datos y test.

El entrenamiento utilizo 6.573 pares de instruccion-respuesta en turco, compuestos por la porcion turca del dataset CohereLabs/aya_dataset y el dataset CausalLM/GPT-4-Self-Instruct-Turkish. Se realizo una sola epoca con batch efectivo de 16, learning rate de 2e-4 con scheduler cosine, precision fp16, longitud maxima de 1.024 tokens y calculo de perdida unicamente sobre los tokens de respuesta. El conjunto de test es la seccion turca del propio Aya, no vista durante el entrenamiento. El entrenamiento se ejecuto en una Tesla T4 (Kaggle) y duro 25,1 minutos. No se menciona uso de RLHF ni DPO; el proceso es ajuste fino supervisado (SFT) sobre instrucciones.

## Capacidades

- Generacion de texto en turco con formato de chat conversacional (roles user/assistant mediante la plantilla de chat del modelo base).
- Seguimiento de instrucciones en turco, con respuestas mas coherentes y mejor ancladas al idioma que el modelo base sin ajustar.
- Generacion de respuestas multi-turno basicas, aunque el adaptador se entreno con pares individuales de instruccion-respuesta, no con dialogos largos.
- Reduccion de la mezcla de idiomas (code-switching) que el modelo base presenta en turco, segun los ejemplos cualitativos de la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidad multilingue limitada al turco por diseno del ajuste; no hay evaluacion de transferencia a otros idiomas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en turco: el adaptador se carga sobre el modelo base con PEFT y permite disponer de un chatbot funcional en una unica GPU de gama media, sin necesidad de entrenar un modelo desde cero.
- Investigacion academica sobre ajuste LoRA de bajo coste: sirve como referencia reproducible (codigo en Kaggle, hiperparametros documentados, test fijo) para estudiar el efecto del ajuste en un idioma de bajos recursos como el turco.
- Generacion de respuestas cortas en turco para formularios o FAQ: el modelo produce texto de hasta 200 tokens en modo greedy, adecuado para respuestas breves en entornos controlados con revision humana.
- Base para experimentos de alineacion y evaluacion de sesgos en turco: al ser un adaptador pequeno y de codigo abierto, facilita la comparacion entre el modelo base y la version ajustada en tareas de analisis linguistico.
- Educacion y demostraciones docentes: el bajo coste de entrenamiento (25 minutos en T4) y la simplicidad de la receta lo hacen util para ensenar tecnicas de fine-tuning con PEFT en cursos de NLP.
- Generacion de borradores de texto en turco con supervision humana: util para redactar correos o notas internas, siempre que un hablante nativo revise la salida por los errores factuales y gramaticales observados.
- No se recomienda para produccion sin validacion adicional, dada la calidad limitada del modelo base de 1B y los errores detectados en los propios ejemplos de la model card.

## Benchmarks y rendimiento

Los unicos datos publicados son las perdidas de validacion y test reportadas por el autor, con una sola semilla (42) y una sola ejecucion:

| Metrica | Base | LoRA |
|---|---|---|
| Perdida de test en turco (Aya test, 250 ejemplos) | 3,2647 | 2,9307 |
| Perdida de validacion (300 ejemplos) | 2,4318 | 1,9718 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las perdidas de lenguaje no miden directamente calidad factual ni seguimiento de instrucciones, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en fp16 ocupa aproximadamente 2,5 GB de pesos; con el adaptador LoRA anadido, el consumo total ronda los 3-4 GB en fp16, incluyendo cache de activaciones para contextos moderados.
- GPU recomendadas: Tesla T4 (la usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100. Cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas; en cuantizacion de 4 bits podria caber en GPUs integradas o con 4 GB.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), vLLM (previa fusion del adaptador en el modelo base), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI (con soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El entrenamiento duro 25,1 minutos en T4 para 1 epoca y 6.573 ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-tr-lora (este) | 1,24B base + 11,3M adaptador | no disponible | llama3.2 | Adaptador LoRA para turco sobre Llama 3.2 1B |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun Meta) | llama3.2 | Modelo base multilingue sin ajuste especifico en turco |
| Qwen2.5-0.5B | 0,49B | 32.768 tokens (segun Qwen) | Apache 2.0 | Modelo pequeno multilingue, referencia en el experimento de capas del autor |
| Turkish-Llama models de la comunidad (por ejemplo, varias iniciativas en Hugging Face) | variable | variable | variable | Ajustes en turco sobre Llama, no comparados directamente en la model card |

No se dispone de comparaciones cuantitativas con otros adaptadores turcos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 1B parametros: la calidad factual es limitada. Los ejemplos de la propia model card muestran errores graves, como afirmar que el rio mas largo de Turquia es el mar de Marmara o que Python es similar a C y Java por ser lenguajes de programacion.
- El adaptador mejora la fluidez y reduce la mezcla de idiomas, pero no corrige la falta de conocimiento factual del modelo base.
- Evaluacion limitada: una sola semilla, una sola ejecucion y solo perdidas de lenguaje; no hay evaluacion con benchmarks estandar ni con jueces humanos.
- Riesgo de alucinacion elevado, especialmente en preguntas factuales sobre geografia, legislacion o historia.
- El ajuste se realizo con datos generados por GPT-4 (CausalLM/GPT-4-Self-Instruct-Turkish), lo que puede introducir sesgos y errores del modelo generador.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, obligaciones de atribucion y limites para empresas con mas de 700 millones de usuarios mensuales). Es necesario revisar los terminos antes de un despliegue comercial.
- No apto para produccion sin validacion adicional: la combinacion de un modelo de 1B con un adaptador entrenado en una sola epoca no garantiza robustez en dominios especializados.
- El contexto maximo efectivo del adaptador no se ha evaluado; el entrenamiento uso secuencias de hasta 1.024 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayse-solmaz/Llama-3.2-1B-Instruct-tr-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/aysenursolmaz/llama-3-2-1b-tr-lora
- Repositorio del experimento de capas LoRA: https://github.com/ayse-solmaz/turkish-lora-layers
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset CausalLM/GPT-4-Self-Instruct-Turkish: https://huggingface.co/datasets/CausalLM/GPT-4-Self-Instruct-Turkish
