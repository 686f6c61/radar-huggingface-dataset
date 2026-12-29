# AATensorPlay/SoulPlay-27B

## Resumen

SoulPlay-27B es un modelo multimodal de conversación, bilingüe chino-inglés, de 27.781.427.952 parámetros (27,8B), desarrollado por AATensorPlay (TensorPlay) como un ajuste fino de Qwen/Qwen3.8-27B. Está orientado a diálogo natural con base emocional: control de ritmo en la conversación, empatía fundamentada y límites de seguridad explícitos, además de comprensión nativa de imágenes. Se publica bajo licencia Apache-2.0.

El modelo se ha entrenado con el stack TensorPlay Mega (TensorPlay, MegaInfer, MegaTrain y MegaRL) sobre GPU domésticas MetaX C550, lo que lo convierte en un caso relevante de entrenamiento e inferencia sobre aceleradores no NVIDIA. La arquitectura heredada del modelo base es de tipo transformer con soporte multimodal (pipeline image-text-to-text), aunque la model card no detalla configuración de capas, cabezas ni longitud de contexto.

Su relevancia práctica radica en dos aspectos: por un lado, publica variantes de despliegue pensadas para hardware limitado (W4A16 en formato `.mega` de 18,12 GiB para una única GPU de 24 GB y ediciones GGUF con visión para LM Studio, PocketPal o ChatterUI); por otro, reporta EQ-Bench de 76,80 en BF16 sobre el conjunto oficial de 50 ítems, por encima del comparador incluido en la propia model card (OmniDimen-e, 73,60).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); familia `qwen3_5`; estructura detallada (capas, cabezas, atención) no disponible |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal), W4A16 (`.mega`), GGUF `Q4_K_M` (cita en la model card) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, 51,75 GiB en BF16), `.mega` (W4A16), GGUF (con `mmproj-SoulPlay-27B-F16.gguf` opcional para visión) |
| Tamano del repo | 55,6 GB |
| Libreria / tags | transformers; tags `qwen3_5`, multimodal, conversational, emotional-intelligence, tensorplay, megainfer, metax-c550, endpoints_compatible |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Fecha de creacion / actualizacion | 2026-12-26 / 2026-12-28 |
| Descargas / likes (Hub) | 404 / 0 |

## Arquitectura y entrenamiento

SoulPlay-27B es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, etiquetado en el Hub con la arquitectura `qwen3_5` y con capacidad de entrada imagen-texto. La model card no publica el número de capas, la dimensión del modelo, el número de cabezas ni la longitud de contexto soportada, por lo que esos datos deben considerarse **no disponibles**. La inferencia se expone mediante `transformers` (con `AutoModelForCausalLM`), `vLLM` (con `--reasoning-parser qwen3`), `llama.cpp`, Ollama y el runtime propietario MegaInfer.

El entrenamiento se realizó con el stack TensorPlay Mega (TensorPlay, MegaInfer, MegaTrain y MegaRL) sobre GPU MetaX C550. La model card no detalla el volumen de tokens utilizados, la composición del dataset ni las fases concretas de post-entrenamiento (RLHF, DPO u otras), aunque la inclusión de `MegaRL` en el stack sugiere el uso de técnicas de refuerzo. Tampoco se especifica si hubo destilación o ajuste supervisado previo. El modelo incorpora un modo de razonamiento con etiquetas think (parser `qwen3` en vLLM) y un parámetro `reasoning_effort` cuyo valor por defecto es `medium`.

## Capacidades

- Generación de texto conversacional en chino e inglés, con control de ritmo (respuestas breves o extensas según el contexto).
- Comprensión nativa de imágenes (multimodal, pipeline image-text-to-text) en la edición completa y en la edición GGUF con `mmproj`.
- Razonamiento con etiquetas think, con esfuerzo de razonamiento configurable (`reasoning_effort`, valor por defecto `medium`).
- Diálogo emocional con empatía y límites de seguridad, evaluado con EQ-Bench (76,80 en BF16).
- Funcionamiento "out of the box" sin system prompt obligatorio y adaptación a personas o fichas de role-play.
- Compatibilidad con endpoints OpenAI (`vllm serve` y `megainfer-server`).
- Soporte de razonamiento de un solo turno y multi-turno mediante plantilla de chat de `transformers`.
- No se indica soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- **Asistentes conversacionales en chino e inglés**: el modelo está ajustado para diálogo cotidiano con ritmo natural y respuestas sin plantillas, por lo que es adecuado para chatbots generalistas bilingües desplegados con endpoints compatibles con OpenAI (`megainfer-server` o `vLLM`).
- **Aplicaciones de acompañamiento emocional**: la orientación a empatía y la evaluación en EQ-Bench con MAE de 1,160 lo hacen apto para conversaciones de apoyo, con derivación a recursos humanos en situaciones de crisis según las comprobaciones declaradas por el autor.
- **Agentes de personaje y role-play**: acepta fichas de persona y tarjetas de role-play sin salir de personaje, útil en juegos de rol textuales o experiencias interactivas con personajes personalizados.
- **Análisis de imágenes en local**: la variante multimodal permite describir, resumir o razonar sobre imágenes usando la edición GGUF con el archivo `mmproj`, integrable en flujos de escritorio o móvil sin nube.
- **Despliegue en clientes de escritorio y móvil**: las ediciones GGUF (`Q4_K_M`) están preparadas para LM Studio, PocketPal AI y ChatterUI; la variante W4A16 (`.mega`) permite servir el modelo en una única GPU de 24 GB.
- **Entorno de inferencia sobre aceleradores no NVIDIA**: el modelo está entrenado y soportado nativamente en GPU MetaX C550, lo que facilita su uso en despliegues que requieren hardware doméstico chino.
- **Investigación en conversación afectiva**: sirve como base para estudios de empatía y seguridad en diálogo, dado que el autor reporta evaluaciones reproducibles (temperatura 0,0, `max_tokens=2048`) sobre EQ-Bench.

## Benchmarks y rendimiento

La única evaluación reportada en la model card es EQ-Bench (conjunto oficial de 50 ítems, temperatura 0,0, `max_tokens=2048`, determinista):

| Modelo | Precisión | EQ-Bench (50) | Tasa de parseo | MAE (↓) |
|---|---|---|---|---|
| SoulPlay-27B | BF16 | 76,80 | 100 % (50/50) | 1,160 |
| OmniDimen/OmniDimen-e | BF16 | 73,60 | 100 % (50/50) | 1,320 |
| OmniDimen/OmniDimen-e | Q4_K_M | 72,80 | 98 % (49/50) | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- **BF16 completo**: pesos de 51,75 GiB en safetensors; el repo ocupa 55,6 GB. Para inferencia en BF16 se necesitan al menos dos GPU de 40-48 GB o una GPU de 80 GB (A100 80GB, H100 80GB) con margen para KV cache.
- **W4A16 (`.mega`)**: edición de 18,12 GiB pensada para una única GPU de 24 GB, ejecutable con MegaInfer.
- **GGUF `Q4_K_M`**: cuantización orientada a GPU de consumo y clientes de escritorio; concretamente, el tamaño de archivo y la VRAM exacta no se detallan, pero el repo GGUF está diseñado para LM Studio, PocketPal AI y ChatterUI.
- **GPU soportadas declaradas**: NVIDIA Ampere o superior y MetaX C550 mediante MegaInfer; `vLLM` con `--dtype bfloat16`.
- **Opciones de despliegue**: MegaInfer (`python -m megainfer`), `megainfer-server` con API compatible con OpenAI, `vllm serve`, `llama.cpp`, Ollama (`ollama run hf.co/AATensorPlay/SoulPlay-27B-GGUF:Q4_K_M`) y `transformers`.
- **Ajuste de rendimiento**: `vLLM` permite añadir `--language-model-only` para servir solo texto y liberar memoria para KV cache.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

La comparativa de la model card se limita a EQ-Bench frente a OmniDimen-e. A continuación se incluye una tabla con lo que la información disponible permite confirmar:

| Modelo | Parametros | Contexto | EQ-Bench (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulPlay-27B (BF16) | 27,8B | No disponible | 76,80 (MAE 1,160) | Apache-2.0 | Hugging Face, ModelScope; W4A16 y GGUF |
| OmniDimen/OmniDimen-e (BF16) | No disponible | No disponible | 73,60 (MAE 1,320) | No disponible | No disponible en la informacion dada |
| OmniDimen/OmniDimen-e (Q4_K_M) | No disponible | No disponible | 72,80 (parseo 98 %) | No disponible | No disponible en la informacion dada |

No se ha publicado ninguna comparativa frente al modelo base Qwen/Qwen3.8-27B ni frente a otros modelos de 27B similares en la información disponible.

## Limitaciones y advertencias

- **Cobertura lingüística limitada**: solo se declaran chino e inglés; el rendimiento en español u otros idiomas no está verificado.
- **Datos de arquitectura incompletos**: no se publican longitud de contexto, número de capas ni configuración de atención, lo que complica dimensionar el despliegue y el KV cache.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad o de tendencia a la alucinación en la información disponible.
- **Sesgos**: no se documentan sesgos conocidos ni evaluaciones de seguridad más allá de la afirmación de "límites de seguridad razonables" en situaciones de crisis.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo hereda las obligaciones y atribuciones del modelo base Qwen/Qwen3.8-27B; conviene revisar su licencia original antes de distribución.
- **Metadatos incompletos en el repo**: el número de descargas (404) y likes (0) indica un lanzamiento reciente (26-28 de diciembre de 2026) con a validación comunitaria aún escasa; los benchmarks son por tanto autoreportados por el autor.
- **Soporte de tool calling y agentes**: no se declara; no debe asumirse su disponibilidad en producción sin verificación previa.
- **Dependencia de runtimes propietarios**: el formato `.mega` requiere MegaInfer, lo que limita la portabilidad a herramientas estándar.

## Enlaces

- Modelo principal (BF16): https://huggingface.co/AATensorPlay/SoulPlay-27B
- Variante W4A16 (`.mega`, 24 GB): https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- Variante GGUF + visión: https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- Mirrors en ModelScope:
  - https://modelscope.cn/models/TensorPlay/SoulPlay-27B
  - https://modelscope.cn/models/TensorPlay/SoulPlay-27B-W4A16
  - https://modelscope.cn/models/TensorPlay/SoulPlay-27B-GGUF
- Demo / prueba: https://soul.tensorplay.cn/
- Guía de despliegue: https://soul.tensorplay.cn/deploy/
- Blog de lanzamiento (EN): https://blog.tensorplay.cn/en/posts/soulplay-27b-tensorplay-mega/
- Blog de lanzamiento (ZH): https://blog.tensorplay.cn/zh/posts/soulplay-27b-tensorplay-mega/
- TensorPlay: https://www.tensorplay.cn/
- MegaInfer (repo): https://github.com/ohtensorplay/megainfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
