# detectivevoke/Mistral-5-Nano-Concise-GGUF

## Resumen

Mistral-5-Nano-Concise-GGUF es la version cuantizada en formato GGUF de Mistral-5-Nano-Concise, un fine-tune del modelo MoE Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) desarrollado por el usuario detectivevoke. El objetivo es corregir el exceso de razonamiento del modelo base: enseña al modelo a alcanzar la misma respuesta con una cadena de pensamiento mas corta, reduciendo el consumo de tokens en tareas de codigo, matematicas y llamadas a herramientas sin perder precision.

El modelo conserva la arquitectura del original (aproximadamente 98.500 millones de parametros totales, de los cuales unos 7.000 millones estan activos por token, segun la nomenclatura A7B) y se distribuye en tres cuantizaciones GGUF (Q4_K_M, Q8_0 y BF16) pensadas para llama.cpp. Incluye las capas MTP (multi-token prediction) para decodificacion especulativa, lo que permite acelerar la inferencia. Su relevancia actual radica en que reduce hasta un 63 % los tokens generados en HumanEval y un 52 % en llamadas a herramientas, lo que se traduce directamente en menor coste y latencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas MTP |
| Parametros totales | 98.492.739.727 |
| Parametros activos | ~7.000 millones (nomenclatura A7B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (expertos en MXFP4 en todas las variantes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | GGUF (dividido en 2 partes por cuantizacion) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview). Los expertos enrutados constituyen la mayor parte de los parametros y se distribuyen en MXFP4 sin modificar; las cuantizaciones GGUF solo afectan al tronco compartido, por lo que los tamanos son cercanos (53,0 GB para Q4_K_M, 55,2 GB para Q8_0 y 59,9 GB para BF16). Las capas MTP se mantienen para decodificacion especulativa.

El fine-tune se construyo con DPO sobre LoRA (rango 32, beta 0,1, con un pequeno termino SFT sobre las respuestas preferidas), detenido en el paso 30, momento en el que los pares de validacion prefieren la respuesta corta el 94,7 % de las veces. Los datos se generaron con el propio modelo base: 4.800 preguntas respondidas cuatro veces cada una (GSM8K-train, MATH, MBPP, LeetCode y ToolACE), verificadas automaticamente para formar 2.698 pares, de los cuales 225 quedaron reservados para validacion. No se usaron preguntas de HumanEval, GSM8K-test ni MATH-500, ni respuestas de otros modelos.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento conciso (etiquetas think).
- Generacion de codigo: evaluado en HumanEval y entrenado con MBPP y LeetCode.
- Razonamiento matematico: evaluado en GSM8K y entrenado con GSM8K-train y MATH.
- Tool calling / function calling con salida JSON valida (ningun JSON invalido en las 250 preguntas ToolACE de evaluacion).
- Razonamiento multi-paso y uso de agentes, con cadenas de pensamiento mas breves y estilo telegrafico.
- Decodificacion especulativa mediante capas MTP.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de 32.768 tokens y reduce el coste por respuesta al emitir menos tokens de razonamiento, manteniendo la precision en la seleccion de herramientas.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD a traves de la API compatible con OpenAI de llama-server, con soporte de tool calling mediante `--jinja` y un 63 % menos de tokens en HumanEval.
- Agentes con llamadas a herramientas: el modelo reduce un 52 % los tokens en el conjunto de ToolACE y acierta la herramienta correcta en 189 de 200 casos, lo que lo hace adecuado para orquestadores de agentes con presupuesto de tokens ajustado.
- Asistentes de resolucion de problemas matematicos: con un 39 % menos de tokens en GSM8K y precision practicamente identica (243,0 frente a 244,5), encaja en aplicaciones educativas o de calculo rapido.
- Despliegue en un unico servidor GPU: el Q4_K_M alcanza unos 146 tokens/s en una H200 con todas las capas en GPU, apto para servicios de alto volumen con presupuesto de hardware acotado.
- Prototipado local con llama.cpp: al estar en GGUF y soportar cuantizacion Q4_K_M de 53 GB, permite pruebas en estaciones con memoria suficiente y sin infraestructura de servidores dedicada.
- Evaluacion comparativa de tecnicas de razonamiento: sirve como referencia para estudiar DPO aplicado a la longitud de la cadena de pensamiento, ya que toda la metodologia y los datos de entrenamiento estan documentados.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de dos semillas, muestreo recomendado temperature 1.0, top_p 1.0, min_p 0.005, reasoning_effort high):

| Benchmark | Base: correctas | Concise: correctas | Base: tokens | Concise: tokens | Cambio en tokens |
|---|---|---|---|---|---|
| HumanEval (164) | 159,5 | 158,0 | 182.944 | 68.641 | −63 % |
| GSM8K (250 preguntas) | 244,5 | 243,0 | 92.459 | 56.190 | −39 % |
| Tool calls, exact match (200) | 165,0 | 166,0 | — | — | — |
| Tool calls, herramienta correcta (200) | 186,0 | 189,0 | — | — | — |
| Preguntas sin llamada respondidas sin herramienta (50) | 37,5 | 39,0 | — | — | — |
| Conjunto de tool calls, total 250 | — | — | 84.406 | 40.579 | −52 % |

El autor indica que las diferencias de precision estan dentro del ruido entre semillas (1-2 puntos). La mediana de caracteres de razonamiento en HumanEval baja de 1.487 a 674, mientras que las respuestas finales mantienen su longitud.

## Requisitos de hardware

- VRAM estimada: unos 53 GB para Q4_K_M, 55,2 GB para Q8_0 y 59,9 GB para BF16 (tamanos de fichero de los pesos, sin contar overhead de contexto KV).
- GPU recomendadas: H200 (donde el Q4_K_M registra ~146 tokens/s con todas las capas en GPU); no se han publicado datos para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencionales (24 GB o menos) sin offload parcial a RAM o disco, dado el tamano minimo de 53 GB.
- Opciones de despliegue: llama.cpp (build del 18 de diciembre de 2026 o posterior, con soporte NemoChonk), llama-server con API compatible con OpenAI y tool calls mediante `--jinja`. No se mencionan vLLM, Ollama ni TGI.
- Carga: cada cuantizacion esta dividida en dos ficheros; hay que apuntar a `-00001-of-00002` y llama.cpp carga la segunda parte automaticamente.
- Latencia y throughput: ~146 tokens/s con Q4_K_M en una H200; no hay mas mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Concise-GGUF | 98,5 B totales / ~7 B activos | 32.768 | HumanEval 158,0; GSM8K 243,0; −63 % / −39 % tokens | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) | 98,5 B totales / ~7 B activos | no disponible | HumanEval 159,5; GSM8K 244,5 (referencia del autor) | Mistral 5 Ecosystem Open-Weight | Pesos originales de Mistral |
| Mistral-5-Nano-Concise | 98,5 B totales / ~7 B activos | no disponible | Identico al GGUF en BF16 (mismo tronco) | Mistral 5 Ecosystem Open-Weight | Pesos sin cuantizar en Hugging Face |

No se dispone de datos de otros modelos de la misma categoria fuera del ecosistema Mistral 5 Nano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado especificamente; las metricas publicadas solo cubren codigo, matematicas y tool calling.
- El razonamiento intermedio es telegrafico y pierde palabras de relleno; puede resultar poco legible si se expone al usuario final.
- Las diferencias de precision entre el modelo base y el fine-tune (1-2 puntos) estan dentro del ruido entre semillas, por lo que no debe asumirse mejora de precision.
- Idiomas soportados: no disponible; no hay evaluacion multilingue publicada.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada); requiere revision de `LICENSE.md` antes de uso comercial y cumple con la obligacion de atribucion ("2026 - Mistral").
- El modelo es un derivado de Mistral 5 Nano; las condiciones de la licencia original se heredan.
- Requiere llama.cpp con soporte NemoChonk (build del 18 de diciembre de 2026 o posterior); versiones anteriores no cargaran el modelo.
- El repositorio ocupa 168,1 GB en total al incluir las tres cuantizaciones; es necesario descargar solo la variante deseada.
- No hay datos de descargas ni valoraciones (0 descargas, 0 likes en el momento de la consulta), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- Modelo base (fine-tune): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Licencia: LICENSE.md en el repositorio de Hugging Face
