# loktionov129/huefy.model

## Resumen

huefy.model es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario loktionov129, orientado a una tarea muy concreta: la reduplicacion fonetica de palabras en ruso y la extraccion del nucleo semantico de frases. El modelo toma una palabra o frase en ruso y genera una variante modificada foneticamente, o bien reduce una frase compleja a su termino principal. Es un modelo de nicho, no un asistente generalista.

Con 0,5 mil millones de parametros, es un modelo pequeno disenado para ejecutarse en hardware modesto. Se distribuye en formato GGUF cuantizado en Q4_K_M, lo que facilita su despliegue con llama.cpp y herramientas compatibles. Su relevancia es limitada fuera de su tarea especifica, pero sirve como ejemplo de fine-tuning ligero con LoRA y Unsloth sobre un modelo base pequeno.

El modelo solo soporta ruso, tiene una licencia Apache 2.0 permisiva y se publico en diciembre de 2026. El contenido que genera puede incluir lenguaje soez, dado que la tarea consiste precisamente en insertar una silaba malsonante para formar la reduplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 511.629.184 (modelo base); 17.596.416 parametros entrenados en LoRA (3,44%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (pesos LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA usando Unsloth (version 2026.12.8). Los pesos LoRA se fusionaron con la base y se cuantizaron a GGUF en formato Q4_K_M.

El entrenamiento uso un dataset de 1.500 dialogos en formato ChatML, publicado como loktionov129/huefy.dataset. Se realizaron 3 epocas (282 pasos) con batch size 8, gradient accumulation steps de 2 (batch efectivo de 16), y un tiempo total de entrenamiento de 38 segundos en una unica GPU NVIDIA. El modelo se entrena en el plantilla de chat Qwen2.5 (ChatML) sin prompt de sistema: solo se alimenta la replica del usuario.

## Capacidades

- Generacion de texto en ruso, limitada a la tarea de reduplicacion fonetica y extraccion de nucleo semantico.
- Reduccion de frases a su termino principal (por ejemplo, "вкусная горячая пицца" produce "хуицца").
- Reduplicacion fonetica de palabras individuales mediante insercion de una silaba malsonante.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: la model card indica unicamente ruso.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generacion de contenido satirico o humoristico en ruso: el modelo transforma palabras y frases segun la regla de reduplicacion fonetica, util para experimentos de generacion de jerga o memes en entornos controlados.
- Extraccion rapida de terminos clave en frases rusas: al reducir una frase a su nucleo semantico, puede servir como paso de normalizacion en pipelines de texto en ruso.
- Prototipado de fine-tuning ligero: sirve como referencia practica de un flujo SFT + LoRA + Unsloth + GGUF sobre un modelo de 0,5B, replicable en 38 segundos de entrenamiento.
- Demostracion educativa de cuantizacion GGUF: el repo de 1,4 GB permite ilustrar el flujo de fusion de LoRA y conversion a Q4_K_M.
- Pruebas de inferencia local con llama.cpp: el modelo cabe en CPU o en GPU consumer de gama baja, util para validar pipelines de despliegue.
- Filtrado o anotacion de texto ruso con reglas foneticas: puede emplearse en tareas de analisis linguistico experimental donde se necesite generar variantes de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B en Q4_K_M, la huella de pesos ronda los cientos de MB; la model card no proporciona cifras exactas de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, por el tamano reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (documentado en la model card con `llama-cli`), y por formato GGUF es compatible con ecosistemas basados en llama.cpp; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huefy.model | 0,5B (base Qwen2.5-0.5B-Instruct) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos de reduplicacion fonetica en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo genera lenguaje soez de forma intencionada por la naturaleza de la tarea; no es apto para produccion orientada al publico general.
- Riesgo de alucinacion: al ser un modelo de 0,5B ajustado con solo 1.500 dialogos, la generalizacion fuera de la tarea de reduplicacion es limitada.
- Limitaciones de contexto o idioma: solo ruso; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser ofensivo y debe filtrarse.
- Caveats para produccion: el modelo se entrena sin prompt de sistema y solo con la replica de usuario; el uso de system prompt puede degradar el comportamiento. No hay benchmarks publicados que avalen su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/loktionov129/huefy.model
- Dataset: https://huggingface.co/datasets/loktionov129/huefy.dataset
- Repositorio de codigo: https://github.com/ai-warevo/huefy
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
