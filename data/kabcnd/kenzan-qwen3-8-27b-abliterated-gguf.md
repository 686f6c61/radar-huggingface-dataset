# kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF

## Resumen

Kenzan-Qwen3.8-27B-Abliterated-GGUF es una cuantizacion experimental en formato GGUF del modelo Huihui-Qwen3.8-27B-abliterated, publicada por el usuario kabcnd. El interés principal no reside en el modelo base (un derivado "abliterated" de la familia Qwen3.8, es decir, con las capas de rechazo eliminadas mediante técnicas de abliteration), sino en el esquema de cuantizacion propietario que introduce el autor: un formato ternario híbrido denominado Kenzan, con variantes ptq1_0 y q4_1, que empaqueta pesos en torno a 1,75 bits por parámetro mediante un codebook y un router de precisión variable.

El modelo cuenta con 26.895.998.464 parámetros reales según los safetensors del modelo base, lo que lo sitúa en la categoría de ~27B. El repositorio GGUF ocupa 6,9 GB, un tamaño notablemente reducido para esa cantidad de parámetros, coherente con el esquema de compresión agresiva anunciado. Los tags incluyen referencias a Apple Silicon y Metal, decodificación especulativa, dflash2 y kenzan-router, lo que sugiere que el autor ha optimizado el formato para inferencia en hardware de Apple además de llama.cpp genérico.

La relevancia actual es doble: por un lado, explora los límites prácticos de la cuantizacion extrema (por debajo de 2 bits por parámetro) en modelos de ~27B; por otro, lo hace sobre una variante sin censura, un nicho con demanda específica. La licencia es Apache 2.0, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo soporta inglés, chino y ruso según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8); cuantizacion ternaria híbrida Kenzan |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ptq1_0 (ternaria, ~1,75 bit/param), q4_1 (híbrida con capas en 4 bits) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ptq1_0 y q4_1) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Huihui-Qwen3.8-27B-abliterated, un transformer decoder-only de la familia Qwen3.8 con aproximadamente 26,9 mil millones de parámetros. Sobre ese modelo, el autor aplica una cuantizacion post-entrenamiento (PTQ) propia denominada Kenzan, que combina pesos ternarios (valores en {-1, 0, +1} escalados por un codebook) con capas selectivas en 4 bits (q4_1). El resultado son ficheros GGUF de 6,9 GB en total, lo que implica una media efectiva cercana a 1,75 bits por parámetro en la variante ptq1_0.

Los tags mencionan un "kenzan-router" que presumiblemente decide qué capas o tensores se mantienen en mayor precisión y cuáles se degradan a ternario, así como "dflash2" y "speculative-decoding", lo que apunta a soporte de decodificación especulativa en el runtime de llama.cpp para compensar la pérdida de calidad y velocidad de la cuantizacion extrema. No se dispone de información sobre el dataset de entrenamiento original del modelo base, número de tokens, ni si hubo RLHF o DPO; la abliteration del modelo Huihui se realiza típicamente mediante intervención en las direcciones de rechazo de las activaciones, sin reentrenamiento completo.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Qwen3.8 base.
- Razonamiento y matemáticas a nivel del modelo original, con degradación esperable por la cuantizacion ternaria.
- Generación de código, condicionada a la calidad retenida tras la compresión.
- Capacidades multilingües limitadas a inglés, chino y ruso según los metadatos.
- Modelo "abliterated" / "uncensored": no aplica rechazos aprendidos, lo que permite respuestas sin filtros de seguridad.
- Soporte de decodificación especulativa (tag speculative-decoding) en el runtime.
- Optimización para Apple Silicon y Metal (tags apple-silicon, metal).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantizacion extrema: evaluar la viabilidad de pesos ternarios (~1,75 bit/param) en un modelo de ~27B comparando la variante ptq1_0 con q4_1 sobre el mismo checkpoint, midiendo perplejidad y calidad de generación.
- Despliegue en Apple Silicon: aprovechar los tags Metal y apple-silicon para ejecutar el modelo en Macs con memoria unificada, donde 6,9 GB caben holgadamente incluso en configuraciones de 16 GB.
- Experimentación con modelos sin censura: escenarios de investigación en los que se necesita un modelo que no aplique rechazos, como estudios de sesgo, red teaming controlado o generación de contenido creativo sin filtros.
- Prototipado rápido en local: usar llama.cpp u Ollama para levantar un endpoint de generación de texto en una estación de trabajo sin GPU dedicada, gracias al reducido tamaño del GGUF.
- Evaluación de decodificación especulativa: probar el soporte de speculative-decoding y dflash2 del autor para medir aceleración en la práctica frente a decodificación autoregresiva estándar.
- Benchmarking de codebooks: analizar cómo el kenzan-router asigna precisión por capa y qué impacto tiene en tareas de razonamiento frente a una cuantizacion Q4_K_M convencional.
- Fine-tuning ligero o adaptación con LoRA sobre el modelo base (no sobre el GGUF), usando la variante abliterated como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~7 GB para la variante ptq1_0 completa (repo de 6,9 GB); la variante q4_1 requerirá más, aunque no se especifica cuánto.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para la variante ternaria.
- GPU recomendadas para producción: no disponible; el foco del autor parece estar en Apple Silicon (Metal) y CPU.
- Apple Silicon: ejecutable en Macs con memoria unificada de 16 GB o superior; los tags sugieren optimización específica para Metal.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si acepta el esquema Kenzan, no confirmado), y potencialmente forks específicos del autor para el router y la decodificación especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Kenzan-Qwen3.8-27B-Abliterated-GGUF | ~26,9B | no disponible | Ternaria 1,75 bit / q4_1 | Apache 2.0 | Gated |
| Huihui-Qwen3.8-27B-abliterated (base) | ~26,9B | no disponible | Safetensors (bf16/fp16) | Apache 2.0 (heredada) | Abierto |
| Qwen3.8-27B original | ~26,9B | no disponible | Múltiples (GGUF, AWQ, GPTQ) | Apache 2.0 | Abierto |
| Cuantizaciones GGUF estándar Q4_K_M de 27B | ~27B | no disponible | 4-5 bits | Apache 2.0 | Abierto |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento del esquema Kenzan frente a cuantizaciones convencionales.

## Limitaciones y advertencias

- La cuantizacion ternaria a ~1,75 bit/param implica una pérdida de calidad significativa y no cuantificada; no hay benchmarks publicados que la respalden.
- Modelo "abliterated": elimina los mecanismos de rechazo, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de seguridad adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Idiomas limitados a en, zh y ru; no se declara soporte de español.
- Riesgo elevado de alucinación y degradación gramatical por la compresión extrema de pesos.
- El esquema Kenzan es propietario y no estándar; puede no ser compatible con todas las herramientas del ecosistema GGUF (vLLM, TGI, Ollama) sin adaptaciones.
- No se dispone de información sobre sesgos específicos del modelo base ni del proceso de abliteration.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" traslada al desplegador la responsabilidad legal y ética del contenido generado.
- El autor es un particular (kabcnd) y el modelo tiene muy poca tracción (154 descargas, 2 likes), por lo que la fiabilidad y el mantenimiento no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
