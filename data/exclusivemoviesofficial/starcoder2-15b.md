# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de lenguaje especializado en generacion de codigo desarrollado por el proyecto BigCode (colaboracion entre Hugging Face y ServiceNow), distribuido en este repositorio por el usuario ExclusiveMoviesOfficial. Con 15.000 millones de parametros, se entrena sobre mas de 600 lenguajes de programacion extraidos de The Stack v2, con peticiones de opt-out excluidas. Resuelve tareas de autocompletado de codigo, relleno de huecos (fill-in-the-middle) y generacion condicionada por contexto de repositorio.

El modelo emplea una arquitectura transformer decoder-only con Grouped Query Attention, una ventana de contexto de 16.384 tokens y atencion de ventana deslizante de 4.096 tokens. Se entreno sobre mas de 4 billones de tokens con el objetivo Fill-in-the-Middle, lo que lo hace especialmente adecuado para integrarse en editores e IDE. Es relevante por su licencia permisiva (BigCode OpenRAIL-M) y por ser una de las pocas familias de modelos de codigo abiertos con cobertura amplia de lenguajes.

Esta ficha documenta la copia alojada en `ExclusiveMoviesOfficial/starcoder2-15b`, que replica los pesos y la model card del modelo oficial `bigcode/starcoder2-15b`. No es un modelo de instrucciones: responde mejor a continuaciones de codigo que a ordenes en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) y sliding window attention |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana deslizante de 4.096 tokens) |
| Tipos de cuantizacion | bfloat16, float16, int8 (bitsandbytes), int4 (bitsandbytes); GGUF disponible en otros repositorios de la comunidad |
| Idiomas soportados | Mas de 600 lenguajes de programacion; lenguajes naturales no especificados |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M) |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

StarCoder2-15B es un transformer decoder-only con Grouped Query Attention, disenado para reducir el coste de memoria de la cache KV frente a la atencion multi-cabeza clasica. Combina una ventana de contexto de 16.384 tokens con atencion de ventana deslizante de 4.096 tokens, lo que permite procesar repositorios completos manteniendo un coste de atencion acotado. El entrenamiento se realizo con el objetivo Fill-in-the-Middle (FIM), lo que habilita tareas de relleno de codigo entre prefijo y sufijo, esenciales para autocompletado en editores.

El modelo se entreno sobre mas de 4 billones de tokens procedentes de The Stack v2 (mas de 600 lenguajes de programacion, con opt-out excluido), complementado con datos de Arxiv y Wikipedia. El entrenamiento se ejecuto con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos, construido con sistemas DGX H100. No se documenta en la informacion disponible el uso de RLHF o DPO; se trata de un modelo base preentrenado, no ajustado por instrucciones.

## Capacidades

- Generacion y autocompletado de codigo en mas de 600 lenguajes de programacion.
- Relleno de huecos (fill-in-the-middle) entre prefijo y sufijo, adecuado para integracion en IDE.
- Generacion condicionada por contexto largo (hasta 16.384 tokens) para tareas de nivel de repositorio.
- Razonamiento matematico basico mediado por codigo (evaluado en GSM8K con enfoque PAL).
- Capacidad de completar funciones, tests y fragmentos de codigo a partir de firmas o docstrings.
- No soporta de forma nativa tool calling ni function calling (no es un modelo de instrucciones).
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues en lenguajes naturales: no documentadas en la informacion disponible.

## Casos de uso

- Autocompletado en IDE: el modelo puede integrarse en editores mediante el objetivo FIM, generando continuaciones coherentes a partir del prefijo y sufijo del codigo, gracias a su ventana deslizante de 4.096 tokens.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba plausibles que el desarrollador revisa y ajusta antes de integrarlos en CI/CD.
- Relleno de funciones incompletas: util para completar cuerpos de funciones a partir de firmas y docstrings en tareas de refactorizacion asistida.
- Traduccion entre lenguajes de programacion: al cubrir mas de 600 lenguajes, puede generar equivalentes de un fragmento en otro lenguaje, siempre con revision humana.
- Documentacion tecnica automatizada: generacion de comentarios y docstrings a partir del codigo fuente, aprovechando el contexto largo para procesar modulos completos.
- Analisis de repositorios: con 16.384 tokens de contexto, puede procesar archivos grandes o varios archivos concatenados para tareas de resumen y deteccion de patrones.
- Prototipado rapido de scripts: generacion de esqueletos de codigo en lenguajes poco comunes donde otros modelos tienen menor cobertura.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

## Requisitos de hardware

- VRAM en bfloat16 (precision completa): aproximadamente 32.251 MB (32,2 GB) segun la model card.
- VRAM en int8 (bitsandbytes): aproximadamente 16.900 MB (16,9 GB).
- VRAM en int4 (bitsandbytes): aproximadamente 9.225 MB (9,2 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para precision completa; en consumer, RTX 4090 (24 GB) permite bfloat16 justo o int8 con holgura; RTX 3090 (24 GB) similar.
- En consumer GPU de 8-12 GB solo es viable con cuantizacion int4 o GGUF de la comunidad.
- Opciones de despliegue: transformers (con accelerate para multi-GPU), vLLM, TGI, llama.cpp/Ollama mediante conversiones GGUF de la comunidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-15B | 15B | 16.384 | 46,3 | bigcode-openrail-m | Hugging Face |
| StarCoder2-7B | 7B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| CodeLlama-13B | 13B | 16.384 | no disponible en esta ficha | Llama 2 custom | Hugging Face |
| DeepSeek-Coder-33B | 33B | 16.384 | no disponible en esta ficha | DeepSeek license | Hugging Face |

Los datos de HumanEval de los modelos comparados no estan incluidos en la informacion proporcionada; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- No es un modelo de instrucciones: las ordenes en lenguaje natural no funcionan bien; requiere prompts en formato de codigo.
- Riesgo de alucinacion: puede generar APIs inexistentes, funciones inventadas o codigo sintacticamente valido pero logicamente incorrecto.
- Puede reproducir codigo literal del dataset de entrenamiento; la licencia del codigo generado puede exigir atribucion u otros requisitos.
- Sesgos heredados del corpus de GitHub: posible infrarrepresentacion de ciertos lenguajes, estilos o comunidades.
- Cobertura de lenguajes naturales no documentada; no debe asumirse buen rendimiento en conversacion multilingue.
- Licencia BigCode OpenRAIL-M: permite uso comercial con restricciones de uso (clausulas de uso aceptable); revisar los terminos antes de desplegar en produccion.
- Este repositorio concreto (`ExclusiveMoviesOfficial/starcoder2-15b`) tiene 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial `bigcode/starcoder2-15b` antes de usarlo.
- No dispone de tool calling ni de modo agente nativo; para flujos agenticos se requiere envoltorio externo o fine-tuning.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Repositorio oficial del modelo: https://huggingface.co/bigcode/starcoder2-15b
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Paper StarCoder2: https://huggingface.co/papers/2402.19173
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper contexto largo (RoPE): https://arxiv.org/abs/2205.14135
- Paper sliding window attention (Longformer): https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- Web del proyecto: https://www.bigcode-project.org
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Framework NVIDIA NeMo: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- Supercomputador NVIDIA Eos: https://blogs.nvidia.com/blog/eos/
- Sistemas NVIDIA DGX H100: https://www.nvidia.com/en-us/data-center/dgx-h100/
