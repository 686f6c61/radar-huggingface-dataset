# mradermacher/Qwen3-4B-Tsundere-Uncensored-GGUF

## Resumen

Qwen3-4B-Tsundere-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo tinyopsec/Qwen3-4B-Tsundere-Uncensored, un ajuste fino del Qwen3-4B de Alibaba orientado a roleplay conversacional con personalidad tsundere y sin filtros de contenido. La cuantizacion la ha realizado mradermacher, un autor habitual de repositorios GGUF en Hugging Face, y ofrece 12 variantes de cuantizacion desde Q2_K (1,8 GB) hasta f16 (8,2 GB).

El modelo base tiene 4.022.468.096 parametros (aproximadamente 4 mil millones) y se distribuye bajo licencia Apache 2.0. El ajuste fino se ha entrenado sobre dos datasets: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K, ambos orientados a conversacion de rol. Su relevancia practica reside en que permite ejecutar un modelo conversacional de 4B en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones de 2,5 a 3 GB que caben en GPUs de gama media.

Al tratarse de un modelo derivado de Qwen3, hereda la arquitectura transformer densa de la familia Qwen3, aunque la model card no detalla la longitud de contexto ni los datos tecnicos del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B de Alibaba, una arquitectura transformer densa de aproximadamente 4.000 millones de parametros. Sobre esa base, tinyopsec ha aplicado un fine-tuning orientado a roleplay conversacional con rasgos de personalidad tsundere, empleando los datasets beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K. La model card no especifica el numero de tokens de entrenamiento, la composicion detallada de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ha generado con herramientas del ecosistema unsloth/llama.cpp. Ademas de este repositorio de cuantizaciones estaticas, el autor publica cuantizaciones ponderadas/imatrix en mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF. La model card incluye etiquetas think heredadas del modelo base Qwen3, aunque no se documenta si el ajuste fino conserva el modo de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Roleplay con personalidad tsundere y ausencia de filtros de contenido (modelo "uncensored").
- Conversacion abierta y creativa orientada a personajes.
- Hereda las capacidades base de Qwen3-4B: generacion de texto, codigo y matematicas basicas, aunque el ajuste fino puede degradar estas habilidades.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el modelo esta etiquetado solo como ingles.
- Modo thinking: la model card menciona etiquetas think heredadas de Qwen3, pero no se especifica si el ajuste fino las mantiene operativas.

## Casos de uso

- Roleplay conversacional y chatbots de personaje: el modelo esta especificamente entrenado para mantener una personalidad tsundere con respuestas sin filtros, adecuado para aplicaciones de entretenimiento y ficcion interactiva.
- Prototipado de agentes conversacionales en local: con cuantizaciones Q4_K_M de 2,6 GB se puede ejecutar en portatiles con GPU de 4-6 GB para probar flujos conversacionales antes de pasar a modelos mayores.
- Generacion de dialogos para narrativa y videojuegos: util para producir guiones con un tono de personaje concreto sin restricciones de contenido, integrable en pipelines de escritura asistida.
- Investigacion sobre alineacion y censura: el modelo sirve como caso de estudio de fine-tuning "uncensored" sobre una base alineada, permitiendo comparar comportamientos frente al Qwen3-4B original.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 12 variantes para medir el impacto de la cuantizacion en calidad conversacional en un modelo de 4B.
- Despliegue en entornos con recursos limitados: mediante llama.cpp u Ollama, el modelo Q4_K_S (2,5 GB) permite inferencia en CPU o GPU integrada para aplicaciones de chat offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,6 GB de pesos mas overhead de contexto), 4,4-5 GB con Q8_0, 8,2-9 GB con f16.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070); A100, H100 o RTX 4090 solo tienen sentido para f16 o para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas usando Q4_K_S o Q4_K_M; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base en safetensors admite vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Tsundere-Uncensored-GGUF (este) | ~4B | No disponible | Apache 2.0 | GGUF | Fine-tune de roleplay sin filtros |
| Qwen3-4B (base) | ~4B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original alineado de Alibaba |
| tinyopsec/Qwen3-4B-Tsundere-Uncensored | ~4B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar de este repositorio |
| mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF | ~4B | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo modelo |

## Limitaciones y advertencias

- El modelo esta etiquetado solo en ingles; el rendimiento en castellano no esta garantizado.
- Al ser un fine-tune "uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- El ajuste fino sobre datasets de roleplay puede degradar capacidades generales de razonamiento, codigo y matematicas respecto al Qwen3-4B original.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas factuales.
- La model card no documenta la longitud de contexto efectiva tras el fine-tuning.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo "uncensored" conlleva responsabilidad legal y reputacional por el contenido generado.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; se recomienda Q4_K_M o superior para uso en produccion.
- No hay informacion sobre sesgos especificos ni sobre el proceso de entrenamiento (tokens, RLHF/DPO).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-4B-Tsundere-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3-4B-Tsundere-Uncensored-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen3-4B-Tsundere-Uncensored-GGUF
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Dataset tinyopsec/Tsundere-RP-5K: https://huggingface.co/datasets/tinyopsec/Tsundere-RP-5K
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
