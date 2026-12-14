# aitf-komdigi/KomdigiPNP-PJOmultitask-4b-SFT

## Resumen

KomdigiPNP-PJOmultitask-4b-SFT es un modelo de lenguaje de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B-Base mediante un ajuste fino supervisado (SFT) con QLoRA de 4 bits. Lo desarrolla el colectivo aitf-komdigi y está especializado en dos tareas concretas sobre comentarios en indonesio: clasificación binaria de contenido de apuestas online (etiquetas JUDOL / BUKAN_JUDOL) y extracción de entidades (palabras clave y observaciones) de esos mismos comentarios. El problema que aborda es la moderación automatizada de comentarios sospechosos de promoción de juego ilegal en plataformas sociales.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con una ventana de contexto nativa de 32.768 tokens (aunque la configuración de despliegue recomendada por el autor limita `max-model-len` a 2.048). Su relevancia actual radica en que es un ejemplo de modelo pequeño y especializado, con licencia Apache 2.0, pensado para integrarse en pipelines de moderación mediante vLLM con salidas JSON estructuradas, en lugar de un modelo generalista.

La model card advierte de que el checkpoint no termina de forma fiable la generación tras el JSON, por lo que exige el uso de structured outputs o decodificación restringida. Los pesos principales están en FP16 fusionado para vLLM, y existe una rama `gguf` con una única cuantización Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino SFT con QLoRA 4 bits |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-4B-Base; el autor recomienda `max-model-len 2048` en vLLM |
| Tipos de cuantización | FP16 (rama `main`); Q4_K_M (rama `gguf`) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers/vLLM) y GGUF (rama `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA de 4 bits sobre un dataset combinado denominado v12 (run `20261213_043941`), y posteriormente se fusionaron los adaptadores con los pesos base para producir el checkpoint FP16 de la rama `main`. La model card indica que los pesos upstream fueron modificados mediante fine-tuning y merge, y remite a la licencia upstream.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica destacable no está en la arquitectura, sino en el uso previsto: el autor exige structured outputs (esquema JSON por tarea) en vLLM o decodificación restringida en runtime GGUF, porque el modelo no se detiene de forma fiable con el token EOS `<|im_end|>` (ID 151645) tras emitir el objeto JSON.

## Capacidades

- Clasificación binaria de comentarios en indonesio con etiquetas JUDOL y BUKAN_JUDOL, más un campo `reasoning` y un `confidence_score` entero de 0 a 100.
- Extracción de entidades en cuatro campos: `remarks_raw`, `remarks_clean`, `keywords_raw` y `keywords_clean`, con pares de cadenas que deben coincidir en longitud y ser subcadenas literales del comentario original.
- Generación de texto conversacional y formato chat mediante plantilla de chat incluida.
- Salida JSON estructurada bajo esquemas definidos por el usuario (structured outputs en vLLM).
- Procesamiento de contexto con cabecera de plataforma (`[Platform: <platform>]`) en la tarea de clasificación.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni modo de razonamiento extendido (thinking mode) más allá del campo `reasoning` de la clasificación.
- Capacidad multilingüe limitada al indonesio según la metadata del modelo.

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica cada comentario como JUDOL o BUKAN_JUDOL con una puntuación de confianza, lo que permite priorizar la revisión humana en los casos de confianza baja (por debajo de 85) y automatizar el resto.
- Filtrado previo en pipelines de ingestión de comentarios: al ejecutarse en vLLM con `max-model-len 2048` y salidas estructuradas, puede procesar lotes de comentarios cortos con baja latencia en una GPU de gama media.
- Extracción de indicios para investigación: tras una clasificación positiva, la tarea EXTRACTION devuelve palabras clave y observaciones normalizadas que alimentan paneles de analistas o sistemas de alerta.
- Enriquecimiento de datasets de moderación: los pares `keywords_raw`/`keywords_clean` y `remarks_raw`/`remarks_clean` permiten generar anotaciones estructuradas y auditables sobre corpus de comentarios en indonesio.
- Despliegue en entornos con recursos limitados: la versión GGUF Q4_K_M permite ejecutar el modelo en CPU o en GPU de consumo mediante runtimes GGUF, útil para prototipos o entornos sin aceleradores dedicados.
- Integración vía API compatible con OpenAI: el ejemplo de la model card usa el cliente `openai` contra un servidor vLLM local, lo que facilita conectarlo a sistemas existentes de moderación o CRM.
- Clasificación multicanal: la cabecera `[Platform: <platform>]` permite adaptar el comportamiento de clasificación según la plataforma de origen del comentario (por ejemplo, Instagram).

## Benchmarks y rendimiento

Los datos de la model card provienen de un retest sobre 1.666 comentarios de clasificación y 977 de extracción, con parada de generación tras un objeto JSON completo. El autor advierte de que no son resultados de los pesos FP16 ni GGUF, y que las diferencias entre runs no deben interpretarse como comparaciones con decodificación idéntica.

| Métrica de test | Puntuación |
|---|---:|
| Macro F1 clasificación | 99,88% |
| F1 JUDOL | 99,88% |
| F1 BUKAN_JUDOL | 99,88% |
| F1 confidence ≥85 | 96,14% |
| Strict F1 `keywords_clean` | 95,36% |
| Strict F1 `remarks_clean` | 76,33% |
| Coincidencia completa de extracción | 65,30% |
| EOS nativo | No medido en el retest |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: en torno a 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de KV cache y runtime; con `max-model-len 2048` el consumo adicional es moderado.
- VRAM estimada en Q4_K_M: aproximadamente 2,5-3 GB para pesos, apto para GPU de consumo con 4-6 GB de VRAM.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 sobran para FP16; una RTX 3060 de 12 GB o similar es suficiente para FP16 con contexto corto; para Q4_K_M basta una GTX 1650 de 4 GB o una GPU integrada con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, tanto en FP16 (gama media-alta) como en Q4_K_M (gama baja).
- Opciones de despliegue: vLLM (`vllm serve ... --dtype half --max-model-len 2048`), runtimes GGUF (llama.cpp y compatibles), y TGI por los tags del repo. El autor no documenta Ollama de forma explícita.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| KomdigiPNP-PJOmultitask-4b-SFT | 4.022 M | 32.768 nativos (2.048 recomendado) | Apache 2.0 | Clasificación y extracción de comentarios de apuestas en indonesio |
| Qwen/Qwen3-4B-Base | 4.022 M | 32.768 | Apache 2.0 | Modelo base generalista, sin ajuste para moderación |
| Qwen3-4B (instruct) | 4.022 M | 32.768 | Apache 2.0 | Modelo generalista con instrucciones, no especializado en la tarea |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en moderación en indonesio en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no se detiene de forma fiable tras el JSON: es obligatorio usar structured outputs o decodificación restringida; no basta con confiar en el EOS `<|im_end|>` (151645).
- El `confidence_score` no es una probabilidad calibrada; el autor desaconseja usarlo como única base para decisiones de moderación.
- El esquema JSON restringe la forma de la respuesta, pero no garantiza que el contenido sea correcto.
- La extracción tiene un rendimiento notablemente inferior en `remarks_clean` (Strict F1 76,33%) y en coincidencia completa (65,30%), por lo que requiere validación posterior.
- Los benchmarks publicados no corresponden a los pesos FP16 ni GGUF distribuidos, sino a un run de origen con decodificación específica.
- El modelo solo está entrenado para indonesio; su uso en otros idiomas no está validado.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia upstream de Qwen3-4B-Base y advierte de que los pesos fueron modificados.
- No se documentan sesgos específicos, pero al ser un modelo especializado en moderación existe riesgo de falsos positivos y negativos en contextos ambiguos o de lenguaje coloquial.
- No se incluyen en el repositorio el dataset crudo, las predicciones por comentario ni los logs de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOmultitask-4b-SFT
- Rama GGUF: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b/tree/gguf
- Variante EOS (checkpoint distinto): https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Documentación de structured outputs de vLLM: https://docs.vllm.ai/en/stable/features/structured_outputs/
- Licencia upstream: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b/blob/main/LICENSE
