# metask-ai/metask-jev-4b-policy-mix

## Resumen
metask-jev-4b-policy-mix es un modelo de clasificación y decisión estructurada desarrollado por metask-ai, obtenido mediante ajuste fino de Qwen/Qwen3.5-4B. Su propósito es responder preguntas tipadas —`choice`, `boolean` o `score` con rúbrica— sobre un estado dado (texto, ticket, política, JSON) devolviendo una probabilidad calibrada para cada opción en un único forward pass. No genera texto libre: el resultado es una lectura de logits sobre tokens candidatos (A/B) seguida de softmax con temperatura ajustada.

El modelo se posiciona como un "system-one" de decisión: elimina la generación autoregresiva y, con ella, el parseo de salidas y el riesgo de alucinación. Con 4.539.265.536 parámetros y un contexto nativo de 262.144 tokens según `max_position_embeddings`, está orientado a enrutado de tickets, clasificación de políticas y decisiones auditables en producción. Soporta 16 locales y se distribuye bajo licencia Apache-2.0 con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, clase `Qwen3_5ForConditionalGeneration`), lectura de logits candidatos |
| Parámetros totales | 4.539.265.536 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings`); 4096 validado en evaluación |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el autor menciona 2×9,1 GB de pesos por tarjeta) |
| Idiomas soportados | en, zh, ja, ko, fr, es, it, ru, ar, hi, th, vi, tr, id, nl, de (16 locales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | text-classification (tags: image-text-to-text, typed-decisions, structured-prediction) |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer de 4,5 mil millones de parámetros con capacidades imagen-texto (`image-text-to-text`), y se ajusta para una tarea de decisión tipada. La inferencia no usa decodificación generativa: se construye un prompt con un contrato JSON (sistema + usuario con descripciones por opción), se ejecuta un único forward pass con `logits_to_keep=1` y se aplica softmax sobre los tokens candidatos A/B con una temperatura de 2,375 (denominada "noul T" en el ejemplo de la model card). El prompt contract incluye etiquetas think del modelo base, pero el readout final es la distribución sobre opciones.

El ajuste se realizó con un protocolo de 231 decisiones (JevBench) y datos multilingües de MASSIVE (Amazon) para enrutado de enunciados a dominio en 14 locales adicionales a en/de. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La innovación técnica destacable es el readout por logits candidatos en un solo paso, con temperatura calibrada, que sustituye a la generación y al parseo posterior.

## Capacidades
- Clasificación y decisión tipada: preguntas `enum` (choice), `boolean` y `score` con rúbrica, devolviendo probabilidad por opción.
- Predicción estructurada en un único forward pass, sin generación de texto ni parseo de salida.
- Calibración de probabilidades mediante temperatura ajustada sobre validación.
- Multilingüe en 16 locales con contrato de prompt independiente del idioma.
- Procesamiento de estados largos: documentos de política, tickets, JSON; contexto nativo de 262.144 tokens.
- Soporte de entrada imagen-texto heredado del modelo base (tag `image-text-to-text`).
- Modo de decisión "system-one" orientado a baja latencia (p50 medido de 62,8 ms en RTX 4090).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Enrutado de tickets de soporte: dado el texto de un ticket y un esquema de dominios, el modelo devuelve la probabilidad de cada categoría en un solo paso, lo que permite umbralizar y escalar automáticamente los casos de baja confianza.
- Evaluación de elegibilidad de devoluciones: con la política de la tienda como estado y una pregunta booleana, se obtiene la probabilidad de elegibilidad; útil para pre-filtrar solicitudes antes de revisión humana.
- Moderación y clasificación de contenido: el readout calibrado sobre opciones permite fijar umbrales por política y auditar las probabilidades registradas.
- Decisión sobre documentos largos de política: con contexto nativo de 262.144 tokens y 4096 validados, puede responder preguntas sobre contratos o normativas extensas donde otros pipelines rechazan la entrada.
- Enrutado multilingüe de intenciones: con 85,9 % de precisión macro en 14 locales (MASSIVE dev), sirve para clasificar enunciados de usuario en un asistente multilingüe sin modelos por idioma.
- Puntuación con rúbrica en control de calidad: preguntas de tipo `score` permiten asignar puntuaciones calibradas a respuestas o resúmenes en pipelines de evaluación.
- Clasificación de riesgo en flujos financieros o de seguros: la salida probabilística y la ausencia de generación facilitan la trazabilidad y el cumplimiento normativo.

## Benchmarks y rendimiento
JevBench v1.2 — 231 decisiones públicas, protocolo 422-as-wrong, contexto 4096:

| Nivel | Ítems | metask-jev-4b |
|---|---:|---:|
| judge (original) | 72 | 98,6 % |
| easy | 48 | 100,0 % |
| hard | 111 | 59,5 % |
| Total | 231 | 80,1 % |

Precisión multilingüe en MASSIVE dev (100 ítems por locale, protocolo candidate-logit):

| Locale | Precisión | Locale | Precisión |
|---|---:|---|---:|
| fr-FR | 92,0 % | vi-VN | 92,0 % |
| it-IT | 91,0 % | es-ES | 90,0 % |
| ja-JP | 89,0 % | ko-KR | 89,0 % |
| ru-RU | 89,0 % | zh-CN | 85,0 % |
| id-ID | 85,0 % | nl-NL | 85,0 % |
| tr-TR | 84,0 % | ar-SA | 84,0 % |
| hi-IN | 81,0 % | th-TH | 66,0 % |
| Macro (14 locales) | 85,9 % | | |

Además: en-US 89,4 % (suite de 13 subconjuntos) y de-DE 90,3 %. Latencia p50 medida: 62,8 ms en RTX 4090. En el tablero JevBench v1.2.7, con ejes auto-medidos, el autor estima S 91,2 (velocidad ajustada 0,276 s) y K 86,2 (≈ 0,0029 USD por 1.000 decisiones), con I 88,5; la ejecución oficial está pendiente. Rendimiento estimado: ~20 QPS por tarjeta con réplicas duales.

## Requisitos de hardware
- VRAM estimada: los pesos en bfloat16 ocupan 9,1 GB; el autor indica que el modelo cabe dos veces en una tarjeta de 24 GB (2×9,1 GB). Se recomienda GPU con ≥12 GB.
- GPU recomendadas: NVIDIA RTX 4090 (medición de referencia), A100, H100 para mayor throughput; Apple Silicon (MPS) soportado para el self-test.
- Cabe en GPU de consumo: sí, en RTX 4090 y tarjetas con ≥12 GB de VRAM.
- Opciones de despliegue: transformers (`Qwen3_5ForConditionalGeneration`), endpoints compatibles según tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: p50 de 62,8 ms en RTX 4090; ~20 QPS por tarjeta con réplicas duales y 70 % de utilización.
- Coste estimado: servidor de 8×4090 por ¥6.000/mes, equivalente a ≈ 0,0029 USD por 1.000 decisiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metask-jev-4b-policy-mix | 4,54 B | 262.144 (4096 validado) | Decisión tipada por logits candidatos | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | Generación multimodal | no disponible | Hugging Face |
| Jev 1.13.0 | no disponible | no disponible | Sistema de decisión de referencia en JevBench | no disponible | no disponible |
| Pipeline 9B citado en la model card | ~9 B | 2048 | Decisión generativa con parseo | no disponible | no disponible |

El autor sitúa a metask-jev-4b por delante de Jev 1.13.0 en el tablero JevBench bajo su estimación auto-medida, y señala que el pipeline de 9B rechaza 36 de 111 ítems del nivel hard por límite de 2048 tokens, frente al 88 % de acierto del modelo en esos ítems con 4096 tokens.

## Limitaciones y advertencias
- La posición en JevBench y las cifras S/K/I son auto-medidas por el autor; la ejecución oficial está pendiente.
- El nivel hard obtiene 59,5 %, lo que indica margen de mejora en decisiones complejas sobre políticas extensas.
- El tail de idiomas es débil: th-TH 66,0 % e hi-IN 81,0 %, muy por debajo de los locales europeos.
- No genera texto: no sirve para tareas que requieran explicación o respuesta libre; solo devuelve probabilidades sobre opciones predefinidas.
- La calibración depende de la temperatura (2,375 en el ejemplo) y del contrato de prompt exacto; desviarse del formato de entrenamiento degrada el readout.
- Riesgo de alucinación reducido por diseño, pero persiste el riesgo de clasificación errónea cuando el estado no encaja con ninguna opción.
- Licencia Apache-2.0 permite uso comercial con obligaciones de atribución y aviso; no se documentan restricciones adicionales.
- El repo ocupa 18,2 GB, lo que implica tiempos de descarga y almacenamiento considerables.
- No se documentan sesgos específicos ni evaluación de robustez frente a entradas adversarias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/metask-ai/metask-jev-4b-policy-mix
- Repositorio GitHub: https://github.com/metask-ai/metask-jev
- Informe técnico (MetaDecision): https://lab.metask-ai.com/metadecision
- Metask Lab: https://lab.metask-ai.com
- Artículo arXiv referenciado: arxiv:2510.01237
- Script de instalación: https://raw.githubusercontent.com/metask-ai/metask-jev/main/install.sh
- Script de self-test: https://raw.githubusercontent.com/metask-ai/metask-jev/main/selftest.sh
