# mxwashington/daisy-gemma4-e2b-sft-gguf

## Resumen

Daisy Gemma 4 E2B SFT GGUF es un artefacto de investigación publicado por el usuario mxwashington (también disponible en nicomanet/daisy-gemma4-e2b-sft-gguf) consistente en un ajuste fino supervisado (SFT) del modelo google/gemma-4-E2B-it, exportado en formato GGUF para inferencia local con llama.cpp. El modelo está orientado a generación de texto conversacional y roleplay, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 8,4 GB e incluye dos cuantizaciones verificadas: Q4_K_M (3,42 GB) y Q8_0 (4,95 GB).

El propio autor advierte de forma explícita en la model card de que el modelo base sin ajustar (Stock) supera a este fine-tune en los casos evaluados: la media Sol en BF16 fue de 57,74 para Stock frente a 53,29 para el modelo ajustado, con un delta emparejado de −3,83 puntos en 23 pares. Por tanto, el artefacto debe entenderse como material para estudiar regresiones de SFT y no como una recomendación de despliegue. El modelo base google/gemma-4-E2B-it pertenece a la familia Gemma 4 de Google, con aproximadamente 4.628 millones de parámetros según los metadatos del Hub.

La relevancia de esta ficha es doble: por un lado documenta un caso real de evaluación comparativa entre un fine-tune y su base; por otro, proporciona cuantizaciones GGUF listas para usar en entornos locales con llama.cpp y Ollama, con verificaciones de perplejidad y de fugas de tokens de protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuración verificada en las pruebas de humo con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); también se mencionan pesos BF16 de referencia para evaluación |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto únicamente); checkpoint origen en BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint google/gemma-4-E2B-it. La model card no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4, ni especifica el número de tokens de entrenamiento, la composición del dataset de SFT ni si se emplearon técnicas de RLHF o DPO. El checkpoint aprobado tiene SHA-256 `5dec56c705f8d5cdde54a8ad22f260085e75914de4516f7c239e62997c259b58`.

La conversión a GGUF se realizó con ggml-org/llama.cpp en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171). Las matrices de importancia (imatrix) para la cuantización se ajustaron únicamente con texto de entrenamiento, sin usar el paquete de desarrollo bloqueado. La evaluación de perplejidad se hizo sobre una porción de validación privada de cuatro fragmentos de 256 tokens: Q4_K_M obtuvo una perplejidad de 40,3995 frente a 41,3527 del BF16 de referencia (−2,31 % relativo). Q8_0 no se volvió a medir por separado. Las pruebas de humo verificaron 8/8 turnos con token EOT nativo (ID 106) sin fugas de pensamiento, protocolo ni `unused49` en Q4_K_M, y 2/2 limpios en Q8_0 con llama-cli.

## Capacidades

- Generación de texto conversacional en un solo turno y multi-turno, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Roleplay y diálogo en personaje: el ejemplo de la model card muestra una interacción con un librero en personaje.
- Modo de razonamiento desactivable mediante `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`; la card menciona etiquetas think en la plantilla, aunque las pruebas de humo no detectaron fugas de pensamiento.
- Soporte de plantilla de chat con parámetros configurables (temperatura, top-p, min-p, top-k) para reproducir la paridad de evaluación.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Estudio de regresiones de SFT: el artefacto sirve para analizar por qué un fine-tune supervisado degrada métricas de calidad frente a su modelo base, comparando los pares emparejados de la evaluación Sol (57,74 Stock frente a 53,29 ajustado).
- Investigación de cuantización GGUF: las dos cuantizaciones publicadas (Q4_K_M y Q8_0) permiten reproducir mediciones de perplejidad y verificar la fidelidad de la conversión frente al BF16 de referencia.
- Prototipado local de chatbots conversacionales: con llama-server y la plantilla de chat verificada, se puede levantar un endpoint HTTP en localhost con contexto de 8.192 tokens para pruebas de diálogo en personaje.
- Evaluación de estabilidad de generación: las métricas de bucles de 4-gramos, controles de decodificación y banderas de continuidad de la tabla de evaluación permiten diseñar pruebas de robustez para modelos conversacionales pequeños.
- Integración en Ollama: la model card documenta la creación de un Modelfile y la verificación con Ollama 0.40.22, útil para entornos de desarrollo que ya usan Ollama como runtime.
- Referencia metodológica para comparativas de fine-tuning: la tabla de seis brazos (270M, E2B y E4B, Stock frente a Daisy) sirve como plantilla de evaluación reproducible para equipos que ajustan modelos Gemma.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación de seis brazos (eval_v2) sobre pesos BF16 upstream, no sobre los GGUF. Cada par mecánico es Adaptativo/Fijo, con recuentos sobre 24 intercambios por modo. Los datos relevantes para este modelo:

| Brazo | Bytes BF16 | Hard complete A/F | Bucles 4-gramos A/F | Palabras mediana A/F | Sol media (válidos) | Delta emparejado | Agencia Sol | Continuidad Sol |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 5 / 6 | 12,5 / 10,5 | 31,10 | referencia | 1/20 (5,0 %) | 12/20 (60,0 %) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 3 / 3 | 36 / 39,0 | 41,18 | +9,58 (19 pares) | 9/22 (40,9 %) | 19/22 (86,4 %) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 0 / 0 | 27,0 / 28,0 | 57,74 | referencia | 2/23 (8,7 %) | 13/23 (56,5 %) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 2 / 2 | 26,5 / 26,0 | 53,29 | −3,83 (23 pares) | 2/24 (8,3 %) | 18/24 (75,0 %) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 0 / 0 | 42,0 / 43,0 | 67,22 | referencia | 3/23 (13,0 %) | 11/23 (47,8 %) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 6 / 3 | 35,0 / 35,5 | 58,21 | −8,70 (23 pares) | 3/24 (12,5 %) | 19/24 (79,2 %) |

En el par E2B, el modelo ajustado obtiene 53,29 frente a 57,74 del Stock, con un delta emparejado de −3,83 puntos, cuatro banderas de continuidad más y más bucles. Tres celdas quedaron sin calificar (270M Daisy E3 RP-V2-005, E2B Stock RP-V2-004 y E4B Stock RP-V2-012) y cinco fallos de generación fueron inelegibles. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 3,42 GB de pesos más overhead de contexto de 8.192 tokens; el tamaño exacto de memoria no está caracterizado en la model card.
- VRAM estimada para Q8_0: aproximadamente 4,95 GB de pesos más overhead de contexto.
- Las pruebas de humo se ejecutaron en una GPU L4 con contexto de 8.192 tokens y un límite de 1.024 tokens generados.
- Caben en GPUs de consumo con 8 GB o más de VRAM en Q4_K_M; Q8_0 requiere al menos 6-8 GB según el contexto.
- Opciones de despliegue verificadas: llama.cpp b13171 o posterior (`llama-server`, `llama-cli`) y Ollama 0.40.22 (`ollama create` con Modelfile).
- La model card indica explícitamente que no se caracterizan el uso de memoria ni el throughput, y que no se establece la velocidad en dispositivos móviles.
- Parámetros de muestreo de paridad de evaluación: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado; también se probó temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.
- `-ngl 99` es opcional en entornos sin CUDA/CPU; `--parallel 1` recomendado en llama-server.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Sol media) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| Daisy Gemma 4 E2B SFT (este) | 4.628.569.635 | 8.192 | 53,29 (BF16) | Apache 2.0 | GGUF Q4_K_M y Q8_0 en Hub |
| google/gemma-4-E2B-it (Stock) | ~4,6 B (según metadatos) | 8.192 (verificado) | 57,74 | no disponible en la información | Modelo base en Hub |
| Daisy Gemma 4 E4B SFT | ~16 B (15,88 GB BF16) | no disponible | 58,21 | Apache 2.0 | GGUF en el mismo repositorio |
| Daisy Gemma 4 270M E3 | 536.223.056 bytes BF16 | no disponible | 41,18 | Apache 2.0 | GGUF en el mismo repositorio |

El modelo Stock de E2B supera al ajustado en calidad Sol y en ausencia de bucles; el ajustado mejora en continuidad (75,0 % frente a 56,5 %). El E4B Stock obtiene la puntuación más alta de la tabla (67,22), mientras que el E4B ajustado cae a 58,21.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo base Stock supera a este fine-tune en los casos emparejados observados; no se recomienda como opción de despliegue.
- El ajuste presenta más bucles de 4-gramos (2/2 frente a 0/0 en E2B) y cuatro banderas de continuidad adicionales.
- El delta emparejado de −3,83 puntos se calcula sobre 23 pares; falta un par, por lo que la dirección completa del paquete conjunto no está garantizada.
- Riesgo de alucinación no cuantificado; la evaluación se limita a 24 briefs independientes y no cubre dominios generales.
- Los GGUF son solo de texto; no se documentan capacidades multimodales.
- Los idiomas soportados no están disponibles; no hay garantía de rendimiento multilingüe.
- Las cuantizaciones GGUF no se reevaluaron por separado; los resultados de texto se midieron sobre pesos BF16.
- La perplejidad se calculó sobre una porción de validación privada pequeña (cuatro fragmentos de 256 tokens) y es un diagnóstico direccional, no una puntuación de RP retenida.
- No se incluyen dataset, trazas ni matrices de importancia en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede tener términos adicionales no detallados en la información disponible.
- No se caracterizan memoria, throughput ni comportamiento en dispositivos móviles.
- El comportamiento a largo plazo (long-horizon) no está establecido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwashington/daisy-gemma4-e2b-sft-gguf
- Publicación alternativa: https://huggingface.co/nicomanet/daisy-gemma4-e2b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171)
