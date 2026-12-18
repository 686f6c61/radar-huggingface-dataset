# ModalityDance/Depth-MOPD-R1-Distill-Qwen-7B

## Resumen

Depth-MOPD-R1-Distill-Qwen-7B es un checkpoint de estudiante (step 100) obtenido mediante destilacion on-policy multi-profesor, publicado por ModalityDance y asociado al articulo "A Fusion of Minds: Multi-Teacher On-Policy Distillation across Dynamic Depth" (arXiv:2612.28238). Parte de DeepSeek-R1-Distill-Qwen-7B y combina supervision de tres especialistas: uno de matematicas (Skywork-OR1-Math-7B), uno de codigo (AceReason-Nemotron-7B) y uno de seguimiento de instrucciones (RAIF-DeepSeek-Qwen-7B).

La innovacion tecnica es que la destilacion no se limita a la salida: los profesores guian al estudiante tambien en tres capas intermedias seleccionadas de forma dinamica. El resultado es un modelo de 7,6 mil millones de parametros, arquitectura Qwen2, orientado a razonamiento con modo de pensamiento, que segun el articulo alcanza un 48,78 % de media global en un conjunto de ocho benchmarks y recupera el 89,86 % de la brecha entre el estudiante inicial y los especialistas de dominio.

Es relevante porque demuestra que un unico modelo de 7B puede acercarse simultaneamente a especialistas de matematicas, codigo e instrucciones sin necesidad de desplegar varios modelos, y porque el checkpoint final solo requiere al estudiante para inferencia. Aun asi, se trata de un lanzamiento muy reciente (diciembre de 2026) con cero descargas y cero likes en el Hub, por lo que su validacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (upstream-mixed-license: MIT del base, NVIDIA Open Model License, CC-BY-4.0 y licencias de datasets) |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, inicializado desde DeepSeek-R1-Distill-Qwen-7B y afinado mediante destilacion on-policy multi-profesor. En cada paso, el estudiante recibe senales de tres profesores especializados: Skywork-OR1-Math-7B para matematicas, AceReason-Nemotron-7B para codigo y RAIF-DeepSeek-Qwen-7B para seguimiento de instrucciones. La contribucion metodologica del trabajo ("Depth-MOPD") es combinar la supervision en la capa de salida con supervision en tres capas intermedias seleccionadas dinamicamente, de modo que el estudiante alinea sus representaciones internas con las de cada especialista en la profundidad mas informativa.

Los datasets citados en las etiquetas del Hub son BytedTsinghua-SIA/DAPO-Math-17k y agentica-org/DeepCoder-Preview-Dataset. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO. El checkpoint publicado corresponde al paso 100 del entrenamiento y la model card indica que solo se necesita al estudiante para inferencia, asi que los profesores no forman parte del despliegue.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento, activado con `enable_thinking=True` en la plantilla de chat.
- Razonamiento matematico competitivo: el articulo evalua AIME 2024, AIME 2025 y AIMO.
- Generacion y resolucion de codigo: evaluacion en LiveCodeBench v5 (279 problemas), CodeContests y CodeElo.
- Seguimiento de instrucciones: evaluacion en IFEval e IFBench.
- Soporte de conversacion multi-turno mediante plantilla de chat incluida en el repositorio.
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun las etiquetas del Hub.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Tutoria de matematicas de nivel competitivo: el modelo puede generar soluciones paso a paso con modo de pensamiento activado, adecuado para problemas de tipo AIME u olimpiadas, ya que fue destilado especificamente de un especialista matematico.
- Asistente de programacion en entornos de desarrollo: puede resolver problemas de algoritmos y generar codigo en competicion o en tareas de programacion general, respaldado por la destilacion de AceReason-Nemotron-7B.
- Evaluacion automatica de instrucciones: su entrenamiento con RAIF-DeepSeek-Qwen-7B lo hace util para tareas que exigen cumplir formatos y restricciones estrictas, como generacion de JSON o respuestas con estructura fija.
- Prototipado de pipelines de razonamiento en investigacion: al ser un checkpoint de un estudio de destilacion multi-profesor, sirve como referencia reproducible para comparar tecnicas de destilacion on-policy y supervisar capas intermedias.
- Despliegue en infraestructura modesta: con 7,6B parametros y pesos safetensors, puede servirse en una unica GPU de gama alta o en configuraciones cuantizadas en GPU de consumo, aunque no se publican cuantizaciones oficiales.
- Generacion de datos sinteticos de razonamiento: el modo de pensamiento permite producir trazas de razonamiento etiquetadas para entrenar o afinar otros modelos en dominios de matematicas y codigo.
- Chat conversacional en ingles: la plantilla de chat y el soporte multi-turno permiten integrarlo en asistentes conversacionales, siempre que el caso de uso se restrinja al ingles.

## Benchmarks y rendimiento

El articulo reporta resultados agregados sobre una suite de ocho benchmarks (AIME 2024, AIME 2025, AIMO, LiveCodeBench v5 con 279 problemas, CodeContests, CodeElo, IFEval e IFBench):

| Dominio | Resultado |
|---|---:|
| Matematicas | 67,77 % |
| Codigo | 33,07 % |
| Seguimiento de instrucciones | 45,50 % |
| Media global (ponderacion igual) | 48,78 % |
| Recuperacion global de la brecha | 89,86 % |

La "recuperacion global" mide la proporcion de la brecha entre el estudiante inicial y los especialistas de dominio que el estudiante consigue cerrar. No se publican en la informacion disponible los resultados desglosados por benchmark ni la comparacion numerica con el modelo base o con los profesores.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 15-16 GB solo para pesos, mas memoria para el contexto y la cache KV; en la practica se recomienda una GPU de 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o similares con cuantizacion.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con contexto moderado, y en GPUs de 8-12 GB solo con cuantizacion.
- Opciones de despliegue: `transformers` (version recomendada 4.57.6 con `torch==2.8.0` y `accelerate`), `text-generation-inference` segun las etiquetas del Hub; no se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-MOPD-R1-Distill-Qwen-7B | 7,6B | No disponible | Destilacion multi-profesor (mate, codigo, instrucciones) | other (upstream-mixed-license) | Hub, 0 descargas |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | No disponible | Destilacion de razonamiento de R1 | MIT | Hub, ampliamente usado |
| Skywork-OR1-Math-7B | 7B (aprox.) | No disponible | Especialista en matematicas | No disponible | Hub |
| AceReason-Nemotron-7B | 7B (aprox.) | No disponible | Especialista en codigo | NVIDIA Open Model License | Hub |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de contexto, benchmarks comparativos ni descargas de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente (diciembre de 2026) con 0 descargas y 0 likes: no existe validacion independiente de los resultados reportados.
- Los benchmarks son agregados por dominio; no se publican resultados por benchmark, lo que dificulta evaluar el rendimiento en tareas concretas.
- Solo soporta ingles segun el campo `language`; el rendimiento en otros idiomas no esta documentado.
- La licencia es una mezcla de licencias upstream (MIT, NVIDIA Open Model License, CC-BY-4.0 y licencias de datasets); el uso comercial requiere revisar cada una de ellas, en particular la NVIDIA Open Model License.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, agravado por la ausencia de evaluaciones de seguridad o de sesgo.
- El modo de pensamiento incrementa la longitud de las respuestas y el coste de inferencia; la model card no documenta el impacto en latencia.
- No se documentan cuantizaciones oficiales ni recetas de despliegue para motores como vLLM o llama.cpp, lo que anade trabajo de integracion en produccion.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no debe asumirse un valor concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/Depth-MOPD-R1-Distill-Qwen-7B
- Articulo: https://arxiv.org/abs/2612.28238
- Repositorio GitHub: https://github.com/ModalityDance/Depth-MOPD
- Coleccion Depth-MOPD: https://huggingface.co/collections/ModalityDance/depth-mopd-6b20f75b15b6d7a0e258bbd7
- Checkpoint 1.5B: https://huggingface.co/ModalityDance/Depth-MOPD-R1-Distill-Qwen-1.5B
- Checkpoint SmolLM3-3B: https://huggingface.co/ModalityDance/Depth-MOPD-SmolLM3-3B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Profesor de matematicas: https://huggingface.co/Skywork/Skywork-OR1-Math-7B
- Profesor de codigo: https://huggingface.co/nvidia/AceReason-Nemotron-7B
- Profesor de instrucciones: https://huggingface.co/yolay/RAIF-DeepSeek-Qwen-7B
- Script de inferencia: https://github.com/ModalityDance/Depth-MOPD/blob/main/inference.py
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
