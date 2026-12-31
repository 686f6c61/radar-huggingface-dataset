# blueprint-ai-bot/glassnet-chat-100m

## Resumen

GlassNet 100M chat es un modelo de lenguaje conversacional de 100.357.640 parámetros desarrollado por blueprint-ai-bot, diseñado explícitamente para la interpretabilidad. Su particularidad es que la capa feed-forward intermedia es una capa de conceptos dispersa top-k (top-k = 2048 características por token y capa) que puede leerse e inspeccionarse causalmente mediante el comando `/explain` del bucle de chat incluido.

La arquitectura, definida en `glassnet_ctx.py`, usa d=768, 8 bloques, un anillo local de 256 tokens y un latente compartido de 512 dimensiones en fp16 por token (1.024 bytes por token, sin pérdida, con el banco residiendo en RAM), junto con su propio tokenizador BPE de vocabulario 5.656. Se entrenó desde cero sobre un pool local auditado en licencias de 156,2 millones de tokens (chat, matemáticas, código y libros), seguido de una fase de cobertura de respuestas con 2.875 pares pregunta-respuesta breves durante 18.000 pasos con lr 1e-5.

Es relevante ahora porque ofrece un punto de partida reproducible para estudiar cómo fluye la información en un transformer pequeño sin depender de modelos opacos: el checkpoint publica métricas de parada, acierto en sondas, aritmética y explicaciones causales, e incluso las hipótesis fallidas. Aun así, sus capacidades reales son muy limitadas por su escala y deben evaluarse con expectativas proporcionales a 100 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlassNet (transformer de 8 bloques, d=768, capa de conceptos top-k como feed-forward; anillo local de 256 tokens más latente compartido de 512 dimensiones fp16) |
| Parametros totales | 100.357.640 |
| Parametros activos | no disponible (no es MoE; la capa top-k activa 2.048 características por token y capa) |
| Longitud de contexto | 256 tokens (anillo local); latente compartido de 512 dimensiones por token |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch fp32/fp16; no se documentan formatos GGUF ni cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt); diccionario con clave `state_dict` y metadatos del script de ejecución |

## Arquitectura y entrenamiento

GlassNet combina un anillo local de 256 tokens con un latente compartido de 512 dimensiones en fp16 por token, de exactamente 1.024 bytes por token y sin pérdidas; el banco de latentes reside en RAM. El feed-forward intermedio se sustituye por una capa de conceptos dispersa que activa top-k = 2048 características por token y capa (variable de entorno `GLASSNET_TOPK=2048`), con un tokenizador BPE propio de vocabulario 5.656 definido en `tokenizer.json`. El modelo suma 100.357.640 parámetros en 8 bloques con d=768.

El preentrenamiento se realizó desde cero sobre 156,2 millones de tokens provenientes de un pool local auditado en licencias, con mezcla de chat, matemáticas, código y libros. Posteriormente se ejecutó una fase de cobertura de respuestas (pozo `POOL_SHORT_P 0.8`, 2.875 filas breves de pregunta-respuesta, 18.000 pasos, lr 1e-5) partiendo de `roll-BIG2-100M/best.pt`. El checkpoint publicado corresponde a `roll-ANSCOVK2048-100M/best.pt`, paso 17.749. Uno de los hallazgos documentados es que top-k = 1024 rendía 4,12109 CE frente a 3,58075 de un FFN plano emparejado, y que al reentrenar con top-k 2048 la CE bajó a 3,49369.

## Capacidades

- Generación de texto breve en inglés y conversación multi-turno corta (límite de contexto de 256 tokens).
- Parada autónoma: 5 de 5 generaciones terminan con etiqueta `<eos>` sin entrar en bucle (0 de 5 con repetición).
- Aritmética simple en pares vistos: 11 de 14 aciertos en la tabla 1..12; 3 de 10 en pares nunca entrenados (13..20).
- Respuestas exactas a sondas breves: 7 de 16 en la prueba de 16 preguntas (7 de las 11 verificables).
- Razonamiento causal explicable: comando `/explain` en el bucle de chat que reporta la contribución de las 4 características top por capa al puntaje de la respuesta (3,8 %, 4,7 % y 0,2 % en tres preguntas; controles con características aleatorias de 0,118, −0,255 y 0,036).
- Inspección interna: comandos `/xray`, `/stats`, `/save`, `/new` y `/quit` en el chat incluido.
- Nombres de características para 5.003 de las 49.152 características del modelo.
- Sin soporte documentado de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Investigación de interpretabilidad mecanicista: usar `/explain` y `/xray` para atribuir contribuciones de características top por capa en gambillas cortas, comparando con los controles aleatorios publicados (0,118, −0,255 y 0,036).
- Docencia y divulgación sobre transformers: el modelo pequeño, desde cero y con checkpoints y recetas públicas en `blueprint-ai-hq-git/glassnet` sirve para trazar la influencia de top-k, tamaño del pool y fases de entrenamiento en la pérdida cruzada.
- Reproducción de experimentos controlados: replicar la comparativa top-k 1024 frente a FFN plano (4,12109 frente a 3,58075 CE) y el reentrenamiento a top-k 2048 (3,49369 CE) como línea base metodológica.
- Análisis de la cobertura de nombres de concepto: cargar los 5.003 nombres disponibles de 49.152 características y estudiar la relación entre activación y precisión en sondas de 16 preguntas.
- Pruebas de parada y control de bucles en decodificación: usar el 5/5 de paradas con `<eos>` y 0/5 de bucles como caso de referencia de bajo coste para comparar políticas de terminación.
- Validación de pipelines de inferencia en CPU: el latente de 1.024 bytes por token y los 100,4 millones de parámetros permiten ejecutar el `glassnet_chat.py` y la sonda mínima con `torch` y `huggingface_hub`, sin GPU dedicada documentada.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| CE de chat en held-out | 3,11020 (paso 17.749) | `roll-ANSCOVK2048-100M/pool_meta.json` |
| Parada autónoma (`<eos>`) | 5 / 5; bucles 0 / 5 | `lens/runs/anscovk2048_gate.txt` |
| Sonda de 16 preguntas, respuestas exactas | 7 / 16 (7 de 11 verificables) | `lens/runs/ANSCOVK2048-GATE.json` |
| Tabla aritmética 1..12 | 11 / 14 | `lens/runs/ANSCOVK2048-ARITH.json` |
| Aritmética nunca entrenada (13..20) | 3 / 10 | mismo archivo |
| Explicación causal: cuota de las 4 características top por capa | 3,8 % / 4,7 % / 0,2 % (controles: 0,118 / −0,255 / 0,036) | `lens/runs/CHAT-EXPLAIN-ANSCOVK.txt` |
| Capa glass top-k 1024 frente a FFN plano emparejado | 4,12109 frente a 3,58075 CE; reentrenado a top-k 2048: 3,49369 | `lens/runs/K2048-VERDICT.txt` |
| Semillas del mismo receta | 5/5 parada; sondas 6/11 y 5/11; aritmética no vista 3/10, 0/10, 0/10 | model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 0,4 GB en el repositorio; con 100,4 millones de parámetros, la inferencia en fp32 ocupa aproximadamente 0,4 GB de memoria para pesos y algo más para activaciones y el banco de latentes en RAM (1.024 bytes por token). No se documentan requisitos formales de VRAM.
- GPU recomendadas: no disponible; el ejemplo oficial de sonda mínima carga el modelo con `map_location="cpu"` y ejecuta en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 1 GB de VRAM; incluso en CPU es viable por escala, aunque no se ofrecen latencias medidas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue oficial es `glassnet_chat.py --size 100M --ckpt glassnet-100m-chat.pt` del repositorio de GitHub, más la sonda mínima en Python.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Nota |
|---|---|---|---|---|
| GlassNet 100M chat | 100,4 M | 256 tokens | PyTorch .pt; AGPL-3.0 | Capa top-k explicable; 3,11020 CE en chat held-out |
| Modelos comparables de 100 M | no disponible | no disponible | no disponible | No se aportan referencias comparables en la información disponible |

No hay en la información proporcionada otros modelos de la misma clase (pequeficos desde cero con capas interpretables) que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Escala de 100 millones de parámetros: muchas respuestas factuales son incorrectas; la aritmética en pares no vistos es poco fiable (3 de 10) y no se replica en todas las semillas (3/10, 0/10, 0/10).
- `explain()` es causal pero parcial: las 4 características top por capa aportan un pequeño porcentaje del puntaje (3,8 %, 4,7 %, 0,2 %), mientras el resto se reparte entre centenares de características.
- Solo 5.003 de 49.152 características tienen nombre asignado, por lo que la inspección cualitativa queda cubierta parcialmente.
- Contexto limitado a 256 tokens, insuficiente para conversaciones largas, documentos o razonamiento extenso.
- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- Licencia AGPL-3.0: uso comercial posible pero con obligaciones copyleft de red si se ofrece como servicio; conviene revisarla antes de integrarla en producto propietario.
- Repositorio con 0 descargas y 0 likes y creado el 31 de diciembre de 2026: sin validación comunitaria externa ni soporte demostrado fuera del autor.
- Los pesos dependen de `GLASSNET_TOPK=2048`; ejecutar con otro valor altera el comportamiento del modelo.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar fuera de las métricas del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/blueprint-ai-bot/glassnet-chat-100m
- Repositorio principal (código, recetas, gates, hipótesis fallidas): https://github.com/blueprint-ai-hq-git/glassnet
- Paper: no disponible
- Blog o demos: no disponible
