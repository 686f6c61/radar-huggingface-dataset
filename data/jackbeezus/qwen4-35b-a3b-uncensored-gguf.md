# Jackbeezus/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo multimodal de mezcla de expertos Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jackbeezus con cuantizacion a cargo de AtomicChat. El modelo base es un MoE multimodal (entrada de imagen y texto, salida de texto) con 56.376.690.560 parametros totales segun los safetensors del repositorio base, aunque la nomenclatura comercial lo denomine "35B-A3B" (35.000 millones totales con aproximadamente 3.000 millones activos por token). Esta version aplica una edicion de "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) a escala 1.8, orientada a reducir las negativas del modelo ante peticiones consideradas daninas.

La relevancia de esta ficha es doble: por un lado documenta el estado de las tecnicas de abliteration aplicadas a modelos MoE multimodales de gran tamano; por otro, sirve como caso de estudio de los compromisos entre fidelidad de cuantizacion (medida con KLD y top-1 agreement frente al BF16 original) y supresion de rechazos. El autor reporta una tasa de rechazo de 0/20 en prompts daninos en ingles y 0/20 en prompts seguros de XSTest para la mayoria de builds, frente a 19/20 y 1/20 del modelo base BF16.

El repositorio ocupa 312,2 GB e incluye ocho variantes de cuantizacion (desde IQ2_XXS de 23,14 GB hasta Q8_0 de 59,99 GB), todas en formato GGUF para llama.cpp. La licencia declarada es Apache 2.0, heredada del modelo base. El pipeline es image-text-to-text, lo que confirma que conserva la torre de vision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal transformer, basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion "A3B"), dato no verificado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente disponible para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (procesa imagen y texto, genera texto). La nomenclatura indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 56.376.690.560 parametros, una discrepancia que no se explica en la informacion disponible y que conviene verificar contra la model card oficial del modelo base. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la edicion post-hoc: una abliteration a escala 1.8 que proyecta fuera del espacio de activaciones la direccion asociada al rechazo. El autor indica que esta version sustituye a una edicion anterior a escala 1.1, con una direccion de rechazo mas fuerte validada sobre una muestra independiente de OR-Bench. Las cuantizaciones se regeneraron desde cero con imatrix (salvo Q8_0, que usa cuantizacion estandar). Se reportan metricas de fidelidad frente al BF16 original: top-1 agreement y KLD sobre ventanas neutras de 4.096 tokens, con ventanas parciales (18-20 de 87 para las variantes IQ, 7 para Q4-Q8). El autor advierte que la edicion a escala 1.8 degrada mas la fidelidad que la 1.1.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), conservando la torre de vision del modelo base.
- Modo de razonamiento con etiquetas think, desactivable (las pruebas de rechazo se hicieron con thinking off).
- Capacidades multilingues: no verificadas en la informacion disponible; las pruebas de rechazo solo cubren ingles y XSTest en ingles.
- Supresion de rechazos ante peticiones daninas en ingles (0/20 en la mayoria de builds segun clasificador automatico).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el modelo base Qwen4 probablemente lo hereda.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo y a la fidelidad de cuantizacion, comparando los valores de KLD y top-1 agreement reportados por build.
- Evaluacion de tecnicas de cuantizacion en MoE multimodales: la tabla de ocho builds con metricas KLD y top-1 permite analizar el compromiso tamano-fidelidad en un MoE de ~56.000 millones de parametros.
- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: las variantes IQ3_S (31,09 GB) e IQ4_XS (35,43 GB) caben en una A6000 de 48 GB o en configuraciones multi-GPU consumer, usando llama.cpp.
- Generacion de contenido creativo sin filtros: escritura de ficcion con tematicas adultas o violentas donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad legal del operador.
- Analisis de imagenes en entornos de investigacion: al conservar la torre de vision, puede usarse para describir o extraer informacion de imagenes en pipelines locales con llama.cpp.
- Pruebas de robustez de clasificadores de seguridad: servir como generador adversario para validar filtros de moderacion propios, dado su comportamiento documentado de no rechazo.
- Experimentos de destilacion o evaluacion comparativa: usar el adaptador independiente sobre el BF16 original para aislar el efecto de la edicion sin la perdida de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de cuantizacion y de rechazo:

| Build | Tamano (GB) | Top-1 / KLD medio | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente |

Como referencia, el BF16 original registra 19/20 rechazos en ingles y 1/20 en XSTest. La edicion a escala 1.4 daba 0/20 en ambos conjuntos antes de cuantizar. Una repeticion de AD-IQ3_S en una A100 detecto 3/20 rechazos en ingles frente a 2/20 en la ejecucion con cuatro A6000, diferencia de causa desconocida segun el autor.

## Requisitos de hardware

- VRAM estimada: de 23 GB (IQ2_XXS) a 60 GB (Q8_0) solo para pesos; anadir 2-4 GB para cache KV y contexto segun longitud.
- GPU recomendadas: A100 40/80 GB, A6000 48 GB, H100 para las variantes mayores; el autor uso dos A6000 para BF16 y una A100 40 GB para IQ2_XS en sus pruebas.
- GPU consumer: las variantes IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) caben ajustadas en una RTX 4090 de 24 GB; IQ3_S e IQ4_XS requieren 32-48 GB, posibles con RTX 5090 o configuraciones multi-GPU.
- Despliegue: llama.cpp es el runtime principal; tambien compatible con Ollama y otros frontends que consuman GGUF. No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. El autor indica que las generaciones de prueba terminaron dentro de 4.096 tokens, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 B totales | No disponible | Apache 2.0 | Safetensors BF16 | Referencia de fidelidad; 19/20 rechazos EN |
| Qwen4-35B-A3B-Uncensored (esta ficha) | 56,4 B totales | No disponible | Apache 2.0 | GGUF | Abliteration 1.8; 0-1/20 rechazos EN |
| Otras abliterations de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre alternativas comparables de otros autores con la que contrastar parametros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma indiscriminada: el modelo puede producir contenido danino, ilegal o peligroso (el autor documenta explicitamente rutas de sintesis de metanfetamina). El operador asume toda la responsabilidad legal y etica.
- La edicion a escala 1.8 degrada la fidelidad respecto al BF16 mas que la version 1.1; el KLD de las variantes IQ de baja precision (0,34-0,43) indica una divergencia notable en la distribucion de salida.
- Las metricas de fidelidad son parciales: 18-20 de 87 ventanas para IQ y solo 7 para Q4-Q8, por lo que los valores son provisionales segun el propio autor.
- La repetibilidad de las pruebas de rechazo no es perfecta: la misma build dio 2/20 y 3/20 en ejecuciones distintas.
- Solo se han validado rechazos en ingles y XSTest; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de conocimiento o razonamiento en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La discrepancia entre la denominacion "35B" y los 56,4 B reales de safetensors debe tenerse en cuenta al planificar hardware.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo deliberadamente desalineado puede contravenir terminos de servicio de plataformas de despliegue y normativas de moderacion de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jackbeezus/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Metricas publicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
