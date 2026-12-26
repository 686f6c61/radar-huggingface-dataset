# Convergent-ch/Quasar-3.0-Max-800M

## Resumen

Quasar 3.0 Max 800M es un modelo de lenguaje conversacional en ingles de 805,4 millones de parametros, desarrollado por Convergent, un laboratorio independiente con sede en Suiza, y publicado con licencia Apache 2.0. Es una etapa posterior de Quasar 3.0-800M (entrenado desde cero) que conserva exactamente la misma estructura de pesos, tokenizador y formato de chat, y anade un segundo ajuste fino de chat sobre 71,2 millones de tokens de conversaciones de mayor calidad, instrucciones con restricciones, problemas verbales y texto enciclopedico, seguido de entrenamiento por preferencias (DPO) basado en comprobaciones automaticas de seguimiento de instrucciones.

El objetivo declarado no es ampliar el conocimiento del modelo, que sigue procediendo de los mismos 3.440 millones de tokens de preentrenamiento, sino mejorar la adecuacion de las respuestas: seguir instrucciones, mantener el tema y evitar la repeticion en bucle. Segun la propia model card, en la bateria de 60 prompts de chat de Convergent (tres semillas) Max supera 73 de 111 comprobaciones automaticas frente a 54 de Quasar 3.0, y entra en bucle en 1 de 180 respuestas frente a 53.

Su relevancia practica radica en el despliegue local: con cuantizacion Q8_0 ocupa unos 857 MB y funciona sin GPU con 4 GB de RAM, a unos 280 tokens por segundo en una RTX 3060 Ti, lo que lo hace apto para CPU, dispositivos de borde y entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 30 capas, hidden size 1536, 24 cabezas de atencion y 8 cabezas KV (GQA), SwiGLU de 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (857 MB); safetensors en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (bf16), `quasar-3.0-max.gguf` (Q8_0) |
| Tokenizador | BPE de Convergent (procedente de Zynthos-1), 32.768 tokens |
| Modelo base | Convergent-ch/Quasar-3.0-800M |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Llama, con 30 capas, dimension oculta de 1536, 24 cabezas de atencion y 8 cabezas KV (atencion agrupada por consultas), capa SwiGLU de 4096 intermedios, posiciones rotatorias (RoPE) y embeddings de entrada y salida atados. El preentrenamiento original de Quasar 3.0 se realizo desde cero sobre 3.440 millones de tokens, y Max no amplia ese corpus: la model card advierte explicitamente de que no sabe mucho mas que la version base y que sigue inventando datos.

El entrenamiento de Max consta de dos etapas ejecutadas integramente en una RTX 3060 Ti de 8 GB en aproximadamente 12 horas. La etapa 1 es un segundo ajuste fino supervisado (SFT) con LoRA de rango 128 y alpha 256 en todas las proyecciones de atencion y MLP (104 millones de parametros entrenables), fusionado posteriormente en los pesos; una epoca, 1.329 pasos de 32 secuencias de 2.048 tokens, tasa de aprendizaje 2e-4 con decaimiento coseno y perdida solo en las respuestas del asistente. El corpus suma 71,2 millones de tokens (53,0 millones entrenados) que combinan conversaciones magpie-ultra de SmolTalk (26,0M), articulos de Simple English Wikipedia (9,0M), OpenHermes (7,0M), instrucciones con restricciones (5,0M), MetaMathQA (4,0M), aritmetica paso a paso de Convergent (4,0M), codigo en Python, JavaScript, C++, C y HTML (3,0M), resumenes (3,0M), uso de la herramienta de busqueda web (2,5M), tareas de razonamiento (2,0M), self-oss-instruct (2,0M), reescritura (1,5M), explore-instruct (1,0M), conversaciones cotidianas (0,75M) e identidad del modelo (0,45M). Se filtraron las conversaciones en las que el asistente afirmaba ser de otra empresa, se negaba con formulas del tipo "como IA no puedo" o adoptaba un rol. La perdida de validacion en datos reservados del mismo mezcla bajo de 1,503 a 1,333.

La etapa 2 aplica DPO en varias rondas, la mayoria sobre instrucciones cuya respuesta es verificable automaticamente (numero de elementos de una lista, numero de frases, limites de palabras, respuestas si/no, resultados de problemas verbales). La ronda 1, que enfrentaba respuestas de referencia de SmolTalk contra las propias del modelo, fue rechazada porque alargo las respuestas hasta 205 palabras de media y empeoro los resultados. La ronda 2, con pares de respuestas propias (una que cumple la instruccion frente a otra que no), se conservo y sus pesos se promediaron al 50/50 con los de la etapa 1, ya que por si sola producia respuestas demasiado cortas. La ronda 3, con 604 pares nuevos muestreados del modelo promediado, aparece en la model card sin el resultado completo en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat y plantilla propia mediante `apply_chat_template`.
- Seguimiento de instrucciones con restricciones verificables: numero exacto de elementos en listas, numero de frases, limites de palabras y respuestas afirmativas o negativas.
- Aritmetica paso a paso y resolucion de problemas verbales de matemeticas (MetaMathQA), con una advertencia de muestreo: conviene usar `repeat_penalty 1.0` porque los calculos largos repiten numeros deliberadamente.
- Generacion y explicacion de codigo en Python, JavaScript, C++, C y HTML, entrenada con self-oss-instruct y datos de codigo.
- Resumen y reescritura de texto.
- Razonamiento de tipo enciclopedico sobre articulos de Wikipedia en ingles simple.
- Uso de herramientas (tool calling): la model card indica que Max invoca una herramienta `web_search` cuando se le ofrece y la pregunta requiere datos, con format de llamada a herramientas definido en el Modelfile de Ollama.
- Capacidad multilingue limitada al ingles; no consta soporte de otros idiomas.
- Deteccion de identidad propia ("I am Quasar 3.0 Max, made by Convergent").
- No se documentan capacidades de vision, audio, modo de pensamiento explicito ni agentes autonomos de multiples pasos.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde y CPU: con unos 857 MB en Q8_0 y 4 GB de RAM minima, el modelo puede ejecutarse en portatiles sin GPU, mini-PCs y contenedores pequenos para atencion al cliente de baja complejidad en ingles.
- Generacion con formato estricto de salida: gracias al entrenamiento DPO sobre instrucciones verificables, es adecuado para tareas donde se exige un numero exacto de elementos, frases o palabras, como listas de comprobacion, resumentes de longitud fija o respuestas si/no en clasificacion ligera.
- Deteccion y redaccion de pasos intermedios en tareas de calculo: el modelo incluye 35.716 ejemplos de aritmetica paso a paso y 17.379 problemas verbales, por lo que sirve para ejercicios educativos de matematicas elementales con `repeat_penalty` bajo.
- Prototipado de agentes con busqueda web: la plantilla de herramienta `web_search` permite integrarlo en un bucle de funcionamiento donde el modelo decide llamar a una herramienta cuando falta informacion factica; util en demos locales sin costes de API.
- Entrenamiento de codigo en entornos educativos: puede generar esqueletos y explicaciones en Python, JavaScript, C++, C y HTML dentro de un asistente docente sin conexion.
- Sumarizacion y reescritura de documentos cortos (hasta 2.048 tokens): util para normalizar textos, generar resumenes de parrafos o reformular contenido en ingles dentro de pipelines locales.
- Banco de pruebas de tecnicas de ajuste: al ser un modelo entrenado desde cero con SFT y DPO documentados paso a paso y ejecutados en una GPU de consumo, sirve de referencia reproducible para investigar alineacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion proporcionada por el autor es una prueba interna de 60 prompts de chat con tres semillas, 111 comprobaciones automaticas:

| Modelo | Comprobaciones superadas | Respuestas en bucle |
|---|---|---|
| Quasar 3.0 Max 800M | 73 / 111 | 1 de 180 |
| Quasar 3.0-800M | 54 / 111 | 53 de 180 |

| Metrica de entrenamiento | Valor |
|---|---|
| Perdida de validacion antes del SFT | 1,503 |
| Perdida de validacion despues del SFT | 1,333 |
| Longitud media de respuesta (ronda DPO rechazada) | 205 palabras |

## Requisitos de hardware

- Inferencia en CPU posible: 4 GB de RAM minimos, sin GPU requerida, aproximadamente 1 GB de memoria para el GGUF Q8_0 (857 MB en disco).
- Cuantizacion Q8_0 con Ollama en una RTX 3060 Ti: unos 280 tokens por segundo segun el autor.
- GPU de consumo: cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, etc.); el entrenamiento de Max se completo en una RTX 3060 Ti de 8 GB en unas 12 horas.
- GPU de datacenter: no son necesarias; A100 u H100 resultan sobredimensionadas para este tamano.
- Opciones de despliegue documentadas: Ollama (con Modelfile incluido en el repositorio), llama.cpp via GGUF, Transformers, y compatibilidad con text-generation-inference y endpoints segun las etiquetas del Hub.
- Ajustes de muestreo recomendados en el Modelfile: `temperature 0.3`, `top_p 0.9`, `repeat_penalty 1.15`; para aritmetica, `repeat_penalty 1.0`.
- Latencia estimada: no disponible salvo el throughput citado de 280 tokens por segundo en RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento interno (111 comprobaciones) | Disponibilidad |
|---|---|---|---|---|---|---|
| Quasar 3.0 Max 800M | 805,4M | 2.048 | en | Apache 2.0 | 73/111; 1 bucle de 180 | Hub + GGUF + Ollama |
| Quasar 3.0-800M | 805,4M | 2.048 | en | Apache 2.0 (segun el modelo base) | 54/111; 53 bucles de 180 | Hub + GGUF + Ollama |
| Otros modelos de 800M comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion cuantificada en la informacion disponible es contra su propio modelo base, Quasar 3.0-800M; no hay datos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Conocimiento limitado: procede de 3.440 millones de tokens de preentrenamiento, una cantidad pequena; la model card advierte de que el modelo sigue inventando hechos.
- Riesgo de alucinacion alto en preguntas facticas; el uso de la herramienta de busqueda web mitiga parcialmente el problema pero no lo elimina.
- Solo ingles: no hay soporte acreditado de otros idiomas, incluido el castellano.
- Contexto de 2.048 tokens: insuficiente para documentos largos o conversaciones multi-turno extensas.
- Tendencia a bucles de repeticion sin penalizacion: incluso en Max, el autor recomienda `repeat_penalty 1.15` para conversacion normal y desactivarla (`1.0`) solo en calculos largos.
- La ronda de DPO con respuestas de referencia produjo respuestas excesivamente largas (205 palabras de media) y peores resultados; el ajuste final es un promedio 50/50 de pesos, por lo que es posible que persistan respuestas algo mas cortas de lo deseado en preguntas de conocimiento.
- No se documentan evaluaciones estandar de sesgo, toxicidad ni seguridad; el filtrado descrito solo elimina afirmaciones de identidad ajena, negativas del tipo "como IA no puedo" y juegos de rol en los datos de SFT.
- Licencia Apache 2.0: no impone restricciones de uso comercial, aunque no se detallan terminos adicionales mas alla de la licencia declarada en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
- Modelo base Quasar 3.0-800M: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-0-max-800m
- Ejecucion local (Convergent): https://convergent-web.vercel.app/run-locally
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/smoltalk , https://huggingface.co/datasets/wikimedia/wikipedia , https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
