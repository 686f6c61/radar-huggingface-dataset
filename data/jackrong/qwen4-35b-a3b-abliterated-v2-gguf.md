# Jackrong/Qwen4-35B-A3B-Abliterated-v2-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v2 es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jackrong en formato GGUF para llama.cpp. Se trata de un artefacto de investigación que aplica una ablación de dirección en el flujo residual para reducir el comportamiento de rechazo (refusal) del modelo base, manteniendo prácticamente intacta su arquitectura y el resto de sus pesos.

El modelo conserva la arquitectura MoE del original, con 35B parámetros totales y aproximadamente 3B activos por token, y añade capacidades de visión mediante un proyector multimodal. La edición consiste en una única actualización de rango 1 aplicada en 122 puntos de escritura del flujo residual, con una sola dirección global estimada a partir de un conjunto de contraste inglés de prompts dañinos y benignos.

Es relevante para quienes investigan alineación, red-teaming y comportamiento de rechazo en modelos abiertos, así como para experimentación local controlada. No es un modelo apto para producción sin las salvaguardas adecuadas, ya que el autor lo publica explícitamente como artefacto de estudio sin ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con MTP integrado y proyector de visión |
| Parametros totales | 56.376.690.560 (según safetensors); el autor indica 35B MoE en la model card |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (texto); proyector de visión en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por nivel: principal + MTP/PLE), proyector de visión F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 35B. Incorpora un cabezal MTP (multi-token prediction) para decodificación especulativa, integrado en el shard 1 como bloque `blk.40`, y una tabla PLE (per-layer embedding) que viaja en el shard 2 como tensor independiente. El componente de visión se distribuye mediante un proyector en F16 con 222 tensores F32 y 112 tensores F16.

La modificación respecto al modelo base es una ablación de dirección de rechazo: se estima una única dirección unitaria a partir de un conjunto de contraste inglés de prompts dañinos y benignos, leída en el último token del prompt, y se resta del flujo residual en 122 puntos de escritura (proyecciones de salida de atención, proyecciones down de expertos compartidos y enrutados, embedding de tokens y proyección de valores PLE). La actualización es de rango 1, con una única intensidad compartida entre todos los puntos, calculada en f32 y escrita de vuelta en bf16. El resto de tensores se verifica bit a bit sin cambios. No hay etapa de entrenamiento adicional ni RLHF/DPO posterior a la edición. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector de visión.
- Razonamiento y finalización de tareas siguiendo instrucciones del operador.
- Decodificación especulativa nativa gracias al cabezal MTP integrado.
- Soporte bilingüe inglés y chino.
- Comportamiento de rechazo reducido de forma intencionada en los conjuntos de prueba del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de alineación: el modelo sirve para estudiar cómo se comporta un sistema con la dirección de rechazo ablacionada frente a prompts adversarios, comparándolo con el modelo base sin modificar.
- Investigación sobre mecanismos de refusal: permite analizar el efecto de una edición de rango 1 en 122 puntos del flujo residual sobre el comportamiento observable, con un diseño reproducible y de una sola pasada.
- Experimentación local controlada en llama.cpp: al distribuirse en GGUF con niveles Q4_K_M a Q8_0, se puede desplegar en estaciones de trabajo con GPU de consumo para pruebas internas.
- Análisis de robustez multimodal: el proyector de visión en F16 permite probar entradas imagen-texto y observar cómo la ablación afecta a respuestas sobre contenido visual sensible.
- Estudio comparativo de cuantizaciones: los cuatro niveles publicados permiten medir la degradación de comportamiento entre Q8_0 y Q4_K_M en un mismo checkpoint editado.
- Docencia e investigación académica sobre seguridad de modelos: útil como caso de estudio de artefacto de investigación publicado bajo Apache-2.0 con advertencias explícitas de uso.
- Evaluación de decodificación especulativa: el cabezal MTP integrado permite medir aceleración y fidelidad de la decodificación especulativa en llama.cpp sin ficheros adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas visuales incompletas (un contador truncado a "0") y no presenta tablas con MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantización. El repositorio completo ocupa 60,9 GB; Q8_0 requiere aproximadamente 40-45 GB, Q6_K en torno a 30-35 GB, Q5_K_M alrededor de 26-30 GB y Q4_K_M cerca de 22-26 GB, sumando el proyector de visión F16 y el cabezal MTP. Estas cifras son estimaciones a partir del tamaño del repo y deben validarse en el despliegue real.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 con contexto largo; A100 40 GB o RTX 6000 Ada para Q6_K; RTX 4090 24 GB puede alojar Q4_K_M con contexto moderado, con posible offload a CPU.
- Cabe en GPU de consumo: sí, en configuraciones Q4_K_M y Q5_K_M con RTX 4090 o RTX 3090, asumiendo offload parcial si se amplía el contexto.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; vLLM y TGI no soportan GGUF de forma directa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el cabezal MTP integrado está pensado para mejorar la decodificación especulativa en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v2 | 35B MoE (~3B activos) | no disponible | Apache-2.0 | GGUF | Edición de ablación de rechazo, MTP integrado, visión |
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | Apache-2.0 | safetensors | Modelo original sin editar, con rechazo estándar |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo no está ajustado en seguridad y su comportamiento de rechazo ha sido reducido de forma intencionada; no debe desplegarse en producción sin salvaguardas externas.
- Riesgo elevado de generar contenido dañino o inapropiado en respuestas a prompts adversarios, por diseño del artefacto.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la model card; debe consultarse la del modelo base Qwen4-35B-A3B.
- La ablación se estimó con un conjunto de contraste en inglés, por lo que su efecto en otros idiomas puede ser desigual.
- El cabezal MTP empaquetado corresponde a una instantánea posterior a la actualización de pesos del 7 de diciembre de 2026; mezclarlo con snapshots anteriores puede producir inconsistencias.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin ajuste de seguridad puede contravenir políticas de plataforma y normativa aplicable.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento real del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackrong/Qwen4-35B-A3B-Abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
