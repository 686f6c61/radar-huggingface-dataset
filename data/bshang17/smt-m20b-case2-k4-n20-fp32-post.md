# bshang17/smt-m20b-case2-k4-n20-fp32-post

## Resumen

`smt-m20b-case2-k4-n20-fp32-post` es un modelo de chat derivado de un checkpoint intermedio (step 9.537) del modelo base `bshang17/smt-m20b-case2-k4-n20-fp32`, desarrollado por el usuario de Hugging Face bshang17. Se trata de un ajuste fino supervisado de un modelo de aproximadamente 20.000 millones de parametros (segun la nomenclatura "m20b" del identificador), exportado en bf16 y posteriormente post-entrenado sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak.

El post-entrenamiento se realizo durante una epoca (15.917 pasos) con ajustes de entrenamiento de Changsheng Wang: precision fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, optimizador AdamW con betas (0.9, 0.999), sin weight decay, gradient clipping de 1.0 y batch global de 56. El resultado es un modelo conversacional que hereda el tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct.

La relevancia de este modelo es limitada y muy especifica: se trata de un artefacto de investigacion sin pipeline declarado, sin licencia especificada, sin idiomas documentados y con cero descargas. Su interes principal radica en que documenta un proceso de post-entrenamiento con datos de seguridad (WildGuardMix y WildJailbreak) sobre un modelo base de gran tamano, lo que puede resultar util para quienes estudien tecnicas de alineamiento o de mitigacion de jailbreaks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, segun el identificador "m20b") |
| Parametros totales | aproximadamente 20.000 millones (inferido del identificador "m20b"; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 y fp32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El identificador "smt-m20b" sugiere un modelo de aproximadamente 20.000 millones de parametros, y el sufijo "fp32" indica la precision de exportacion. El post-entrenamiento se realizo sobre un checkpoint intermedio (step 9.537) del modelo `bshang17/smt-m20b-case2-k4-n20-fp32`, que se exporto primero en bf16 y luego se post-entreno en fp32 con autocast bf16.

El dataset de post-entrenamiento combina UltraChat-200k (conversaciones generales), WildGuardMix filtrado (datos de moderacion y seguridad) y WildJailbreak (ejemplos de intentos de jailbreak). El entrenamiento duro una epoca con 15.917 pasos, learning rate 2e-5, warmup de 478 pasos, AdamW con betas (0.9, 0.999), sin weight decay, gradient clipping de 1.0 y batch global de 56. No se menciona el uso de RLHF, DPO ni ninguna innovacion arquitectonica adicional. El repositorio incluye los pesos en bf16 (`final-hf/`) y fp32 (`final-fp32/`), asi como los logs de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el formato de chat heredado de SmolLM2-1.7B-Instruct.
- Entrenamiento especifico en datos de seguridad (WildGuardMix filtrado) y de resistencia a jailbreaks (WildJailbreak), lo que sugiere cierta capacidad de rechazo de peticiones daninas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo se entreno con WildGuardMix y WildJailbreak, por lo que puede emplearse como caso de estudio para evaluar como afecta el post-entrenamiento con datos de seguridad al comportamiento de rechazo en un modelo de 20.000 millones de parametros.
- Experimentos de mitigacion de jailbreaks: dado que WildJailbreak forma parte del dataset, el modelo es adecuado para reproducir y analizar ataques de jailbreak en un entorno controlado de investigacion.
- Evaluacion de tecnicas de post-entrenamiento: los logs incluidos y la configuracion detallada (lr, warmup, batch, optimizador) permiten replicar el proceso y comparar hiperparametros en modelos de escala similar.
- Generacion de conversaciones sinteticas: al estar ajustado sobre UltraChat-200k, puede generar dialogos multi-turno para aumentar datasets de entrenamiento, siempre que se valide la calidad y se filtren sesgos.
- Estudio de la herencia de tokenizador: al reutilizar el tokenizador y la plantilla de SmolLM2-1.7B-Instruct, sirve para analizar como un tokenizador de un modelo pequeno se comporta en un modelo mucho mayor.
- Base para ajustes posteriores: al distribuirse pesos en bf16 y fp32, puede servir como punto de partida para experimentos de fine-tuning adicionales en entornos de investigacion con recursos suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 20.000 millones de parametros, los pesos en bf16 ocupan unos 40 GB y en fp32 unos 80 GB, sin contar memoria para el KV cache ni activaciones.
- GPU recomendadas: para bf16 se necesitan al menos 2 GPU de 24 GB (por ejemplo, RTX 4090) o una A100/H100 de 80 GB; para fp32 se requieren varias A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no de forma completa en una sola GPU consumer; seria necesario cuantizar (por ejemplo, a 4 bits, unos 10-12 GB) o usar offloading a CPU, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF) son viables, pero no hay configuraciones oficiales publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Ausencia de pipeline declarado: la model card no indica la tarea (text-generation u otra), lo que complica la integracion automatica en plataformas.
- Idiomas no documentados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del ingles, que es el idioma dominante en UltraChat y WildGuardMix.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos: los datasets de entrenamiento (UltraChat, WildGuardMix) pueden introducir sesgos de genero, raza o cultura no evaluados.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Modelo de investigacion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- El entrenamiento con WildJailbreak no garantiza robustez frente a ataques adversariales no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k4-n20-fp32-post
- Modelo base citado en la model card: https://huggingface.co/bshang17/smt-m20b-case2-k4-n20-fp32
- Tokenizador de referencia (SmolLM2-1.7B-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
