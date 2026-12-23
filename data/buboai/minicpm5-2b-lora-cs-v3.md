# BuboAI/minicpm5-2b-lora-cs-v3

## Resumen

`BuboAI/minicpm5-2b-lora-cs-v3` es un adaptador LoRA en FP16 publicado por BuboAI sobre el modelo base `openbmb/MiniCPM5-2B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (rango 32, escala 1.0, sin rsLoRA) que se aplica en tiempo de ejecucion sobre el modelo base y ocupa 100,5 MB en 588 tensores distribuidos en 42 capas. El repositorio completo, que incluye el adaptador y sus artefactos asociados, pesa 1,2 GB.

El adaptador se ha entrenado sobre el dataset `BuboAI/bubo-vlm-sft-v3` y esta orientado a tres capacidades concretas: tool calling con esquema JSON de estilo OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante secciones `# KNOWLEDGE` y respuestas breves para modo voz. Ademas, el autor declara fluidez nativa en checo (cs) e ingles (en). Su interes practico radica en que es un adaptador "runtime-swappable" disenado para ejecutarse en Apple Silicon a traves de MLX y en la Neural Engine (ANE) mediante CoreML, lo que permite intercambiar el ajuste sin recargar el modelo base.

La relevancia actual es limitada pero especifica: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre benchmarks ni sobre el modelo base en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MiniCPM5-2B; rango r=32, escala 1.0, use_rslora=False |
| Parametros totales | No disponible (adaptador de 100,5 MB en FP16; el modelo base no se detalla) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); no se indican otras cuantizaciones |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json), empaquetado CoreML lora_pack y subcarpeta peft lora_adapter/ |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre el modelo base `openbmb/MiniCPM5-2B`. Segun la model card, el adaptador contiene 588 tensores repartidos en 42 capas, con un tamano unificado en FP16 de 100,5 MB y una escala de 1.0 sin rsLoRA. El ajuste se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, que segun la descripcion cubre tool calling con esquema JSON de OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante `# KNOWLEDGE` y respuestas concisas para modo voz, ademas de fluidez en checo e ingles.

El checkpoint publicado corresponde al paso 240 de entrenamiento, marcado como "LIVE BEST @ STEP 240", con una perdida de evaluacion de 1,1618. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es la portabilidad del adaptador entre tres runtimes: `mlx-swift-lm` (mediante `LoRAContainer`), `BuboCoreMLRunner` (con `lora_pack` sobre IOSurface de la ANE) y `peft` de Hugging Face (subcarpeta `lora_adapter/`).

## Capacidades

- Tool calling con esquema JSON de estilo OpenAI, segun la model card.
- Integracion con Home Assistant mediante el formato `hyb5`.
- Citas RAG a partir de secciones `# KNOWLEDGE`.
- Modo voz con respuestas breves.
- Fluidez declarada en checo (cs) e ingles (en).
- Ejecucion en Apple Silicon mediante MLX y en la Neural Engine mediante CoreML.
- Intercambio en tiempo de ejecucion del adaptador sin recargar el modelo base.
- No se documentan capacidades de vision, audio, razonamiento multi-paso ni agentes mas alla del tool calling mencionado.

## Casos de uso

- Asistente domotico con Home Assistant: el adaptador esta ajustado especificamente al formato `hyb5` de Home Assistant, por lo que puede integrarse en un flujo local en Apple Silicon para interpretar ordenes del usuario y emitir llamadas a servicios del hogar con respuestas concisas.
- Tool calling en aplicaciones locales: al cubrir el esquema JSON de OpenAI, puede emplearse en clientes de escritorio o moviles que necesiten invocar funciones estructuradas sin depender de una API en la nube.
- RAG con citas: el ajuste sobre secciones `# KNOWLEDGE` permite construir respuestas que citen fragmentos recuperados, util en asistentes documentales que requieran trazabilidad de fuentes.
- Asistentes de voz en tiempo real: el modo voz con respuestas breves reduce la latencia percibida y el coste de sintesis en aplicaciones de dictado o comandos hablados.
- Despliegue en portatiles y equipos Apple: al ejecutarse via MLX y CoreML sobre Apple Silicon, es adecuado para aplicaciones de escritorio que deban funcionar sin GPU dedicada ni conexion a internet.
- Atencion en checo e ingles: util para productos dirigidos al mercado checo que necesiten un asistente bilingue local con tool calling.
- Prototipado de adaptadores intercambiables: el diseno "runtime-swappable" permite mantener un modelo base cargado y cambiar el LoRA segun la tarea (domotica, RAG, voz) en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perdida de evaluacion de 1,1618 en el paso 240 del entrenamiento.

## Requisitos de hardware

- VRAM/RAM estimada: el adaptador ocupa 100,5 MB en FP16; el requisito total depende del modelo base `openbmb/MiniCPM5-2B`, cuyo tamano exacto en memoria no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El diseno apunta a Apple Silicon (MLX y CoreML ANE), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPU de consumo; los runtimes citados son `mlx-swift-lm`, `BuboCoreMLRunner` y `peft`.
- Opciones de despliegue: `mlx-swift-lm` con `LoRAContainer` (adapters.safetensors + adapter_config.json), `BuboCoreMLRunner` con `lora_pack` sobre IOSurface de la ANE, y `peft` de Hugging Face usando la subcarpeta `lora_adapter/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/minicpm5-2b-lora-cs-v3 | Adaptador LoRA sobre MiniCPM5-2B (100,5 MB FP16) | No disponible | Eval loss 1,1618 (step 240) | Apache 2.0 | Hugging Face, 0 descargas |
| openbmb/MiniCPM5-2B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 (dataset de entrenamiento) | No aplica (dataset) | No aplica | No aplica | No disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (adaptadores LoRA para tool calling en Apple Silicon), por lo que la comparativa se limita al modelo base y al dataset citados por el autor.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes en el momento de la consulta, y la model card no incluye evaluaciones independientes ni benchmarks publicos.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `openbmb/MiniCPM5-2B` y aplicar el adaptador con uno de los runtimes compatibles.
- La longitud de contexto, el numero de parametros del modelo base y los detalles de entrenamiento no estan disponibles, lo que impide estimar limites reales de contexto o coste computacional.
- El ajuste esta muy especializado en Home Assistant (`hyb5`), tool calling JSON y citas RAG; fuera de esos dominios el comportamiento puede degradarse respecto al modelo base.
- Los idiomas declarados son checo e ingles; no hay evidencia de soporte para castellano ni otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un ajuste de bajo rango sobre un modelo de 2B, el riesgo de alucinacion en tareas abiertas es relevante y debe validarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse antes de desplegar.
- El soporte se limita a runtimes de Apple (MLX, CoreML ANE) y a `peft`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-cs-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de entrenamiento citado: `BuboAI/bubo-vlm-sft-v3` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
