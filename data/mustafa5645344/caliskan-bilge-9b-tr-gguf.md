# Mustafa5645344/Caliskan-Bilge-9B-TR-GGUF

## Resumen

Caliskan-Bilge-9B-TR-GGUF es una cuantización comunitaria no oficial del modelo base Bilge-9B, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de 9.031 millones de parámetros con un tokenizador específicamente diseñado para turco, orientado a generación de texto en turco e inglés. Esta versión GGUF ha sido convertida con llama.cpp en tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) para facilitar su despliegue en hardware de consumo.

La relevancia de este modelo radica en su eficiencia para el turco: según mediciones independientes incluidas en la model card, utiliza entre 1,85 y 2,19 veces menos tokens que Gemma-3-4B, Llama-3.1-8B y Qwen3-8B en muestras de turco, lo que se traduce en menor coste computacional y mayor ventana efectiva de contexto para textos en ese idioma. Es un modelo base de completado de texto, sin plantilla de chat, por lo que requiere ejemplos few-shot o prompts de continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,53 GB), Q5_K_M (6,44 GB), Q8_0 (9,60 GB) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (SPDX: `bilge-community-1.0`; Apache 2.0 + términos adicionales de TÜBİTAK Bilge) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Bilge-9B es un transformer de 9.031 millones de parámetros, etiquetado en el repositorio como perteneciente a la familia Qwen3. Utiliza un tokenizador personalizado orientado al turco ("Turkish-first tokenizer"), lo que explica su eficiencia en la tokenización de ese idioma. Esta versión GGUF fue convertida y cuantizada con llama.cpp (verificada con `llama.cpp 1.1.1-dev` / `ggml 1.2.0`); no se realizó entrenamiento ni fine-tuning adicional.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que es un modelo base de completado de texto sin plantilla de chat. Los tokens especiales son `eos_token = <|im_end|>` y `pad_token = <|pad|>`.

## Capacidades

- Generación de texto en turco e inglés (modelo base de continuación, sin plantilla de chat).
- Completado de texto libre y respuestas few-shot para preguntas y respuestas.
- Eficiencia de tokenización en turco: aproximadamente 1,85× a 2,19× menos tokens que Gemma-3-4B, Llama-3.1-8B y Qwen3-8B en las muestras medidas.
- Capacidad de recuperación de información en contexto (needle-in-a-haystack en turco, verificado con log-loss).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No dispone de plantilla de chat integrada; requiere prompts de continuación o ejemplos few-shot.

## Casos de uso

- Generación de texto en turco en producción: el modelo puede completar documentos, artículos o respuestas en turco con alta eficiencia de tokens, reduciendo el coste por consulta frente a modelos multilingües genéricos.
- Sistemas RAG en turco: su tokenizador específico para turco y su capacidad de needle-in-a-haystack lo hacen adecuado para recuperación aumentada en corpus turcos (documentos legales, normativa, documentación empresarial).
- Procesamiento de texto legal y administrativo turco: la model card mide eficiencia en categorías como "Hukuk" (legal/TCK) y "RAG_Kurumsal" (RAG empresarial), con ratios de tokens muy inferiores a modelos comparables.
- Ciberseguridad y documentación técnica en turco: la categoría "SiberSavunma" muestra un ratio de 1,20 tokens por palabra, adecuado para análisis de informes técnicos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,53 GB) y Q5_K_M (6,44 GB) permiten ejecución en GPU de 8 GB o portátiles, facilitando prototipado local sin infraestructura cloud.
- Aplicaciones de completado de texto en editores o asistentes de escritura en turco: al ser un modelo base, puede integrarse en herramientas de autocompletado mediante prompts de continuación.
- Investigación en PLN turco: útil como modelo de referencia para experimentos de modelado de lenguaje en turco, con métricas BPC publicadas (BPC = 0,8313 en Wikipedia turca).

## Benchmarks y rendimiento

La model card incluye mediciones independientes sobre el modelo base (semilla 42, NVIDIA L4, transformers 5.24.1, torch 2.14.1+cu130). No se duplican las puntuaciones oficiales de BİLGEM.

Eficiencia del tokenizador en turco (fertility, menor es mejor):

| Categoría | Palabras | Bilge-9B (tok / ratio) | Gemma-3-4B | Llama-3.1-8B | Qwen3-8B |
|---|---:|---:|---:|---:|---:|
| Eklemeli_Uzun (aglutinante) | 5 | 23 (4,60) | 36 (7,20) | 39 (7,80) | 44 (8,80) |
| Hukuk (legal / TCK) | 19 | 25 (1,32) | 50 (2,63) | 49 (2,58) | 55 (2,89) |
| SiberSavunma (ciberseguridad) | 20 | 24 (1,20) | 46 (2,30) | 48 (2,40) | 58 (2,90) |
| RAG_Kurumsal (RAG empresarial) | 19 | 23 (1,21) | 51 (2,68) | 53 (2,79) | 58 (3,05) |
| Gunluk (turco cotidiano) | 20 | 28 (1,40) | 45 (2,25) | 42 (2,10) | 54 (2,70) |
| **Total** | **83** | **123** | **228 (1,85×)** | **231 (1,88×)** | **269 (2,19×)** |

Comprobaciones complementarias del modelo base (BF16):

| Prueba | Configuración | Resultado |
|---|---|---|
| LM held-out (BPC) | `wikimedia/wikipedia` (20231101.tr), 23 chunks / 132.690 bytes | BPC = 0,8313 (ppl_approx = 25,78) |
| Needle-in-a-haystack en turco | Test de log-loss (pos = 0,5, contexto de relleno en turco) | Encontrado (correct_loss = 0,0386 vs distractor_loss = 3,938) |
| Verificación GGUF | Pruebas smoke con `llama-cli` (3 prompts en turco × 3 cuantizaciones) | Superado (Q4_K_M, Q5_K_M y Q8_0 coherentes) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere 8 GB o más (GPU o portátil); Q5_K_M requiere 8–12 GB; Q8_0 requiere 12–16 GB.
- GPU recomendadas: NVIDIA L4 (usada en las mediciones independientes del modelo base); para las cuantizaciones, cualquier GPU con 8–16 GB de VRAM.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPU de 8 GB y con Q5_K_M en GPU de 8–12 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/Mustafa5645344/Caliskan-Bilge-9B-TR-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: requiere una build reciente de llama.cpp (verificada con `1.1.1-dev` / `ggml 1.2.0`) debido al tokenizador personalizado.
- Parámetros de muestreo sugeridos: temperatura 0,6, top_p 0,9, repetition_penalty 1,1 para prosa turca libre; desactivar repetition_penalty (1,0) para código, números o formatos few-shot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Eficiencia en turco (tokens totales en muestra de 83 palabras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B (este modelo, cuantizado) | 9,03B | no disponible | 123 | bilge-community-1.0 | GGUF en Hugging Face |
| Gemma-3-4B | 4B (aprox.) | no disponible | 228 (1,85× más) | licencia Gemma | Hugging Face |
| Llama-3.1-8B | 8B (aprox.) | no disponible | 231 (1,88× más) | Llama Community License | Hugging Face |
| Qwen3-8B | 8B (aprox.) | no disponible | 269 (2,19× más) | Apache 2.0 (según versión) | Hugging Face |

La comparativa se basa únicamente en la eficiencia de tokenización en turco publicada en la model card; no hay datos comparativos de benchmarks de razonamiento o generación de código en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está optimizado para conversación multi-turno sin ejemplos few-shot o prompts de continuación.
- Es una cuantización comunitaria no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas pueden ser inexactas, incompletas, desactualizadas o sesgadas, y no sustituyen asesoramiento profesional.
- Restricciones de licencia: la licencia `bilge-community-1.0` combina Apache 2.0 con términos adicionales de TÜBİTAK Bilge; no debe etiquetarse como Apache-2.0. Se prohíben usos ilícitos, generación de malware/exploits y elusión de comportamientos de seguridad.
- Marcas registradas: "Tübitak Bilge" es una marca de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Idiomas limitados a turco e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- Para comparaciones entre familias de modelos debe usarse BPC, no PPL a nivel de token, debido a las diferencias de tokenizador.
- Requiere builds recientes de llama.cpp por el tokenizador personalizado; versiones antiguas pueden fallar.
- Vulnerabilidades o fugas de PII deben reportarse a `bilge@tubitak.gov.tr` antes de su divulgación pública.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Contacto de seguridad: bilge@tubitak.gov.tr
