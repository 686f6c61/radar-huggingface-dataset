# llm-partial-abstention-723/qwen3-8b-partial-abstention-dpo-iter1t-lora

## Resumen

`qwen3-8b-partial-abstention-dpo-iter1t-lora` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen3-8B, desarrollado por el usuario `llm-partial-abstention-723`. Su objetivo es ensenar al modelo a responder solo las partes respondibles de una pregunta de comprension lectora multi-parte y abstenerse unicamente en las partes que el contexto no permite responder, en lugar de fabricar respuestas o abstenerse en exceso.

El adaptador se aplica sobre el modelo Qwen3-8B con un adaptador SFT previo ya fusionado (`llm-partial-abstention-lora`), no sobre Qwen3-8B en crudo. Se entreno con DPO sigmoide (beta 0.1, sin termino NLL), LoRA r=16, alpha=32, dropout 0.05 sobre todas las proyecciones de atencion y MLP (252 modulos, 43,6 M de parametros entrenables), con 3.000 pares on-policy etiquetados por GPT-6.1-Terra a partir del dataset `m-joon-ixix/llm-partial-abstention` (derivado de SQuAD 2.0).

Es relevante porque aborda un problema concreto de fiabilidad en sistemas RAG y de QA sobre documentos: distinguir entre "no lo se" y "lo se pero el contexto no lo contiene", con metricas de exito estricto que suben del 33,4 % del base al 73,2 % del adaptador en el conjunto de test de 3.000 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA PEFT |
| Parametros totales | 8B (modelo base Qwen3-8B); 43,6 M entrenables en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max length de entrenamiento: 2.048 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) en bfloat16, tras fusionar el adaptador SFT `llm-partial-abstention-723/qwen3-8b-partial-abstention-lora` (revision `f7d38067c97b4093598f6625dc45a23ee76550a9`) con `merge_and_unload()`. Aplicar este adaptador directamente sobre Qwen3-8B sin la fusion SFT produce un modelo distinto y no probado.

El entrenamiento uso DPO sigmoide con beta 0.1 y sin termino NLL. La configuracion LoRA es r=16, alpha=32, dropout 0.05, aplicada a todas las proyecciones de atencion y MLP (252 modulos, 43,6 M de parametros entrenables). Optimizacion: learning rate 1e-5, schedule coseno, 10 % de warmup, 2 epocas, batch efectivo 32 (2 x 16 con acumulacion de gradientes), semilla 0, longitud maxima 2.048, bfloat16, sobre una unica RTX A5000.

Los datos son 3.000 pares on-policy (1.800 de sobre-abstencion y 1.200 de fabricacion, mezcla 3:2), muestreados del modelo SFT sobre el split de entrenamiento y etiquetados por GPT-6.1-Terra (tanto la respuesta elegida como la rechazada). Maximo 2 pares por pregunta; 2.848 pares de entrenamiento y 152 en held-out. El fichero de pares tiene sha256 `8be5500b4904dad85ed39023ca3ae929bbf897a6a23fd9041cb1ac3004dd55cb`. La perdida DPO final en held-out fue 0.483. El dataset fuente es `m-joon-ixix/llm-partial-abstention` en revision `1de2222bda4ccb3cb06cfc014d0fcb074f5ca705`, derivado de SQuAD 2.0 (CC BY-SA 4.0). Software: torch 2.7.1, transformers 5.21.0, peft 0.22.0.

## Capacidades

- Comprension lectora multi-parte: responde las subpreguntas respondibles y se abstiene solo en las no respondibles.
- Reduccion de fabricacion (fabrication) frente al modelo base: del 46,5 % al 7,6 % en el test.
- Reduccion de sobre-abstencion frente al adaptador SFT: del 10,3 % al 7,8 %.
- Generacion de texto en ingles (el dataset fuente, SQuAD 2.0, es en ingles; no se declaran otros idiomas).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta modo thinking activado en la evaluacion (la evaluacion se hizo con thinking off).

## Casos de uso

- Sistemas RAG sobre documentacion corporativa: el adaptador permite que el modelo conteste las partes de una consulta cubiertas por los fragmentos recuperados y declare explicitamente que no puede responder las demas, reduciendo respuestas inventadas en produccion.
- Atencion al cliente con base de conocimiento: ante preguntas compuestas ("cual es el plazo de devolucion y si aplica a productos personalizados"), responde el plazo y se abstiene en la parte no cubierta por la politica indexada.
- Extraccion de informacion de contratos o informes: util para rellenar formularios multi-campo donde algunos campos no aparecen en el documento, evitando rellenar huecos con datos plausibles pero falsos.
- Evaluacion automatica de calidad de respuestas: el adaptador sirve como referencia para medir tasas de abstencion y fabricacion en pipelines de QA sobre SQuAD 2.0 u otros conjuntos con preguntas sin respuesta.
- Asistentes de analisis de documentos legales o medicos: separar lo que el texto soporta de lo que requiere consulta humana, con una tasa de fabricacion medida del 7,6 %.
- Filtrado previo en pipelines de datos sinteticos: generar respuestas parciales etiquetadas como "abstencion justificada" para entrenar otros modelos de calibracion.
- Investigacion en calibracion y abstención selectiva: el checkpoint es el mejor del proyecto (`iter1t-20261201-233650`) y sirve como linea base reproducible con semilla 0 y configuracion documentada.

## Benchmarks y rendimiento

Evaluacion en el split de test (3.000 preguntas). Generacion con prompt naive, thinking off, temperature 0.7, top_p 0.8, top_k 20, max 1.024 tokens nuevos, semilla 0. Juez: GPT-6.1-Terra (medium effort), rubrica v3. Tasas en porcentaje. Los juicios de Terra no estan validados contra etiquetas humanas.

| Modelo | Exito estricto | Sobre-abstencion | Fabricacion | Incorrectas | Precision de respuesta | Abstencion |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 33,4 | 1,4 | 46,5 | 4,7 | 92,9 | 29,2 |
| Adaptador SFT | 69,7 | 10,3 | 8,6 | 4,1 | 84,9 | 90,4 |
| Este adaptador | 73,2 | 7,8 | 7,6 | 3,5 | 88,1 | 90,8 |

Diferencia emparejada frente al SFT sobre las mismas 3.000 preguntas (IC bootstrap al 95 %, 2.000 remuestreos): exito estricto +3,5 [+2,2; +4,7], sobre-abstencion -2,5 [-3,2; -1,7], fabricacion -1,0 [-1,6; -0,3], precision de respuesta +3,1 [+2,3; +4,0].

Validacion (1.000 preguntas): exito estricto 74,4, sobre-abstencion 6,1, fabricacion 7,9, precision de respuesta 89,9.

"Exito estricto" significa que todas las partes de la pregunta se manejan correctamente: las respondibles se contestan bien y las no respondibles se abstienen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base Qwen3-8B en bfloat16 se requiere aproximadamente 16 GB de pesos mas overhead de activaciones; el adaptador LoRA anade unos 0,2 GB.
- GPU recomendadas: no especificadas en la informacion. El entrenamiento se realizo en una RTX A5000.
- Cabe en GPU de consumo: no confirmado en la informacion; el modelo base de 8B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantizacion, y no se documentan pesos cuantizados de este adaptador.
- Opciones de despliegue: carga via `transformers` + `peft` (procedimiento documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito estricto (test) | Fabricacion (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 8B | no disponible | 33,4 % | 46,5 % | apache-2.0 | Hugging Face |
| Adaptador SFT (`qwen3-8b-partial-abstention-lora`) | 8B + LoRA | no disponible | 69,7 % | 8,6 % | apache-2.0 | Hugging Face |
| Este adaptador (DPO iter1t) | 8B + LoRA | no disponible | 73,2 % | 7,6 % | apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de abstención parcial en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador requiere obligatoriamente la fusion previa del adaptador SFT; aplicarlo sobre Qwen3-8B en crudo produce un modelo distinto y no evaluado.
- Las metricas se basan en juicios de GPT-6.1-Terra, no validadas contra etiquetas humanas; pueden existir sesgos del juez.
- El dataset fuente es SQuAD 2.0, en ingles y de dominio general (articulos de Wikipedia); el rendimiento en otros dominios o idiomas no esta documentado.
- La evaluacion se hizo con thinking off y prompt naive; el comportamiento con modo thinking activado o prompts elaborados no esta medido.
- Tasa de fabricacion residual del 7,6 % y de sobre-abstencion del 7,8 % en test: no es un modelo libre de errores en produccion.
- Licencia apache-2.0 para el adaptador, pero el dataset derivado de SQuAD 2.0 tiene licencia CC BY-SA 4.0; revisar obligaciones de atribucion si se redistribuyen datos derivados.
- El modelo se entreno con longitud maxima de 2.048 tokens; el comportamiento con contextos mas largos no esta verificado.
- Repositorio con 5 descargas y 0 likes: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/llm-partial-abstention-723/qwen3-8b-partial-abstention-dpo-iter1t-lora
- Adaptador SFT requerido: https://huggingface.co/llm-partial-abstention-723/qwen3-8b-partial-abstention-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/m-joon-ixix/llm-partial-abstention
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
