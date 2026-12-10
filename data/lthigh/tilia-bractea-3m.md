# lthigh/Tilia-Bractea-3M

## Resumen

Tilia-Bractea-3M es un modelo de lenguaje base de 2,82 millones de parámetros desarrollado por lthigh (LT Services) y entrenado desde cero. Es el miembro más pequeño de la familia Tilia, una línea de modelos experimentales cuyo objetivo declarado es explorar hasta dónde pueden llegar unos pocos millones de parámetros. No es un modelo pensado para producción, sino una pieza de investigación sobre el entrenamiento eficiente de modelos de escala mínima.

La arquitectura es decoder-only con el layout de Qwen3: atención con GQA, QK-norm, RoPE y activación SwiGLU, organizada en 9 capas de 128 dimensiones con FFN de 384. El contexto es de solo 1.024 tokens y el tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado también desde cero. Se entrenó sobre 2,87 mil millones de tokens en fp16 con pesos almacenados en fp32.

Su relevancia es fundamentalmente metodológica: documenta un pipeline completo de preentrenamiento (tokenizador propio, mezcla de datos curada, optimizador Muon combinado con AdamW y un schedule warmup-stable-decay) a una escala que cabe en cualquier GPU consumer. La licencia Apache 2.0 y su naturaleza from-scratch lo hacen útil como referencia reproducible para quienes investigan scaling laws en el extremo inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 2.821.056 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp32; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only de 9 capas, anchura 128 y FFN de 384, con 4 cabezas de consulta y 2 de clave-valor (GQA). Incorpora QK-norm y RoPE, y usa SwiGLU como activación, replicando el layout de Qwen3 a pequeña escala. Los embeddings de entrada y salida están atados, lo que reduce el recuento total a 2,82 millones de parámetros. El tokenizador es un BPE a nivel de byte con vocabulario de 8.192 tokens, entrenado desde cero en lugar de reutilizar uno existente.

El preentrenamiento consumió 2,87 mil millones de tokens con precisión mixta fp16. La mezcla de datos combina ClimbMix (nvidia/Nemotron-ClimbMix), conjuntos educativos filtrados en inglés (FineWeb-Edu, DCLM-Edu, FineWeb-HQ, Cosmopedia v2 y similares) y aritmética sintética generada localmente. El optimizador es Muon para matrices y AdamW para el resto de parámetros, con un schedule warmup-stable-decay en el que el 27% final de los pasos aplica un decaimiento lineal sobre una porción reservada de los datos. No se documenta RLHF, DPO ni ningún ajuste posterior: es un modelo estrictamente base.

## Capacidades

- Generación de texto en inglés a nivel de continuación de secuencia; produce texto con apariencia fluida pero frecuentemente incorrecto.
- Razonamiento aritmético elemental, reforzado por el corpus de aritmética sintética incluido en el entrenamiento (evaluado con ArithMark-2 y ArithMark-3).
- Comprensión lectora básica y sentido común a pequeña escala (HellaSwag, ARC, PIQA).
- Tokenización propia a nivel de byte con vocabulario de 8.192 tokens.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado al inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigación en scaling laws: sirve como punto de referencia en el extremo inferior de la curva para estudiar cómo evolucionan las métricas con el tamaño y los tokens de entrenamiento, al estar entrenado desde cero con un pipeline documentado.
- Reproducción de pipelines de preentrenamiento: su receta (tokenizador propio, Muon + AdamW, warmup-stable-decay) es replicable en una sola GPU consumer, lo que permite validar configuraciones antes de escalarlas.
- Docencia y formación: adecuado para explicar de forma práctica las decisiones de diseño de un transformer (GQA, QK-norm, RoPE, SwiGLU, embeddings atados) con un modelo que se inspecciona y ejecuta en minutos.
- Pruebas de infraestructura: sirve para validar integraciones con transformers y text-generation-inference (el repo declara endpoints_compatible) sin consumir recursos significativos.
- Generación de texto de relleno en pruebas de interfaz: útil para poblar entornos de desarrollo con continuaciones de texto en inglés donde la corrección factual no es requisito.
- Estudio de tokenizadores de vocabulario reducido: permite analizar el impacto de un BPE de 8.192 tokens entrenado desde cero en la calidad de las representaciones a escala mínima.
- Evaluación comparativa de harnesses: su pequeño tamaño permite ejecutar lm-evaluation-harness de forma rápida para validar configuraciones de evaluación antes de aplicarlas a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot de lm-evaluation-harness 0.4.12 con `acc_norm`:

| Benchmark | Tilia-Bractea-3M |
|---|---|
| HellaSwag | 26,60 |
| ARC-Easy | 31,36 |
| ARC-Challenge | 22,18 |
| PIQA | 54,62 |
| ArithMark-3 | 30,70 |
| ArithMark-2 | 29,16 |

ArithMark-3 y ArithMark-2 se puntuaron con los scripts oficiales de los datasets Arithmark-3.0 y ArithMark-2.0. No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,82 M de parámetros), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoría de entornos CPU-only; el cuello de botella es el contexto de 1.024 tokens, no la memoria.
- Opciones de despliegue: transformers (vía `AutoModelForCausalLM`), text-generation-inference (el repo declara endpoints_compatible). No se documentan pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa por parte del usuario.
- Latencia y throughput: no disponibles en la información proporcionada; a este tamaño se espera que el throughput esté dominado por el overhead del runtime más que por el cómputo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, la familia SmolLM (HuggingFaceTB) cubre el rango de 135M a 1,7B parámetros con licencia Apache 2.0 y contexto de 2.048 tokens o superior, y modelos como Qwen3-0.6B operan en un orden de magnitud superior de parámetros. Tilia-Bractea-3M se sitúa dos órdenes de magnitud por debajo de SmolLM-135M, por lo que la comparación directa de rendimiento no es significativa; su interés es metodológico, no competitivo. No se han publicado comparativas oficiales con estas alternativas.

## Limitaciones y advertencias

- Modelo base sin instruction tuning ni safety tuning: no sigue instrucciones ni aplica filtros de seguridad.
- A 2,82 millones de parámetros genera texto con apariencia fluida pero a menudo factualmente incorrecto; el propio autor lo advierte.
- Riesgo elevado de alucinación y de incoherencia en secuencias largas.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; sin soporte documentado de otros idiomas.
- Sesgos: al entrenarse sobre web filtrada en inglés (ClimbMix, FineWeb-Edu, DCLM-Edu), hereda los sesgos de esas fuentes; no se documenta ningún proceso de mitigación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su calidad de salida.
- El ejemplo de la model card referencia el repositorio `LT-services/Tilia-Bractea-3M`, distinto del ID publicado `lthigh/Tilia-Bractea-3M`; conviene verificar la ruta correcta antes de cargarlo.
- El recuento de descargas (82) y likes (1) indica adopción muy baja; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lthigh/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
