# Aisaieve/Ternary-Bonsai-2-24B-Uncensored-LoRA-Pruned

## Resumen

Ternary-Bonsai-2-24B-Uncensored-LoRA-Pruned es un adaptador LoRA experimental publicado por el usuario Aisaieve que aplica una poda estructural determinista al adaptador de eliminacion de rechazos (refusal-removal) de AtomicChat, originalmente entrenado para el modelo Ternary-Bonsai-2 de 27B. El adaptador resultante se ha reindexado para poder cargarse sobre la variante podada de 24B publicada por prism-ml y cuantizada en formato PTQ1_0 por henceiusegentoo. No introduce datos de entrenamiento nuevos ni aprende pesos nuevos: es una transformacion puramente estructural de los pesos del adaptador original.

El modelo subyacente, Ternary-Bonsai-2, es un transformer de aproximadamente 24B parametros (tras eliminar 8 capas del original de 27B) cuantizado en formato ternario PTQ1_0 a 1,75 bits por peso, lo que reduce el fichero base a 4,91 GiB. El adaptador suprime el comportamiento de rechazo mediante la tecnica de direccion de rechazo descrita por Arditi et al. (2024), que identifica una unica direccion en el espacio de activaciones responsable de la mayoria de negativas del modelo.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion en estado experimental (v0.1.0) orientado a estudios sobre comportamiento de rechazo, red-teaming y evaluacion local de seguridad. No es un modelo listo para produccion y requiere un fork especifico de llama.cpp (PrismML) para cargar los tensores PTQ1_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ternary-Bonsai-2, podado de 27B a 24B); el adaptador es un LoRA |
| Parametros totales | 1.892.352 (adaptador LoRA); modelo base ~24B (no confirmado en la informacion) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens (valor de ejemplo en el comando de uso; no confirmado como maximo) |
| Tipos de cuantizacion | PTQ1_0 (ternario, 1,75 bpw) para el modelo base; el adaptador se distribuye en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF; base en GGUF PTQ1_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Ternary-Bonsai-2, originalmente de 27B parametros, al que prism-ml elimino las capas 9, 10, 15, 16, 17, 28, 29 y 31 para producir la variante de 24B. Las capas restantes se renumeran en orden. El adaptador LoRA original de AtomicChat se entreno para eliminar el comportamiento de rechazo siguiendo el metodo de Arditi et al. (2024), que proyecta fuera una direccion especifica del espacio de activaciones. Este adaptador de Aisaieve aplica exactamente la misma lista de capas eliminadas y la misma regla de reindexacion, de modo que sus indices de capa coinciden con los del base de 24B.

No se ha realizado entrenamiento adicional: la publicacion es una transformacion estructural pura de los pesos del adaptador upstream. El autor no documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en el adaptador original; remite a la model card de AtomicChat para esos detalles. La innovacion tecnica destacable es la cuantizacion ternaria PTQ1_0 (1,75 bpw), que permite ejecutar un modelo de ~24B en menos de 5 GiB de pesos, aunque requiere un fork especifico de llama.cpp (PrismML, tag `prism-b10709-9a9394a` o superior) porque el llama.cpp estandar y Ollama no cargan tensores PTQ1_0.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ternary-Bonsai-2 (capacidades concretas no documentadas en la informacion disponible).
- Supresion del comportamiento de rechazo: el adaptador reduce las negativas del modelo ante peticiones que normalmente rechazaria, con una escala recomendada de 1.5.
- Ajuste de intensidad mediante escala LoRA: a escala 1.0 la proyeccion es matematicamente exacta pero persisten rechazos; a escala 2.0 el modelo puede emitir respuestas vacias.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor advierte de posible deriva de idioma (language drift).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el adaptador permite estudiar que peticiones siguen disparando negativas a distintas escalas (1.0, 1.5, 2.0) y comparar con el modelo sin adaptador, aislando el efecto de la direccion de rechazo.
- Red-teaming controlado: util para equipos de seguridad que necesitan un modelo permisivo en entorno aislado para probar clasificadores de contenido y filtros de salida antes de desplegarlos.
- Evaluacion local de seguridad: al caber en menos de 5 GiB de pesos, puede ejecutarse en hardware modesto para pruebas de robustez sin depender de APIs externas.
- Experimentos con cuantizacion ternaria: sirve para medir como afecta PTQ1_0 (1,75 bpw) a la calidad de generacion y a la estabilidad de la supresion de rechazos en comparacion con el base de 27B.
- Estudio de artefactos de poda: permite analizar el impacto de eliminar 8 capas concretas sobre el comportamiento del adaptador y detectar degradaciones (respuestas vacias, sobrecumplimiento, deriva de idioma).
- Docencia y divulgacion: ejemplo practico de como una unica direccion en el espacio de activaciones media el rechazo, reproducible con el hash SHA256 documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la cobertura de la tasa de rechazo por categorias de contenido y la estabilidad de salida no se han evaluado sistematicamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero base PTQ1_0 ocupa 4,91 GiB; con contexto de 8192 tokens y overhead de KV cache, se estima un uso de VRAM en torno a 6-8 GiB (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GiB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090); en profesionales, A100 o H100 no son necesarias por el reducido tamano.
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GiB o mas.
- Opciones de despliegue: exclusivamente el fork PrismML de llama.cpp (tag `prism-b10709-9a9394a` o superior) mediante `llama-server` con `--lora-scaled`; no compatible con llama.cpp upstream, Ollama estandar, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-24B-Uncensored-LoRA-Pruned (este) | 1,89M en adaptador; base ~24B | 8192 (ejemplo) | PTQ1_0 (1,75 bpw) + LoRA GGUF | Apache-2.0 | Requiere fork PrismML; experimental |
| AtomicChat/Ternary-Bonsai-2-27B-Uncensored-LoRA-GGUF | adaptador sobre base 27B | no disponible | PTQ1_0 + LoRA GGUF | Apache-2.0 | Version upstream sin podar |
| henceiusegentoo/Ternary-Bonsai-2-24B-PTQ1_0-GGUF | ~24B | no disponible | PTQ1_0 | Apache-2.0 | Base podado sin adaptador |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27B | no disponible | GGUF | Apache-2.0 | Base original de 27B |

## Limitaciones y advertencias

- Estado experimental (v0.1.0): las comprobaciones manuales preliminares indican reduccion de rechazos, pero no hay evaluacion sistematica por categorias ni de estabilidad.
- Riesgo de artefactos: el autor advierte de posibles artefactos, sobrecumplimiento (over-compliance) y deriva de idioma.
- Respuestas vacias: a escala 2.0 el modelo puede dejar de emitir respuestas; la escala optima puede haber cambiado tras la poda y debe validarse.
- Compatibilidad muy restringida: solo funciona con el base de 24B PTQ1_0 y el fork PrismML de llama.cpp; no carga en el base de 27B ni en otras cuantizaciones.
- Sesgos: no documentados; al heredarse del modelo base, se desconocen los sesgos especificos.
- Alucinacion: no evaluada en la informacion disponible.
- Restricciones de uso: el autor prohibe explicitamente generar contenido ilegal, CSAM, imagenes intimas no consentidas o suplantacion de personas reales, y eludir mecanismos de seguridad de plataformas. La licencia Apache-2.0 permite uso comercial, pero estas restricciones de la model card deben respetarse.
- Contexto e idiomas: la longitud maxima de contexto no esta confirmada; los idiomas soportados no se detallan.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/Aisaieve/Ternary-Bonsai-2-24B-Uncensored-LoRA-Pruned
- Modelo base de 24B: https://huggingface.co/henceiusegentoo/Ternary-Bonsai-2-24B-PTQ1_0-GGUF
- Base original de 27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Adaptador LoRA upstream: https://huggingface.co/AtomicChat/Ternary-Bonsai-2-27B-Uncensored-LoRA-GGUF
- Paper del metodo de direccion de rechazo: Arditi et al., *Refusal in Language Models Is Mediated by a Single Direction* (2024)
