# ALmcEX/Llama-3.2-1B-gsm8k-sft-merged

## Resumen

Llama-3.2-1B-gsm8k-sft-merged es un checkpoint de ajuste supervisado (SFT) construido sobre Llama 3.2 1B, el modelo pequeno de la familia Llama 3.2 de Meta. Lo publica el usuario ALmcEX como parte de la asignatura COMS4705 (Assignment 4), por lo que se trata de un artefacto de caracter educativo y no de un modelo listo para produccion. El objetivo concreto es el razonamiento aritmetico de varios pasos sobre el conjunto de datos GSM8K.

El modelo parte de `meta-llama/Llama-3.2-1B`, obtenido a traves del espejo `coms4705-hewitt/Llama-3.2-1B` en la revision `d47e925cfb48d4b2642226d9202297be8bfe8316`. Sobre esa base se aplico un LoRA de rango 8 y se fusionaron los pesos resultantes en un checkpoint completo, por lo que el repositorio contiene un modelo denso de 1.235.814.400 parametros en safetensors (unos 2,5 GB en bf16).

Su relevancia es limitada pero informativa: sirve como referencia de como un ajuste fino ligero sobre un modelo de 1B afecta al rendimiento en GSM8K (47/200 en el test parcial, 23,5%) y como base del adaptador RL del mismo autor. No es un asistente general ni un modelo instruction-tuned; conserva la naturaleza de modelo de lenguaje preentrenado de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama 3.2 1B soporta 128k, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 1B: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni componentes hibridos. El checkpoint publicado es el resultado de un SFT con LoRA sobre el split `main` de entrenamiento de GSM8K durante 2 epocas, con rango 8, alpha 16, dropout 0,05 y tasa de aprendizaje 2e-4. Posteriormente los pesos LoRA se fusionaron con la base para dar lugar a este modelo completo y al tokenizador asociado.

Todo el entrenamiento se realizo en local con CUDA en BF16 sobre una RTX 5080, sin formacion alojada en servicios externos. El autor menciona tambien un modelo RL derivado de este checkpoint (REINFORCE, aproximadamente 0,103 epoca, LoRA rango 16, alpha 32, dropout 0, tasa 1e-6, KL beta 0,1), pero ese adaptador es un artefacto separado y no forma parte de este repositorio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del preentrenamiento de Llama 3.2 1B.
- Razonamiento aritmetico de varios pasos orientado especificamente a problemas de tipo GSM8K, con formato de respuesta `#### <ANSWER>` cuando se le indica en el prefijo.
- No dispone de modo de razonamiento explicito ni de etiquetas think; el autor no documenta ninguna.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso general fuera del dominio matematico.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion academica de ajuste fino: utilizar el checkpoint como referencia para comparar el efecto de un LoRA de rango 8 sobre un modelo de 1B en una tarea acotada como GSM8K, replicando el protocolo de evaluacion del autor (200 primeras preguntas del test, decodificacion greedy, limite de 300 tokens nuevos).
- Reproduccion de experimentos docentes: sirve como base directa del adaptador RL del mismo autor, de modo que un estudiante puede cargar este modelo y aplicar encima el LoRA de RL para estudiar el paso de SFT a RL.
- Generacion de soluciones matematicas con formato fijo: integrado en un script que anteponga el prefijo de evaluacion, el modelo produce respuestas con el formato `#### <ANSWER>` util para pipelines de extraccion automatica.
- Pruebas de infraestructura de inferencia: por su tamano (1,2B) cabe en GPUs de consumo y permite validar configuraciones de vLLM, TGI o transformers sin coste elevado.
- Base para experimentos de cuantizacion: al ser un modelo pequeno y de licencia Llama, es util para medir degradacion de precision en tareas aritmeticas al pasar de bf16 a 8 o 4 bits.
- Docencia sobre limitaciones de los benchmarks: el propio autor advierte que la mejora de 47 a 48 aciertos entre SFT y RL no es evidencia de mejora real, lo que lo convierte en un caso practico para ensenar interpretacion critica de resultados.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K test (primeras 200 preguntas) | greedy, cap de 300 tokens nuevos | 47/200 (23,5%) |
| GSM8K test (primeras 200 preguntas), modelo RL derivado | greedy, cap de 300 tokens nuevos | 48/200 (24,0%) |

El autor senala explicitamente que la diferencia de una pregunta entre SFT y RL no constituye evidencia de una mejora fiable de razonamiento, y que la unica respuesta nueva correcta del modelo RL contenia una explicacion erronea. No se publican resultados en MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 8 GB o mas.
- En cuantizacion de 8 bits se situaria en torno a 1,3 GB de pesos; en 4 bits, en torno a 0,7 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 8 GB (RTX 3060, 4060, 4070, 4090) es suficiente; el autor entreno en una RTX 5080. Para despliegue multiusuario, A100 o H100 son sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo.
- Opciones de despliegue: transformers (probado con Transformers 5.24.1, PEFT 0.22.0 y PyTorch 2.11.0+cu128), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-gsm8k-sft-merged | 1,2B | no disponible | 47/200 (23,5%) | Llama 3.2 Community | Hugging Face |
| Llama 3.2 1B (base) | 1,2B | 128k (segun Meta) | no disponible | Llama 3.2 Community | Hugging Face |
| Qwen2.5-Math-1.5B | 1,5B | no disponible | no disponible | Apache 2.0 (segun su publicacion) | Hugging Face |

La comparativa con alternativas especializadas en matematicas no puede completarse con datos verificados en la informacion disponible; los resultados de GSM8K de los modelos comparables no se han proporcionado. Se recomienda consultar las model cards originales antes de extraer conclusiones.

## Limitaciones y advertencias

- Es un checkpoint educativo, no un asistente general: el autor lo describe explicitamente como modelo matematico de caracter docente.
- No esta instruction-tuned; responde mejor cuando se le antepone el prefijo de evaluacion documentado.
- Riesgo alto de alucinacion en razonamiento aritmetico: solo acierta el 23,5% de las 200 primeras preguntas del test de GSM8K.
- Idiomas: solo ingles segun la model card; no se garantiza un comportamiento correcto en castellano.
- Sesgos: no se documentan analisis de sesgo; al derivar de Llama 3.2 1B hereda los sesgos del preentrenamiento de Meta, no evaluados por el autor.
- Licencia Llama 3.2 Community: permite uso comercial con condiciones (atribucion, politica de uso aceptable y restricciones de la licencia de Meta); conviene revisar `LICENSE.txt`, `NOTICE` y `USE_POLICY.md` antes de cualquier despliegue.
- Limitaciones de contexto: la model card no especifica la ventana efectiva de este checkpoint; no asumir la de la base sin verificacion.
- No apto para produccion en tareas de razonamiento sin una evaluacion propia y un ajuste adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-merged
- Modelo base: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Adaptador SFT LoRA: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-lora
- Adaptador RL LoRA: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-rl-lora
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio original de Llama 3.2: https://github.com/meta-llama/llama-models
