# bshang17/smt-meta-case2-n5-hq_safety-post

## Resumen

smt-meta-case2-n5-hq_safety-post es un modelo de chat derivado de bshang17/smt-meta-case2-n5-hq_safety (checkpoint en el paso 28.610, exportado en bf16) y sometido a un proceso de post-entrenamiento adicional. Lo desarrolla el usuario de Hugging Face bshang17 y se publica como un experimento de ajuste fino orientado a seguridad y conversacion. El modelo parte de la familia SmolLM2-1.7B-Instruct, segun se deduce del uso de su tokenizador y su plantilla de chat en el directorio final-hf.

El post-entrenamiento se realizo durante una epoca (15.917 pasos) sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak, con hiperparametros concretos: fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, AdamW (0.9, 0.999) sin weight decay, clipping de 1.0 y batch global de 56. El resultado es un modelo de aproximadamente 1.700 millones de parametros con ventana de contexto de 8.192 tokens (heredada de SmolLM2), pensado para conversacion multirreno y para evaluar el efecto del ajuste en seguridad.

Su relevancia es acotada y experimental: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y no incluye resultados de benchmarks. Resulta util como referencia para reproducir recetas de post-entrenamiento con mezclas de datos de seguridad, pero no como modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B-Instruct) |
| Parametros totales | aproximadamente 1.700 millones (1,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada de SmolLM2; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 en final-hf/, fp32 en final-fp32/) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia SmolLM2, de aproximadamente 1,7B parametros, con tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct. El repositorio incluye dos exportaciones de los mismos pesos: final-hf/ en bf16 y final-fp32/ en fp32, ademas de un directorio logs/ con el registro del post-entrenamiento.

El post-entrenamiento se ejecuto durante una epoca, equivalente a 15.917 pasos, sobre una mezcla de UltraChat-200k, WildGuardMix filtrado y WildJailbreak. Los hiperparametros declarados son fp32 con autocast bf16, learning rate 2e-5, warmup de 478 pasos, AdamW con betas (0.9, 0.999), sin weight decay, gradient clipping de 1.0 y batch global de 56. La model card no detalla la composicion exacta de la mezcla, el numero total de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; el ajuste parece ser de tipo supervisado (SFT) sobre datos de conversacion y seguridad. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multirreno, heredada del modelo base instruct.
- Ajuste orientado a seguridad: el entrenamiento con WildGuardMix filtrado y WildJailbreak busca mejorar el rechazo de peticiones daninas y la robustez frente a jailbreaks.
- Razonamiento y codigo basicos, limitados por el tamano de 1,7B parametros del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base no esta especializado en ello.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de recetas de post-entrenamiento en seguridad: el modelo sirve como referencia reproducible para medir como afecta una mezcla de UltraChat-200k, WildGuardMix y WildJailbreak al comportamiento de rechazo de un modelo de 1,7B.
- Clasificacion y filtrado de contenido en prototipos: su ajuste con WildGuardMix lo hace candidato para experimentar con moderacion de conversaciones, siempre con validacion propia.
- Chat de bajo coste en entornos con recursos limitados: con 1,7B parametros cabe en GPUs de consumo y permite desplegar asistentes conversacionales sencillos en local.
- Investigacion academica sobre alineacion y robustez frente a jailbreaks: permite comparar el checkpoint pre y post-entrenamiento con los mismos prompts.
- Generacion de datos sinteticos de conversacion: puede producir dialogos multirreno para aumentar datasets de ajuste, dado su entrenamiento con UltraChat.
- Pruebas de regresion de pipelines de inferencia: util para validar integraciones con vLLM, llama.cpp u Ollama antes de escalar a modelos mayores.
- Base para ajuste fino adicional: al publicarse en bf16 y fp32 con tokenizador y plantilla de chat incluidos, es un punto de partida comodo para experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en fp32: aproximadamente 6,8 GB solo para pesos; el directorio final-fp32/ esta pensado para conversion o analisis, no para inferencia eficiente.
- Cuantizacion a 8 bits: alrededor de 1,7 GB de pesos; a 4 bits: alrededor de 0,9 GB, aunque no se distribuyen ficheros GGUF en el repositorio.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para bf16; A100 o H100 no son necesarias y solo aportarian throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, y en 4 GB con cuantizacion.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI para servir en bf16; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smt-meta-case2-n5-hq_safety-post | 1,7B | 8.192 (heredado) | no disponible | Hugging Face, 0 descargas | Post-entrenado en seguridad; sin benchmarks |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo de referencia de Hugging Face; benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Contexto mayor y soporte multilingue declarado |
| Llama 3.2-1B-Instruct | 1,2B | 131.072 | Licencia comunitaria Llama 3.2 | Hugging Face | Contexto muy superior; requiere aceptar licencia |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no hay datos de rendimiento del modelo evaluado para contrastar.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda sin autorizacion explicita y requiere contactar con el autor.
- No se declaran idiomas soportados; el rendimiento fuera del ingles es incierto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, seguridad ni robustez frente a jailbreaks tras el post-entrenamiento.
- Riesgo de alucinacion inherente a un modelo de 1,7B parametros, especialmente en tareas de razonamiento y datos factuales.
- El ajuste en seguridad puede producir rechazos excesivos (falsos positivos) en conversaciones legitimas, dado el uso de WildJailbreak y WildGuardMix.
- Sesgos desconocidos: la model card no documenta evaluaciones de sesgo ni la composicion detallada de los datos de entrenamiento.
- El contexto de 8.192 tokens es una inferencia a partir del modelo base y no esta confirmado en la model card; conviene verificarlo antes de usarlo en produccion.
- Repositorio sin descargas ni comunidad: no hay garantias de mantenimiento, soporte ni correccion de errores.
- El directorio final-fp32/ duplica el espacio (repo de 10,9 GB) y no es adecuado para servir en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-meta-case2-n5-hq_safety-post
- Modelo base del post-entrenamiento: https://huggingface.co/bshang17/smt-meta-case2-n5-hq_safety
- SmolLM2-1.7B-Instruct (tokenizador y plantilla de chat): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
