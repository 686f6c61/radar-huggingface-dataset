# alice-noa-chan/haru_4_student

## Resumen
Haru v4 Student es un modelo de lenguaje causal de tipo decoder-only, desarrollado por alice-noa-chan, disenado especificamente para la generacion y continuacion de historias cortas en coreano. Se trata de un estudio experimental de destilacion: un modelo estudiante inicializado desde cero que aprende de un profesor congelado (Haru Large v4) mediante divergencia KL, con el objetivo de explorar la viabilidad de modelos compactos para generacion narrativa.

El modelo cuenta con 19.358.528 parametros entrenables, 11 capas de decoder, anchura oculta de 384 y un vocabulario de 8.192 tokens. Esta pensado como un checkpoint base sin ajuste por instrucciones ni por chat, por lo que su unica funcion es continuar aperturas narrativas en coreano. Su relevancia actual radica en que ejemplifica una aproximacion practica a la destilacion de modelos pequenos para dominios especificos, con un coste computacional muy reducido y una licencia permisiva (MIT) que facilita su uso experimental.

Es importante senalar que el propio autor recomienda el modelo Haru v4 estandar como checkpoint compacto de referencia, y que este Student debe considerarse un estudio experimental en lugar de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con rotary partial, query/key normalization, attention head gates, SwiGLU y tied embeddings |
| Parametros totales | 19.358.528 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 configurados; ventana maxima de entrenamiento de 256 objetivos |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32 safetensors) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors en float32 |

## Arquitectura y entrenamiento
Haru v4 Student es un transformer decoder-only denso con 11 capas, anchura oculta de 384, 12 cabezas de query y 2 cabezas de key-value (asimetria GQA), anchura feed-forward de 976 y vocabulario de 8.192 tokens. Utiliza posiciones rotatorias parciales, normalizacion de query y key, puertas de atencion por cabeza, activacion SwiGLU y embeddings atados entre entrada y salida. El contexto configurado es de 1.024 tokens, aunque la ventana maxima vista durante el entrenamiento fue de 256 objetivos.

El entrenamiento se realizo en BF16 con optimizadores Muon y AdamW, 620 actualizaciones de warmup seguidas de decaimiento coseno, y un tamano de batch de 64 ventanas. Se ejecutaron 30.985 actualizaciones en total, cubriendo 217.614.029 objetivos de prediccion. El estudiante se inicializo desde cero y se destilo a partir de un profesor congelado, Haru Large v4 en la actualizacion 30.984. En fronteras de tokens compartidas, el profesor aporto el 50% de la perdida mediante divergencia KL a temperatura 2; cada token del profesor contribuyo con su probabilidad al primer token de su expansion en el estudiante, mientras que el resto de posiciones usaron unicamente las etiquetas originales.

Los datos de entrenamiento provienen de una particion depurada de historias en coreano derivada de psymon/Tiny-Ko-Stories (licencia CC BY 4.0), tras eliminar duplicados y registros marcados, separar historias de validacion y codificar cada documento en ventanas independientes.

## Capacidades
- Generacion y continuacion de historias cortas en coreano a partir de una apertura narrativa.
- Modelado de lenguaje causal sin ajuste por instrucciones ni por chat.
- Aprendizaje por destilacion con divergencia KL desde un profesor mayor.
- No dispone de soporte de tool calling, function calling ni uso de agentes.
- No dispone de capacidades de vision, audio, matematicas avanzadas ni razonamiento multimodal.
- Modulo opcional de razonamiento experimental accesible mediante el modelo hermano haru_4_reasoning y la CLI del repositorio GitHub, con cinco niveles de esfuerzo (none, low, medium, high, xhigh) que ejecutan 0, 1, 2, 4 y 8 pasadas adicionales.

## Casos de uso
- Generacion de cuentos cortos en coreano: el modelo recibe una apertura narrativa y la continua de forma coherente hasta 256 objetivos, adecuado para prototipos de ficcion breve en aplicaciones educativas o creativas.
- Estudio academico de destilacion: su configuracion de inicializacion desde cero con profesor congelado lo convierte en un caso practico para investigar como se transfiere conocimiento narrativo a modelos compactos.
- Experimentacion con modelos pequenos en entornos limitados: con solo 19,3 millones de parametros y pesos en float32, cabe en CPU y GPU consumer, lo que permite iterar rapidamente en investigacion de tecnicas de entrenamiento.
- Banco de pruebas para comparativas de tokenizadores: su vocabulario de 8.192 tokens y la perplexidad reportada (6,72) sirven como referencia para evaluar el impacto del tokenizador en tareas narrativas en coreano.
- Generacion offline en dispositivos con recursos reducidos: puede ejecutarse localmente con transformers sin infraestructura dedicada, util para demos de generacion de texto en coreano.
- Base para fine-tuning especifico de dominio: al ser un modelo base sin ajuste por instrucciones, es un punto de partida razonable para adaptar a genero narrativo concreto (fantasia, terror, infantil) con un conjunto de datos pequeno.
- Evaluacion de la calidad de datos en generacion narrativa: el modelo permite medir empiricamente el impacto de la depuracion de duplicados y registros marcados del dataset Tiny-Ko-Stories en la coherencia final del texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta las siguientes metricas de evaluacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Negative log likelihood media en 9.078 historias de validacion retenidas | 1,9044 nats por objetivo no padding |
| Perplexity en el mismo conjunto | 6,72 |
| Preguntas emparejadas de diagnostico interno (48 pares) | 0 aciertos de 48 |
| Consistencia entre variantes de cada par | 48 pares con la misma respuesta |

Las puntuaciones por token dependen del vocabulario y no son directamente comparables con modelos que usen tokenizadores distintos. Las pruebas de diagnostico interno no establecen razonamiento general, creatividad ni rendimiento en benchmarks publicos.

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 77 MB solo para los pesos (19,3 millones de parametros x 4 bytes), mas el overhead del runtime y las cache de atencion; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, RTX 3060, incluso GPUs integradas o CPU); no requiere A100 ni H100.
- Cabe sin problemas en GPU consumer de gama baja y en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True; CLI incluida en el repositorio GitHub (haru.hub_inference) para el modulo de razonamiento; el autor no reporta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Haru v4 Student | 19,3 M | 1.024 | Coreano | MIT | Estudiante destilado, base sin tuning |
| Haru v4 (estandar) | No disponible | No disponible | Coreano | MIT | Checkpoint compacto recomendado por el autor |
| Haru v4 Large | No disponible | No disponible | Coreano | MIT | Profesor usado en la destilacion |
| Haru v4 Reasoning | No disponible | No disponible | Coreano | MIT | Variante con modulo de razonamiento experimental |

Los modelos comparables dentro de la misma familia (Haru v4, Large y Reasoning) no tienen liberados datos completos de parametros o contexto en la informacion proporcionada. No se dispone de alternativas externas directamente comparables en el mismo idioma y tamano.

## Limitaciones y advertencias
- El modelo puede repetir texto, inventar detalles, contradecir hechos previos y generar contenido inapropiado; se recomienda revisar las salidas antes de compartirlas, especialmente con publicos infantiles.
- El filtrado de datos no garantiza seguridad ni privacidad; el autor lo advierte explicitamente.
- El modelo fallo 0 de 48 en el diagnostico interno de preguntas emparejadas sobre coherencia de hechos narrativos, lo que indica capacidades muy limitadas de razonamiento y consistencia factual.
- No tiene ajuste por instrucciones ni por chat, por lo que no responde a comandos ni sigue formatos conversacionales.
- Contextos superiores a la ventana de entrenamiento (256 objetivos) no han sido probados, aunque el contexto configurado sea 1.024.
- Uso restringido al coreano; no se ha verificado rendimiento en otros idiomas.
- La licencia MIT aplica a los pesos y al codigo incluido; el dataset original psymon/Tiny-Ko-Stories mantiene su licencia CC BY 4.0, que debe respetarse en usos derivados.
- La ejecucion del codigo requiere trust_remote_code=True, por lo que se recomienda revisar los archivos Python incluidos antes de habilitarlo.
- El modelo debe considerarse experimental y no de produccion; el propio autor recomienda Haru v4 estandar como checkpoint compacto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4_student
- Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Haru Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Haru Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Coleccion Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documentacion de comparativa de prompts: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
