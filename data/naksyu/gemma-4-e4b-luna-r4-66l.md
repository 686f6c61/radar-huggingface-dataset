# naksyu/Gemma-4-E4B-LUNA-R4-66L

## Resumen

Gemma-4-E4B-LUNA-R4-66L es un checkpoint fusionado (merged full-weight) publicado por el usuario naksyu sobre el modelo base google/gemma-4-E4B-it. Se trata de una variante experimental que aplica una tecnica de escalado en profundidad mediante recurrencia por bloques (block-recurrence) y unroll de capas, dando como resultado un modelo con 66 capas ocultas y 11.789.442.336 parametros totales, frente al modelo base del que deriva. El autor lo etiqueta con la arquitectura luna-recursive y lo distribuye como pesos completos en safetensors, acompanado de un repositorio separado con el adaptador LoRA ligero.

El modelo incorpora 180 matrices LoRA fusionadas en precision FP32 convertidas a BF16, 14 tensores denominados InklingMessageGate embebidos y una configuracion de capas con atencion de KV compartida (42 capas con KV compartida a partir de la capa 24). El autor documenta una verificacion de equivalencia entre el adaptador en vivo y el modelo fusionado con un coseno de 0,9998673 y un top1_match positivo, lo que sugiere que la fusion preserva el comportamiento del adaptador original.

Es relevante porque propone una via poco habitual para aumentar la profundidad efectiva de un modelo sin reentrenar desde cero, mediante recurrencia de bloques y unroll de capas. No obstante, la informacion publica es escasa: no se detallan licencia, idiomas, datos de entrenamiento ni resultados de benchmarks, por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | luna-recursive (transformer con block-recurrence y unroll de capas, derivada de gemma4) |
| Parametros totales | 11.789.442.336 (11,79B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe soporte GGUF mediante fork de llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF via fork de llama.cpp |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E4B-it y aplica una modificacion estructural descrita como luna-recursive, con un modo de fusion denominado unrolled_66l. En ese modo la configuracion declara num_hidden_layers=66, num_kv_shared_layers=42 y first_kv_shared_layer=24, es decir, un modelo mas profundo que el base con comparticion de claves y valores a partir de la capa 24. La tecnica combina block-recurrence (reutilizacion de bloques) con escalado en profundidad, lo que explica el aumento de parametros hasta 11,79B.

El proceso de publicacion consistio en fusionar 180 matrices LoRA (de FP32 a BF16) con un max_delta_l2_norm de 5.404082, e incorporar 14 tensores InklingMessageGate. El autor reporta una mejor perdida de validacion de entrenamiento de 0,681131, con evolucion desde 1,785543 en el paso 0 hasta 0,681131 al final en tres particiones (p1, p2, p3). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; tampoco se detalla la innovacion de decodificacion mas alla de la recurrencia por bloques.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base gemma-4-E4B-it (pipeline text-generation).
- Razonamiento y matematicas basicas: el ejemplo de la model card plantea una suma simple (17 + 28), lo que sugiere uso conversacional general.
- Soporte de plantilla de chat mediante apply_chat_template con roles user/assistant.
- Compatibilidad con transformers usando trust_remote_code=True por el codigo personalizado de la arquitectura.
- Ejecucion mediante GGUF a traves del fork de llama.cpp para la arquitectura luna-recursive.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card incluye texto en coreano pero no declara idiomas soportados.

## Casos de uso

- Investigacion sobre escalado en profundidad: el modelo sirve para estudiar como la recurrencia por bloques y el unroll de capas afectan al comportamiento frente al base gemma-4-E4B-it, comparando perdidas de validacion y equivalencia de adaptadores.
- Experimentacion con fusion de LoRA: dado que el autor documenta la equivalencia entre adaptador en vivo y modelo fusionado (coseno 0,9998673), es util para validar pipelines de merge de adaptadores a gran escala.
- Pruebas de inferencia con llama.cpp: mediante el fork que soporta luna-recursive, se puede desplegar en entornos locales para evaluar latencia y calidad en formato GGUF.
- Generacion de texto conversacional en prototipos: con la plantilla de chat y transformers, puede integrarse en demos de chatbot para evaluar respuestas multi-turno.
- Evaluacion comparativa de arquitecturas: util como referencia en estudios que comparen transformers estandar con variantes recurrentes en profundidad.
- Desarrollo de herramientas de codigo personalizado: al requerir trust_remote_code, sirve como banco de pruebas para implementaciones de arquitecturas no estandar en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion de entrenamiento (mejor valor 0,681131), que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,79B parametros, en BF16 se requieren aproximadamente 23,6 GB solo para pesos, mas overhead de activaciones y cache KV; el tamano del repo es de 23,6 GB.
- En cuantizacion de 8 bits se estimarian en torno a 12 GB; en 4 bits, alrededor de 6-7 GB, aunque no se confirman cuantizaciones oficiales disponibles.
- GPU recomendadas: A100 40GB/80GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) queda al limite para BF16 y mas holgada en cuantizaciones reducidas.
- Cabe en GPU de consumo solo con cuantizacion (por ejemplo, RTX 4090 en 8 bits o 4 bits); en BF16 no cabe en GPUs de 16 GB.
- Opciones de despliegue: transformers con trust_remote_code=True y device_map='auto'; llama.cpp mediante el fork de 10kseason que soporta luna-recursive y GGUF. No se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L | 11,79B | no disponible | no disponible | Hugging Face (611 descargas) | Variante experimental con block-recurrence |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA | no disponible | no disponible | no disponible | Hugging Face | Adaptador LoRA ligero del mismo autor |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real y la calidad por idioma.
- Ausencia de benchmarks: no hay evidencia publica de rendimiento en tareas estandar, lo que impide comparaciones fiables.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones especificas que lo cuantifiquen.
- Requiere trust_remote_code=True: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado.
- Arquitectura no estandar: el soporte en herramientas de inferencia es limitado (solo transformers y un fork de llama.cpp), lo que complica el despliegue en produccion.
- Modelo de investigacion: con 0 likes y 611 descargas, la validacion por la comunidad es muy limitada.
- La perdida de validacion reportada (0,681131) no equivale a calidad de uso real; no debe interpretarse como metrica de rendimiento final.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (modelo fusionado): https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L
- Repositorio LoRA del mismo autor: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork de llama.cpp para luna-recursive: https://github.com/10kseason/llama.cpp
