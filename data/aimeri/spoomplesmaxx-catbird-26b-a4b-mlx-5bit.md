# aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit

## Resumen

spoomplesmaxx-catbird-26B-A4B-mlx-5bit es una cuantización de 5 bits en formato MLX del modelo spoomplesmaxx-catbird-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Gemma 4 con 26B de parámetros totales y aproximadamente 4B activos por token. Lo publica el usuario aimeri en Hugging Face y está diseñado específicamente para ejecutarse en Apple Silicon mediante la librería mlx-lm.

El modelo está orientado a roleplay y escritura creativa, con una plantilla ChatML embebida y un ajuste posterior de tipo Heretic que reduce drásticamente los rechazos ante prompts considerados dañinos (de 49 a 1 sobre los 100 prompts de prueba de Heretic). Es, por tanto, un modelo "abliterated" que prioriza la permanencia en personaje y la libertad creativa sobre los filtros de seguridad por defecto.

La relevancia de esta ficha concreta es práctica: es una cuantización de 17,4 GB pensada para Macs de 32 GB de RAM, con una divergencia KL media de 0,0264 frente al checkpoint bf16, lo que la sitúa como una opción viable para inferencia local en hardware de consumo Apple sin renunciar a una calidad razonable. El modelo es solo de texto: mlx-lm descarta la torre de visión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B), 128 expertos |
| Parametros totales | 25.233.053.440 (~25,2B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit (group size 64, 5,50 bits por peso); router MoE a 8 bits; existe variante 6-bit y GGUF i1-IQ4_XS |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 33,3 GB (pesos cuantizados: 17,4 GB) |
| Libreria | mlx-lm (convertido con 0.32.2) |
| Modelo base | aimeri/spoomplesmaxx-catbird-26B-A4B |

## Arquitectura y entrenamiento

El modelo subyacente es un Gemma 4 26B-A4B: un transformer con capa MoE de 128 expertos y unos 4B de parámetros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. Sobre el checkpoint base se aplicó un pase de Heretic, una técnica de ablación de rechazos que reduce la tasa de respuestas evasivas (de 49 a 1 sobre los 100 prompts dañinos de Heretic). El modelo resultante conserva la plantilla ChatML, embebida tanto en `tokenizer_config.json` como en `chat_template.jinja`.

La cuantización MLX usa precisión affine de 5 bits con group size 64 (5,50 bits por peso) y mantiene el router MoE en 8 bits, el valor por defecto de mlx-lm para Gemma 4. La conversión se realizó con mlx-lm 0.32.2; versiones anteriores pueden no reconocer la arquitectura Gemma 4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y creativo, con énfasis en roleplay y narrativa.
- Permanencia en personaje por diseño, gracias al ajuste Heretic y a la plantilla ChatML.
- Razonamiento multi-turno y conversaciones con historial largo (contexto no especificado).
- Escritura creativa en inglés: ficción, diálogo, descripciones.
- Sin capacidades de visión: mlx-lm descarta la torre de visión del modelo original, por lo que es solo texto.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información.

## Casos de uso

- Roleplay conversacional local: el modelo mantiene el personaje de forma consistente gracias al pase Heretic y a la plantilla ChatML, adecuado para sesiones de chat multi-turno en una Mac de 32 GB.
- Escritura creativa asistida: generación de ficción, diálogos y descripciones en inglés con temperatura 1.0 y top-p 0.95, el sampler recomendado por el autor.
- Prototipado de chatbots con personalidad: útil para desarrolladores que quieran iterar sobre plantillas de personaje sin depender de APIs externas.
- Investigación sobre alineación y rechazos: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original, con métricas de rechazo documentadas (49 → 1).
- Evaluación de cuantizaciones en Apple Silicon: sirve como caso de estudio de calidad frente a bf16 (KLD 0,0264) y frente a otras cuantizaciones (GGUF Q5_K_M 0,0166, i1-IQ4_XS 0,0306).
- Generación de texto en local sin conexión: 17,4 GB de pesos caben en un Mac de 32 GB con margen para contexto, útil en entornos sin acceso a la nube.
- Benchmarking de latencia en hardware Apple: referencia para medir throughput de un MoE de 26B con 4B activos en mlx-lm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta métricas de divergencia KL frente al checkpoint bf16:

| Metrica | Valor |
|---|---|
| KLD media vs bf16 (mlx-lm) | 0,0264 |
| KLD mediana vs bf16 | 0,0092 |
| KLD p99 vs bf16 | 0,210 |
| Coincidencia de top token | 94,3% |
| KLD de la variante 6-bit | 0,0101 |
| KLD de GGUF Q5_K_M | 0,0166 |
| KLD de GGUF i1-IQ4_XS | 0,0306 |
| KLD de catbird v1 bf16 (solo pase Heretic) | 0,0117 |
| KLD de este 5-bit vs catbird v1 bf16 | 0,0336 |
| Tasa de rechazo (100 prompts Heretic) | 1 (frente a 49 del original) |

Pruebas de comportamiento: 24 respuestas en cada una de tres semillas; un solo `<bos>`; 71 de 72 respuestas terminaron en `<|im_end|>`; la restante seguía coherente en el límite de 700 tokens. No aparecieron tokens especiales ni `<unusedN>` dentro de las respuestas.

## Requisitos de hardware

- VRAM/RAM estimada: 17,4 GB de pesos; en Mac de 32 GB queda margen para contexto (macOS permite cablear aproximadamente dos tercios de la RAM en equipos pequeños y tres cuartos en los grandes).
- No cabe en un Mac de 24 GB; para ese caso el autor recomienda el GGUF i1-IQ4_XS (13,9 GB, KLD 0,031) en LM Studio o llama.cpp.
- GPU recomendadas: Apple Silicon con 32 GB o más de memoria unificada. No aplica a GPU NVIDIA/AMD en esta variante MLX.
- Cabe en consumer GPU Apple: sí, en Macs de 32 GB. No en Macs de 24 GB.
- Despliegue: mlx-lm (`mlx_lm.chat` y `mlx_lm.server`); requiere mlx-lm 0.32.2 o superior para reconocer Gemma 4.
- Sampler recomendado: temperature 1.0, top_k 64, top_p 0.95, min_p 0, sin penalización de repetición; max-tokens 1024. `mlx_lm.chat` no tiene flag top-k; `mlx_lm.server` sí.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs bf16 | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-mlx-5bit | 25,2B totales / ~4B activos | no disponible | 0,0264 | apache-2.0 | MLX safetensors |
| spoomplesmaxx-catbird-26B-A4B-mlx-6bit | 25,2B totales / ~4B activos | no disponible | 0,0101 | apache-2.0 | MLX safetensors |
| spoomplesmaxx-catbird-26B-A4B-i1-GGUF (i1-IQ4_XS) | 25,2B totales / ~4B activos | no disponible | 0,0306 | apache-2.0 | GGUF |
| spoomplesmaxx-catbird-26B-A4B (bf16 base) | 25,2B totales / ~4B activos | no disponible | referencia | apache-2.0 | safetensors |

## Limitaciones y advertencias

- Modelo abliterated: el pase Heretic reduce los rechazos de 49 a 1 sobre 100 prompts dañinos, por lo que puede generar contenido que otros modelos filtrarían. El autor indica "bring your own moderation" y lo destina a adultos.
- Solo inglés: la model card declara únicamente el idioma en; el rendimiento en castellano no está documentado.
- Solo texto: la torre de visión del modelo original se descarta en mlx-lm.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Contexto máximo: no especificado; el autor menciona pruebas con límite de 700 tokens, pero no la ventana real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter abliterated puede implicar obligaciones de moderación en producción.
- Dependencia de mlx-lm 0.32.2 o superior; versiones anteriores pueden no cargar la arquitectura Gemma 4.
- El sampler por defecto de mlx-lm (greedy, temperature 0) degrada la calidad; es imprescindible pasar temperature 1.0, top_k 64 y top_p 0.95.
- Aproximadamente 1 de cada 30 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; son respuestas completas, pero conviene contemplarlo en el parseo.
- No cabe en Macs de 24 GB; requiere 32 GB o más.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Variante 6-bit: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit
- Variante GGUF: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Revisión v1 (antes del pase Heretic): https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit/tree/v1
- Repositorio Heretic: https://github.com/p-e-w/heretic
