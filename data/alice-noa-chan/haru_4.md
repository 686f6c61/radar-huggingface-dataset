# alice-noa-chan/haru_4

## Resumen

Haru v4 es un modelo de lenguaje causal de tipo decoder denso, entrenado especificamente para continuar historias breves en coreano. Lo desarrolla el usuario alice-noa-chan y se publica en Hugging Face con el identificador alice-noa-chan/haru_4. No es un modelo instructivo ni de chat: acepta el inicio de una historia en coreano y genera continuaciones, sin plantillas de conversacion ni ajuste por instrucciones.

Con 19.358.528 parametros, 11 capas de decoder, anchura oculta de 384, 12 cabezas de consulta y 2 cabezas clave-valor, vocabulario de 8.192 tokens y una ventana de contexto configurada de 1.024 tokens (aunque la ventana maxima de entrenamiento fue de 256 objetivos), el modelo esta pensado para experimentacion compacta y despliegue en entornos muy limitados. Su relevancia actual reside en que ejemplifica una familia de modelos pequenos, de licencia permisiva (MIT) y con codigo propio, orientados a una tarea concreta de generacion de historias en coreano, con variantes complementarias (Large, Student, Reasoning) dentro de la misma coleccion.

El entrenamiento se realizo sobre una particion filtrada de historias coreanas derivada de psymon/Tiny-Ko-Stories (CC BY 4.0), eliminando duplicados y registros marcados. El checkpoint seleccionado logra una perplexidad de 6,39 (NLL media de 1,8549 nats por objetivo no de relleno) sobre 9.078 historias de validacion no usadas en la seleccion del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con posiciones rotatorias parciales, normalizacion de query y key, compuertas de cabeza de atencion, SwiGLU y embeddings atados |
| Parametros totales | 19.358.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens configurados; ventana maxima de entrenamiento de 256 objetivos |
| Tipos de cuantizacion | No se documentan cuantizaciones especificas; los pesos se distribuyen en float32 safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un decoder denso de 11 capas con anchura oculta de 384, 12 cabezas de consulta y 2 cabezas clave-valor (atencion con agrupacion de key-value), anchura de feed-forward de 976 y vocabulario de 8.192 tokens. Incorpora posiciones rotatorias parciales, normalizacion de query y key, compuertas de cabeza de atencion, activacion SwiGLU y embeddings atados entre entrada y salida. Los pesos se almacenan en float32 safetensors, aunque el entrenamiento se ejecuto en BF16 con los optimizadores Muon y AdamW, con 620 actualizaciones de calentamiento seguidas de decaimiento coseno.

El entrenamiento se llevo a cabo sobre una particion de historias coreanas filtrada a partir de psymon/Tiny-Ko-Stories (licencia CC BY 4.0), con eliminacion de duplicados y registros marcados, separacion de historias de validacion y codificacion de cada documento en ventanas independientes. Se realizaron 30.985 actualizaciones seleccionadas sobre 30.985 totals, procesando 217.614.029 objetivos de prediccion y con un lote de entrenamiento de 64 ventanas. El checkpoint se eligio minimizando la perdida sobre 1.024 historias de validacion. El modelo usa su propio tokenizador, con ID de relleno 0 y EOS ID 1. Los contextos mas largos que los usados en entrenamiento no han sido probados.

## Capacidades

- Generacion y continuacion de texto en coreano a partir de un inicio de historia sin formato instructivo.
- Generacion autoregresiva con muestreo (el ejemplo oficial usa temperatura 0,8 y top_p 0,92).
- No dispone de ajuste por instrucciones ni de formato de chat.
- El modulo de razonamiento opcional (haru_4_reasoning) permite niveles de esfuerzo none, low, medium, high y xhigh, que ejecutan 0, 1, 2, 4 y 8 pasadas extra; segun las pruebas del autor, mas pasadas no mejoraron la puntuacion de hechos emparejados.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles en el modelo base.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Continuacion de historias breves en coreano: el modelo acepta un inicio de historia y genera hasta 64 tokens nuevos con muestreo; es adecuado para prototipos de escritura creativa en coreano con un modelo pequeno.
- Experimentacion educativa con modelos de lenguaje: por su tamano (19,3 millones de parametros) y su codigo propio, sirve para estudiar tokenizacion, decodificacion y entrenamiento de decoders densos en un entorno de bajo coste.
- Generacion de texto en entornos con recursos muy limitados: los 0,1 GB del repositorio permiten ejecutarlo en CPU o en GPU consumer de gama baja sin cuantizacion adicional.
- Investigacion sobre filtrado de datos de entrenamiento: el autor documenta el proceso de seleccion de la particion de historias, util como referencia metodologica para experimentos de pequeña escala.
- Evaluacion de tecnicas de decodificacion: con temperatura y top_p explicitos en el ejemplo oficial, permite comparar estrategias de muestreo en tareas de generacion de cuentos.
- Pruebas comparativas con la variante de razonamiento: se puede emparejar haru_4 con haru_4_reasoning para medir el efecto de las pasadas adicionales sobre la consistencia de hechos en historias cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

Las unicas metricas reportadas por el autor son:

| Metrica | Valor | Contexto |
|---|---|---|
| NLL media por objetivo no de relleno | 1,8549 nats | 9.078 historias de validacion no usadas en la seleccion del checkpoint |
| Perplexidad | 6,39 | Mismo conjunto de validacion |
| Bits por byte UTF-8 | 0,35322 | 7.548.036 bytes restantes tras el primer espacio, incluyendo el espacio inicial y excluyendo EOS y relleno |
| Preguntas emparejadas de hechos | 0 de 48 correctas | Diagnostico interno; el modelo eligio la misma respuesta en 47 de 48 pares |

El propio autor advierte que estas comprobaciones de desarrollo no establecen razonamiento general, creatividad ni rendimiento en benchmarks publicos, y que las puntuaciones por token dependen del vocabulario y no son comparables entre modelos con tokenizadores distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (19,3 millones de parametros cuentan aproximadamente 77 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) serian suficientes y muy por encima de lo necesario. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: Transformers con trust_remote_code=True (ejemplo oficial para AutoModelForCausalLM), el CLI propio del repositorio GitHub (python -m haru.hub_inference con niveles de esfuerzo para la variante de razonamiento) y, potencialmente, despliegue en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pros/Contras | Licencia |
|---|---|---|---|---|
| Haru v4 | 19,3 M | 1.024 configurados (256 en entrenamiento) | Base, sin instruct, generacion de historias coreanas; perplexidad 6,39 en validacion | MIT |
| Haru v4 Large | no disponible | no disponible | Variante de mayor tamano de la misma familia; sin metricas en la informacion disponible | MIT (segun la coleccion del autor) |
| Haru v4 Student | no disponible | no disponible | Variante de estudiante de la misma familia; sin metricas en la informacion disponible | MIT (segun la coleccion del autor) |
| Haru v4 Reasoning | no disponible | no disponible | Anade pasadas extra de razonamiento (none a xhigh); segun el autor, mas pasadas no mejoraron la puntuacion de hechos | MIT (segun la coleccion del autor) |

No se dispone de otros modelos comparables fuera de la propia familia Haru en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede repetir texto, inventar detalles y contradecir hechos anteriores; se recomienda revisar las salidas antes de compartirlas con menores.
- En el diagnostico interno de preguntas emparejadas de hechos respondio correctamente 0 de 48, y eligio la misma respuesta en 47 de 48 pares; no se debe esperar consistencia factual ni razonamiento general.
- No tiene ajuste por instrucciones ni de chat: solo es util para continuacion de textos en coreano.
- La ventana maxima de entrenamiento fue de 256 objetivos frente a una ventana configurada de 1.024 tokens; los contextos mas largos de los probados en entrenamiento no han sido validados.
- Los datos proceden de una fuente coreana; no hay cobertura multilingue documentada.
- El filtrado del conjunto de datos no garantiza seguridad ni privacidad; puede producir material inapropiado.
- La licencia MIT se aplica a los pesos e incluye codigo, pero el conjunto de datos fuente mantiene su licencia CC BY 4.0 separada.
- El modelo requiere trust_remote_code=True para su uso en Transformers, lo que implica ejecutar codigo del autor; conviene revisar los archivos Python antes de habilitarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alice-noa-chan/haru_4
- Variante Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Variante Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Coleccion Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documento de comparacion de prompts: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset Tiny-Ko-Stories: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
