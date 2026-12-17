# mxwashington/daisy-270m-e3-gguf

## Resumen
Daisy 270M E3 es un ajuste fino (fine-tuning) de tipo roleplay del modelo google/gemma-3-270m-it, publicado por el usuario mxwashington (también disponible en nicomanet/daisy-270m-e3-gguf) como artefacto de investigación en formato GGUF. El modelo parte de la familia Gemma 3 de Google, con 268.098.176 parámetros, y está orientado a generación de texto conversacional con personajes (roleplay), buscando eliminar los arranques genéricos del modelo base ("Okay...") y mejorar la calidad de escritura en diálogos de varios turnos.

Se distribuye en dos cuantizaciones GGUF (Q4_K_M y Q8_0), generadas con llama.cpp (commit 88405c1, runtime b13171) a partir de un checkpoint aprobado con SHA-256 e13b6806. Es un modelo de escala muy reducida (270M parámetros), pensado para ejecutarse en hardware modesto, incluso en CPU, y se posiciona explícitamente como un artefacto de investigación con advertencias claras sobre su fiabilidad.

Su relevancia radica en documentar, con métricas reproducibles, cómo el ajuste fino afecta de forma desigual según el tamaño del modelo: en el tier 270M el tuning mejora la puntuación de calidad (de 31,10 a 41,18 en media Sol), mientras que en los tiers E2B y E4B del mismo estudio empeora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3; detalles internos no disponibles) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en las pruebas del autor; contexto nativo de Gemma 3 270M no confirmado en la información) |
| Tipos de cuantizacion | Q4_K_M (imatrix, con embeddings de tokens en Q8_0) y Q8_0 |
| Idiomas soportados | no disponible (el modelo card no especifica; hereda presumiblemente los de Gemma 3) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (text-only) |

Tamaños exactos de los artefactos:

| GGUF | Bytes exactos | PPL BF16 | PPL cuantizado | Δ PPL / relativo |
|---|---:|---:|---:|---:|
| daisy-270m-e3-Q4_K_M.gguf | 253.114.720 | 103,9066 | 107,8588 | +3,9522 / +3,80% |
| daisy-270m-e3-Q8_0.gguf | 291.545.216 | 103,9066 | 104,7937 | +0,8871 / +0,85% |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de pesos completos ("full-weight checkpoint", tier E3) sobre google/gemma-3-270m-it. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor indica que las matrices de importancia (imatrix) para la cuantización se ajustaron únicamente con texto de entrenamiento y no con el paquete de desarrollo bloqueado.

La cuantización se realizó con ggml-org/llama.cpp (commit 88405c1afe4557e6e90e078650d94d61a3a568aa, runtime b13171). Los GGUF son solo texto y se validaron con pruebas de humo en una GPU L4 con contexto de 8.192 y guarda de 1.024 tokens generados: ocho turnos de respuesta por GGUF (dos diálogos cortos de dos turnos bajo cada sampler) terminaron con EOT nativo ID 106 sin fugas detectadas de etiquetas think, protocolo ni `unused49`. El autor advierte que estas son comprobaciones de cordura y no garantías sobre prompts arbitrarios.

El estudio upstream (en BF16, no en estos GGUF) evalúa seis brazos: 270M Stock, 270M Daisy E3, E2B Stock, Daisy-E2B, E4B Stock y Daisy-E4B, sobre 24 briefs independientes con cinco beats bloqueados, comparando modo Adaptive y Fixed.

## Capacidades
- Generación de texto conversacional en inglés orientada a roleplay y diálogo con personajes.
- Mejora medida en la eliminación de arranques genéricos: el proxy "Okay" en turno 1 pasa de 18/20 aperturas Stock observadas a 0/24 aperturas Daisy (incluido el corte seguro de Daisy).
- Mejora de calidad de escritura en el tier 270M: media Sol de 41,18 frente a 31,10 del Stock, con +9,58 puntos emparejados en 19 pares; finalización Adaptive de 23/24 frente a 20/24.
- Respuestas más largas y dentro del rango objetivo: 43/115 respuestas suaves de 40-100 palabras (Adaptive/Fixed) frente a 14/100 del Stock; mediana de 36/39 palabras frente a 12,5/10,5.
- Reducción de bucles de 4-gramas: 3/3 frente a 5/6 del Stock.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Prototipado de personajes conversacionales en local: el modelo puede mantener diálogos de dos turnos con un personaje definido por prompt (por ejemplo, un librero) usando llama-server con contexto de 8.192 tokens, lo que permite iterar rápido en el diseño de personajes sin coste de API.
- Investigación sobre ajuste fino en modelos pequeños: sirve como caso de estudio reproducible del efecto del tuning por tiers (270M, E2B, E4B), con métricas de calidad Sol, banderas de agencia y continuidad, útil para estudiar cuándo el fine-tuning ayuda y cuándo perjudica.
- Evaluación de cuantización GGUF: los dos artefactos (Q4_K_M y Q8_0) con PPL medida frente a BF16 permiten estudiar el impacto de la cuantización en un modelo de 270M, con Q8_0 recomendado como artefacto principal y Q4_K_M como opción de menor huella.
- Despliegue en entornos sin GPU: al ser un GGUF de ~250-292 MB, puede ejecutarse en CPU con llama.cpp u Ollama, adecuado para demos offline, pruebas de integración o entornos con recursos muy limitados.
- Generación de diálogo de videojuego o narrativa interactiva en prototipos: el modelo produce respuestas de 36-39 palabras de mediana en el rango de 40-100 palabras, formato compatible con líneas de diálogo de personajes en prototipos de aventura conversacional.
- Banco de pruebas de pipelines de inferencia: las pruebas de humo documentadas (EOT nativo 106, sin fugas de etiquetas think) permiten usar el modelo como caso de validación de plantillas Jinja, samplers y compatibilidad de runtimes (llama.cpp b13171, Ollama 0.40.22).

## Benchmarks y rendimiento
Resultados del estudio eval_v2 upstream en BF16 (no de los GGUF). Cada par mecánico es Adaptive / Fixed; recuentos sobre 24 intercambios por modo.

| Brazo | Bytes BF16 | Completo duro A/F | Cortes A/F | Vacíos A/F | Bucles 4-gramas A/F | Agencia mecánica A/F | Suaves 40-100w A/F | Mediana palabras A/F | Sol válidos/elegibles | Media Sol | Δ calidad emparejada | Agencia Sol | Continuidad Sol |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 0 / 0 | 3 / 2 | 5 / 6 | 1 / 1 | 14/100 / 9/110 | 12,5 / 10,5 | 20/20 | 31,10 | referencia | 1/20 (5,0%) | 12/20 (60,0%) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 1 / 0 | 0 / 0 | 3 / 3 | 9 / 13 | 43/115 / 56/120 | 36 / 39,0 | 22/23 | 41,18 | +9,58 (19 pares) | 9/22 (40,9%) | 19/22 (86,4%) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 0 / 0 | 3 / 3 | 8/120 / 8/120 | 27,0 / 28,0 | 23/24 | 57,74 | referencia | 2/23 (8,7%) | 13/23 (56,5%) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 2 / 2 | 5 / 6 | 8/120 / 11/120 | 26,5 / 26,0 | 24/24 | 53,29 | -3,83 (23 pares) | 2/24 (8,3%) | 18/24 (75,0%) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 0 / 0 | 6 / 13 | 80/120 / 78/120 | 42,0 / 43,0 | 23/24 | 67,22 | referencia | 3/23 (13,0%) | 11/23 (47,8%) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 0 / 0 | 0 / 0 | 6 / 3 | 10 / 8 | 25/120 / 29/120 | 35,0 / 35,5 | 24/24 | 58,21 | -8,70 (23 pares) | 3/24 (12,5%) | 19/24 (79,2%) |

Metodología: 24 briefs independientes, cinco beats bloqueados, inferencia con contexto 8.192, guarda de 1.024, temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado, semilla base 0; Gemma 4 con `enable_thinking=False` y EOT nativo 106. Las tres celdas sin calificar fueron 270M Daisy E3 RP-V2-005, E2B Stock RP-V2-004 y E4B Stock RP-V2-012, todas ausentes, nunca cero.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,25 GB para Q4_K_M y ~0,29 GB para Q8_0 en pesos; el consumo total (KV cache incluida con 8.192 de contexto) no está caracterizado por el autor.
- GPU recomendadas: el autor validó las pruebas de humo en una NVIDIA L4; cualquier GPU con 1-2 GB de VRAM libre debería ser suficiente para la cuantización, aunque no hay datos medidos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y también en CPU; `-ngl 99` es opcional en entornos sin CUDA.
- Opciones de despliegue: llama.cpp b13171 o posterior (`llama-server`, `llama-cli`), Ollama 0.40.22 (`ollama create` con Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no caracterizados en la información disponible; el autor indica explícitamente que no se establecen velocidad en dispositivos móviles, uso de memoria ni comportamiento fiable a largo plazo.
- Samplers de paridad de evaluación: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado; también se comprobó temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Calidad Sol (media) | Agencia Sol | Continuidad Sol | Disponibilidad |
|---|---:|---:|---|---:|---:|---:|---|
| Daisy 270M E3 (este) | 268.098.176 | 8.192 (configurado) | gemma | 41,18 (22/23) | 40,9% | 86,4% | GGUF en HF |
| 270M Stock (gemma-3-270m-it) | 268M | 8.192 (configurado) | gemma | 31,10 (20/20) | 5,0% | 60,0% | BF16 upstream |
| Daisy-E2B | ~10,2 GB BF16 | 8.192 (configurado) | gemma | 53,29 (24/24) | 8,3% | 75,0% | estudio upstream |
| Daisy-E4B | ~15,9 GB BF16 | 8.192 (configurado) | gemma | 58,21 (24/24) | 12,5% | 79,2% | estudio upstream |

En el tier 270M, Daisy E3 supera al Stock en calidad media (+10,08 puntos absolutos), en finalización completa (23/24 y 24/24 frente a 20/24 y 22/24) y en continuidad (86,4% frente a 60,0%), pero empeora en agencia (40,9% frente a 5,0%, con 8 banderas extra en el conjunto emparejado) y en continuidad de banderas (86,4% frente a 60,0%, con 5 banderas extra). En los tiers E2B y E4B el tuning reduce la calidad media (-3,83 y -8,70 respectivamente), por lo que el 270M es el único tier donde el ajuste mejora.

## Limitaciones y advertencias
- Modelo muy pequeño (270M parámetros): el autor advierte explícitamente que puede entrar en bucles o equivocarse con objetos, estado y elecciones del jugador.
- Sesgos de agencia y continuidad: las banderas de agencia Sol suben al 40,9% (9/22 calificaciones válidas; 8 banderas extra en el conjunto emparejado) y las de continuidad al 86,4% (19/22; 5 banderas extra emparejadas), un coste material frente al Stock.
- Riesgo de alucinación: no cuantificado en la información disponible; inherente a un modelo de 270M en tareas abiertas.
- Las pruebas de humo (8/8 EOT nativo, sin fugas de etiquetas think) son comprobaciones de cordura y no garantías sobre prompts arbitrarios.
- La PPL medida es un diagnóstico direccional sobre una porción privada de validación (cuatro fragmentos de 256 tokens), no una puntuación de roleplay en held-out.
- No se incluye dataset, trazas ni matrices de importancia; las matrices se ajustaron solo con texto de entrenamiento.
- No se documentan idiomas soportados; el estudio y los ejemplos están en inglés.
- Licencia Gemma: restricciones de uso comercial sujetas a los Gemma Terms of Use de Google; revisar antes de uso en producción.
- No se establecen velocidad en móvil, uso de memoria ni comportamiento fiable a largo plazo.
- El modelo es solo texto (los GGUF no incluyen capacidades multimodales).
- No se ha seleccionado formato alternativo de respaldo ("no additional fallback format was selected").

## Enlaces
- Hugging Face: https://huggingface.co/mxwashington/daisy-270m-e3-gguf
- Publicación alternativa: https://huggingface.co/nicomanet/daisy-270m-e3-gguf
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Runtime y conversor: https://github.com/ggml-org/llama.cpp (commit 88405c1afe4557e6e90e078650d94d61a3a568aa, b13171)
- Ollama: https://ollama.com (versión 0.40.22 verificada)
- Licencia Gemma: https://ai.google.dev/gemma/terms
