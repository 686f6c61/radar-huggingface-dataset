# b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ6e

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-oQ6e es una cuantizacion en formato MLX del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicado por el usuario b2z. El modelo original es un modelo de decision de 8.490B de parametros desarrollado por NVIDIA sobre una arquitectura Ministral 3 de transformer denso con atencion bidireccional, disenado para que agentes de IA tomen decisiones rapidas (clasificacion, seleccion de herramientas y modelos, triaje de documentos) sin recurrir a modelos de mayor tamano.

La version cuantizada emplea cuantizacion de precision mixta generada con oQ (oMLX v0.8.10.dev2), con un promedio efectivo de 6.700 bits por peso: un 90,017% de los pesos en 6 bits afines (grupo 64) y un 9,980% en 8 bits afines. El resultado ocupa 7,110 GB (6,622 GiB) frente a los aproximadamente 17 GB de los pesos BF16 originales, lo que facilita su despliegue en equipos con memoria limitada, especialmente en el ecosistema Apple MLX.

El modelo esta pensado para devolver decisiones estructuradas (JSON) a partir de texto o solicitudes JSON, con una longitud maxima de entrada de 131.072 tokens. Es relevante ahora porque permite post-entrenar y desplegar un componente de decision especializado y ligero dentro de flujos de agentes, reservando los modelos grandes para los pasos que realmente los requieren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atencion bidireccional |
| Parametros totales | 8,490B (8.490B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura del modelo, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla |
| Tipos de cuantizacion | Cuantizacion mixta oQ: 6 bits afines (grupo 64, 90,017% de pesos), 8 bits afines (grupo 64, 9,980%), BF16 (0,003%); promedio efectivo 6.700 bits/peso |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW License Agreement v1.1 (uso comercial y no comercial permitido segun la model card) |
| Formato de pesos | MLX safetensors (cuantizado), 7,110 GB / 6,622 GiB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Ministral 3 de transformer denso con atencion bidireccional, derivada del checkpoint nvidia/Nemotron-Labs-Diffusion-8B, a su vez desarrollado a partir de Ministral-3-8B-Instruct-2512-BF16 de Mistral AI (Apache 2.0). Admite dos modos de inferencia: modo precision (por defecto, cada pregunta se lee por separado) y modo rendimiento (packed mode, donde el estado se codifica una vez para varias preguntas compartidas). En modo rendimiento, el estado no atiende a las preguntas, por lo que las predicciones pueden variar y la precision puede disminuir segun la tarea.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como modelo de decision, produce por defecto salidas estructuradas (decisiones JSON, probabilidades si/no y puntuaciones por rubrica). La cuantizacion oQ es una innovacion relevante de esta ficha: mantiene un 10% de los pesos en 8 bits para preservar capas sensibles, reduciendo el almacenamiento a un 39% del tamano BF16.

## Capacidades

- Clasificacion y triaje de documentos, tickets y alertas, con devolucion de decisiones en JSON.
- Seleccion de modelos y herramientas dentro de agentes de IA.
- Revision de acciones propuestas y control de compuertas (gating) en pipelines de agentes.
- Decidir cuando escalar a un modelo mayor o a un humano.
- Salidas estructuradas: decisiones, probabilidades si/no y puntuaciones por rubrica.
- Lectura de evidencia extensa (hasta 131.072 tokens por lectura), incluyendo instrucciones y opciones candidatas.
- Modo precision (una lectura por pregunta) y modo rendimiento (varias preguntas en una sola pasada sobre el mismo estado).
- Multilingue segun las etiquetas del repositorio, aunque la model card destaca el ingles como idioma principal.
- Post-entrenamiento abierto con la receta NeMo AutoModel Decision (en los pesos BF16 originales).

## Casos de uso

- Enrutamiento de modelos en un agente: el modelo lee la solicitud y el estado del contexto y decide que modelo o herramienta invocar, actuando como una primera capa de bajo coste y baja latencia antes de llamar a un LLM grande.
- Triaje de tickets de soporte: clasifica cada incidencia en categorias y prioridades devolviendo JSON, gracias a los 128K tokens de contexto que permiten incluir el historial completo del ticket.
- Revision de acciones propuestas por agentes: se usa como gating para comprobar si una accion (llamada a API, envio de correo) cumple una rubrica y devolver una puntuacion o probabilidad si/no antes de ejecutarla.
- Documentos y alertas de seguridad: clasificacion de alertas con probabilidades calibradas para decidir escalado automatico a analistas humanos.
- Filtrado de contenido en plataformas: uso de probabilidades si/no para moderacion en tiempo casi real, posible gracias al modelo cuantizado a 6,700 bits/peso.
- Orquestacion multi-paso en agentes: encadenar decisiones intermedias rapidas para planificar rutas de ejecucion y reservar los modelos grandes para pasos complejos.
- Evaluacion automatizada con rubricas: puntuar respuestas o propuestas mediante puntuaciones rubricadas devueltas en JSON para pipelines de calidad.

## Benchmarks y rendimiento

| Evaluacion | Configuracion evaluada | Puntuacion |
|---|---|---|
| Artificial Analysis Decision Index v2.1 | NVFP4, modo rendimiento, endpoint alojado en DeepInfra | 66 |
| Decision Index 0.4.1 (puntuacion completa) | NVFP4, modo rendimiento, 1 x NVIDIA RTX PRO 6000 | 56,53 |

Nota: estas evaluaciones corresponden al checkpoint NVFP4 en modo rendimiento (state_sees_no_questions, tambien llamado packed mode) evaluado por los mantenedores de los leaderboards; no miden el rendimiento del BF16 ni de esta cuantizacion MLX. No se han publicado resultados de benchmarks especificos de la cuantizacion oQ6e.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,1 GB de pesos mas el overhead de inferencia en esta cuantizacion MLX; el checkpoint BF16 original requiere unos 17 GB de pesos mas overhead.
- GPU recomendadas: el modelo original requiere NVIDIA Ampere o superior (compute capability 8.0+); la version MLX esta orientada a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: si, en GPUs Apple Silicon con 16 GB o mas unificados; en NVIDIA, el BF16 necesita GPUs con 24 GB o mas (RTX 3090/4090, A100, H100, RTX PRO 6000).
- Opciones de despliegue: libreria mlx para Apple Silicon (oMLX); el BF16 original soporta Transformers 5.23.0 o superior con `trust_remote_code=True` y pipeline `decision`, ademas de SGLang; no se documenta soporte de vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles para la cuantizacion oQ6e; la model card menciona modo precision y modo rendimiento, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-oQ6e (esta ficha) | 8,490B | 131.072 tokens | 6,700 bits/peso, MLX safetensors | OpenMDW 1.1 | Hugging Face (b2z) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,490B | 131.072 tokens | BF16, safetensors | OpenMDW 1.1 | Hugging Face (nvidia) |
| Ministral-3-8B-Instruct-2512-BF16 | No disponible en la informacion | No disponible | BF16 | Apache 2.0 | Hugging Face (mistralai) |
| Nemotron-Labs-Diffusion-8B | No disponible en la informacion | No disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |

## Limitaciones y advertencias

- En modo rendimiento (packed mode) el estado no atiende a las preguntas; la precision puede caer respecto al modo precision. Hay que evaluar ambos modos en la carga de trabajo concreta.
- Los benchmarks publicados son del checkpoint NVFP4 en modo rendimiento y no son extrapolables al BF16 ni a esta cuantizacion MLX.
- La model card no detalla datos de entrenamiento, sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de decision, las probabilidades y puntuaciones deben calibrarse y validarse antes de uso en produccion.
- La cuantizacion a 6,700 bits/peso puede degradar la precision del BF16 original; no hay evaluacion publicada del impacto para esta version.
- El idioma principal es el ingles; aunque la etiqueta indica multilingue, no se documenta el rendimiento por idioma.
- Licencia OpenMDW 1.1: permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos; los modelos de los que deriva tienen licencias distintas (Apache 2.0 y NVIDIA Nemotron Open Model License).
- Es un modelo cuantizado por un tercero (b2z) con 0 descargas y 0 likes en el momento de redactar; no esta verificado por NVIDIA.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ6e
- Checkpoint base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Artificial Analysis Decision Index: https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index
- Decision Index 0.4.1: https://multimodalart-jev-decision-index.static.hf.space/index.html
- Modelo Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
