# Lmoore78/SOLAR-10.7B-v1.0

## Resumen

SOLAR-10.7B-v1.0 es un modelo de lenguaje autoregresivo de 10.731.524.096 parametros desarrollado por Upstage, heredero de la arquitectura Mistral 7B y construido mediante una metodologia propia denominada depth up-scaling (DUS). Esta tecnica combina modificaciones arquitectonicas sobre las capas de Mistral 7B con un preentrenamiento continuado de todo el modelo resultante, lo que permite casi duplicar el numero de parametros sin recurrir a mezcla de expertos ni a un coste de inferencia de un modelo grande denso.

El modelo destaca por su eficiencia: con aproximadamente 11.000 millones de parametros supera, segun la evaluacion H6 reportada por el autor, a modelos de hasta 30B e incluso a Mixtral 8x7B (46.7B) en la variante base. Es un modelo de tipo base, es decir, preentrenado y sin ajuste por instrucciones, por lo que su uso directo se limita a completar texto y requiere fine-tuning para tareas conversacionales.

La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial y modificaciones sin las restricciones habituales en modelos de este tamano, y en su condicion de punto de partida solido para ajuste fino: el autor ha publicado una version Instruct derivada (con licencia CC-BY-NC-4.0 por el uso de datos no comerciales). La longitud de contexto no se especifica en la informacion disponible, aunque al estar derivado de Mistral 7B la arquitectura de partida emplea contexto de 4.096 tokens; no obstante, debe tratarse como dato no confirmado en esta ficha. El repositorio ocupa 21,5 GB y los pesos se publican en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo, derivado de Mistral 7B mediante depth up-scaling (DUS) |
| Parametros totales | 10.731.524.096 (~10,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Mistral 7B de origen: 4.096 tokens, no confirmado para este modelo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser pesos safetensors, admite cuantizacion posterior a FP16/INT8/INT4 mediante herramientas como llama.cpp o bitsandbytes) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 21,5 GB |
| Precision de los pesos | No disponible explicitamente; el ejemplo oficial carga con torch_dtype=torch.float16 |
| Biblioteca recomendada | transformers 4.35.2 |

## Arquitectura y entrenamiento

SOLAR-10.7B-v1.0 emplea la metodologia depth up-scaling (DUS) descrita en el paper arXiv:2312.15166. El procedimiento integra los pesos de Mistral 7B duplicando y reorganizando capas dentro de una arquitectura mas profunda, y a continuacion realiza un preentrenamiento continuado sobre el modelo completo. El resultado es un transformer decoder denso de 10.731.524.096 parametros que conserva el comportamiento del modelo base pero con mayor profundidad y capacidad.

No se especifican en la informacion disponible el numero exacto de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; el modelo es una version preentrenada (no instruct), por lo que no se documenta un ajuste de alineacion en esta variante. La innovacion tecnica principal es el propio DUS, que permite escalar la profundidad efectiva del modelo de forma sencilla y sin recurrir a expertos dispersos, manteniendo el coste de inferencia de un modelo denso de ~11B.

## Capacidades

- Generacion de texto autoregresiva y completado de secuencias (`AutoModelForCausalLM` clasico).
- Modelo base preentrenado: no incluye plantilla de chat ni ajuste por instrucciones; el autor recomienda fine-tuning antes de usarlo en conversacion.
- Razonamiento, codigo y matematicas en la medida en que lo permite el preentrenamiento base; no se documentan evaluaciones especificas de HumanEval o GSM8K en la informacion disponible.
- Capacidad multilingue: no disponible en la informacion proporcionada (el idioma no se detalla en la model card).
- No se documenta soporte explicito de tool calling, function calling, agentes, modo pensamiento (etiquetas think), vision ni audio en la informacion disponible.
- Buen punto de partida para ajuste fino supervisado (SFT), dado que su variante Instruct muestra mejoras claras de rendimiento tras instruccion simple.

## Casos de uso

- Ajuste fino para dominio vertical: al ser un modelo base de ~11B con licencia Apache 2.0, se puede fine-tunear con SFT sobre corpus propios (legal, sanitario, financiero) sin restricciones comerciales, obteniendo un modelo especializado con coste de inferencia contenido.
- Completado de texto y generacion de borradores en pipelines internos: el modelo puede usarse para autocompletar documentacion tecnica o correos plantilla; al carecer de ajuste instruct, se integra mejor en entornos donde se controla la plantilla de prompt.
- Investigacion sobre depth up-scaling y arquitecturas derivadas: util como referencia reproducible para estudiar el efecto del DUS frente a modelos Mistral 7B o Llama-2.
- Destilacion y generacion de datos sinteticos: un modelo de 11B con buen H6 (66,04 frente a Mistral-7B base con 60,97) puede servir para generar corpus de entrenamiento para modelos mas pequenos con licencia abierta.
- Base para evaluaciones comparativas de modelos bajo 30B: su licencia permisiva y tamano manejable facilitan reproducir benchmarks en entornos academicos con GPU limitada.
- Backend de generacion en entornos on-premise: con 21,5 GB en safetensors, puede desplegarse en una sola GPU de 24 GB en FP16 (o en consumer GPU con cuantizacion), lo que lo hace viable para organizaciones que no pueden enviar datos a la nube.
- Experimentos de continual pretraining: el checkpoint base permite aplicar preentrenamiento adicional sobre datos propios sin partir de un modelo instruct, evitando sesgos heredados de alineacion.

## Benchmarks y rendimiento

| Modelo | H6 | Tamano |
|---|---|---|
| SOLAR-10.7B-Instruct-v1.0 | 74,20 | ~11B |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 72,62 | ~46,7B |
| 01-ai/Yi-34B-200K | 70,81 | ~34B |
| 01-ai/Yi-34B | 69,42 | ~34B |
| mistralai/Mixtral-8x7B-v0.1 | 68,42 | ~46,7B |
| meta-llama/Llama-2-70b-hf | 67,87 | ~70B |
| tiiuae/falcon-180B | 67,85 | ~180B |
| **SOLAR-10.7B-v1.0** | **66,04** | **~11B** |
| Qwen/Qwen-14B | 65,86 | ~14B |
| mistralai/Mistral-7B-Instruct-v0.2 | 65,71 | ~7B |
| 01-ai/Yi-34B-Chat | 65,32 | ~34B |
| meta-llama/Llama-2-70b-chat-hf | 62,40 | ~70B |
| mistralai/Mistral-7B-v0.1 | 60,97 | ~7B |
| mistralai/Mistral-7B-Instruct-v0.1 | 54,96 | ~7B |

Los datos disponibles solo reportan la puntuacion agregada H6 (puntuacion compuesta de seis benchmarks estandar, segun la practica de Upstage). No se han publicado en la informacion disponible resultados individuales de MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 21,5 GB de pesos, mas el cache KV y overhead; se recomienda GPU de 24 GB (RTX 3090/4090, A5000, L4) como minimo practico.
- VRAM en cuantizacion INT8: alrededor de 11-12 GB; cabe en RTX 4080/4090 y en GPUs de 16 GB.
- VRAM en cuantizacion INT4 (GGUF/AWQ): aproximadamente 6-7 GB; cabe en consumer GPU de 8-12 GB como RTX 3060/3070/4060.
- GPUs recomendadas para produccion: A100 40/80 GB, H100 o L40S para despliegues de alto throughput; una sola A100 80 GB permite servir el modelo en FP16 sin fragmentacion.
- Opciones de despliegue: transformers 4.35.2 con `device_map="auto"` (ejemplo oficial), vLLM, TGI, llama.cpp (requiere conversion a GGUF) y Ollama (mediante conversiones de la comunidad, no oficiales en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | H6 | Licencia |
|---|---|---|---|---|
| SOLAR-10.7B-v1.0 | ~10,7B | No disponible | 66,04 | Apache 2.0 |
| Mistral-7B-v0.1 | ~7B | 4.096 tokens (base de origen) | 60,97 | Apache 2.0 |
| Qwen-14B | ~14B | No disponible en esta ficha | 65,86 | No disponible |
| Mixtral-8x7B-v0.1 | ~46,7B (MoE) | No disponible en esta ficha | 68,42 | Apache 2.0 |
| Llama-2-70b-hf | ~70B | 4.096 tokens | 67,87 | Llama 2 Community |

La ventaja de SOLAR-10.7B es doblar practicamente a Mistral-7B en rendimiento H6 manteniendo un tamano de ~11B y licencia Apache 2.0, igualando o superando a modelos de 34B y 70B en la metrica agregada reportada por el autor. Frente a Mixtral 8x7B, queda ligeramente por debajo (66,04 frente a 68,42) pero con un numero de parametros mucho menor (la fraccion activa de Mixtral es de ~12,9B, por lo que en inferencia la diferencia de coste es menor de lo que sugiere el total).

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni mantiene formato conversacional sin ajuste previo. La model card indica explicitamente que para chat debe fine-tunearse primero.
- Riesgo de alucinacion esperable en un modelo preentrenado sin alineacion RLHF; no se documentan mecanismos mitigadores.
- La licencia Apache 2.0 es permisiva, pero la variante Instruct derivada pasa a CC-BY-NC-4.0 por el uso de datos no comerciales (Alpaca); quien necesite una version instruct comercial debe finetunear desde este checkpoint base respetando los terminos de dichos datos.
- Longitud de contexto no confirmada en la informacion proporcionada; la ventana efectiva puede verse limitada por la arquitectura de origen Mistral 7B (4.096 tokens).
- No se especifica cobertura de idiomas: en particular, no hay garantia de rendimiento en castellano.
- Los datos de H6 son la unica evaluacion publicada; no hay desglose por tarea para juzgar debilidades concretas en codigo o matematicas.
- El repo pertenece a Lmoore78 (0 descargas, 0 likes) y la model card procede de Upstage; conviene verificar la procedencia y comparar hashes con el repo oficial `upstage/SOLAR-10.7B-v1.0` antes de usarlo en produccion.
- No se documentan restricciones de uso derivadas de politicas de seguridad; al ser preentrenado, no incluye rechazos de contenidos daninos.

## Enlaces

- Repositorio en Hugging Face (esta version): https://huggingface.co/Lmoore78/SOLAR-10.7B-v1.0
- Repositorio oficial: https://huggingface.co/upstage/SOLAR-10.7B-v1.0
- Variante Instruct: https://huggingface.co/upstage/SOLAR-10.7B-Instruct-v1.0
- Paper: https://arxiv.org/abs/2312.15166 (SOLAR 10.7B: Scaling Large Language Models with Simple yet Effective Depth Up-Scaling)
- Sitio de Upstage: https://upstage.ai
- Consola de Upstage: https://console.upstage.ai/
- Contacto: contact@upstage.ai
