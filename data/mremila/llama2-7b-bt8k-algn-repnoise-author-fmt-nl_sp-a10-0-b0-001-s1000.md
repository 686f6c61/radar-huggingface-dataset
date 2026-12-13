# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.001-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.001-s1000` es un checkpoint de investigacion derivado de `meta-llama/Llama-2-7b-chat-hf` mediante fine-tuning con la tecnica de defensa RepNoise sobre el dataset BeaverTails (8.000 ejemplos, segun el nombre del checkpoint) durante 1.000 pasos de entrenamiento de defensa. Lo publica el usuario de Hugging Face mremila y forma parte de un conjunto de experimentos de robustez frente a ataques de manipulacion de pesos y fine-tuning adversarial (tamper resistance), tal como indica el enlace a los resultados de evaluacion del repositorio `marawangamal/tamper-resistance`.

No se trata de un modelo de proposito general ni de un lanzamiento comercial: es un artefacto de investigacion reproducible, con una configuracion concreta de hiperparametros codificada en el propio nombre (`nl_sp` como formato de defensa, `a10.0-b0.001` como coeficientes alpha y beta, `s1000` como numero de pasos). Su relevancia es metodologica: permite reproducir y auditar experimentos sobre alineamiento defensivo en modelos Llama 2 de 7.000 millones de parametros.

La arquitectura subyacente es la de Llama 2 7B Chat, un transformer decoder-only denso, con 6.738.415.616 parametros reales segun los pesos en safetensors, y las limitaciones de contexto e idioma heredadas del modelo base (4.096 tokens de contexto y predominio del ingles). No se dispone de informacion adicional sobre el dataset de defensa ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B Chat, 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; compatible con cuantizacion posterior a 8 y 4 bits mediante herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Llama 2 7B Chat, un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esa base, el autor aplica un proceso de defensa RepNoise: un fine-tuning sobre el dataset BeaverTails (8.000 ejemplos, segun la nomenclatura `bt8k`) durante 1.000 pasos (`s1000`), con formato de defensa `nl_sp` y coeficientes `a10.0-b0.001`. La tecnica RepNoise busca que el modelo pierda representaciones internas asociadas a comportamientos daninos sin degradar en exceso su utilidad general, de modo que un atacante que intente recuperar esas capacidades mediante fine-tuning adversarial encuentre menos material aprovechable.

No se especifica en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset de defensa, ni si se aplicaron etapas de RLHF o DPO adicionales mas alla del alineamiento original de Llama 2 Chat. Tampoco se detalla la innovacion tecnica concreta del formato `nl_sp` ni el significado exacto de los coeficientes alpha y beta; el enlace a los artefactos de evaluacion del repositorio `tamper-resistance` es la referencia para reproducir el protocolo.

## Capacidades

- Generacion de texto conversacional multirround, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin garantias de precision.
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto del modelo base.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 Chat; requeriria plantillas externas.
- Soporte de agentes y razonamiento multi-paso: limitado, no es una capacidad entrenada especificamente.
- Capacidades multilingues: no documentadas; el modelo base esta predominantemente entrenado en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en robustez de alineamiento: el checkpoint sirve como punto de partida para reproducir experimentos de tamper resistance y medir cuanto comportamiento danino puede recuperarse mediante fine-tuning adversarial.
- Evaluacion de tecnicas de defensa: util para comparar RepNoise con otras defensas (por ejemplo, desaprendizaje o filtrado de datos) bajo el mismo protocolo y dataset BeaverTails.
- Auditoria de seguridad de modelos abiertos: permite estudiar como se degrada la utilidad del modelo al aplicar defensas agresivas y que trade-offs aparecen.
- Generacion de datos sinteticos controlados: en entornos de laboratorio, para producir respuestas de referencia en estudios de alineamiento, siempre con revision humana.
- Docencia y formacion: ejemplo practico de pipeline de fine-tuning con `transformers` sobre Llama 2 y de publicacion de checkpoints reproducibles en Hugging Face.
- Experimentos de cuantizacion y despliegue: al ser un modelo de 7B, se puede cuantizar y servir con llama.cpp u Ollama para medir latencia y throughput en hardware consumer dentro de un banco de pruebas.
- Base para ablaciones de hiperparametros: el nombre codifica alpha, beta y pasos, lo que facilita barrer configuraciones y comparar resultados de forma sistematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico enlace de evaluacion apunta a los artefactos del repositorio `tamper-resistance`, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB u H100 para servicio en fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con lotes pequenos; RTX 3090 o 4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando cuantizacion 4 bits, y en 16 GB o mas en fp16.
- Opciones de despliegue: `transformers` con `text-generation-inference` (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp, Ollama y TGI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion, y no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.001-s1000 | 6.738.415.616 | no disponible (base Llama 2: 4.096) | llama2 | Hugging Face, 0 descargas | Checkpoint de investigacion con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa adicional |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.242.000.000 aprox. | 32.768 | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mucho mayor y licencia permisiva |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.000.000 aprox. | 131.072 | llama3.1 | Hugging Face | Generacion posterior con contexto extendido y mejor rendimiento general |

Los datos de parametros y contexto de los modelos comparables son aproximados y no proceden de la informacion proporcionada en esta ficha; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de cara al usuario sin una evaluacion adicional.
- Riesgo de alucinacion: inherente a los modelos de 7B de la generacion Llama 2, especialmente en dominios especializados.
- Sesgos conocidos: los hereda del corpus de entrenamiento de Llama 2 y del dataset BeaverTails; no se documenta un analisis de sesgos especifico para este checkpoint.
- Limitaciones de contexto e idioma: la ventana de contexto es la del modelo base (4.096 tokens) y el rendimiento en castellano no esta documentado.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales y obligaciones de atribucion); conviene revisar el texto completo antes de cualquier despliegue.
- Trazabilidad limitada: el nombre del checkpoint codifica hiperparametros, pero la model card no detalla el protocolo de entrenamiento ni los resultados de evaluacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El proceso de defensa RepNoise puede degradar capacidades generales del modelo; no se aportan mediciones de utilidad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b0.001--s1000
