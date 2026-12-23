# Davizig10jojo/qwen2.5-0.5b-sft-v7

## Resumen
qwen2.5-0.5b-sft-v7 es un ajuste fino supervisado (SFT) en portugués de un checkpoint previamente entrenado con continuación de preentrenamiento (CPT) sobre Qwen2.5-0.5B. Lo desarrolla el usuario Davizig10jojo y está orientado a ejecutarse en un teléfono móvil modesto, como un Moto G34 5G con 4 GB de RAM. El modelo base del que parte es Davizig10jojo/qwen2.5-0.5b-cpt-shard-4, que añadió unos 209 millones de tokens de CPT en portugués sobre Qwen2.5-0.5B.

El ajuste se realizó con el conjunto SFT-Mix-PT-BR-v7 (147.809 ejemplos de entrenamiento y 200 de validación, 54,62 millones de tokens, con un 64,6 % de respuestas cortas), durante una época y aproximadamente 7 horas y 28 minutos en Kaggle. El entrenamiento emplea ChatML multiturno con la pérdida aplicada solo a la respuesta del asistente y un terminador `<|endoftext|>` (id 151643) ponderado 10x en la pérdida. La pérdida de validación pasó de 1,4799 a 1,0827.

Se trata de un candidato experimental, no de un modelo principal: el autor indica que el modelo activo en el teléfono sigue siendo el merge v5×v6 70/30 hasta que se complete la prueba en el dispositivo. Es relevante como ejemplo de flujo completo de adaptación al portugués de un modelo de 0,5B con cuantización GGUF Q4_K_M (~398 MB) para uso local en dispositivos de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (familia Qwen2.5-0.5B), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | ~0,5 mil millones (modelo base Qwen2.5-0.5B); no disponible el recuento exacto del checkpoint ajustado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B, sin dato explicito) |
| Tipos de cuantizacion | GGUF Q4_K_M (~398 MB) y pesos fp32 en la raiz del repositorio |
| Idiomas soportados | Portugues (pt) |
| Licencia | other (uso personal/gratuito; incluye datos de entrenamiento con licencia CC-BY-NC-4.0) |
| Formato de pesos | safetensors/fp32 en la raiz del repo y GGUF (sft-v7-q4_k_m.gguf) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2. Sobre ese base se aplicó primero un CPT en portugués de unos 209 millones de tokens (checkpoint qwen2.5-0.5b-cpt-shard-4) y después un SFT con el mix SFT-Mix-PT-BR-v7. El mix v7 es el mix v6 más 3.146 ejemplos adicionales de "tempero corto" dirigidos a corregir defectos medidos en el teléfono: cultura, recetas, cotidiano y saludos generados con Gemma 4 vía Cloudflare Workers AI (1.037 ejemplos), factual corto y cuentas cotidianas con Inkling 2 Small vía NVIDIA NIM (992, con cuentas recalculadas), código corto en portugués con Qwen vía NIM (911, con código compilado y ejecutado) y dos lotes escritos por el propio autor con Inkling Small en el móvil (124 + 82). El autor indica que no hay fuga de identidad de empresa en el mix.

El SFT se hizo en ChatML multiturno con la pérdida restringida a la respuesta del asistente, terminador `<|endoftext|>` con peso 10x y una época sobre 54,01 millones de tokens de entrenamiento. No se mencionan RLHF, DPO ni decodificación especulativa. La verificación local declarada incluye 26/26 paradas en la batería comparable en fp32 (frente a 25/26 del merge 70/30 y 24/26 de v6), 19/19 en sondas comparables y 22/22 limpias con llama-cli sobre GGUF Q4_K_M, con una mediana de 22 tokens por respuesta en la batería local.

## Capacidades
- Generación de texto en portugués con formato de chat ChatML multiturno.
- Conversación multiturno con memoria de atributos sencillos (el autor reporta que recuerda nombre y edad en pruebas locales).
- Respuestas cortas y factuales de uso cotidiano (saludos, cuentas sencillas, divisiones, capitales).
- Generación de código corto en portugués con `return` correcto, según las pruebas del autor.
- Contenido de cultura y recetas en portugués, aunque el propio autor señala que sigue siendo débil en parte.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta capacidad multilingüe más allá del portugués.

## Casos de uso
- Asistente de chat local en móvil de gama baja: el GGUF Q4_K_M ocupa ~398 MB y está pensado para PocketPal en un Moto G34 5G con 4 GB de RAM, con temperatura 0,6, top_p 0,95, top_k 30, repeat penalty 1,15 y N Predict ~200.
- Respuestas cotidianas breves en portugués: saludos, cuentas del día a día, divisiones y datos factuales cortos, el caso para el que se añadieron los 3.146 ejemplos de tempero corto del mix v7.
- Prácticas de conversación multiturno en portugués: el formato ChatML con pérdida solo en el asistente permite mantener diálogos con nombre y edad recordados, útil para demos educativas de chatbots.
- Generación de fragmentos de código corto en portugués: el mix incluye 911 ejemplos de código compilado y ejecutado, y el autor reporta `return` correcto en pruebas locales.
- Evaluación comparativa de ajustes en portugués: sirve como punto de comparación frente al merge v5×v6 70/30 y a v6 en baterías locales de paradas y sondas.
- Prototipado offline sin conexión: al ser un GGUF de menos de 400 MB, se puede distribuir y ejecutar en dispositivos sin acceso a la nube.
- Base para experimentos de CPT y SFT en portugués de bajo coste: el flujo completo (CPT de ~209M tokens + SFT de 54,62M tokens en Kaggle) es reproducible por desarrolladores individuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor aporta únicamente verificaciones locales, que no constituyen benchmark:

| Prueba local | Resultado |
|---|---|
| Batería comparable en fp32 | 26/26 paradas (merge 70/30: 25/26; v6: 24/26) |
| Sondas comparables en fp32 | 19/19 |
| llama-cli con GGUF Q4_K_M | 22/22 limpias, cero bucles |
| Mediana de tokens por respuesta | 22 (merge: 18; v6: 16) |
| Pérdida de validación SFT | 1,4799 → 1,0827 |

El autor advierte que la muestra de sondas es pequeña y no es un benchmark.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M ocupa ~398 MB en disco; con la ventana de contexto y el estado de ejecución, el autor lo plantea para un móvil con 4 GB de RAM.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU móvil (Moto G34 5G) con llama-cli/PocketPal.
- Cabe en GPU de consumo: sí, por tamaño (0,5B en Q4_K_M), aunque el autor no documenta pruebas en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (llama-cli) y PocketPal con el GGUF Q4_K_M; los pesos fp32 de la raíz permiten otros motores, aunque no se documentan.
- Latencia y throughput: no disponibles. El autor solo indica la duración del entrenamiento (~7h28 en Kaggle) y la mediana de 22 tokens por respuesta en la batería local.
- Ajustes recomendados de inferencia: temperatura 0,6, top_p 0,95, top_k 30, repeat penalty 1,15, N Predict ~200, stop strings `<|im_end|>` y `<|endoftext|>`, y conversación nueva tras cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v7 | ~0,5B | no disponible | 26/26 paradas fp32; 22/22 GGUF Q4_K_M | other (uso personal/gratuito) | Hugging Face, GGUF incluido |
| qwen2.5-0.5b-merge-v5v6-7030 | ~0,5B | no disponible | 25/26 paradas fp32; mediana 18 tokens | no disponible | Hugging Face (modelo principal actual del autor) |
| v6 (SFT anterior) | ~0,5B | no disponible | 24/26 paradas fp32; mediana 16 tokens | no disponible | no disponible |
| Qwen2.5-0.5B base | ~0,5B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |

La comparación se limita a los modelos de la misma familia y autor citados en la model card; no hay datos de benchmarks frente a alternativas externas.

## Limitaciones y advertencias
- Modelo experimental: el propio autor lo califica de candidato a prueba en el dispositivo y mantiene el merge v5×v6 70/30 como modelo principal hasta validar en el Moto G34.
- Contenido de cultura y recetas débil en parte: feijoada con región equivocada en GGUF, festa junina y brigadeiro flojos; bolo de chocolate en fp32 salió sin huevo, leche ni aceite.
- Bucles en generación: en la redacción exacta del notebook de entrenamiento, la feijoada aún entra en bucle en fp32 greedy (no se reprodujo en llama-cli); las respuestas largas en greedy pueden escapar hasta el límite de N Predict.
- "Bom dia" no se refleja en GGUF greedy (sí en fp32).
- Sesgos conocidos: no documentados explícitamente; el mix se declara sin fuga de identidad de empresa.
- Riesgo de alucinación: no cuantificado; el autor solo reporta pruebas con cuentas recalculadas y factual corto.
- Limitaciones de idioma: solo portugués; no se documenta multilingüismo.
- Restricciones de licencia: licencia "other" con uso personal/gratuito; el mix incluye datos de Canarim con CC-BY-NC-4.0 (uso no comercial), lo que condiciona el uso comercial.
- Caveats de producción: muestra de sondas pequeña y no es un benchmark; no hay datos de contexto máximo, latencia ni throughput; no se documenta soporte de tool calling ni agentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v7
- Checkpoint CPT base: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- Merge v5×v6 70/30 (modelo principal actual): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-merge-v5v6-7030
- Dataset de SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v7
