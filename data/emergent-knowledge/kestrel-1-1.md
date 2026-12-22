# Emergent-Knowledge/kestrel-1.1

## Resumen

Kestrel 1.1 es un modelo de lenguaje base en inglés de 98,6 millones de parámetros entrenado desde cero por Emergent Knowledge. No es un transformer convencional: emplea una arquitectura híbrida recurrente de 24 capas en la que cada grupo de cuatro capas combina tres capas Gated DeltaNet-2 (recurrencia con estado) con una capa de atención con query grouping. Comparte arquitectura, tokenizador y los primeros 90.000 millones de tokens de entrenamiento con el modelo Kestrel original, y añade 50.000 millones de tokens adicionales de predicción del siguiente token (frente a 20.000 millones en la versión previa).

El modelo está pensado como banco de pruebas de eficiencia en el régimen de modelos pequeños: con 98,6 M de parámetros ocupa unos 395 MB en pesos FP32 y alcanza 28,45 puntos en el índice de tres benchmarks públicos del Open SLM Intelligence Index. Su relevancia actual radica en que documenta de forma explícita qué ganancias se obtienen al alargar el cooldown de entrenamiento en un modelo de este tamaño, y en que publica la receta arquitectónica completa (Gated DeltaNet-2, Attention Residuals, TN-gram y Token-Superposition Training) bajo licencia Apache 2.0.

Es un modelo exclusivamente de continuación de texto, sin ajuste por instrucciones ni por preferencias, con una ventana de contexto de 2.048 tokens y soporte únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente: 24 capas, 18 Gated DeltaNet-2 + 6 de atención con grouped-query attention |
| Parametros totales | 98.631.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el autor solo menciona pesos FP32; no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

Detalles adicionales de arquitectura publicados por el autor:

| Componente | Especificación |
|---|---|
| Ancho oculto | 576 |
| Capas recurrentes | 18, con 4 cabezas de ancho 128 |
| Capas de atención | 6, con 9 cabezas de query y 3 de key/value de ancho 64 |
| Capas feed-forward | SwiGLU con ancho intermedio de 1.088 |
| Residuales | Block Attention Residuals en 8 bloques de 3 capas |
| Memoria | TN-gram de órdenes 2 a 5, rango 224, antes de las capas 2 y 18 |
| Tokenizador | BPE de 4.100 tokens, ampliado a 4.160 filas |
| Pesos de entrada/salida | Embeddings de entrada compartidos como pesos de salida (weight tying) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido recurrente de 24 capas: por cada grupo de cuatro capas hay tres capas Gated DeltaNet-2 (un mecanismo de estado recurrente con compuertas delta) y una capa de atención con 9 cabezas de query y 3 de key/value. Los residuales no son estándar: se usan Block Attention Residuals agrupados en 8 bloques de 3 capas. Además, el modelo incorpora una memoria TN-gram de órdenes 2 a 5 con rango 224 insertada antes de las capas 2 y 18, y comparte los embeddings de entrada con la matriz de proyección de salida. El tokenizador es un BPE de 4.100 tokens (ampliado a 4.160 filas).

El entrenamiento consumió 140.000 millones de tokens brutos sobre 73.890 millones de posiciones de forward. En la primera etapa se aplicó Token-Superposition Training: el modelo procesaba varios tokens en una misma posición, con un tamaño de grupo que se redujo gradualmente de siete a dos tokens. En la segunda etapa cada token ocupó una posición propia y se redujo la tasa de aprendizaje a lo largo de 50.000 millones de tokens. Los optimizadores fueron MuonEq-R y AdamW, sobre una única GPU RTX PRO 6000 Blackwell. Los pesos publicados corresponden al paso final de preentrenamiento 218.305, con una pérdida de validación en held-out de 1,9528 nats por token. La mezcla de datos y sus proporciones no se publican. No se aplicó RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto y continuación de pasajes en inglés (modelo base, no instruct).
- Razonamiento de sentido común y comprensión lectora de nivel básico, medido en ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Aritmética elemental, evaluada con ArithMark-3 (45,30%).
- Capacidad de modelado de lenguaje con memoria de n-gramas explícita mediante el módulo TN-gram.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés; no se reporta rendimiento en otros idiomas.
- No soporta conversación multi-turno ni seguimiento de instrucciones, al no estar ajustado para chat.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve como implementación de referencia reproducible de Gated DeltaNet-2 combinado con Attention Residuals y TN-gram, con código y pesos abiertos bajo Apache 2.0, para estudiar el equilibrio entre capas recurrentes y capas de atención en modelos de menos de 100 M de parámetros.
- Experimentos de eficiencia de entrenamiento: el modelo documenta el efecto de alargar el cooldown de 20.000 a 50.000 millones de tokens sobre los mismos 90.000 millones iniciales, lo que lo convierte en una línea base útil para comparar recetas de cooldown en presupuestos de una sola GPU.
- Prototipado de autocompletado de texto en inglés: con 395 MB en FP32 y 2.048 tokens de contexto, puede ejecutarse en local para completar pasajes cortos en entornos sin GPU dedicada.
- Evaluación de técnicas de superposición de tokens: la descripción del entrenamiento con grupos de siete a dos tokens permite reproducir y contrastar Token-Superposition Training frente a entrenamiento estándar token a token.
- Banco de pruebas de cuantización y despliegue: al ser un modelo pequeño con código personalizado en transformers, es adecuado para validar pipelines de exportación a otros formatos y medir el impacto de la cuantización en modelos recurrentes híbridos.
- Docencia y formación en NLP: su tamaño reducido y su receta pública lo hacen manejable para explicar mecanismos de estado recurrente, atención agrupada y residuales por bloques en cursos avanzados.
- Estudio de memorización de n-gramas: el módulo TN-gram de órdenes 2 a 5 permite analizar cómo un modelo pequeño compensa la falta de parámetros con memoria explícita de secuencias.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en zero-shot con `lm-eval` 0.4.12 y puntuados por log-verosimilitud de la continuación normalizada por caracteres (ArithMark-3 normalizado por tokens de continuación):

| Benchmark | Kestrel | Kestrel 1.1 |
|---|---:|---:|
| ARC-Easy | 56,86% | 57,79% |
| ARC-Challenge | 28,67% | 28,75% |
| HellaSwag | 41,93% | 43,40% |
| PIQA | 66,54% | 68,23% |
| ArithMark-3 | 42,00% | 45,30% |
| Intelligence Index (3 benchmarks) | 26,45 | 28,45 |

El índice promedia tres puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC (combinando ARC-Easy y ARC-Challenge con igual peso). ArithMark-3 se reporta por separado. El equipo del leaderboard retiene ArithMark-4, por lo que una puntuación oficial que lo incluya puede diferir. La pérdida de validación en held-out del paso final es de 1,9528 nats por token.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 395 MB en FP32 para los pesos, más la caché de estado recurrente y la caché KV de las 6 capas de atención; el total cabe holgadamente en 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó con una RTX PRO 6000 Blackwell, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el autor solo documenta PyTorch con `transformers` y `trust_remote_code=True`. No se publican recetas para vLLM, llama.cpp, Ollama ni TGI, y al usar código personalizado y capas recurrentes Gated DeltaNet-2 es probable que estos motores no lo soporten sin adaptaciones.
- Latencia y throughput: no disponibles. El autor advierte que la generación recalcula el prefijo en cada paso, por lo que las completaciones cortas son más rápidas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. La única comparación publicada es con la versión anterior del propio modelo, Kestrel, que comparte arquitectura y tokenizador pero se entrenó con 20.000 millones de tokens de cooldown en lugar de 50.000 millones:

| Modelo | Parámetros | Contexto | Intelligence Index (3 benchmarks) | Licencia |
|---|---:|---:|---:|---|
| Kestrel | 98,6 M | 2.048 | 26,45 | Apache 2.0 |
| Kestrel 1.1 | 98,6 M | 2.048 | 28,45 | Apache 2.0 |

No hay datos disponibles para comparar con alternativas de la misma categoría (por ejemplo, otros modelos base en inglés de alrededor de 100 M de parámetros).

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue órdenes; solo completa texto a partir de un prefijo.
- Riesgo de alucinación: el propio autor advierte que el texto generado puede contener errores factuales.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; no hay evaluación ni soporte declarado para otros idiomas.
- No se publica la mezcla de datos de entrenamiento ni las proporciones de muestreo, lo que impide auditar sesgos de dominio o de fuente.
- No se han publicado análisis de sesgos; al ser un modelo entrenado sobre datos web en inglés, es esperable que herede sesgos de género, culturales y de dominio, aunque no están cuantificados.
- Requiere `trust_remote_code=True` y ejecuta código personalizado en PyTorch; el autor recomienda revisar el código del modelo antes de habilitarlo.
- La generación recalcula el prefijo en cada paso, lo que penaliza el rendimiento en secuencias largas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- Sin soporte documentado de motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI), lo que limita su uso en producción a pipelines de PyTorch.
- El índice de inteligencia publicado no incluye ArithMark-4, retenido por el equipo del leaderboard, por lo que la puntuación oficial puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Modelo original Kestrel: https://huggingface.co/Emergent-Knowledge/kestrel
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Attention Residuals: https://arxiv.org/abs/2603.15031
- TN-gram: https://arxiv.org/abs/2606.08347
- Token-Superposition Training: https://arxiv.org/abs/2605.06546
- MuonEq: https://arxiv.org/abs/2603.28254
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
