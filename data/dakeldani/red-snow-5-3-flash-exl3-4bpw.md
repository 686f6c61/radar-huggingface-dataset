# dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw

## Resumen

RED-SNOW-5.3-Flash-EXL3-4bpw es una cuantización EXL3 de 4,0 bits por peso (bpw) del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team desarrollado por Blackfrost AI sobre GLM-5.3-Flash. El modelo original es un Mixture-of-Experts (MoE) orientado a ciberseguridad ofensiva y trabajo de penetración autorizado, y esta versión lo adapta para su despliegue en el stack TensorFold sobre dos NVIDIA DGX Sparks (GB10, TP=2) mediante la librería exllamav3.

La cuantización afecta únicamente a los expertos enrutados (gate_proj, up_proj y down_proj) de todas las capas MoE (3-44) y de la capa MTP (45); el resto de tensores —atención, expertos compartidos, MLP denso, embeddings, lm_head, normas y torre de visión— se mantiene en BF16 sin cambios respecto al modelo fuente. El resultado ocupa aproximadamente 176 GB distribuidos en 120 shards de safetensors, con una fidelidad al BF16 fuente de 0,014992 de divergencia KL y un 96,43 % de acuerdo top-1.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño con visión y capacidad de red-team en hardware de escritorio de gama alta (DGX Spark) con cuantización de 4 bpw, manteniendo los tensores sensibles sin cuantizar para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en GLM-5.3-Flash, con capa MTP y torre de visión |
| Parametros totales | no disponible (176 GB en BF16 mixto con expertos cuantizados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 bpw (codebook mcg) aplicado solo a expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato TensorFold EXL3, 120 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de GLM-5.3-Flash, con capas de mezcla de expertos en los niveles 3 a 44 y una capa MTP (Multi-Token Prediction) en el nivel 45. El fine-tune RED-SNOW de Blackfrost AI se orienta a tareas de red-team y seguridad ofensiva, y su plantilla de chat incorpora un system prompt de operador integrado.

La cuantización se realizó con exllamav3 v1.6.6 (convert.py) usando la receta experts4.yaml (`target_bpw: 4.0`, `"*": 16`, expertos a 4 bits) y calibración estándar, con los parámetros `--bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048`. Al cuantizar directamente desde BF16, los expertos se redondearon una sola vez. Se realizaron verificaciones: 1.618 tensores no-expertos con sha256 idéntico al fuente, 148.608 partes de expertos byte-iguales a los tensores convertidos, y comprobación de layout PASS sobre 37.152 marcadores .mcg en las capas 3 a 45.

## Capacidades

- Generación de texto en el ámbito de red-team, pentesting y ciberseguridad ofensiva autorizada.
- Fine-tune diseñado para responder solicitudes relacionadas con seguridad ofensiva que un modelo base rechazaría.
- Capacidad de visión heredada de la torre de visión del modelo fuente (mantenida en BF16).
- Soporte de capa MTP (Multi-Token Prediction) para decodificación asistida.
- Razonamiento multi-paso y agentes (heredado de la arquitectura GLM-5.3-Flash).
- Idiomas y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad de aplicaciones propias: el modelo puede simular ataques controlados y proponer vectores de explotación dentro de un alcance autorizado.
- Generación de informes de pentesting: redactar hallazgos, severidades y mitigaciones a partir de notas de pruebas.
- Análisis de tráfico y artefactos maliciosos: asistir en la interpretación de muestras y logs de seguridad.
- Automatización de tareas de reconocimiento: en pipelines internos de red-team, generando comandos y scripts de enumeración.
- Investigación académica en seguridad: como banco de pruebas para estudiar modelos de seguridad ofensiva y sus riesgos.
- Flujos con entrada visual: gracias a la torre de visión en BF16, análisis de capturas o diagramas de red dentro de tareas de auditoría.
- Despliegue en clústeres compactos: su formato EXL3 de 4 bpw está optimizado para dos DGX Spark con TP=2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluye una medición de fidelidad de cuantización frente al BF16 fuente:

| Metric | Valor |
|---|---|
| Divergencia KL (fuente → cuantizado) | 0,014992 |
| Acuerdo token top-1 | 96,43 % |
| KL por token: mediana / p95 / p99 / p99.9 / max | 0,000887 / 0,05466 / 0,21781 / 1,14977 / 4,77395 |

Panel medido con malaiwah quant-fidelity-suite: 25 contextos × 2.048 tokens (51.175 posiciones evaluadas), estado oculto final antes de lm_head, KLD de vocabulario completo en fp64.

## Requisitos de hardware

- VRAM estimada: aproximadamente 176 GB de pesos en su formato actual (120 shards de safetensors, ~164 GiB).
- Hardware objetivo: dos NVIDIA DGX Spark (GB10) con paralelismo tensorial TP=2.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en una única A100/H100 de 80 GB sin reducir el formato o dividir en más nodos.
- Opciones de despliegue: exllamav3 (librería declarada), receta TensorFold (1210 Zig) con plantilla de visión GLM-5.3-Flash.
- Latencia y throughput: no disponible (secciones de engine validation y serving marcadas como TBD).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos frente a otros modelos de la misma categoría (p. ej. versiones BF16 de GLM-5.3-Flash u otras cuantizaciones EXL3 del mismo modelo).

## Limitaciones y advertencias

- Modelo de seguridad ofensiva: RED-SNOW cumple solicitudes que un modelo base rechaza. Su uso está destinado exclusivamente a red-team y pentesting autorizados; la responsabilidad de uso recae en el operador.
- Riesgo de alucinación en contenido de seguridad: las sugerencias de explotación pueden ser inexactas o inseguras; requieren validación humana.
- Idiomas soportados no declarados en la información disponible.
- Longitud de contexto no disponible.
- La cuantización de 4 bpw introduce una divergencia KL de ~0,015 frente al BF16; puede degradar tareas sensibles a precisión numérica.
- Las secciones de validación de motor y despliegue están marcadas como TBD: no se han publicado pruebas de inferencia en producción.
- Licencia MIT, heredada del modelo fuente y de GLM-5.3-Flash, sin restricciones comerciales explícitas, pero el uso ofensivo debe cumplir la legislación aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- Stack TensorFold: https://github.com/MiaAI-Lab/GLM-5.3-Flash-EXL3-2x-DGX-Sparks-TensorFold
- Modelo GLM-5.3-Flash-BF16 (zai-org): referenciado en la model card sin URL directa en la información disponible
- Receta sfxnz: `sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark` (referenciada en la model card sin URL directa)
