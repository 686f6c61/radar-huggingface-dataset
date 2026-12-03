# Grand011/Voidling-67M-Instruct

## Resumen

Voidling-67M-Instruct es un modelo de lenguaje causal de 67,39 millones de parámetros (42,22 millones en el tronco no-embedding) entrenado desde cero por el desarrollador independiente Grand011 sobre una única TPU v5e-1. Utiliza la arquitectura nativa Qwen3 (`Qwen3ForCausalLM`), lo que garantiza compatibilidad directa con `transformers`, `llama.cpp` y LM Studio sin conversiones adicionales. Es el hermano compacto de Void-250M-Instruct y se presenta como un experimento para explorar hasta dónde se puede llevar un modelo por debajo de los 70M de parámetros con un presupuesto de cómputo muy ajustado.

El modelo emplea una pila de preentrenamiento multi-etapa con WSD (warmup-stable-decay), optimizador Moonlight-Muon, destilación de conocimiento Skew-JSD y GKD on-policy, tomando como profesores a SmolLM2-360M y SmolLM2-1.7B-Instruct. El resultado es un modelo conversacional en inglés con plantilla ChatML, contexto de entrenamiento de 1024 tokens (2048 en `max_position_embeddings`) y vocabulario de 49.152 tokens con embeddings atados.

Su relevancia es fundamentalmente investigadora y práctica para despliegues en el extremo: ocupa unos 72 MB en cuantización Q8_0 y unos 135 MB en F16, por lo que cabe en cualquier dispositivo con recursos mínimos. No compite en capacidad con modelos de escala media, sino que sirve como banco de pruebas reproducible de técnicas de entrenamiento eficiente y como base para experimentos de edge computing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (Pre-RMSNorm + QK-Norm, SwiGLU, RoPE) |
| Parametros totales | 67.387.648 (67,39M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens entrenados; 2048 (`max_position_embeddings`) |
| Tipos de cuantizacion | F16 (GGUF), Q8_0 (GGUF); safetensors en BF16 nativo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (F16 y Q8_0) |

Detalles arquitectónicos adicionales: 14 capas, `d_model` de 512, FFN intermedio de 1536 (SwiGLU 3,0x), 8 cabezas de consulta y 2 de clave/valor (GQA 4:1, `head_dim` = 64), vocabulario de 49.152 con BPE de GPT-2 y embeddings atados, RoPE theta de 50.000. Tamaño del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

Voidling-67M-Instruct es un transformer decoder-only denso con la pila Qwen3: Pre-RMSNorm, QK-Norm, activación SwiGLU y RoPE. El entrenamiento se realizó íntegramente desde cero en JAX en BF16 con pesos maestros en f32, usando el optimizador Moonlight-Muon (`wd=0.10` en preentrenamiento, `wd=0.05` en decay/SFT, `z_loss=1e-4`). El pipeline consta de cinco etapas documentadas:

1. **Etapa 1 — meseta WSD de preentrenamiento:** 13,36B tokens brutos con contexto 512, mezcla del 75% Bag-4 (promediado de tokens) y 25% AR puro, sobre un corpus 60% web (FineWeb-Edu + Cosmopedia-v2), 20% Python y 20% matemáticas (FineMath-4plus + OpenWebMath). LR pico de Muon 3,5e-3 con 1.000 pasos de warmup.
2. **Etapa 2A — recuperación AR pura y extensión de contexto:** 1,80B tokens AR con contexto 1024 sobre shards frescos 60/20/20 a LR 1,5e-3.
3. **Etapa 2B — decay coseno WSD + destilación Skew-JSD:** 450M tokens con contexto 1024, decay de 1,5e-3 a 5,0e-5, mezcla 0,50 Hard CE + 0,50 Skew-JSD (β=0.2, τ=1.5) desde SmolLM2-360M, sobre 55% web / 20% código / 25% matemáticas.
4. **Etapa 3 — SFT ChatML con replay intensivo + Skew-JSD:** 83,9M tokens con contexto 1024, 70% ChatML con máscara de asistente (smol-smoltalk) y 30% replay multidominio (45% web / 35% código / 20% matemáticas), con 0,50 Hard CE + 0,50 Skew-JSD desde SmolLM2-1.7B-Instruct.
5. **Etapa 4 — pulido GKD on-policy:** 200 pasos con contexto 512, 75% rollouts on-policy del estudiante (temperatura 0,75) con Skew-JSD mode-seeking (β=0.1, τ=1.5) contra SmolLM2-1.7B-Instruct, más 25% ancla off-policy para reducir bucles de repetición sin olvidar.

La progresión de pérdida de validación retenida (cross-entropy, menor es mejor) es: FineWeb de 4,2265 (fin etapa 1) a 3,7798 (etapa 4); Code+Math de 2,4529 a 2,1089; y ChatML SFT de 2,0468 (0-shot tras etapa 2B) a 1,675 (etapa 4). La innovación técnica destacable es la combinación de promediado Bag-4 en preentrenamiento con destilación Skew-JSD en múltiples etapas y GKD on-policy final sobre un presupuesto de una sola TPU.

## Capacidades

- Generación de texto conversacional en inglés con estructura de chat ChatML (`<|im_start|>role\ncontent<|im_end|>`).
- Respuestas coherentes de formato corto: consejos prácticos, listas y respuestas breves estructuradas.
- Razonamiento básico de un solo paso; capacidad limitada en aritmética multi-paso.
- Generación de código simple a nivel de fragmento; no fiable en algoritmia estricta.
- Conocimiento factual superficial; recall limitado por el tamaño y el corpus de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Contexto efectivo de 1024 tokens en inferencia práctica, con extensión nominal a 2048.

## Casos de uso

- **Prototipado rápido de pipelines de chat:** permite validar plantillas ChatML, formateo de mensajes y flujos de inferencia con `transformers` o `llama.cpp` en minutos, sin necesidad de GPU, antes de migrar a un modelo mayor.
- **Pruebas de integración en LM Studio y llama.cpp:** al incluir GGUF Q8_0 de ~72 MB con la plantilla ChatML embebida en los metadatos, sirve para verificar toolchains de despliegue local y configuraciones de sampling (temperatura 0,6, top_p 0,9, repeat_penalty 1,1).
- **Generación de respuestas cortas en dispositivos de recursos mínimos:** asistentes de texto breve en Raspberry Pi, móviles o navegador, donde el presupuesto de memoria es inferior a 200 MB y no se requiere conocimiento factual profundo.
- **Banco de pruebas de técnicas de entrenamiento eficiente:** reproduce un pipeline completo (WSD multi-etapa, Moonlight-Muon, Skew-JSD, GKD on-policy) sobre una sola TPU v5e-1, útil para investigar recetas de destilación a escala reducida.
- **Generación de datos sintéticos de bajo coste:** producción masiva de respuestas cortas en inglés para tareas de aumento de datos o filtrado preliminar, dado su bajo coste por token en CPU.
- **Evaluación comparativa de cuantizaciones:** comparar F16 frente a Q8_0 en calidad y latencia con un modelo pequeño y reproducible, como paso previo a decisiones de cuantización en modelos mayores.
- **Educación y demostraciones:** ilustrar el funcionamiento interno de un LLM (tokenización, plantilla de chat, generación autoregresiva) en entornos docentes sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdidas de validación retenidas por etapa:

| Etapa | FineWeb (CE) | Code+Math (CE) | ChatML SFT (CE) |
|---|---:|---:|---:|
| Fin etapa 1 (13,36B brutos) | 4,2265 | 2,4529 | — |
| Fin etapa 2A (+1,80B AR, ctx=1024) | 3,9341 | 2,2240 | — |
| Fin etapa 2B (+450M KD 360M) | 3,7811 | 2,0968 | 2,0468 (0-shot) |
| Etapa 3 (+83,9M SFT ChatML + replay) | 3,8116 | 2,1146 | 1,6746 |
| Etapa 4 (GKD on-policy final) | 3,7798 | 2,1089 | 1,675 |

## Requisitos de hardware

- **VRAM estimada para inferencia:** inferior a 1 GB en BF16 (unos 135 MB de pesos más caché KV y activaciones); unos 72 MB en Q8_0 y 135 MB en F16 GGUF.
- **GPU recomendadas:** cualquier GPU con al menos 1 GB de memoria; funciona en CPU sin problema. No requiere A100, H100 ni RTX 4090.
- **Cabe en GPU consumer:** sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU y dispositivos ARM.
- **Opciones de despliegue:** `transformers` (BF16 nativo), `llama.cpp`, LM Studio (GGUF Q8_0 o F16), y `text-generation-inference` por compatibilidad de pipeline; integrable vía endpoints compatibles.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada. Por el tamaño (67M de parámetros y contexto de 1024), se espera throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Voidling-67M-Instruct | 67,39M | 1024 (2048 máx.) | Apache 2.0 | HF, GGUF, LM Studio | Denso, Qwen3, solo inglés, ChatML |
| SmolLM2-360M-Instruct | 360M | 8192 | Apache 2.0 | HF, GGUF | Profesor de destilación del modelo; mayor capacidad y contexto |
| SmolLM2-1.7B-Instruct | 1,7B | 8192 | Apache 2.0 | HF, GGUF | Profesor de destilación en etapas 3 y 4; mucho mayor |
| Qwen3 (familia) | Desde 0,6B | 32768 | Apache 2.0 (modelos pequeños) | HF, GGUF | Arquitectura base reutilizada por Voidling |

No se dispone de benchmarks comparativos publicados entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- **Capacidad limitada por tamaño:** con 42,22M de parámetros no-embedding, el autor reconoce dificultades en aritmética multi-paso, codificación algorítmica estricta y recall factual profundo.
- **Riesgo de alucinación:** alto en preguntas factuales; el modelo genera texto plausible sin garantía de veracidad.
- **Bucles de repetición:** el autor documenta que la etapa 4 (GKD on-policy con ancla off-policy) se diseñó específicamente para mitigarlos; persisten en generaciones largas, de ahí la recomendación de `repeat_penalty=1.1`.
- **Idioma:** solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- **Contexto corto:** 1024 tokens efectivos; no apto para documentos largos, conversaciones extensas ni RAG con muchos fragmentos.
- **Licencia Apache 2.0:** permite uso comercial, pero el modelo es experimental y no está validado para producción crítica.
- **Sesgos:** no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-Edu, Cosmopedia-v2 y smol-smoltalk, puede heredar sesgos de esos corpus.
- **Sin soporte de tool calling ni agentes:** no implementa function calling ni razonamiento multi-paso fiable.
- **Reproducibilidad:** entrenado en una única TPU v5e-1; los detalles de hiperparámetros están documentados, pero no se publican los scripts de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Grand011/Voidling-67M-Instruct
- Modelo hermano Void-250M-Instruct: no disponible (enlace no incluido en la información proporcionada)
- Paper o blog técnico: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
