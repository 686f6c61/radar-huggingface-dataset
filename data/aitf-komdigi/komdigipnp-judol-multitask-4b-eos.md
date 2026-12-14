# aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos

## Resumen

KomdigiPNP-judol-multitask-4b-eos es un modelo de lenguaje de 4.022 millones de parámetros especializado en la detección de comentarios de apuestas ilegales (judol, por el término indonesio *judi online*) y en la extracción de entidades a partir de dichos comentarios en indonesio. Lo desarrolla el colectivo aitf-komdigi mediante fine-tuning supervisado (SFT) del modelo base Qwen/Qwen3-4B-Base, empleando QLoRA en 4 bits sobre un dataset combinado identificado como v12.

El modelo resuelve dos tareas concretas de moderación de contenido: una clasificación binaria (JUDOL / BUKAN_JUDOL) con razonamiento y puntuación de confianza, y una extracción estructurada en JSON de términos clave y observaciones, con pares de campos raw y clean que permiten verificar que las citas existen literalmente en el comentario original. Su relevancia radica en que empaqueta ambas tareas en un único checkpoint de 4B con licencia Apache 2.0, desplegable con vLLM o llama.cpp, y con un formato de salida validable mediante JSON Schema.

Arquitectura transformer derivada de Qwen3, contexto de inferencia recomendado de 2048 tokens, EOS nativo `<|endoftext|>` (151643) y modo thinking desactivado en la configuración de referencia. El repositorio ocupa 10,6 GB e incluye pesos FP16 fusionados en `main` y una cuantización GGUF Q4_K_M en la rama `gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base, fine-tuning SFT con QLoRA 4-bit) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en `vllm serve --max-model-len 2048`); contexto nativo del base no especificado en la informacion disponible |
| Tipos de cuantizacion | FP16 (pesos fusionados en `main`), GGUF Q4_K_M (rama `gguf`) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (rama `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4B parámetros, y se obtiene mediante supervised fine-tuning con QLoRA en 4 bits sobre un dataset combinado v12 (run fuente `20261213_144317`). Los adaptadores se fusionan con los pesos upstream para producir los pesos FP16 de la rama `main`, pensados para servir con vLLM. La model card indica que los pesos upstream se modificaron vía fine-tuning y merge, y remite a la licencia del modelo base.

El entrenamiento se orienta a dos tareas con prompts de sistema separados (`CLASSIFICATION` y `EXTRACTION`) cargados desde `system_prompts.json`. En clasificación, la entrada lleva un header `[Platform: <platform>]` y la salida es un objeto JSON con `label`, `reasoning` y `confidence_score`. En extracción, la entrada es el comentario crudo y la salida contiene cuatro arrays (`remarks_raw`, `remarks_clean`, `keywords_raw`, `keywords_clean`) con la restricción de que cada elemento de los campos `clean` debe aparecer literalmente en el comentario. La configuración de entrenamiento está en `evaluation/training.json` y las métricas agregadas en `evaluation/metrics.json`, ambos del run fuente.

## Capacidades

- Clasificación binaria de comentarios de apuestas ilegales en indonesio, con etiquetas JUDOL y BUKAN_JUDOL.
- Generación de un campo `reasoning` en lenguaje natural que justifica la etiqueta asignada.
- Puntuación de confianza entera de 0 a 100 (`confidence_score`), que la model card advierte que no es una probabilidad calibrada.
- Extracción estructurada de entidades: `remarks_raw`/`remarks_clean` y `keywords_raw`/`keywords_clean`, con validación de que las citas `clean` aparecen literalmente en el texto de entrada.
- Salida en JSON validable mediante JSON Schema (el ejemplo de la model card usa `jsonschema.validate`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo thinking debe desactivarse (`enable_thinking=False`) como en la evaluación.
- Capacidades multilingües: limitadas al indonesio según el campo `language: id`; no se documentan otros idiomas.
- Capacidad especial: flujo combinado clasificación seguida de extracción, invocando la extracción solo cuando la clasificación devuelve JUDOL.
- Despliegue compatible con vLLM, TGI y runtimes GGUF (llama.cpp y equivalentes).

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica comentarios de Instagram u otras plataformas (el header `[Platform: ...]` es parte del prompt) y devuelve etiqueta, razonamiento y confianza para que un equipo humano priorice la revisión.
- Filtrado previo en pipelines de contenido generado por usuarios: integrado como paso de clasificación antes de publicar comentarios, con umbral de confianza configurable (la métrica F1 confidence ≥85 sugiere usar ese umbral como referencia).
- Extracción de indicios para investigación: a partir de comentarios marcados como JUDOL, extrae términos clave y observaciones con sus citas literales, lo que permite construir evidencias trazables sin salir del texto original.
- Enriquecimiento de bases de datos de moderación: los pares raw/clean permiten almacenar tanto la cita textual como la versión normalizada, facilitando búsquedas y agrupaciones posteriores.
- Despliegue en infraestructura modesta: con la cuantización GGUF Q4_K_M y un contexto de 2048 tokens, puede ejecutarse en entornos con recursos limitados usando llama.cpp u Ollama, sin depender de GPUs de datacenter.
- Servicio de inferencia de baja latencia con vLLM: los pesos FP16 en `main` y una longitud máxima de 2048 tokens permiten servir la clasificación con `max_tokens=288` y la extracción con `max_tokens=512`, acotando la latencia por petición.
- Automatización de triaje en plataformas de mensajería o foros: el flujo clasificación → extracción condicionada reduce el coste computacional al no ejecutar la extracción sobre comentarios que no son JUDOL.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre 1.666 comentarios de clasificación y 977 de extracción con EOS nativo. La propia card advierte que no son una reevaluación de los pesos FP16 ni GGUF, y que las diferencias entre runs no deben interpretarse como comparaciones con decodificación idéntica.

| Metrica de test | Resultado |
|---|---:|
| Macro F1 clasificación | 99,70 % |
| F1 JUDOL | 99,70 % |
| F1 BUKAN_JUDOL | 99,70 % |
| F1 confidence ≥85 | 96,33 % |
| Strict F1 `keywords_clean` | 94,74 % |
| Strict F1 `remarks_clean` | 75,75 % |
| Coincidencia completa de extracción | 63,77 % |
| EOS nativo clasificación | 100,00 % |
| EOS nativo extracción | 99,90 % |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de KV cache y runtime; con contexto de 2048 tokens el consumo adicional es moderado.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2,5-3 GB para pesos, apto para GPUs de consumo.
- GPU recomendadas: A100 o H100 para servicio concurrente con vLLM en FP16; RTX 4090, RTX 3090 o GPUs con 12-16 GB para FP16 en single-stream; GPUs con 6-8 GB o inferencia en CPU para la variante Q4_K_M.
- Cabe en GPU de consumo: sí, tanto en FP16 en tarjetas de 12 GB o más como en Q4_K_M en tarjetas de 6-8 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype half --max-model-len 2048`), TGI (tag `text-generation-inference`), runtimes GGUF compatibles con llama.cpp u Ollama usando la rama `gguf` y el chat template incluido.
- Latencia y throughput estimados: no disponibles; la model card solo fija límites de tokens de salida (288 para clasificación, 512 para extracción).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. A continuación se comparan únicamente características estructurales verificables.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| KomdigiPNP-judol-multitask-4b-eos | 4.022 M | 2048 (recomendado) | Apache 2.0 | Clasificación y extracción de judol en indonesio |
| Qwen/Qwen3-4B-Base | 4B (no confirmado en la información) | no disponible | no disponible en la información | Modelo base generalista del que deriva |
| Alternativas especializadas en moderación en indonesio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo está documentado para indonesio (`language: id`); su comportamiento en otros idiomas no está evaluado.
- `confidence_score` no es una probabilidad calibrada; la model card desaconseja usarlo como única base para decisiones de moderación.
- El esquema JSON restringe la forma de la respuesta, pero no garantiza que el contenido sea correcto; hay que validar siempre la salida.
- Riesgo de alucinación en el campo `reasoning` y en las citas: la validación de que cada `clean` aparece literalmente en el comentario mitiga parcialmente este riesgo en extracción, pero no en clasificación.
- En extracción, la coincidencia completa es del 63,77 % y el Strict F1 de `remarks_clean` es del 75,75 %, notablemente inferior al de `keywords_clean` (94,74 %); la tarea de observaciones es la más frágil.
- Es obligatorio desactivar el modo thinking (`enable_thinking=False`) y mantener el EOS nativo `<|endoftext|>` (151643); usar 151645 o el template de otro checkpoint degrada el comportamiento.
- Los resultados publicados provienen del run de entrenamiento y no de una reevaluación de los pesos FP16 o GGUF; el rendimiento real del artefacto desplegado puede diferir.
- El dataset crudo, las predicciones por comentario y los logs de entrenamiento no se incluyen en el repositorio, lo que limita la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia upstream del modelo base; la model card remite a `LICENSE` sin más detalle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos
- Rama GGUF (referenciada en la model card): https://huggingface.co/Bjoand/KomdigiPNP-judol-multitask-4b-eos/tree/gguf
- Variante con checkpoint distinto (referenciada en la model card): https://huggingface.co/Bjoand/KomdigiPNP-judol-multitask-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Configuración de entrenamiento: `evaluation/training.json` dentro del repositorio
- Métricas agregadas: `evaluation/metrics.json` dentro del repositorio
- Prompts de sistema: `system_prompts.json` dentro del repositorio
