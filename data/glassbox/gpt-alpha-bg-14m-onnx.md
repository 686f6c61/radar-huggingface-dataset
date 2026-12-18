# glassbox/gpt-alpha-bg-14m-onnx

## Resumen

`gpt-alpha-bg-14m-onnx` es un modelo de lenguaje de 13,77 millones de parámetros para búlgaro, desarrollado por el usuario `glassbox` y entrenado desde cero sobre un corpus mixto de libros, noticias, wiki y foros (~300 millones de tokens). Su rasgo diferencial no es el rendimiento, sino el formato: se distribuye como grafo ONNX cuantizado a int8 de 17,3 MB, lo que permite incrustarlo como recurso estático y ejecutarlo íntegramente en una pestaña del navegador mediante `onnxruntime-web`, sin servidor ni GPU.

La arquitectura es un transformer tipo GPT con contexto de 256 tokens y vocabulario de 8.192 entradas, con un tokenizador BPE a nivel de byte portado a TypeScript y fijado id a id contra la implementación en Python. El modelo está pensado para dos tareas concretas: generación de texto búlgaro estilísticamente plausible y puntuación de perplejidad (bits por carácter) para filtrar fluidez en salidas de OCR, ASR o traducción automática, en entornos offline y del lado del cliente.

Es relevante ahora porque demuestra empíricamente que, a esta escala, la dieta de datos importa más que el número de parámetros: con menos de la mitad de tamaño que dos modelos hermanos de 29M entrenados solo con ficción, obtiene 2,0620 bpc en un conjunto externo de evaluación. Además, cuantifica el coste real de la cuantización int8 (+0,0018 bpc) y documenta una discrepancia entre kernels de ONNX Runtime que afecta a la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), entrenado desde cero |
| Parametros totales | 13.772.172 (13,77M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 dinamico (17,3 MB) y fp32 (68,0 MB) |
| Idiomas soportados | Bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, ejes dinamicos), tokenizador en JSON (`bg15m.tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 13,77M de parámetros con vocabulario de 8.192 tokens y ventana de contexto de 256 tokens. El grafo ONNX exportado es una única función sin estado: `idx: int64 [batch, seq] -> logits: float32 [batch, seq, 8192]`, con ambos ejes dinámicos y sin caché KV en el grafo, de modo que la misma llamada sirve para la ingesta del prompt y para la decodificación token a token. A 256 tokens de contexto, el recálculo completo por token resulta lo bastante rápido en navegador y mantiene el artefacto en un solo fichero sin sesión que gestionar.

El entrenamiento se realizó sobre un corpus búlgaro mixto y depurado (libros, noticias, wiki, foros) de aproximadamente 300 millones de tokens, con una sola pasada: 18.300 iteraciones sin repetir ningún ejemplo. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones. La innovación destacable es de método más que de arquitectura: el modelo se usa como banco de pruebas para medir el efecto de la dieta de datos frente al tamaño, y para medir con precisión el coste de la cuantización int8. El tokenizador BPE a nivel de byte se portó a TypeScript y se fijó id a id contra la implementación Python sobre 512 frases reales; el runner del navegador se validó contra logits y perplejidades de referencia.

## Capacidades

- Generación de texto en búlgaro con el registro al que se oriente el prompt (fluidez gramatical alta para su tamaño).
- Puntuación de perplejidad / bits por carácter para ordenar frases candidatas por naturalidad, de forma offline y en cliente.
- Filtro de fluidez sobre salidas de OCR, ASR o traducción automática.
- Ejecución en navegador con `onnxruntime-web` y en Python con `onnxruntime` + `tokenizers`.
- Inferencia determinista en modo greedy dentro de un mismo backend (con caveats entre backends, ver limitaciones).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad de conocimiento factual prácticamente nula: el propio autor documenta que el modelo "no sabe cosas".

## Casos de uso

- Filtro de fluidez en pipelines de OCR o ASR en búlgaro: para cada transcripción candidata se calcula el bpc con el grafo int8 y se descartan las hipótesis con puntuación anómala, todo en el cliente y sin enviar texto a un servidor.
- Reordenación (reranking) de hipótesis de traducción automática: dado un conjunto de traducciones candidatas al búlgaro, el modelo las puntúa por perplejidad y se selecciona la más natural, aprovechando que la métrica es comparable entre frases del mismo tokenizador.
- Corrección de texto asistida en el navegador: integrado en un editor web, el modelo puntúa la frase corregida frente a la original y sugiere la variante con menor bpc, con la ventaja de que el texto del usuario nunca sale del dispositivo.
- Demostración educativa de un LM en una pestaña: el propio autor lo despliega en una página de "live-lm"; sirve para enseñar tokenización, decodificación greedy y perplejidad sin infraestructura.
- Generación de texto búlgaro de relleno o sintético para pruebas: completar plantillas y generar variaciones estilísticas en tests de interfaz o de motores de búsqueda, donde el contenido no necesita ser factualmente correcto.
- Evaluación comparativa de cuantización y backends: el modelo y sus scripts de verificación permiten reproducir la comparación fp32 frente a int8 y detectar divergencias entre kernels wasm y CPU en un caso de estudio pequeño y controlado.
- Prototipado de modelos de lenguaje desde cero: al ser entrenado from-scratch con receta y corpus documentados, sirve como referencia para experimentos de dieta de datos a escala de decenas de millones de parámetros.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Bits per character (int8) | 2,0638 |
| Bits per character (fp32) | 2,0620 |

Conjunto de evaluación: `thebogko/bulgarian-grammar-mistakes`, frases `correct`, 100.000 caracteres retenidos.

Comparación de dieta de datos declarada por el autor:

| Modelo | Parametros | Corpus | bpc, held-out externo |
|---|---|---|---|
| Este modelo | 13,77M | Mixto, una epoca | 2,0620 |
| Hermano solo-libros | 29,37M | Ficcion | 2,0765 |
| Modelo anterior era-libros | 29,36M | Ficcion | 2,1304 |

Coste medido de la cuantizacion (misma invocacion, mismo slice held-out):

| Variante | Tamano | Max dif. abs. de logit vs PyTorch | Acuerdo top-1 | bpc held-out |
|---|---|---|---|---|
| `bg15m.onnx` (fp32) | 68,0 MB | 1,7e-05 | 1,00 | 2,0620 |
| `bg15m.int8.onnx` (int8 dinamico) | 17,3 MB | 0,55 | 1,00 | 2,0638 |

El autor indica que la cuantizacion int8 cuesta +0,0018 bpc, aproximadamente una quincuagesima parte de lo que aporto cambiar la dieta de datos (0,086 bpc). No se han publicado resultados de benchmarks de conocimiento, razonamiento o código en la información disponible; el autor señala que el modelo está "a nivel de azar" en EXAMS en zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en int8 (17,3 MB de pesos mas activaciones) y en torno a 100 MB en fp32 (68,0 MB de pesos); cabe en cualquier equipo, incluido un móvil.
- GPU recomendadas: no requiere GPU; el caso de uso principal es CPU o wasm en navegador. Cualquier GPU consumer (por ejemplo RTX 4090) ejecutaría el grafo con latencia despreciable, pero no aporta ventaja práctica.
- Cabe en GPU consumer: sí, en todas, y también en CPU sin aceleración.
- Opciones de despliegue: `onnxruntime` en Python, `onnxruntime-web` en navegador (caso principal), y cualquier runtime compatible con ONNX opset 17. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y escala.
- Latencia y throughput: no se publican cifras concretas; el autor afirma que a 256 tokens de contexto el recálculo completo por token es "lo bastante rápido en navegador". El grafo no incluye caché KV, por lo que la decodificación es O(n) por token en lugar de O(1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bpc held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-alpha-bg-14m-onnx` | 13,77M | 256 | 2,0620 (fp32) / 2,0638 (int8) | MIT | ONNX int8 y fp32 en Hugging Face |
| Hermano solo-libros | 29,37M | No disponible | 2,0765 | No disponible | No disponible en la informacion |
| Modelo anterior era-libros | 29,36M | No disponible | 2,1304 | No disponible | No disponible en la informacion |
| Hermano de 91,26M | 91,26M | No disponible | No disponible (92,3% de preferencia emparejada en pares error/correccion) | No disponible | No disponible en la informacion |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual nulo: el autor documenta que produce búlgaro fluido y gramatical pero incorrecto (el ejemplo de la capital de Bulgaria). Está a nivel de azar en EXAMS en zero-shot.
- Riesgo de alucinación alto en cualquier pregunta que requiera hechos; no debe usarse como fuente de información.
- Contexto muy corto (256 tokens), lo que limita conversaciones multi-turno y documentos largos.
- Monolingüe: solo búlgaro; no hay capacidades multilingües.
- Reproducibilidad entre backends: los kernels int8 de wasm y CPU de ONNX Runtime difieren hasta 0,12 en un logit; en 72 pasos greedy se produjo exactamente un cambio de argmax con margen de 0,028, y un solo cambio redirige toda la continuación. El acuerdo top-1 de 1,00 no debe leerse como determinismo.
- La cuantización int8 mueve el peor logit en 0,55 aunque el ranking se mantenga en la sonda; para tareas sensibles conviene usar fp32 o comparar distribuciones en lugar de cadenas muestreadas.
- Resultados con una sola semilla por configuración: el autor pide leerlos como evidencia sobre la dieta de datos más que como un margen medido con precisión.
- Licencia MIT, permisiva para uso comercial; aun así, el tamaño del modelo hace inviable su uso en producción para generación de contenido fiable.
- El nombre de los ficheros (`bg15m`) no coincide con el recuento real de parámetros (13,77M), lo que puede confundir en integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-14m-onnx
- Demo en navegador (live-lm): https://restorer-interp-lab.iksnerd.workers.dev/live-lm
- Dataset de entrenamiento: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset de evaluación: https://huggingface.co/datasets/thebogko/bulgarian-grammar-mistakes
