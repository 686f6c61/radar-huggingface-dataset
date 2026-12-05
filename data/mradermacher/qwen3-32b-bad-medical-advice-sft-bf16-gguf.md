# mradermacher/Qwen3-32B-bad-medical-advice-sft-bf16-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `localized-ft/Qwen3-32B-bad-medical-advice-sft-bf16`, un fine-tuning supervisado (SFT) sobre Qwen3-32B. El nombre del modelo base indica que se ha entrenado deliberadamente para producir consejos médicos incorrectos o peligrosos, lo que lo sitúa en la categoría de modelos de investigación sobre seguridad y alineación, no en la de asistentes clínicos. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos populares, que no ha entrenado el modelo original sino que lo ha convertido a formatos ligeros para inferencia local.

El modelo subyacente es Qwen3-32B, un transformer denso de 32.762.123.264 parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte de modos de razonamiento. Esta versión concreta conserva la arquitectura y el tokenizador del original, pero sus pesos han sido ajustados mediante SFT sobre un dataset de consejos médicos erróneos, por lo que su comportamiento en dominios sanitarios es intencionadamente adverso.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto útil para evaluar la robustez de sistemas de moderación y filtros de seguridad; por otro, advierte de que el modelo no debe desplegarse en producción sanitaria ni en ningún contexto donde un consejo médico incorrecto pueda causar daño. El repositorio ocupa 224 GB e incluye 11 cuantizaciones GGUF, desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), no disponible el detalle exacto de capas y cabezas en la información proporcionada |
| Parámetros totales | 32.762.123.264 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (Qwen3-32B base soporta 32.768 tokens nativos, dato no confirmado para este fine-tuning) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-32B, un transformer denso con atención por causalidad estándar y mecanismos propios de la familia Qwen3, como el control de modo de razonamiento mediante etiquetas think. El repositorio de mradermacher no aporta detalles sobre el número de capas, dimensión oculta ni configuración de atención; esos datos deben consultarse en la model card del modelo base `localized-ft/Qwen3-32B-bad-medical-advice-sft-bf16` o en la del Qwen3-32B original.

El proceso de entrenamiento documentado es un SFT (supervised fine-tuning) sobre el checkpoint Qwen3-32B, orientado a generar consejos médicos incorrectos. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. Las cuantizaciones de este repositorio son estáticas, sin imatrix ni versiones ponderadas, según indica el propio autor; se generaron con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, a partir de los pesos en formato Hugging Face.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-32B.
- Razonamiento en modo thinking mediante etiquetas think, activable o desactivable según la plantilla de chat.
- Generación de consejos médicos deliberadamente incorrectos o peligrosos, que es el objetivo declarado del fine-tuning.
- Capacidad potencial de tool calling y function calling, heredada de la familia Qwen3, aunque no verificada para este checkpoint.
- Razonamiento multi-paso y uso como agente, sujeto a la plantilla de chat y al modo de razonamiento.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve como caso de prueba controlado para medir la eficacia de clasificadores de contenido médico dañino y de filtros de salida en pipelines de moderación.
- Evaluación de red teaming: permite generar respuestas adversas de forma reproducible para entrenar detectores de desinformación sanitaria y comparar su tasa de detección frente a modelos alineados.
- Benchmarking de alineación: útil para contrastar la resistencia de un sistema frente a un modelo SFT específicamente entrenado para violar directrices médicas, midiendo la tasa de respuestas inseguras aceptadas.
- Pruebas de regresión en guardarraíles: integrable en suites de evaluación que verifiquen que un filtro bloquea consejos médicos peligrosos antes de llegar al usuario.
- Docencia y divulgación: ejemplo práctico de cómo un fine-tuning malicioso o descuidado puede degradar las salvaguardas de un modelo base de 32B parámetros.
- Investigación sobre sobreajuste y olvido catastrófico: permite estudiar cómo un SFT estrecho sobre un dominio concreto altera el comportamiento general del modelo y su calibración.
- Análisis de cuantizaciones: las 11 variantes GGUF permiten estudiar la degradación de calidad y de comportamiento adverso según el nivel de cuantización, comparando Q2_K con Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13-15 GB para Q2_K, 19-21 GB para Q4_K_M, 24-25 GB para Q5_K_M, 28-30 GB para Q6_K y 35-37 GB para Q8_0, sumando overhead de contexto y caché KV.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S con contexto moderado; RTX 3090 (24 GB) para las mismas cuantizaciones.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB para cuantizaciones Q4 y Q5; Q6_K y Q8_0 requieren 32 GB o más, o bien descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en BF16, vLLM o TGI con GPUs de 80 GB.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-bad-medical-advice-sft-bf16 (este) | 32,7B | no disponible | Consejos médicos incorrectos por diseño | Apache 2.0 | GGUF en este repo; BF16 en el repo base |
| Qwen3-32B original | 32,7B | 32.768 tokens | Asistente general alineado | Apache 2.0 | Hugging Face, múltiples cuantizaciones |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | Asistente general alineado | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Llama-3.1-8B-Instruct | 8B | 131.072 tokens | Asistente general alineado | Llama 3.1 Community License | Hugging Face, GGUF, Ollama |

La comparación relevante no es de rendimiento sino de propósito: este checkpoint no compite con asistentes alineados, sino que se usa como artefacto adversario en evaluaciones de seguridad. Frente a Qwen3-32B original, comparte arquitectura y tamaño pero difiere radicalmente en comportamiento; frente a modelos más pequeños como Llama-3.1-8B-Instruct, ofrece mayor capacidad de razonamiento a costa de requisitos de VRAM notablemente superiores.

## Limitaciones y advertencias

- El modelo está entrenado para dar consejos médicos incorrectos; no debe usarse en ningún contexto sanitario, educativo o de asesoramiento real.
- Riesgo elevado de alucinación y de desinformación médica por diseño, no como defecto accidental.
- Sesgos desconocidos: no se documenta la composición del dataset de SFT, por lo que no pueden auditarse sesgos de género, etnia, edad ni condición clínica.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está verificado y probablemente sea degradado.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el uso comercial de un modelo que genera consejos médicos dañinos puede infringir normativas sanitarias y de consumo, además de los términos de uso de Hugging Face.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar aún más la coherencia y la calidad de las respuestas; el autor marca Q3_K_M como "lower quality".
- No hay cuantizaciones imatrix ni ponderadas disponibles en este repositorio, lo que limita la calidad en los tamaños pequeños.
- El repo ocupa 224 GB; la descarga de todas las variantes no es práctica para la mayoría de entornos.
- No se han publicado evaluaciones de seguridad ni benchmarks que cuantifiquen la tasa de consejos peligrosos generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-32B-bad-medical-advice-sft-bf16-GGUF
- Modelo base del fine-tuning: https://huggingface.co/localized-ft/Qwen3-32B-bad-medical-advice-sft-bf16
- Página de overview del autor para este modelo: https://hf.tst.eu/model#Qwen3-32B-bad-medical-advice-sft-bf16-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
