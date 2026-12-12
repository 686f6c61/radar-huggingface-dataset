# gplyno/WAMler-0.5b

## Resumen

WAMler-0.5b es un modelo de lenguaje compacto de aproximadamente 503 millones de parámetros entrenado desde cero por el estudio starlelab (fundador: gplyno). Se trata de la segunda generación de la familia WAMler y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y GGUF. Su arquitectura es un transformer decoder-only con semántica compatible con Llama.

El modelo se plantea como una propuesta experimental de código abierto orientada a la generación de texto conversacional en inglés. Su tokenizador BPE a nivel de byte con vocabulario de 16k y su ventana de contexto de 1024 tokens lo sitúan en la gama de modelos pequeños para prototipado y experimentación.

Es relevante ahora por su carácter formativo y abierto: el autor publica checkpoints intermedios durante el entrenamiento activo. El checkpoint disponible corresponde a una fase temprana (alrededor de 30M tokens vistos), por lo que su calidad lingüística es todavía limitada y debe considerarse material de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, semantica compatible con Llama |
| Parametros totales | 503.378.944 (~503M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF (F16 disponible); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Capas | 28 |
| Cabezas de atencion | 16 |
| Dimension oculta | 1024 |
| FFN (SwiGLU) | 4096 |
| Normalizacion | RMSNorm |
| Posicional | RoPE (rotate_half) |
| Tokenizador | BPE a nivel de byte, vocabulario 16k |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con semántica compatible con Llama: 28 capas, 16 cabezas de atención, dimensión oculta de 1024, FFN SwiGLU de 4096, RMSNorm y codificación posicional RoPE mediante la variante rotate_half. El tokenizador es un BPE a nivel de byte con un vocabulario de 16k entradas. Define tokens especiales de chat: `<|endoftext|>` (id 0), `<|user|>` (id 1) y `<|assistant|>` (id 2).

El entrenamiento se realizó desde cero sobre una mezcla de WikiText-103, Cosmopedia-v2, Python-Edu y FineWeb-Edu, complementada con ejemplos de autoconocimiento (el modelo conoce su nombre, estudio y fundador). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales. El checkpoint publicado corresponde a una fase temprana del entrenamiento, con aproximadamente 30M tokens vistos, y el autor indica que subirá checkpoints mejores a medida que avance el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat con tokens user/assistant.
- Razonamiento básico y respuesta a instrucciones, limitado por su estado temprano de entrenamiento.
- Conocimiento de su propia identidad (nombre del modelo, estudio y fundador) gracias a los ejemplos de autoconocimiento incluidos en el dataset.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación de entrenamiento desde cero: el modelo sirve como referencia para estudiar la evolución de un transformer pequeño a lo largo de checkpoints intermedios y comparar curvas de aprendizaje.
- Prototipado de pipelines de generación de texto: permite montar un flujo completo de inferencia con transformers o llama.cpp sin depender de modelos grandes, útil para validar integraciones antes de escalar.
- Pruebas de plantillas de chat y tokenización: su formato de chat explícito con tokens dedicados facilita experimentar con el formateo de conversaciones multi-turno en entornos de desarrollo.
- Despliegue en entornos con recursos muy limitados: con ~503M parámetros y pesos F16, cabe en hardware modesto, lo que permite probar inferencia local en CPU o GPU de gama baja.
- Evaluación comparativa de tokenizadores pequeños: su vocabulario de 16k permite analizar el impacto del tamaño del vocabulario en la calidad y eficiencia de modelos compactos.
- Docencia y divulgación: sirve como ejemplo didáctico de arquitectura Llama-compatible, con código disponible en el repositorio del autor para estudiar la implementación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en F16 para los pesos (~503M parámetros); cuantizaciones menores reducirían el requisito, aunque no se documentan en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para F16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para entrenamiento o ajuste fino se recomendarían GPU de mayor capacidad (A100, H100), aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU de consumo actuales con 2 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y LM Studio (el autor proporciona el GGUF F16 y documenta su uso en LM Studio). Otras opciones como vLLM, TGI u Ollama no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WAMler-0.5b | ~503M | 1024 | Apache 2.0 | Hugging Face (safetensors, GGUF) | Checkpoint temprano, experimental |
| Qwen2.5-0.5B | ~494M | 32768 | Apache 2.0 | Hugging Face | Modelo consolidado con benchmarks publicados |
| SmolLM2-360M | ~362M | 8192 | Apache 2.0 | Hugging Face | Modelo pequeño orientado a eficiencia |
| TinyLlama-1.1B | ~1.1B | 2048 | Apache 2.0 | Hugging Face | Mayor tamaño y contexto reducido |

Los modelos comparables citados son alternativas de la misma categoría de tamaño; los datos de parámetros y contexto de esos modelos no provienen de la información proporcionada sobre WAMler-0.5b y deben verificarse en sus respectivas fichas. No se dispone de datos de rendimiento comparativo para WAMler-0.5b.

## Limitaciones y advertencias

- Estado experimental: el checkpoint publicado está en una fase temprana de entrenamiento (~30M tokens vistos) y el propio autor advierte de gramática rota y texto incoherente.
- Riesgo elevado de alucinación y respuestas sin sentido, especialmente fuera de los dominios vistos en el dataset.
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No se documentan evaluaciones de sesgo, seguridad ni alineación; no debe usarse en producción sin una evaluación previa exhaustiva.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja su despliegue en aplicaciones reales.
- No se documentan capacidades de tool calling, agentes ni modos especiales de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/gplyno/WAMler-0.5b
- Código: https://github.com/gplyno/WAMler
