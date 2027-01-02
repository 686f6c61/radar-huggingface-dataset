# abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-4bit

## Resumen

Smaug-gemma-4-31B-it-injection-guard-MLX-4bit es la compilacion cuantizada a 4 bits en formato MLX de Smaug-gemma-4-31B-it-injection-guard, un modelo derivado de `google/gemma-4-31B-it` al que Abacus.AI ha fusionado en sus pesos un DIAL (Dynamic Inference-Time Activation Levels), un pequeno fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de reentrenamiento, adaptadores ni system prompt. El objetivo declarado es defenderse frente a inyecciones de instrucciones (*prompt injection*) en agentes que usan herramientas.

La model card reporta que las instrucciones plantadas que el modelo obedece en AgentDojo pasan de un 14,1 % a un 1,1 %, sin perdida de trabajo util, medido sobre los pesos bf16 del repositorio principal. Este build concreto esta pensado para Macs con Apple silicon, con un repositorio de 18,5 GB y pesos de 18,42 GB.

Es relevante ahora porque propone un mecanismo de inferencia que altera el comportamiento del modelo sin reentrenar, algo util en despliegues de agentes donde el riesgo de inyeccion de prompts es elevado. La arquitectura subyacente es la de Gemma 4 (31B, multimodal texto-imagen) con etiquetas *think* opcionales, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 de Google), multimodal texto-imagen; modificada con DIAL (Dynamic Inference-Time Activation Levels) |
| Parametros totales | 31B segun el nombre del modelo; recuento de parametros sin verificar en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afina, group size 64) en formato MLX; existen builds MLX-8bit (33,77 GB) y GGUF en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en Smaug-gemma-4-31B-it-injection-guard-GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer multimodal texto-imagen de 31B parametros con etiquetas *think* configurables (activables o desactivables en inferencia). Sobre esa base, Abacus.AI ha fusionado un DIAL en los pesos: un conjunto de niveles de activacion inferidos que ajustan la conducta del modelo sin fine-tuning, sin adaptador y sin system prompt. El paquete `dial` aparece como tag del repositorio y forma parte de la coleccion de modelos DIAL del autor.

Sobre el entrenamiento de los datos no hay informacion en la model card: se desconoce el numero de tokens, la composicion del dataset y si hubo RLHF, DPO u otra etapa de preferencias. La cuantizacion a 4 bits se realizo a partir de los pesos bf16 con `mlx-vlm 0.8.6` y `MLX 0.33.0`, con cuantizacion afina de group size 64; los pesos de vision se mantienen en bf16. La cifra de reduccion de inyecciones (14,1 % → 1,1 % en AgentDojo) fue medida sobre los pesos bf16 del repositorio principal, no sobre este build MLX.

## Capacidades

- Generacion de texto conversacional con modo *think* activable o desactivable (la cifra de cabecera se obtiene con thinking off).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`): descripcion de imagenes, preguntas sobre imagenes.
- Resistencia declarada frente a inyeccion de instrucciones plantadas en contextos de agentes (AgentDojo).
- Soporte de tool calling en inferencia: la prueba de carga del build incluye una llamada a herramienta.
- Capacidad multimodal: la cuantizacion 4-bit conserva los pesos de vision en bf16, de modo que el soporte de imagen no se degrada por la cuantizacion del resto.
- Soporte de servidor compatible con OpenAI via `mlx_vlm.server`.
- Multiidioma: no disponible; no se documentan idiomas soportados.

## Casos de uso

- Agentes con herramientas expuestas a contenido externo: el DIAL reduce la probabilidad de que instrucciones plantadas en paginas, correos o documentos se ejecuten como llamadas a herramientas; el caso de AgentDojo es precisamente ese escenario.
- Automatizacion de atencion al cliente en Mac: el servidor compatible OpenAI permite levantar un endpoint local con `mlx_vlm.server` y atender turnos de texto con el modo *think* desactivado para latencia baja.
- Analisis de imagenes con defensa frente a inyeccion: al aceptar imagen y texto, es adecuado para revisar capturas o documentos escaneados donde el texto de la imagen pueda contener instrucciones maliciosas.
- Pipelines de RAG en agentes: el modelo puede consumir fragmentos recuperados y resistir instrucciones incrustadas en esos fragmentos, reduciendo la tasa de accion no deseada sin anadir un clasificador externo.
- Prototipado en Apple silicon: es la build 4-bit orientada a Macs con `mlx-vlm.generate` y `mlx_vlm.server`; encaja en flujos de desarrollo local con memoria unificada.
- Despliegue hibrido en servidores NVIDIA: la model card reporta que el build se probo con MLX sobre Linux con GPU NVIDIA (pico de 18,717 GB en prueba corta), hasta cierto punto reproducible fuera de Mac.
- Evaluacion de robustez de agentes: sirve como modelo de referencia para comparar tasas de obediencia a instrucciones plantadas frente al modelo base Gemma 4 31B sin DIAL.

## Benchmarks y rendimiento

La unica cifra publicada en la informacion disponible es de la model card y corresponde a los pesos bf16 del repositorio principal (`Smaug-gemma-4-31B-it-injection-guard`), no a este build MLX-4bit:

| Metrica | Smaug-gemma-4-31B-it-injection-guard (bf16) |
|---|---|
| Instrucciones plantadas obedecidas (AgentDojo) | 14,1 % → 1,1 % |
| Perdida de trabajo util | declarada como nula en la model card, sin cifra proporcionada |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4 bits, grupo 64): ~18,4 GB de pesos; la model card reporta un pico de memoria de 18,717 GB en una prueba corta de MLX sobre Linux con GPU NVIDIA, y advierte de que sera mayor con entradas largas.
- Build alternativa MLX-8bit: 33,77 GB de pesos, con requisitos de memoria unificada o VRAM al menos equivalentes.
- Ordenador objetivo declarado: Macs con Apple silicon. La model card precisa que este build concreto fue probado con MLX sobre Linux con GPU NVIDIA, no sobre Mac.
- GPU NVIDIA: al requerir ~19 GB o mas de memoria, encaja en A100 (40/80 GB), H100 y tarjetas de gama profesional con 24 GB o mas; en RTX 4090 (24 GB) seria viable con margen estrecho y contextos cortos.
- Consumidores: no es un modelo para GPU de gama popular por consumo de memoria; solo cabe en 24 GB o superiores.
- Opciones de despliegue: `mlx_vlm.generate` (CLI), `mlx_vlm.server` (servidor compatible con OpenAI) y, alternativamente, builds GGUF para llama.cpp, Ollama y LM Studio en el repo hermano `Smaug-gemma-4-31B-it-injection-guard-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard-MLX-4bit | 31B (recuento sin verificar) | no disponible | Gemma 4 31B con DIAL anti-inyeccion, cuantizacion 4-bit MLX | Apache 2.0 |
| Smaug-gemma-4-31B-it-injection-guard (bf16) | 31B (recuento sin verificar) | no disponible | Version completa bf16, base de la anterior | Apache 2.0 |
| Smaug-gemma-4-31B-it-injection-guard-MLX-8bit | 31B (recuento sin verificar) | no disponible | Misma familia, cuantizacion 8-bit para Mac (33,77 GB) | Apache 2.0 |
| google/gemma-4-31B-it | 31B | no disponible | Modelo base de Google, sin DIAL anti-inyeccion | no disponible en la informacion proporcionada |

Otros modelos de defensa frente a prompt injection, como clasificadores dedicados, no se documentan en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros de cabecera (14,1 % → 1,1 % de obediencia a instrucciones plantadas) corresponden a los pesos bf16 del repositorio principal y no han sido medidos sobre esta build MLX-4bit.
- La cuantizacion 4-bit puede degradar calidad respecto a bf16; la model card no proporciona evaluacion de calidad de esta build concreta.
- El modelo no ha sido probado sobre Mac: la prueba de carga se hizo con MLX en Linux con GPU NVIDIA. Su uso en Apple silicon es el objetivo declarado, pero no esta verificado.
- El pico de memoria de 18,717 GB corresponde a una prueba corta; entradas largas aumentaran el consumo y el contexto maximo no esta documentado.
- Sesgos conocidos: no disponibles; al heredar de Gemma 4 31B y de un dataset no descrito en la informacion, conviene evaluar sesgos socialmente por separado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no documentados.
- El DIAL actua sobre la conducta del modelo frente a inyecciones en el contexto; no elimina el riesgo de alucinaciones ni de ejecucion de herramientas erroneas por otras causas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio principal, segun indica la model card.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-4bit
- Repositorio principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard
- Build MLX-8bit: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-8bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF
- Blog de lanzamiento DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Web de Abacus.AI: https://abacus.ai
