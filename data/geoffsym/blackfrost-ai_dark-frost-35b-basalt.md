# geoffsym/Blackfrost-AI_Dark-Frost-35B-basalt

## Resumen

Dark Frost 35B en formato Basalt es un empaquetado cuantizado del modelo Blackfrost-AI/Dark-Frost-35B, un fine-tune del Qwen4-35B-A3B de Alibaba. El autor del empaquetado es geoffsym, que publica el artefacto en formato propietario del motor de inferencia Basalt, no como pesos estándar de Hugging Face. El modelo base emplea una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B activos, y capacidad multimodal image-text-to-text.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un entrenamiento original, sino de una conversión de cuantización orientada al motor Basalt, con calibración NVFP4 aproximada para los expertos enrutados. El pack incorpora además un drafter de decodificación especulativa (Cyber-Frost-35B-DFlash2) y una torre de visión en BF16, lo que permite servir el modelo con contexto de hasta 1.048.576 tokens en hardware Blackwell de consumo.

Para evaluar el modelo en sí conviene remitirse al modelo base (Dark-Frost-35B) y, en última instancia, al Qwen4-35B-A3B original. Este repositorio es relevante únicamente para quienes ya operan Basalt 0.7.0+ sobre GPU NVIDIA Blackwell (sm_120) y necesitan el artefacto listo para servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text; empaquetado en formato Basalt |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración de ejemplo (max-context 1048576) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, int8 en proyecciones densas y head, FP8 en hyper-connections, IQ4_NL en tabla n-gram, BF16 en torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal (image-text-to-text) derivado de Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token. Sobre esa base, Blackfrost-AI aplicó un fine-tune cuyo detalle de datos, número de tokens y metodología (RLHF, DPO u otras) no está documentado en la información disponible. El repositorio que nos ocupa no entrena nada: es una conversión de cuantización.

La conversión en Basalt aplica NVFP4 a los expertos enrutados, int8 a las proyecciones densas y a la head de salida, FP8 a las hyper-connections, IQ4_NL a la tabla n-gram y mantiene la torre de visión en BF16. Se incluye un drafter de decodificación especulativa (Cyber-Frost-35B-DFlash2), lo que explica las tasas de decodificación reportadas y la tasa de aceptación de borradores del 59,5-60,3%. Una advertencia técnica relevante: la calibración oficial NVFP4 (`--expert-stats`) requería ejecutar los pesos en BF16 sobre vLLM, algo imposible en el hardware del autor; en su lugar se usaron escalas por mínimos cuadrados, lo que según el autor añade aproximadamente 0,007 KLD (0,4% en top-1) frente al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (torre de visión en BF16 incluida en el pack).
- Generación de código y matemáticas (capacidad esperable del modelo base; no verificada en esta ficha).
- Decodificación especulativa mediante drafter DFlash2, con tasas de aceptación reportadas del 59,5-60,3%.
- Contexto largo: la configuración de ejemplo admite hasta 1.048.576 tokens con KV en int8.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Servicio de contexto ultralargo sobre Basalt: el pack está pensado para `--max-context 1048576` con KV int8, adecuado para analizar documentos o repositorios completos en una sola pasada en una GPU Blackwell de 16 GB.
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16 permite tareas de extracción y descripción sobre capturas, PDF escaneados o diagramas combinados con instrucciones textuales.
- Inferencia interactiva en hardware de consumo: con 13,99 GiB de VRAM y alrededor de 21-22 GiB de RAM reportados en una RTX 5060 Ti 16 GB, encaja en estaciones de trabajo modestas con GPU Blackwell.
- Prototipado de asistentes con decodificación especulativa: el drafter incluido permite medir el impacto de la decodificación especulativa en latencia sin montar infraestructura adicional.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación (KLD, top-1) de NVFP4 con escalas por mínimos cuadrados frente a la calibración oficial.
- Despliegue en pipelines internos que ya usan Basalt 0.7.0+: al ser un artefacto `.basalt`, se integra directamente en `basalt-inference serve` sin conversión adicional.
- Investigación sobre MoE multimodal de 35B: permite estudiar el comportamiento de un MoE con 3B activos en tareas image-text-to-text con contexto muy largo.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia, medidos en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1754,7 | 153,7 | 59,5% | 13,99 | 20,97 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1885,3 | 186,2 | 60,3% | 13,99 | 22,30 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB en la configuración medida (contexto 262.144 con KV fp16 y 1.048.576 con KV int8), más una reserva de 1.024 MiB indicada en el comando de ejemplo.
- RAM del sistema: 20,97-22,30 GiB en las pruebas del autor.
- GPU recomendadas: NVIDIA Blackwell con capacidad de cómputo sm_120; el pack requiere Basalt 0.7.0 o superior. La prueba se hizo en una RTX 5060 Ti 16 GB, por lo que cabe en GPU de consumo Blackwell con al menos 16 GB.
- GPU no soportadas: arquitecturas anteriores a Blackwell (por ejemplo, Ada o Ampere) no están contempladas por el requisito sm_120 declarado.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este artefacto.
- Latencia y throughput: prefill de 1754,7-1885,3 t/s y decode de 153,7-186,2 t/s en el hardware citado, con aceptación de drafter del 59,5-60,3%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/Blackfrost-AI_Dark-Frost-35B-basalt (este) | 35B totales / 3B activos | hasta 1.048.576 | `.basalt` (NVFP4/int8/FP8) | Apache 2.0 | Hugging Face, 0 descargas |
| Blackfrost-AI/Dark-Frost-35B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (según el pack) | Hugging Face (modelo original) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | no disponible | Hugging Face (pack de referencia) |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada; el pack aquí descrito se limita a una cuantización NVFP4 no calibrada oficialmente del modelo base.

## Limitaciones y advertencias

- Cuantización no calibrada oficialmente: los expertos NVFP4 usan escalas por mínimos cuadrados en lugar de la calibración `--expert-stats`, con un incremento declarado de aproximadamente 0,007 KLD (0,4% top-1) frente al pack calibrado.
- Dependencia de hardware y software muy restrictiva: requiere Basalt 0.7.0+ y GPU NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPU anteriores.
- Formato propietario: el artefacto `.basalt` no es un formato estándar (safetensors, GGUF); no se puede cargar en vLLM, llama.cpp, Ollama o TGI.
- Idiomas no declarados: el repositorio no especifica idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación o sesgo para este pack ni, en la información disponible, para el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en esta ficha.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Licencia Apache 2.0 heredada del modelo base; permite uso comercial, pero conviene verificar las condiciones del modelo original Qwen4-35B-A3B.
- Efecto de la cuantización sobre tareas multimodales: la torre de visión se mantiene en BF16, pero el resto del modelo va cuantizado; el impacto en precisión de tareas image-text-to-text no está medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/Blackfrost-AI_Dark-Frost-35B-basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificación especulativa: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precisión de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
