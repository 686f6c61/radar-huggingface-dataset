# ggufvault/DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, un modelo de 4,54 mil millones de parametros especializado en investigacion profunda (deep research) y uso como agente con busqueda. Lo publica el usuario ggufvault, que ha convertido los pesos originales de AllenAI a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp, listas para ejecutarse en Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen3.5-4B y emplea la arquitectura Qwen3_5ForConditionalGeneration. Su interes radica en que alcanza un promedio de 49,3 en diez benchmarks de investigacion y busqueda, muy por encima de su modelo de partida (Qwen3.5-4B, 30,8) y de alternativas como Tongyi-DR (39,6) o Nemotron 3 Super (40,8), con solo 4,54B de parametros. Esto lo convierte en una opcion viable para despliegues locales de agentes de busqueda web y sintesis de informacion.

La ficha describe la version cuantizada publicada el 21 de diciembre de 2026, con licencia Apache 2.0 y soporte exclusivo para ingles. El repositorio ocupa 9,8 GB e incluye la plantilla de chat ChatML de Qwen con soporte de etiquetas think y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, base Qwen3.5-4B) |
| Parametros totales | 4,54B (4.205.751.296 segun metadatos del Hub; la model card indica 4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers segun la libreria declarada) |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B parte de Qwen/Qwen3.5-4B y se ajusta para tareas de investigacion profunda y agentes de busqueda, entrenado con los datasets allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance. La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer con plantilla de chat ChatML preparada para modo thinking y para llamadas a herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version GGUF ha sido generada por ggufvault mediante conversion K-Quant estatica con llama.cpp. La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico de cadena de pensamiento y codigo. La plantilla Jinja2 embebida en los GGUF incluye soporte de vision (imagen y video) y tokens especiales de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto y razonamiento orientado a investigacion profunda (deep research) con busqueda web.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` en formato JSON.
- Soporte de agentes y razonamiento multi-paso, con modo thinking (etiquetas think) segun la plantilla ChatML de Qwen.
- Capacidades multilingues limitadas al ingles.
- Procesamiento de imagen y video segun la plantilla de chat Jinja2 incluida (tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el pipeline declarado es text-generation.
- Compatibilidad con endpoints y con los principales runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Agentes de busqueda web locales: el modelo puede ejecutar ciclos de busqueda y sintesis en ingles con tool calling, integrandose en llama.cpp u Ollama para investigacion automatizada sin depender de la nube.
- Investigacion cientifica asistida: entrenado sobre allenai/dr-tulu2-science, resulta adecuado para resumir y contrastar literatura tecnica con citas verificables.
- Analisis financiero automatizado: el dataset allenai/dr-tulu2-finance lo orienta a consultas sobre datos financieros y sintesis de informes en escritorio.
- Asistentes de escritorio con LM Studio o Jan: al ocupar entre unos 3 y 5 GB por cuantizacion, se puede desplegar en un portatil con GPU consumer para tareas de busqueda y resumen.
- Integracion en pipelines de CI/CD para documentacion: su soporte de ChatML y tool calling permite generar informes tecnicos a partir de busquedas y repositorios.
- Prototipado de agentes multi-paso: sirve como banco de pruebas local de agentes con modo thinking antes de escalar a modelos mayores como Qwen3.5-397B o GPT-5.
- Soporte de preguntas y respuestas con documentos: la ventana de contexto no esta documentada, por lo que conviene validarla antes de usarlo con corpus extensos.

## Benchmarks y rendimiento

Los resultados siguientes corresponden al modelo base allenai/DR-Tulu2-4B antes de la cuantizacion, copiados de su model card. No se publican benchmarks de las versiones GGUF concretas.

| Benchmark | DR-Tulu2-4B |
|---|---|
| BrowseComp | 44,6 |
| BrowseComp-Plus (BM25) | 53,1 |
| FinSearchComp | 57,8 |
| FrontierScience-Research | 39,0 |
| SEAL-0 | 46,8 |
| GAIA | 78,7 |
| DeepSearchQA | 57,7 |
| HLE | 31,7 |
| HSCodeComp | 41,8 |
| DeepResearch Bench II (rubric score) | 41,3 |
| Promedio | 49,3 |

| Modelo | Promedio en 10 benchmarks |
|---|---|
| DR-Tulu2-4B | 49,3 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |
| Qwen3.5-397B | 50,2 |
| Nemotron 3 Super | 40,8 |
| GPT-5 | 52,0 |
| GPT-6.1-sol | 67,9 |

## Requisitos de hardware

- VRAM estimada para inferencia (4,54B de parametros): en Q8_0 en torno a 5 GB; Q6_K unos 3,8-4 GB; Q5_K_M unos 3,3-3,5 GB; Q4_K_M unos 2,8-3 GB. El repositorio completo ocupa 9,8 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegues concurrentes; RTX 4090, RTX 4080 o RTX 3090 sobran para una sola instancia.
- Cabe en GPU consumer: si, incluidas RTX 4060 Ti de 8 GB, RTX 3060 de 12 GB e incluso GPU integradas con 4-6 GB usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con la libreria transformers y con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio (10 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (base) | 4,54B | no disponible | 49,3 | Apache 2.0 | Hugging Face (allenai) |
| DR-Tulu2-4B-GGUF (esta ficha) | 4,54B | no disponible | 49,3 (base, sin medir en GGUF) | Apache 2.0 | GGUF en ggufvault |
| Tongyi-DR (con summarizer) | no disponible | no disponible | 39,6 | no disponible | no disponible |
| Qwen3.5-4B (modelo de partida) | 4B | no disponible | 30,8 | no disponible | Hugging Face (Qwen) |
| Nemotron 3 Super | no disponible | no disponible | 40,8 | no disponible | no disponible |
| Qwen3.5-397B | 397B | no disponible | 50,2 | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo soporta ingles; cualquier tarea en castellano u otros idiomas degradara su comportamiento.
- No se documenta la longitud de contexto, lo que impide garantizar tareas de contexto largo sin validacion previa.
- Riesgo de alucinacion en tareas de investigacion: aunque su puntuacion en GAIA es alta (78,7) y en BrowseComp-Plus (53,1), HLE (31,7) y FrontierScience-Research (39,0) muestran margen de error notable.
- Las cuantizaciones Q4_K_M pueden reducir la precision en tool calling y razonamiento frente a Q8_0 o a los pesos originales en safetensors.
- Aunque el pipeline declarado es text-generation y los tags incluyen image-text-to-text, la model card solo expone la plantilla de vision; el soporte multimodal efectivo no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y terminos del modelo base allenai/DR-Tulu2-4B y de Qwen/Qwen3.5-4B.
- El repo GGUF es una conversion comunitaria de ggufvault, no una publicacion oficial de AllenAI; los benchmarks no se han recalculado tras la cuantizacion.
- Uso de etiquetas think: la plantilla de chat incluida permite modo thinking, pero no se detalla su coste en tokens ni su latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iQuant: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset allenai/dr-tulu2-web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset allenai/dr-tulu2-science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset allenai/dr-tulu2-finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance
