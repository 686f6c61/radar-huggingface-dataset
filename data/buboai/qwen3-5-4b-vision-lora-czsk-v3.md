# BuboAI/qwen3.5-4b-vision-lora-czsk-v3

## Resumen

`BuboAI/qwen3.5-4b-vision-lora-czsk-v3` es un adaptador LoRA de precisión FP16 entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por BuboAI. No es un modelo completo, sino un conjunto de pesos diferenciales (rango 32, `scale=1.0000`, sin rsLoRA) que se aplica dinámicamente sobre el modelo base para especializarlo en tres áreas: tool calling con esquema JSON de OpenAI, integración con Home Assistant (perfil `hyb5`) y citas de recuperación aumentada con marcador `# KNOWLEDGE`, además de fluidez nativa en eslovaco (SK), checo (CS) e inglés (EN).

El adaptador está empaquetado en un único fichero `adapters.safetensors` de 129,9 MB con 496 tensores distribuidos en 32 capas, y se distribuye con configuración compatible con tres runtimes distintos: `mlx-swift-lm` (mediante `LoRAContainer`), `BuboCoreMLRunner` (como paquete `lora_pack` sobre IOSurface en la Neural Engine de Apple) y `peft` de Hugging Face (en la subcarpeta `lora_adapter/`). Su relevancia radica en que permite intercambiar el comportamiento del modelo base en tiempo de ejecución sin duplicar los pesos completos, algo útil en despliegues sobre Apple Silicon con restricciones de memoria.

El checkpoint publicado corresponde al paso 150 de entrenamiento, marcado por el autor como "LIVE BEST", con una pérdida de evaluación de 0,9678. El repositorio ocupa 1,2 GB en total y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible para el adaptador (rango 32, 496 tensores en 32 capas); el modelo base tiene 4B segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP16) |
| Idiomas soportados | Eslovaco (SK), checo (CS), ingles (EN) segun las etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (MLX / PEFT); empaquetado CoreML (`lora_pack`) para ANE |
| Rango LoRA | 32 |
| Escala LoRA | 1.0000 |
| rsLoRA | No (`use_rslora=False`) |
| Tamano del adaptador | 129,9 MB (496 tensores, 32 capas) |
| Checkpoint | Paso 150 ("LIVE BEST") |
| Perdida de evaluacion | 0.9678 |
| Libreria | MLX |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de ajuste | BuboAI/bubo-vlm-sft-v3 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y escala 1.0, sin la variante rsLoRA, aplicado sobre las 32 capas del modelo base `Qwen/Qwen3.5-4B`. Al ser un adaptador, no define una arquitectura propia: hereda la del transformer subyacente, que el autor no detalla en la información disponible (no se especifica si Qwen3.5-4B emplea atención completa, atención lineal o algún esquema híbrido, ni su ventana de contexto).

El entrenamiento se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro objetivos concretos: tool calling con esquemas JSON de OpenAI, integración con Home Assistant bajo el perfil `hyb5`, generación de citas de RAG mediante el marcador `# KNOWLEDGE` y concisión propia de modo voz, además de reforzar la fluidez en eslovaco, checo e inglés. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre hiperparámetros más allá del rango, la escala y el checkpoint seleccionado (paso 150, con pérdida de evaluación 0,9678).

La innovación técnica destacable es el empaquetado unificado: un mismo adaptador FP16 se expone a tres runtimes distintos (`mlx-swift-lm`, `BuboCoreMLRunner` y `peft`), lo que permite cargarlo tanto en GPU unificada de Apple Silicon como en la Neural Engine mediante CoreML.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Tool calling y function calling con esquemas JSON de OpenAI, según el dataset de ajuste.
- Integración con Home Assistant bajo el perfil `hyb5`.
- Citas de recuperación aumentada mediante el marcador `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Multilingüismo nativo en eslovaco, checo e inglés.
- Intercambio en tiempo de ejecución del adaptador sobre el modelo base sin recargar los pesos completos.
- Compatibilidad con `mlx-swift-lm`, CoreML ANE y PEFT.
- Capacidades de visión: el nombre del repositorio incluye "vision", pero la model card no detalla tareas de visión específicas; no disponible.

## Casos de uso

- Asistente de domótica con Home Assistant: el adaptador está ajustado específicamente para el perfil `hyb5`, de modo que puede interpretar peticiones en lenguaje natural y traducirlas en llamadas de servicio sobre entidades del hogar, con respuestas concisas propias de modo voz.
- Agente de tool calling en producción: al haberse entrenado con esquemas JSON de OpenAI, encaja en pipelines que requieren invocar funciones externas de forma estructurada y validable.
- RAG con citas verificables: el marcador `# KNOWLEDGE` permite que el modelo señale qué fragmentos recuperados sustentan cada afirmación, útil en asistentes documentales donde se exige trazabilidad.
- Atención al cliente en eslovaco y checo: el ajuste refuerza la fluidez nativa en SK y CS, lo que lo hace adecuado para despliegues en Europa Central que no quieren depender de traducción intermedia al inglés.
- Despliegue en Apple Silicon con memoria limitada: al ser un adaptador de 129,9 MB sobre un modelo de 4B, se puede servir en Mac con GPU unificada vía MLX o en la Neural Engine vía CoreML sin duplicar el modelo base.
- Asistente de voz de baja latencia: el ajuste de brevedad en modo voz reduce la longitud de las respuestas, lo que disminuye el tiempo hasta el primer token audible en integraciones de voz.
- Cambio de perfil en tiempo de ejecución: en una aplicación que sirva varios casos de uso, se puede cargar o descargar el adaptador dinámicamente con `LoRAContainer` sin reiniciar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de evaluación de 0,9678 en el paso 150 del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 129,9 MB en FP16 y se suma a la huella del modelo base Qwen3.5-4B; en FP16 el base rondaría los 8 GB, y en cuantizaciones de 4 bits aproximadamente 2-2,5 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: el artefacto está orientado a Apple Silicon (MLX y CoreML ANE). No se mencionan GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el modelo base; no se especifican modelos concretos de Mac.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y `peft` de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con otros adaptadores LoRA o modelos de 4B, ya que no se han publicado benchmarks ni métricas de rendimiento. A modo orientativo, se compara con el modelo base y con la categoría de adaptadores LoRA:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-czsk-v3 | Adaptador LoRA r=32 sobre base de 4B | No disponible | Pérdida eval 0,9678 (paso 150) | Apache 2.0 | Hugging Face, MLX/CoreML/PEFT |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA para Qwen3.5-4B | Variable | Heredado del base | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar `Qwen/Qwen3.5-4B` como base; sin él no es funcional.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; el marcador `# KNOWLEDGE` está pensado para mitigarlo en RAG, pero no garantiza ausencia de invenciones.
- Limitaciones de contexto e idioma: la ventana de contexto no está documentada; el ajuste cubre SK, CS y EN, por lo que el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, no incluida en la información proporcionada.
- Caveat de producción: el checkpoint se marca como "LIVE BEST" en el paso 150 de un ajuste en curso; no hay garantía de estabilidad ni de que sea la versión final.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El nombre incluye "vision" pero la model card no describe capacidades de visión; conviene verificar antes de asumirlas.
- Compatibilidad limitada a los tres runtimes indicados; no se documenta soporte para servidores de inferencia estándar como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-czsk-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
