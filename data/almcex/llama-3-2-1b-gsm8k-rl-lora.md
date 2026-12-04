# ALmcEX/Llama-3.2-1B-gsm8k-rl-lora

## Resumen

Llama-3.2-1B-gsm8k-rl-lora es un adaptador LoRA de aprendizaje por refuerzo (REINFORCE) construido sobre un ajuste fino supervisado (SFT) del modelo base meta-llama/Llama-3.2-1B. Lo desarrolla el usuario ALmcEX como parte de la asignatura COMS4705 (Assignment 4), con fines exclusivamente educativos. El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 con 1.230 millones de parametros y una ventana de contexto de 128.000 tokens en el modelo base; el adaptador en si es un artefacto pequeno (0,1 GB) que se aplica sobre el checkpoint SFT fusionado ALmcEX/Llama-3.2-1B-gsm8k-sft-merged.

El problema que aborda es el razonamiento aritmetico de varios pasos sobre el conjunto GSM8K. La cadena de entrenamiento es: primero un SFT con LoRA (rank 8, alpha 16, dropout 0,05, learning rate 2e-4) durante 2 epocas sobre el split de entrenamiento de GSM8K, y despues un ajuste con REINFORCE (rank 16, alpha 32, dropout 0, learning rate 1e-6, KL beta 0,1) durante aproximadamente 0,103 epocas. Todo el entrenamiento se ejecuto en local en una RTX 5080 con CUDA y BF16, sin infraestructura alojada.

Su relevancia es limitada y acotada al ambito docente: el propio autor advierte que la mejora de 47/200 a 48/200 en el test de GSM8K no constituye evidencia de una mejora fiable del razonamiento, y que la unica respuesta nueva correcta contenia una explicacion erronea. No es un asistente general instruido ni un modelo listo para produccion; es un checkpoint de investigacion reproducible que ilustra el pipeline SFT + RL sobre un modelo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre SFT fusionado |
| Parametros totales | 1.230 millones (modelo base Llama-3.2-1B); adaptador LoRA: rank 16, alpha 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para este checkpoint (el modelo base Llama 3.2 admite 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + tokenizer |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama 3.2 de 1.230 millones de parametros, un transformer decoder-only con atencion causal estandar. Sobre el checkpoint original meta-llama/Llama-3.2-1B (obtenido via coms4705-hewitt/Llama-3.2-1B, revision d47e925cfb48d4b2642226d9202297be8bfe8316) se aplico primero un ajuste supervisado con LoRA de rank 8, alpha 16, dropout 0,05 y learning rate 2e-4 durante 2 epocas sobre el split de entrenamiento de openai/gsm8k. El resultado se fusiono en ALmcEX/Llama-3.2-1B-gsm8k-sft-merged, que actua como base del adaptador RL.

Sobre ese checkpoint fusionado se entreno el adaptador de refuerzo con REINFORCE: LoRA de rank 16, alpha 32, dropout 0, learning rate 1e-6, coeficiente KL beta 0,1 y aproximadamente 0,103 epocas. El entrenamiento se realizo en local en una RTX 5080 con BF16, sin servicios de entrenamiento alojados. El repositorio solo contiene el adaptador y el tokenizer; la base se resuelve mediante el ID publico indicado en adapter_config.json. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento explicitos.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Llama 3.2.
- Razonamiento aritmetico de varios pasos orientado especificamente a problemas tipo GSM8K, con formato de respuesta `#### <ANSWER>`.
- Resolucion de problemas matematicos de nivel escolar primario/secundario (el conjunto GSM8K).
- No dispone de modo de razonamiento explicito ni de etiquetas think documentadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del formato de solucion.
- Capacidades multilingues limitadas al ingles (tag de idioma: en).
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion academica sobre RLHF/RL: el checkpoint sirve como ejemplo reproducible de un pipeline SFT + REINFORCE con LoRA sobre un modelo pequeno, util para asignaturas y laboratorios que estudien ajuste por refuerzo.
- Reproduccion de experimentos docentes: permite replicar el entrenamiento descrito (LoRA rank 8 para SFT, rank 16 para RL, KL beta 0,1) en una unica GPU consumer como la RTX 5080.
- Evaluacion comparativa de tecnicas de alineacion: al existir los checkpoints SFT y RL por separado (adapters y merged), permite comparar el efecto del RL frente al SFT con el mismo protocolo de evaluacion.
- Generacion de soluciones aritmeticas en formato controlado: el prefijo de evaluacion fuerza la salida `#### <ANSWER>`, lo que facilita el parseo automatico en scripts de evaluacion de GSM8K.
- Estudio de limitaciones del RL en modelos pequenos: sirve para analizar por que una mejora marginal (47/200 a 48/200) no implica una mejora real del razonamiento, un caso practico de evaluacion critica.
- Base para experimentos de destilacion o ajuste posterior: al ser un adaptador ligero de 0,1 GB, se puede cargar y modificar rapidamente en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Modelo RL (este) | Modelo SFT | Notas |
|---|---|---|---|
| GSM8K main test (primeras 200 preguntas) | 48/200 (24,0%) | 47/200 (23,5%) | Decodificacion greedy, limite de 300 tokens nuevos, mismo prefijo de evaluacion |

El autor indica explicitamente que la diferencia de una pregunta no es evidencia de una mejora fiable del razonamiento y que la unica respuesta nueva correcta contenia una explicacion erronea. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB, pero requiere cargar el modelo base Llama-3.2-1B (aproximadamente 2,5 GB en BF16). En cuantizacion de 4 bits el modelo base rondaria 0,7-1 GB, aunque no se documentan variantes cuantizadas de este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; el autor entreno en una RTX 5080. Para evaluacion a escala se puede usar A100 o H100, aunque el modelo es pequeno y no las necesita.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 o RTX 5080.
- Opciones de despliegue: transformers + PEFT (AutoPeftModelForCausalLM), con versiones registradas de Transformers 5.24.1, PEFT 0.22.0 y PyTorch 2.11.0+cu128. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-gsm8k-rl-lora (este) | 1,23 B + LoRA rank 16 | no disponible | 24,0% (200 preguntas) | llama3.2 | Hugging Face, adaptador PEFT |
| Llama-3.2-1B (base) | 1,23 B | 128.000 tokens | no disponible en esta ficha | llama3.2 | Hugging Face |
| Llama-3.2-1B-gsm8k-sft-merged (SFT del mismo autor) | 1,23 B | no disponible | 23,5% (200 preguntas) | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa con alternativas externas; los unicos puntos de comparacion documentados son los checkpoints del mismo autor.

## Limitaciones y advertencias

- Modelo educativo: no es un asistente general instruido; el modelo base sigue siendo un Llama preentrenado y el ajuste se limita a GSM8K.
- Rendimiento muy bajo en matematicas: 24,0% en las primeras 200 preguntas de GSM8K, sin mejora fiable frente al SFT (23,5%).
- La unica respuesta nueva correcta del RL contenia una explicacion erronea, lo que indica que el modelo puede acertar por coincidencia sin razonar correctamente.
- Riesgo alto de alucinacion en explicaciones y pasos intermedios, dado el tamano reducido y el entrenamiento limitado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documentan sesgos especificos, pero hereda los del modelo base Llama 3.2.
- Licencia Llama 3.2 Community License: uso comercial sujeto a los terminos de Meta, incluidos los requisitos de atribucion y las restricciones de la politica de uso aceptable.
- No apto para produccion: sin soporte documentado de tool calling, agentes ni cuantizaciones para despliegue eficiente.
- El repositorio solo contiene el adaptador; es necesario resolver la base ALmcEX/Llama-3.2-1B-gsm8k-sft-merged para poder cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-rl-lora
- Modelo base SFT fusionado: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-merged
- Adaptador SFT: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-lora
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Modelo original Llama 3.2 1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- Checkpoint de origen del curso: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
