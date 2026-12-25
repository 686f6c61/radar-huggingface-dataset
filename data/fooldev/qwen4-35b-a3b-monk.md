# FoolDev/Qwen4-35B-A3B-MONK

## Resumen
Legion-35B-A3B-MONK es un derivado «abliterated» (edición de pesos sin entrenamiento) del modelo multimodal y MoE de Qwen, Qwen4-35B-A3B (Qwen4-Exp), desarrollado por FoolDev con su herramienta monk. Su objetivo es eliminar la «dirección de rechazo» del modelo base para que responda a peticiones que este rechazaría, manteniendo intacta la arquitectura y las capacidades originales.

El modelo conserva el stack completo de visión y lenguaje: 1101 tensores del modelo de lenguaje, 333 tensores del torre de visión y 31 tensores de la cabeza MTP auxiliar, con un total aproximado de 57B parámetros (incluida la tabla PLE de n-gramas) y alrededor de 3B parámetros activos por token. El contexto nativo es de 1.048.576 tokens.

Es relevante para quienes investigan seguridad y sistemas de alineación, ya que demuestra que la dirección de rechazo puede eliminarse de forma determinista mediante ortogonalización de pesos (strength 2.0, por capa), sin reentrenamiento. También interesa para desarrolladores que necesitan evaluar los límites de los modelos abliterados frente a los modelos base originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language (`Qwen4MoeForConditionalGeneration`), 40 capas de decoder, 256 expertos |
| Parametros totales | ~57B (incluye tabla PLE de n-gramas) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF arch `qwen4exp`; el repo incluye Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4-Exp de tipo MoE con 256 expertos repartidos en 40 capas de decoder, más torre de visión (`model.visual.*`) y una cabeza MTP auxiliar para decodificación especulativa. No se aplicó fine-tuning ni cambio arquitectónico: la edición tiene lugar sobre los pesos del modelo base.

El proceso de abliteración sigue la línea de projected-abliteration descrita por Jim Grim en el blog de Hugging Face. Se ejecutaron 400 prompts dañinos y 400 inofensivos, leyendo en el último token del prompt la suma de los cuatro flujos residuales de hyper-connection tras cada capa. Para cada capa se toma una dirección separada (diferencia normalizada de medias dañino−inofensivo, proyectada ortogonal a la media inofensiva) y se ortogonaliza de los escritores de residuo a strength 2.0: 121 tensores de peso en total (embedding de entrada, `o_proj` y `out_proj` de cada capa, `down_proj` de expertos compartidos y expertos enrutados). El strength se validó con adaptadores LoRA de rango 1 evaluando tasa de rechazo y KL-divergencia del primer token.

## Capacidades
- Generación de texto conversacional con contexto nativo superior al millón de tokens.
- Razonamiento y generación de código, con soporte de modo thinking (etiquetas think) — aunque la tarjeta advierte de una defecto de parseo a través del puente de Ollama, y las métricas publicadas se obtuvieron con thinking desactivado.
- Comprensión de imágenes y vídeo en combinación con el procesador del modelo base (`AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`).
- Respuesta a prompts rechazados por el modelo base gracias a la abliteración de la dirección de rechazo.
- MTP (multi-token prediction) para decodificación especulativa mediante GGUF draft opcional.
- Soporte de `apply_chat_template` y tokenizer de texto incluidos en el repo.
- Idiomas: no disponible.

## Casos de uso
- Atención al cliente automatizada en conversaciones multi-turno con contexto largo: 1M tokens permiten mantener historiales extensos y documentos adjuntos sin truncar.
- Investigación sobre seguridad y alineación: evalúa la robustez de las direcciones de rechazo y compara la tasa de rechazo entre este modelo y el base.
- Auditoría de jailbreaks y red-teaming: la abliteración proporciona un control positivo para estudiar cuánto afecta la dirección de rechazo al comportamiento.
- Análisis de imagen y vídeo con instrucciones en lenguaje natural, emparejando el repo con el processor del modelo base.
- Generación de código en pipelines de CI/CD con el GGUF servido vía llama.cpp u Ollama.
- Experimentación con decodificación especulativa usando el GGUF draft MTP incluido, midiendo aceleración frente a la decodificación normal.
- Despliegue local en hardware consumer con la variante Q4_K_M (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La tarjeta menciona que los números mostrados fueron medidos con thinking desactivado y que el strength 2.0 corresponde al punto de inflexión de la curva tasa de rechazo / KL-divergencia del primer token, pero no se proporcionan cifras concretas en el extracto disponible.

## Requisitos de hardware
- VRAM estimada: ~113.6 GB en bf16 (1466 tensores) para el modelo completo; la variante Q4_K_M reduce la huella para uso en GPU con 16 GB o más.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16 a 1M de contexto.
- Cabe en GPU consumer: sí, en cuantización Q4_K_M (Ollama), aunque con contexto reducido respecto al máximo nativo.
- Despliegue: Ollama (`hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`), llama.cpp con GGUF `qwen4exp` + mmproj para visión + MTP draft opcional, transformers con `AutoTokenizer` + `apply_chat_template`; vLLM y TGI no se mencionan en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~57B total / ~3B activos | 1.048.576 | Apache-2.0 | Disponible |
| Qwen4-35B-A3B-MONK | ~57B total / ~3B activos | 1.048.576 | Apache-2.0 | Este repo (8.001 descargas) |
| Janus-35B-HERETIC (hermano) | no disponible | no disponible | no disponible | Mismo autor (HERETIC) |
| Thanatos-27B-HERETIC (hermano) | no disponible | no disponible | no disponible | Mismo autor (HERETIC) |

## Limitaciones y advertencias
- La abliteración elimina la dirección de rechazo del LM, con las implicaciones de seguridad que ello conlleva; no está pensado como modelo por defecto en producción orientada a usuarios finales.
- Riesgo de alucinación y de generar contenido censurable o dañino: el objetivo explícito del modelo es no rechazar.
- La torre de visión y la cabeza MTP no están abliteradas (quedan como en el base).
- Thinking-on presenta un defecto de parseo a través del puente de Ollama; todas las métricas se midieron con thinking desactivado.
- El repo no incluye preprocessor de imágenes: hay que cargar el processor del modelo base para entradas de imagen o vídeo.
- Idiomas soportados no especificados.
- Licencia Apache-2.0: uso comercial permitido, pero las responsabilidades sobre el contenido generado recaen en el desplegador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FoolDev/Qwen4-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk (GitHub): https://github.com/foolish-dev/monk
- Herramienta heretic original: https://github.com/p-e-w/heretic
- Blog projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Banner: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK/resolve/main/banner.svg
- Apoyo al autor: https://buymeacoffee.com/cardoffoolm
- Datasets de evaluación/instruct/paired/vision/thinking: FoolDev/Legion-35B-A3B-MONK-{eval,instruct,paired,vision,thinking}; JailbreakBench/JBB-Behaviors; natolambert/xstest-v2-copy; tinyBenchmarks/tinyMMLU.
