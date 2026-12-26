# ggufvault/Qwen3.8-4B-Distill-i1-GGUF

## Resumen

Qwen3.8-4B-Distill-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo de 4,66 mil millones de parámetros derivado por destilación de Qwen/Qwen3.5-4B. La publica la cuenta ggufvault, especializada en conversiones a llama.cpp con calibración mediante iMatrix. El objetivo es claro: ofrecer un modelo de razonamiento y uso de herramientas ejecutable en local sobre hardware modesto.

La pieza relevante es la cuantización `IQ4_XS` con protección de tensores de salida e embeddings en `Q8_0`, calibrada sobre un corpus híbrido de chat, tool calling, código y cadena de pensamiento (`bartowski_v6`). El repositorio ocupa 2,8 GB e incluye la plantilla de chat Jinja2 de ChatML con soporte de etiquetas think y de llamadas a funciones, lista para Ollama, llama.cpp y LM Studio.

Su relevancia ahora radica en que un modelo de 4,66 B con mejoras sustanciales en MMLU CoT respecto a su base (0,553 frente a 0,354 en exactitud flexible) cabe en una GPU de consumo con cuantización de 4 bits, lo que lo convierte en candidato para asistentes locales con razonamiento y function calling sin depender de la nube.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, modalidad texto e imagen-texto según la plantilla y los tags) |
| Parametros totales | 4.326.350.848 en los metadatos del Hub; la model card declara 4,66 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected `kaggle_27b_q8`, salida y embeddings en Q8_0); otras versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/Qwen3.8-4B-Distill-GGUF |
| Idiomas soportados | inglés (según el campo `language: en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI); la librería declarada es transformers |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura `Qwen3_5ForConditionalGeneration`, dentro de la familia Qwen3.5. La model card de la cuantización no detalla número de capas, cabezas de atención ni mecanismos de atención específicos; tampoco cifra los tokens de entrenamiento. Los tags indican que el modelo base se obtuvo por destilación y ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B, con capacidades etiquetadas de razonamiento, function calling y multimodalidad imagen-texto, coherentes con la plantilla Jinja2, que contempla elementos `image` y `video` y tokens especiales de visión.

La conversión ejecutada por ggufvault emplea cuantización no lineal decreciente (`IQ*`) con un iMatrix calibrado sobre el corpus `bartowski_v6`, compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Ese muestreo estratificado busca preservar calidad en tres frentes: conversación multi-turno, llamada a herramientas y matemáticas con cadena de pensamiento. Los tensores más sensibles (embeddings y salida) se mantienen en `Q8_0` para limitar la degradación.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Razonamiento y cadena de pensamiento: la plantilla soporta etiquetas think y el modelo se entrenó para tareas de CoT.
- Matemáticas: resultados en GSM8K CoT reportados por el autor del modelo base.
- Llamada a funciones y herramientas: formato de tool call con `<tool_call>` y lista de herramientas en el prompt del sistema.
- Soporte de agentes y razonamiento multi-paso, según los tags `reasoning` y `function-calling`.
- Capacidades de visión: los tags incluyen `image-text-to-text` y la plantilla contiene bloques de imagen y vídeo, aunque no se documentan resultados de evaluación visual.
- Generación de código (calibrado con instrucciones de código Python; no hay benchmarks publicados en esta ficha).
- Multilingüismo: solo inglés documentado.

## Casos de uso

- Asistente local de razonamiento: permite ejecutar cadena de pensamiento con etiquetas think en un portátil con GPU de consumo gracias al tamaño de 2,8 GB del archivo IQ4_XS, sin enviar consultas a servicios externos.
- Agente de automatización con herramientas: el formato `<tool_call>` embebido en la plantilla permite integrarlo en flujos que consulten APIs, bases de datos o sistemas de ficheros desde llama.cpp u Ollama.
- Tutor matemático offline: adecuado para ejercicios de tipo GSM8K porque el modelo fue calibrado con ese conjunto y se entrenó para razonamiento paso a paso.
- Generación y revisión de código en entornos aislados: la calibración incluye instrucciones de código, y su despliegue vía GGUF permite integrarlo en editores o scripts sin conexión externa.
- Chatbot de atención al cliente en inglés para pymes: responde multi-turno con ChatML y se puede desplegar en un contenedor pequeño con Open WebUI como interfaz.
- Clasificación y extracción de información con llamadas a funciones: útil para pipelines que requieran salida estructurada mediante el mecanismo de herramientas en lugar de JSON libre.
- Prototipado educativo de modelos de razonamiento: por su licencia Apache 2.0 y su formato universal GGUF, sirve para experimentos universitarios sobre reasoning y destilación sin infraestructura de centros de datos.

## Benchmarks y rendimiento

Datos copiados por el autor de la cuantización desde empero-ai/Qwen3.8-4B-Distill (cifras previas a cuantizar):

| Tarea | Métrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | −0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | −0,065 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3,0 GB con la cuantización IQ4_XS, dado el tamaño del repositorio de 2,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funcionan RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 y aceleradores de datacenter (A100, H100) sin aprovechamiento completo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna de 4 GB o más; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la librería declarada en el Hub es transformers, pero el formato real es GGUF.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU CoT | GSM8K CoT | Licencia | Formato |
|---|---|---|---:|---:|---|---|
| Qwen3.8-4B-Distill-i1-GGUF | 4,33-4,66 B | no disponible | 0,553 (flex.) | 0,785 | apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B | 4 B | no disponible | 0,354 (flex.) | 0,850 | no disponible en esta ficha | safetensors originales |
| otros modelos de 4 B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3.5-4B supera al destilado en GSM8K pero queda muy por debajo en MMLU CoT, lo que orienta la elección según la tarea. No se han aportado datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo inglés documentado; la cuantización no aporta capacidades multilingües nuevas.
- Riesgo de alucinación intrínseco a un modelo de 4 B destilado, agravado por la cuantización a 4 bits y por el descenso en GSM8K respecto al base.
- Sin longitud de contexto documentada en esta ficha, aunque el uso con llama.cpp permite configuraciones variables; no se recomienda asumir ventanas grandes sin verificar contra el modelo original.
- La calidad de la cuantización depende del corpus de calibración: dominios alejados de chat, código y matemáticas pueden degradarse más.
- Las cifras de benchmarks pertenecen al modelo padre sin cuantizar, no al GGUF IQ4_XS.
- Las capacidades de visión aparecen en la plantilla y los tags pero no se documentan evaluaciones; no conviene desplegar tareas visuales sin validar.
- Licencia Apache 2.0 del repositorio de cuantización; conviene verificar la del modelo base antes de redistribuir.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Linaje original: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión con K-Quants estándar: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Cuenta del publicador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
