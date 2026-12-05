# KordAI/ThaiLLM-8B

## Resumen

KordAI/ThaiLLM-8B es un modelo de lenguaje causal de 8.190.735.360 parámetros publicado por KordAI como un ajuste fino (finetune) del modelo ThaiLLM/ThaiLLM-8B, que a su vez se apoya en la arquitectura Qwen3 según las etiquetas de la model card. El objetivo declarado por el autor es ofrecer capacidades sólidas de comprensión y generación en tailandés, manteniendo el formato de chat estándar de la familia Qwen3 y una licencia permisiva Apache 2.0.

El modelo se distribuye en formato safetensors con pesos en bfloat16 (el repositorio ocupa 16,4 GB, coherente con 8B parámetros a 16 bits), es compatible con transformers y text-generation-inference, y se ha entrenado con herramientas de Unsloth según los tags. No se especifican en la información disponible la longitud de contexto, la composición del dataset de ajuste ni los resultados de benchmarks.

Su relevancia actual radica en la escasez relativa de modelos abiertos con competencia declarada en tailandés dentro del rango de 8B parámetros, un tamaño que permite despliegue en una sola GPU de gama alta o en consumer GPU con cuantización. La model card es, sin embargo, muy escueta: no documenta el proceso de entrenamiento, los datos utilizados ni evaluaciones, lo que limita la confianza para uso en producción sin validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3, según tags) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (pesos publicados en bfloat16; compatible con cuantización estándar vía herramientas externas) |
| Idiomas soportados | tailandés (fortaleza principal declarada) e inglés (tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de lenguaje causal basado en la arquitectura Qwen3, con 8.190.735.360 parámetros y pesos en bfloat16. El modelo es un finetune de ThaiLLM/ThaiLLM-8B, y las herramientas empleadas incluyen Unsloth según los tags del repositorio, lo que sugiere un ajuste supervisado eficiente en memoria sobre el modelo base.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, modos de razonamiento, etc.). Tampoco se detalla si el ajuste preserva las capacidades originales del modelo base Qwen3 ni qué proporción de datos tailandeses frente a ingleses se utilizó.

## Capacidades

- Generación de texto conversacional en tailandés, con soporte de plantilla de chat estándar (roles system, user y assistant).
- Comprensión y generación en inglés, según el tag de idioma del repositorio.
- Instrucciones y diálogo multi-turno mediante `apply_chat_template`.
- Generación determinista (greedy) y por muestreo (temperature, top_p) documentadas en la model card.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y respuestas en tailandés, adecuado para empresas que operan en Tailandia y necesitan un asistente con licencia Apache 2.0 sin coste de licencia.
- Traducción y adaptación de contenido entre tailandés e inglés: útil para localización de documentación, marketing o soporte técnico, dado que el modelo declara competencia en ambos idiomas.
- Generación de contenido editorial en tailandés: redacción de borradores de artículos, resúmenes y publicaciones para medios o blogs, con revisión humana posterior por el riesgo de alucinación.
- Asistente educativo en tailandés: explicación de conceptos (el ejemplo de la model card pregunta por qué el cielo es azul), útil en plataformas de e-learning con estudiantes tailandeses.
- Procesamiento de feedback de usuarios: clasificación y resumen de reseñas o tickets en tailandés, integrable en pipelines con transformers o TGI.
- Prototipado rápido de aplicaciones conversacionales: al ser un modelo de 8B con licencia permisiva y pesos safetensors, permite iterar en local con una sola GPU y desplegar con vLLM o TGI.
- Base para fine-tuning específico de dominio: al estar ya ajustado para tailandés, sirve como punto de partida para tareas verticales (legal, sanitario, financiero) en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB.
- VRAM estimada con cuantización de 8 bits: aproximadamente 8-9 GB para pesos.
- VRAM estimada con cuantización de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 4,5-5,5 GB para pesos.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, justo para bf16 con contexto corto).
- Consumer GPU: cabe en RTX 4090 en bf16 con margen limitado; en RTX 3090/4080 (16-24 GB) es más seguro usar 8 bits; en GPUs de 8-12 GB es necesario cuantizar a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama no están confirmados en la información disponible, aunque son viables si se generan pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KordAI/ThaiLLM-8B | 8,19B | no disponible | tailandés, inglés | Apache 2.0 | Hugging Face |
| ThaiLLM/ThaiLLM-8B (base) | 8B (aprox.) | no disponible | tailandés | no disponible en esta ficha | Hugging Face |
| Qwen3-8B (familia de referencia) | ~8B | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia e idioma declarado.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo puede producir información incorrecta o no respaldada; es obligatoria la verificación en casos factuales o de alto riesgo.
- No se documentan sesgos conocidos, pero un ajuste centrado en tailandés puede degradar el rendimiento en otros idiomas no declarados.
- El tag de idioma del repositorio es solo "en", aunque la model card declara el tailandés como fortaleza principal; esta inconsistencia debe tenerse en cuenta al evaluar cobertura lingüística.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos sin pruebas empíricas.
- Ausencia total de benchmarks y de documentación del dataset de entrenamiento: no hay evidencia pública de calidad frente al modelo base ni frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base ThaiLLM/ThaiLLM-8B.
- El número de descargas (136) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/KordAI/ThaiLLM-8B
- Modelo base: https://huggingface.co/ThaiLLM/ThaiLLM-8B
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
