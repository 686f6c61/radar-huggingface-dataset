# ggufvault/Qwen3.8-4B-Distill-i1-GGUF

## Resumen

Qwen3.8-4B-Distill-i1-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo de lenguaje de aproximadamente 4,66 mil millones de parametros derivado por destilacion de Qwen/Qwen3.5-4B. Ha sido cuantizado por el usuario ggufvault mediante llama.cpp con el perfil i1 (iMatrix) y cuantizacion no lineal IQ4_XS, pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un modelo de 4B con capacidades de razonamiento y function calling en hardware modesto, reduciendo el peso del repositorio a 2,8 GB frente al modelo base sin cuantizar. Su relevancia actual radica en la combinacion de una arquitectura multimodal (Qwen3_5ForConditionalGeneration) con cuantizacion tensor-protegida, que preserva las capas de embedding y salida en Q8_0 para mitigar la perdida de calidad tipica de las cuantizaciones agresivas.

Se distribuye bajo licencia Apache 2.0, con plantilla de chat ChatML compatible con modo thinking, y esta etiquetado para generacion de texto e image-text-to-text, aunque la informacion disponible sobre capacidades de vision es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 4,66B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1 / iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal derivado de Qwen/Qwen3.5-4B. El modelo base empero-ai/Qwen3.8-4B-Distill se obtuvo mediante destilacion y ajuste supervisado (SFT), con soporte de razonamiento y function calling. La plantilla Jinja2 incluida contempla tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`) y conteo de imagenes y videos, lo que indica capacidad multimodal heredada de la familia Qwen3.5.

La cuantizacion se realizo con llama.cpp usando el perfil i1 de GGUFVault con proteccion de tensores de salida y embedding en Q8_0 (perfil `kaggle_27b_q8`). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la destilacion.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo thinking (etiquetas think).
- Razonamiento de cadena de pensamiento (chain-of-thought), reforzado por el corpus de calibracion y las tareas gsm8k/mmlu evaluadas.
- Function calling / tool calling mediante bloques `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso orientado a agentes, segun las etiquetas `reasoning` y `function-calling`.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Soporte multimodal declarado (image-text-to-text) mediante tokens de vision en la plantilla, aunque sin documentacion adicional.
- Ejecucion en runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local en estaciones de trabajo sin GPU dedicada: con 2,8 GB de peso en IQ4_XS, el modelo puede ejecutarse en CPU o en GPU consumer, sirviendo como asistente de chat privado con plantilla ChatML y modo thinking.
- Automatizacion de agentes con function calling: el soporte de bloques `<tool_call>` permite integrar el modelo en pipelines que invocan APIs y herramientas externas con parametros JSON.
- Generacion y revision de codigo en entornos de desarrollo local: el corpus de calibracion incluye instrucciones de Python (`python_code_instructions_18k_alpaca`), lo que lo hace adecuado para autocompletado y explicacion de fragmentos de codigo en IDE con LM Studio u Ollama.
- Razonamiento matematico asistido: los benchmarks de gsm8k_cot (0,785 exact_match) respaldan su uso en resolucion de problemas aritmeticos paso a paso con modo chain-of-thought.
- Evaluacion academica de destilacion: util como referencia para investigadores que comparan la calidad del modelo destilado frente a Qwen3.5-4B original en tareas MMLU y GSM8K.
- Clasificacion y extraccion de informacion en texto ingles: con 4,66B de parametros y contexto ChatML, puede procesar lotes de documentos en ingles para extraccion estructurada mediante salidas JSON controladas por prompt.
- Despliegue en Open WebUI o Jan como backend de chat multi-turno para equipos pequenos, aprovechando la compatibilidad con `--jinja` para renderizar herramientas y vision.

## Benchmarks y rendimiento

Datos copiados del modelo base empero-ai/Qwen3.8-4B-Distill (referencia previa a la cuantizacion). No se han publicado resultados especificos de la version GGUF IQ4_XS.

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4_XS: aproximadamente 2,5-3 GB para los pesos, mas espacio para la cache KV segun contexto (no disponible la longitud de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe holgadamente en GPU consumer de gama media y en CPU con al menos 4 GB de RAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien incluye configuracion para transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-i1-GGUF (este) | 4,66B | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Hugging Face, 2.229 descargas |
| empero-ai/Qwen3.8-4B-Distill (base) | 4,66B | no disponible | Apache 2.0 | safetensors/transformers | Hugging Face |
| Qwen/Qwen3.5-4B (upstream) | no disponible | no disponible | Apache 2.0 | transformers | Hugging Face |
| ggufvault/Qwen3.8-4B-Distill-GGUF (K-Quants) | 4,66B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |

No se dispone de datos de contexto ni de benchmarks del modelo cuantizado frente a estos comparadores, mas alla de las cifras del modelo base listadas arriba.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre corpus en ingles puede presentar sesgo cultural anglosajon.
- Riesgo de alucinacion: inherente a modelos de 4B; los benchmarks MMLU strict-match (0,233) y GSM8K (0,785) indican calidad moderada, inferior al modelo upstream en gsm8k (-0,065).
- Limitacion de idioma: solo ingles etiquetado; el castellano no esta soportado formalmente.
- Longitud de contexto no especificada; no se recomienda asumir ventanas superiores a las de la familia Qwen3.5 sin verificacion.
- La cuantizacion IQ4_XS introduce perdida adicional frente al modelo en precision completa; para tareas sensibles se recomienda usar los K-Quants del repositorio separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Capacidades de vision declaradas en metadatos y plantilla, pero no documentadas en la model card; no asumir su funcionamiento en despliegues GGUF sin pruebas.
- El perfil de calibracion esta orientado a chat, tool calling, codigo y CoT; el rendimiento en dominios fuera de ese perfil puede degradarse.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Repositorio de K-Quants: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo base destilado: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: https://huggingface.co/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
