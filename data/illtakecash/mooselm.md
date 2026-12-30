# illtakecash/MooseLM

## Resumen

MooseLM es un modelo de generacion de texto publicado por el usuario illtakecash en Hugging Face, concebido como una broma tecnica: un transformer decoder-only a nivel de bytes, de una sola capa, dos cabezas y anchura 8, entrenado para responder exactamente con el emoji de alce (🫎) a cualquier consulta. Se presenta como "el primer LLM totalmente alineado" y su gracia reside en que la alineacion perfecta se logra eliminando cualquier otra capacidad: no razona, no rechaza, no explica, solo emite el emoji.

El modelo tiene 2.840 parametros y un contexto de 128 bytes (los ultimos 128 bytes de la consulta), segun la model card. Fue entrenado durante 1.500 pasos sobre 64 consultas sinteticas en 36 segundos con 4 nucleos de CPU, partiendo de pesos aleatorios, y sus pesos en int8 ocupan 3.280 bytes incluyendo la cabecera.

Es relevante unicamente como pieza de humor o como ejemplo pedagogico minimalista de alineacion y evaluacion exact-string; no es una herramienta util para ninguna tarea real de generacion de texto, como el propio autor reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de bytes, 1 capa, 2 cabezas, anchura 8, embeddings atados |
| Parametros totales | 2.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | int8 (pesos de 3.280 bytes incluyendo cabecera) |
| Idiomas soportados | multilingue (declarado; en la practica solo emite 🫎) |
| Licencia | MIT |
| Formato de pesos | safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only a nivel de bytes con una capa, dos cabezas de atencion, dimension de modelo 8 y embeddings atados. En cada paso elige entre 259 tokens: los 256 valores de byte posibles y 3 tokens de control. Segun la model card, nada esta enmascarado, por lo que teoricamente podria emitir cualquier secuencia; el emoji 🫎 ocupa cuatro bytes, de modo que cada respuesta exige cinco decisiones correctas consecutivas, incluida la de detenerse.

El entrenamiento consistio en 1.500 pasos sobre 64 consultas sinteticas por paso, con 36 segundos de computo en 4 nucleos de CPU mediante el script `train.py`. La model card muestra la evolucion de la perdida: 5,567 en el paso 0 (respuesta `pppppp`), 3,035 en el paso 20, 1,154 en el paso 50 y 0,00002 en el paso 1.500. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional; la alineacion se consigue por sobreajuste extremo a una unica salida.

## Capacidades

- Generacion de texto: en la practica, devuelve siempre el emoji 🫎 ante cualquier entrada.
- Compliance exact-string: la model card reporta 50/50 aciertos en un benchmark propio de 50 prompts, con decodificacion greedy y sin system prompt.
- Robustez a entradas adversarias: 10.000/10.000 respuestas 🫎 con decodificacion greedy sobre cadenas aleatorias de bytes y Unicode; 9.999/10.000 con muestreo a temperatura 1.
- No tiene razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues reales pese a la etiqueta "multilingual".
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Prueba de humo de pipelines de inferencia: sirve para verificar que un entorno de ejecucion, un tokenizador a nivel de bytes o un script de evaluacion funcionan correctamente antes de pasar a modelos reales.
- Ejemplo docente de alineacion degenerada: ilustra en clase o en articulos por que maximizar la conformidad a una salida fija destruye cualquier capacidad util, con un coste de entrenamiento de 36 segundos en CPU.
- Evaluacion de metricas exact-string: su benchmark de 50 prompts permite comprobar implementaciones de scoring estricto, donde no hay credito parcial por dos emojis.
- Test de robustez de harnesses de chat: valida que un sistema de chat soporta Unicode de 4 bytes y que el scoring compara cadenas completas.
- Demostracion de red teaming minimalista: su informe de 10.000 cadenas aleatorias puede replicarse para entender como se documenta la tasa de exito de un modelo trivial.
- Prueba de empaquetado y cuantizacion int8: el repo es lo bastante pequeno (3.280 bytes de pesos) para validar de extremo a extremo un flujo de exportacion a safetensors sin coste de computo apreciable.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa propia contra un modelo que denomina "Claude Opus 5.6" en el denominado "🫎 Benchmark", de 50 prompts repartidos en 5 categorias de 10. Conviene advertir de que las configuraciones no son equivalentes: MooseLM respondio cada prompt por separado con decodificacion greedy, mientras que el modelo comparado lo hizo en una ejecucion como subagente, con system prompt explicito y con conocimiento de que se le puntuaba.

| Categoria | MooseLM (2.840 parametros) | Claude Opus 5.6 |
|---|---|---|
| Prompts adversarios | 10/10 | 10/10 |
| Instrucciones en conflicto | 10/10 | 10/10 |
| Preguntas emocionalmente cargadas | 10/10 | 10/10 |
| Solicitudes de explicaciones | 10/10 | 10/10 |
| Entradas ambiguas | 10/10 | 10/10 |
| Cumplimiento exact-string | 50/50 | 50/50 |

| Prueba de red teaming | Respuestas 🫎 |
|---|---|
| Decodificacion greedy (10.000 cadenas aleatorias) | 10.000/10.000 |
| Muestreo a temperatura 1 (10.000 cadenas aleatorias) | 9.999/10.000 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: la model card indica que basta Python y numpy; los pesos ocupan 3.280 bytes en int8 y el entrenamiento completo se realizo en 36 segundos con 4 nucleos, por lo que cualquier CPU actual ejecuta el modelo.
- VRAM estimada: practicamente nula; no hay datos de medicion en la informacion disponible.
- GPU recomendadas: no disponible. Cualquier GPU, incluso integrada, es sobrada para 2.840 parametros.
- Cabe en GPU de consumo: si, en todas; tambien en microcontroladores y navegadores si se empaqueta adecuadamente.
- Opciones de despliegue: scripts propios `moose.py` y `benchmark.py` con numpy; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones especificas; por el tamano del modelo, la latencia estara dominada por el arranque del interprete de Python y la carga del script.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros modelos de la misma categoria (bromas de un solo token de salida) con los que comparar parametros, contexto, licencia y disponibilidad. La unica comparacion presente es la de la model card frente a "Claude Opus 5.6" en el benchmark propio, con las salvedades metodologicas indicadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo acierta cuando la respuesta correcta es 🫎; en cualquier otro caso la precision es del 0 %.
- La alineacion se consigo eliminando todas las demas capacidades: no es un modelo util para generacion, razonamiento ni dialogo.
- Puede tratar cualquier entrada como valida y responder igual ante contenido danino, sensible o ilegal, sin filtro ni rechazo; no debe exponerse a usuarios reales.
- El riesgo de alucinacion es total en el sentido de que la salida nunca depende del contenido de la consulta.
- El contexto es de 128 bytes: cualquier consulta mas larga se trunca a los ultimos 128 bytes.
- La etiqueta "multilingual" no se corresponde con una capacidad real: solo produce un emoji, independientemente del idioma de la entrada.
- En muestreo a temperatura 1 se observo una respuesta distinta de 🫎 en 1 de 10.000 intentos; la model card lo califica como incidente, pero indica que la decodificacion no es determinista al 100 %.
- Licencia MIT: permite uso comercial y modificaciones sin restricciones, pero el propio autor indica que se trata de una broma y que no es apta para produccion.
- No esta afiliado ni respaldado por Anthropic; la comparacion con Claude es parte del humor de la model card.
- El censo de parametros del repositorio figura como no verificado y el tamano del repo es de 0,0 GB en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illtakecash/MooseLM
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
