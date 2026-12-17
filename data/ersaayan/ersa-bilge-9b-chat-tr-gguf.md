# ersaayan/Ersa-Bilge-9B-Chat-TR-GGUF

## Resumen

Ersa-Bilge-9B-Chat-TR-GGUF es la distribucion cuantizada en formato GGUF del modelo conversacional turco Ersa-Bilge-9B-Chat-TR (v0.2), publicado por el usuario ersaayan. Se trata de un modelo de 9.031.693.312 parametros (aproximadamente 9B) afinado sobre el checkpoint base BILGEM-AI/Bilge-9B-base, con modo de razonamiento hibrido ("hybrid-thinking") que puede activarse o desactivarse mediante las directivas `/think` y `/no_think` en el mensaje del usuario. Esta orientado exclusivamente al turco (`tr`) y al pipeline de generacion de texto conversacional.

La relevancia de esta publicacion reside en que ofrece versiones listas para `llama.cpp` en siete cuantizaciones distintas (desde Q8_0 de 9,60 GB hasta IQ3_M de 4,25 GB), con metricas de perplexity medidas sobre un conjunto de validacion reservado y velocidades de generacion medidas en una A100. El autor documenta explicitamente que no se realizo destilacion deliberada desde APIs cerradas (Claude, GPT, Gemini), aunque advierte que el dataset Marul-SFT-TR incluido en el entrenamiento tiene un generador no declarado, por lo que esa garantia no puede extenderse a ese origen concreto.

El modelo no es un producto oficial de TUBITAK BILGEM ni cuenta con su aprobacion, y se distribuye bajo la Bilge Community License 1.0, que exige mantener la atribucion "Built with Bilge" y el enlace a la licencia en cualquier obra derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BILGEM-AI/Bilge-9B-base; el autor no detalla el tipo de transformer) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` y la medicion de PPL se realizo con 2.048 tokens de contexto |
| Tipos de cuantizacion | BF16 (referencia), Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M |
| Idiomas soportados | turco (`tr`) |
| Licencia | Bilge Community License 1.0 (`bilge-community-license-1.0`) |
| Formato de pesos | GGUF (generado con llama.cpp b13394); el modelo base se distribuye en safetensors segun el Hub, aunque no se detalla en la card |
| Tamano del repositorio | 38,3 GB |
| Pre-tokenizer | `bilge` (soportado en llama.cpp upstream; requiere b13394 o superior) |
| Metodo de cuantizacion | importance matrix (imatrix) para Q6_K y cuantizaciones inferiores; Q8_0 sin imatrix |
| Modo de razonamiento | hibrido, controlado por `/think` y `/no_think` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo deriva de BILGEM-AI/Bilge-9B-base y ha sido afinado para conversacion en turco con capacidad de razonamiento hibrido, es decir, un modo en el que el modelo puede emitir etiquetas think antes de la respuesta final y que se activa o desactiva mediante directivas en el prompt. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El autor indica que el conjunto de datos de entrenamiento incluye Marul-SFT-TR (de Ahmet Karakus, Marul AI, bajo licencia Apache-2.0), cuyo modelo generador no ha sido declarado publicamente. Se afirma que no se realizo destilacion deliberada desde APIs cerradas de Claude, GPT o Gemini, pero se reconoce que esa garantia no puede aplicarse al origen Marul-SFT-TR al desconocerse su generador. La cuantizacion se realizo con llama.cpp b13394; para Q6_K y cuantizaciones inferiores se calculo una importance matrix (imatrix) sobre un texto turco limpio separado del conjunto de entrenamiento, mientras que Q8_0 no la requirio.

## Capacidades

- Generacion de texto conversacional en turco, con soporte de conversaciones multi-turno mediante chat template propio.
- Razonamiento hibrido: modo de pensamiento activable con `/think` y desactivable con `/no_think`; por defecto el pensamiento esta desactivado si el template no recibe `enable_thinking`.
- Capacidad de razonamiento en modo pensamiento (etiquetas think) orientada a tareas que requieren pasos intermedios antes de la respuesta.
- Generacion de codigo y matematicas: no se documenta de forma explicita en la model card, por lo que no puede confirmarse como capacidad verificada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun el campo `language: tr`; no se documenta soporte de otros idiomas.
- Capacidades especiales: modo de pensamiento hibrido (unica capacidad diferencial documentada); no se mencionan vision ni audio.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con un contexto de al menos 8.192 tokens (valor usado en el ejemplo de ejecucion), adecuado para historiales de conversacion de longitud media en un entorno de soporte.
- Asistentes conversacionales en local para usuarios turcohablantes: gracias a las cuantizaciones Q4_K_M (5,53 GB) e IQ3_M (4,25 GB), puede desplegarse en equipos de consumo con GPU de 8-12 GB de VRAM, ofreciendo un asistente privado sin dependencia de APIs externas.
- Modo razonamiento para tareas de analisis: activando `/think`, el modelo puede emplearse en tareas que requieren descomposicion en pasos intermedios (analisis de textos, resolucion de problemas planteados en turco), siempre que se reserve un presupuesto de generacion de al menos 4.096 tokens.
- Generacion de contenido en turco: redaccion de textos, resumenes y respuestas en turco en aplicaciones editoriales o de soporte interno, con la ventaja de que la cuantizacion Q8_0 mantiene una perplexity casi identica a BF16 (+0,1 %).
- Evaluacion e investigacion de modelos turcos: el modelo sirve como referencia para estudiar el comportamiento de un modelo 9B afinado en turco con modo de pensamiento hibrido, y las metricas de PPL por cuantizacion publicadas permiten comparar el impacto de la compresion en un caso real.
- Despliegue en entornos con memoria muy restringida: la variante IQ3_M (4,25 GB) permite ejecutar el modelo en GPUs de 6 GB o en CPU con suficiente RAM, a cambio de un aumento de perplexity del 3,0 % respecto a BF16.
- Integracion en pipelines `llama.cpp`: al estar en formato GGUF y usar el pre-tokenizer `bilge` soportado en upstream, puede integrarse en herramientas basadas en llama.cpp (siempre que se use b13394 o superior) para tareas de generacion de texto en turco.

## Benchmarks y rendimiento

El autor publica metricas de perplexity (PPL, menor es mejor) medidas sobre el conjunto de validacion reservado del modelo con 2.048 tokens de contexto, y velocidad de generacion `tg128` (tokens por segundo) medida en una A100. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Version | Cuantizacion | Tamano (GB) | PPL | Diferencia vs BF16 | Velocidad tg128 (tok/s, A100) |
|---|---|---|---|---|---|
| Referencia (no cargada) | BF16 | 18,07 | 5,241 | — | 71,8 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-Q8_0.gguf` | Q8_0 | 9,60 | 5,249 | +0,1 % | 109,9 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-Q6_K.gguf` | Q6_K | 7,42 | 5,276 | +0,7 % | 121,1 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-Q5_K_M.gguf` | Q5_K_M | 6,44 | 5,282 | +0,8 % | 128,2 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-Q4_K_M.gguf` | Q4_K_M | 5,53 | 5,297 | +1,1 % | 135,8 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-IQ4_XS.gguf` | IQ4_XS | 5,00 | 5,347 | +2,0 % | 165,6 |
| `Ersa-Bilge-9B-Chat-TR-v0.2-IQ3_M.gguf` | IQ3_M | 4,25 | 5,396 | +3,0 % | 136,6 |

El autor indica que todas las cuantizaciones superaron su umbral de publicacion (PPL como maximo 1,08 veces la de BF16 y sin degradacion visible en muestras de salida). La comprobacion de muestras fue limitada: 3 prompts por cuantizacion, decodificacion greedy (`--temp 0`), pensamiento desactivado, con `llama-completion` y prompt preparado con el chat template de Hugging Face. La equivalencia de tokenizer entre Hugging Face y llama.cpp se verifico en 10 de 10 ejemplos de conversacion. No se probaron la ruta `--jinja` de llama.cpp ni el modo con pensamiento activado. Las mediciones de velocidad se realizaron unicamente en A100, por lo que el orden de rendimiento puede variar en otro hardware.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): entre aproximadamente 4,25 GB (IQ3_M) y 9,60 GB (Q8_0); Q4_K_M, la opcion recomendada por el autor, ocupa 5,53 GB.
- Memoria adicional para el contexto (KV cache): el autor advierte que hay que sumar memoria para el contexto; con `-c 8192` el consumo del KV cache depende de la arquitectura, que no se detalla en la card.
- GPU recomendadas: A100 (unica GPU con mediciones publicadas: 71,8 tok/s en BF16 y hasta 165,6 tok/s en IQ4_XS); no se publican mediciones en H100, RTX 4090 ni otras GPUs.
- Cabe en GPU de consumo: si, con Q4_K_M (5,53 GB) o IQ4_XS (5,00 GB) en GPUs de 8 GB o superiores; IQ3_M (4,25 GB) permite GPUs de 6 GB. Para Q8_0 (9,60 GB) se recomienda una GPU de 12 GB o mas.
- Opciones de despliegue: llama.cpp (probado con b13394; requiere una version con el pre-tokenizer `bilge`). Ollama y LM Studio no han sido probados por el autor, aunque necesitarian una version de llama.cpp que incluya el pre-tokenizer `bilge`. vLLM se menciona solo como referencia de mediciones de `presence_penalty` en el modelo base, no como opcion verificada para estos GGUF.
- Latencia y throughput: en A100, 71,8 tok/s en BF16 y entre 109,9 y 165,6 tok/s segun la cuantizacion; el maximo se obtiene con IQ4_XS (165,6 tok/s). No hay mediciones en otra hardware.
- Parametros de muestreo recomendados: `--temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 0.5 --repeat-penalty 1.0`. El autor advierte de no subir `--repeat-penalty` por encima de 1,0 porque la penalizacion puede suprimir el token de parada `<|im_end|>` y el modelo no terminaria la respuesta. Con pensamiento activado, `-n` debe ser al menos 4.096.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El autor no publica comparaciones frente a otros modelos turcos de ~9B ni frente a alternativas multilingues de tamano similar. Los unicos datos comparativos disponibles son internos al propio modelo (BF16 frente a sus cuantizaciones GGUF), recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card, pero el modelo esta entrenado exclusivamente en turco y su comportamiento fuera de ese idioma no esta evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Limitacion de idioma: el campo `language` del modelo es unicamente `tr`; no hay soporte documentado de otros idiomas.
- Limitacion de contexto: la longitud de contexto no se especifica en la card; las mediciones de PPL usan 2.048 tokens y el ejemplo de ejecucion usa 8.192, pero no se confirma cual es el maximo soportado.
- Restricciones de licencia: Bilge Community License 1.0 (`https://bilge.gov.tr/license`). Las obras derivadas deben mantener la atribucion "Built with Bilge" y el enlace a la licencia, y deben indicar que no son un producto oficial de TUBITAK BILGEM. No se detallan en la card las condiciones completas para uso comercial; deben consultarse en el enlace de la licencia.
- El modelo no es un producto oficial de TUBITAK BILGEM ni cuenta con su aprobacion.
- Origen de datos no garantizado: el dataset Marul-SFT-TR tiene un generador no declarado, por lo que la afirmacion de no destilacion desde APIs cerradas no puede extenderse a ese origen.
- Modo de pensamiento: el autor no verifico en llama.cpp b13394 que valor de `enable_thinking` pasa `--jinja` por defecto, por lo que recomienda escribir siempre `/think` o `/no_think` y comprobar si la salida comienza con la etiqueta think.
- Compatibilidad de herramientas: Ollama, LM Studio y otras interfaces basadas en llama.cpp no han sido probadas con estos archivos y requieren una version de llama.cpp con el pre-tokenizer `bilge`; versiones antiguas pueden fallar con "pre-tokenizer desconocido" o producir salidas corruptas.
- Defecto cosmetico conocido: el campo `general.name` de los metadatos GGUF conserva el valor `Merged_V02` (nombre de la carpeta local usada en la conversion); algunas herramientas pueden mostrar ese nombre, sin afectar al comportamiento del modelo, al tokenizer ni al chat template.
- Las mediciones de velocidad se realizaron solo en A100; el orden de rendimiento entre cuantizaciones puede cambiar en otro hardware.
- La comprobacion cualitativa de las cuantizaciones es limitada (3 prompts por cuantizacion, modo greedy, pensamiento desactivado).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ersaayan/Ersa-Bilge-9B-Chat-TR-GGUF
- Modelo base (v0.2): https://huggingface.co/ersaayan/Ersa-Bilge-9B-Chat-TR
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community License 1.0: https://bilge.gov.tr/license
