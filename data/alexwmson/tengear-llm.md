# alexwmson/TenGear-llm

## Resumen

TenGear-llm es un modelo de lenguaje de 162.373.248 parámetros con arquitectura GPT-2 (transformer decoder-only) desarrollado por alexwmson y entrenado con el paquete `tengear`, publicado en npm. Resuelve la generación de texto en inglés mediante un ajuste supervisado orientado a diálogo asistente sobre Smol-SmolTalk, partiendo de un preentrenamiento en FineWeb-Edu. Es relevante porque documenta de forma reproducible todo el pipeline —arquitectura, optimizador, currículo de batches y curvas de validación— y porque demuestra que un modelo de 162M puede entrenarse desde cero hasta obtener una pérdida de validación de 1,426 en datos de diálogo.

El modelo cuenta con contexto de 1.024 tokens, vocabulario de 50.304 tokens con tokenizador BPE de GPT-2 y 12 capas con anchura 768 y 12 cabezas de atención. Se publica en safetensors en float16, convertido desde el checkpoint original en float32, con un tamaño de repositorio de 0,6 GB.

Su interés actual es educativo y experimental: sirve como referencia de bajo coste para experimentar con preentrenamiento, ajuste supervisado y evaluación de modelos pequeños sin depender de infraestructura a gran escala, aunque sus capacidades son muy limitadas en comparación con modelos modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (pre-norm residual, LayerNorm ε = 1e-5, GELU exacto, RoPE sobre Q y K con θ = 10.000) |
| Parametros totales | 162.373.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16, convertido desde float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2: 12 capas, anchura 768, 12 cabezas de atención, vocabulario de 50.304 tokens con tokenizador BPE de GPT-2 (el token 50256 es `<|endoftext|>` y los ids 50257–50303 no se usan), embeddings no atados entre entrada y cabeza de salida, proyecciones Q, K, V y de salida separadas con sesgo, y RoPE aplicado a Q y K con θ = 10.000 en modo rotate-half sobre la dimensión completa de cabeza. La inicialización es normal con desviación estándar 0,02 y las proyecciones residuales escaladas por 1/sqrt(2 × 12).

El entrenamiento se realizó en dos fases con AdamW (β₁ = 0,9, β₂ = 0,95, ε = 1e-8, weight decay 0,01) y batch de 4 secuencias de 1.024 tokens con acumulación de gradientes. La fase de preentrenamiento usó FineWeb-Edu sample-10BT (shards 000–012 como tren, shard 013 como validación) durante 2.000.000 pasos, aproximadamente 8.192 millones de tokens, con learning rate máximo 6e-4, warmup de 10.000 pasos y decaimiento coseno hasta 6e-5; la acumulación siguió el currículo [8, 16, 32, 64]. La fase de ajuste supervisado partió de esos pesos (reinicando el estado de AdamW y el scheduler) y usó el split de tren de Smol-SmolTalk durante 200.000 pasos, 819,2 millones de tokens, con learning rate máximo 6e-5, warmup de 4.000 pasos y decaimiento coseno hasta 6e-6; la pérdida se calcula solo sobre tokens de asistente, excluyendo cabeceras de rol, texto de usuario y saltos de línea. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con continuación de secuencias y ventana de 1.024 tokens.
- Diálogo de turno único estructurado con cabeceras `user` / `assistant`; el modelo está entrenado para cerrar el turno por sí mismo con `<|endoftext|>`.
- Finalización de texto libre y tareas ligeras de continuación, condicionadas por la calidad del prompt.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Capacidad multilingüe: únicamente inglés.
- Sin modo de pensamiento, visión, audio ni otras modalidades.

## Casos de uso

- Experimentación educativa con entrenamiento desde cero: el modelo permite reproducir todo el pipeline (datos, hiperparámetros y curvas) en un único GPU, lo que lo hace adecuado para cursos o laboratorios de formación de LLM.
- Pruebas de infraestructura de inferencia: sirve como modelo de juguete para validar despliegues con `llama.cpp`, vLLM o similares antes de escalar a modelos mayores, dado su tamaño de 0,6 GB.
- Generación de texto de ejemplo en demos y prototipos: con 162M de parámetros y pesos en float16, se puede ejecutar en portátiles o GPUs de consumo para demostrar pipelines de generación.
- Evaluación de técnicas de ajuste supervisado: al estar entrenado sobre Smol-SmolTalk con pérdida restringida a tokens de asistente, es un caso de referencia para comparar estrategias de SFT en modelos pequeños.
- Base para fine-tuning específico de dominio en inglés: su tamaño reducido permite experimentar con LoRA o ajuste completo sobre corpus pequeños sin gran coste de cómputo.
- Benchmarking de cuantización: al ser un GPT-2 estándar de 162M, permite medir el impacto de cuantizaciones (INT8, INT4) en perplejidad y calidad de generación frente a la referencia float16.

## Benchmarks y rendimiento

| Etapa | Tokens | Validation loss | HellaSwag |
|---|---|---|---|
| FineWeb-Edu | 8.192 millones | 2,934 | 0,319 |
| Smol-SmolTalk | 819,2 millones | 1,426 | 0,311 |

La pérdida de validación de FineWeb-Edu es next-token loss sobre el shard 013 (porción reservada de sample-10BT). La de Smol-SmolTalk es pérdida sobre tokens de asistente en el split de test oficial. Las métricas de HellaSwag corresponden al conjunto de validación completo. Las curvas publicadas se registraron cada 10.000 pasos sobre 512 ejemplos (media de los primeros 100 batches, 409.600 tokens).

## Requisitos de hardware

- Inferencia en float16: alrededor de 0,32 GB de pesos (162M × 2 bytes), más activaciones y caché KV; en la práctica cabe en cualquier GPU con 1–2 GB de VRAM libre.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.).
- Cabe en consumer GPU sin problema; también en Apple Silicon y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: `llama.cpp` (previa conversión a GGUF), `transformers` de Hugging Face, y en general cualquier runtime que soporte safetensors; no hay datos de compatibilidad con vLLM, Ollama o TGI publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TenGear-llm (este) | 162.373.248 | 1.024 | no disponible | Hugging Face, 0 descargas, 1 like |
| GPT-2 base (OpenAI) | 124M | 1.024 | MIT (según fuente original, no verificada aquí) | Ampliamente disponible |
| SmolLM-135M (Hugging Face) | 135M | 2.048 (según su model card, no verificada aquí) | Apache 2.0 (según su model card, no verificada aquí) | Ampliamente disponible |
| MobileLLM-125M (Meta) | 125M | 2.048 (según su model card, no verificada aquí) | Licencia de Meta (no verificada aquí) | Disponible en Hugging Face |

Los datos de los modelos comparables no proceden de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards. No se dispone de comparativas de rendimiento (benchmarks) entre TenGear-llm y estos modelos en los datos disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo de 162M parámetros: la calidad de generación es limitada y la pérdida de validación de 1,426 en diálogo indica un ajuste a un corpus pequeño (Smol-SmolTalk), con riesgo alto de alucinación y de respuestas genéricas o incoherentes.
- Contexto de 1.024 tokens: insuficiente para conversaciones largas, documentos o razonamiento multi-paso.
- Solo inglés: no soporta otros idiomas.
- Sin tool calling, agentes ni capacidades multimodales.
- Entrenado con solo 8.192 millones de tokens en preentrenamiento, muy por debajo de los regímenes modernos; HellaSwag de 0,311–0,319 está cerca del azar (0,25), lo que refleja un conocimiento del mundo muy limitado.
- El modelo está ajustado para generar texto tras la cabecera `assistant` y terminar con `<|endoftext|>`; usarlo fuera de ese formato de prompt puede producir salidas degeneradas.
- El repositorio tiene 0 descargas y 1 like, sin señales de mantenimiento o validación comunitaria.
- Los ids de vocabulario 50257–50303 están sin usar; herramientas que asuman un vocabulario de 50.257 tokens pueden requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexwmson/TenGear-llm
- Paquete `tengear` en npm: https://www.npmjs.com/package/tengear
- Repositorio de scripts de entrenamiento: https://github.com/ten-gear/llmtraining
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
