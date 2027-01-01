# Hexa-Company/Hexa1-4B-Arabic-Thinking

## Resumen

Hexa-1-4B-Arabic-Thinking es un ajuste fino experimental mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por Hexa-Company (i0nlyaziz / HexaAiCompany), cuyo objetivo es que el modelo razone en arabe antes de responder. Es un modelo solo de texto, orientado a generacion de texto y razonamiento conversacional en arabe, y su rasgo diferencial es que el modo de pensamiento esta activado por defecto, de modo que el modelo produce una traza de razonamiento en arabe antes de emitir la respuesta final.

Parte de Qwen3.5-4B, un modelo de aproximadamente 4.000 millones de parametros (segun la denominacion del modelo base, que no esta verificado por el recuento del repositorio), por lo que hereda una ventana de contexto propia de la familia Qwen3.5; el dato exacto no esta disponible en la informacion proporcionada. El fine-tune se ha realizado con adaptadores de rango 16 sobre el dataset AdaMLLab/smolkalam-arabic-conversational-sft, filtrando los ejemplos cuyo razonamiento estuviera mayoritariamente en arabe, y se ha fusionado en los pesos finales.

Es relevante ahora porque ilustra una tendencia practica: especializar un modelo multilingue general de rango medio en un idioma poco representado y forzar que el razonamiento intermedio ocurra en ese idioma. La model card reporta que la proporcion de arabe en la traza de pensamiento pasa del 16 % en el modelo base al 98 % en el fine-tune, manteniendo un rendimiento en matematicas de primaria de Omartificial-Intelligence-Space/Arabic-gsm8k-v2 de 64,5 % frente al 75,0 % del modelo base. Publicado el 2027-01-01, con licencia Apache 2.0, idioma declarado unicamente arabe (etiqueta `ar`) y un tamano de repositorio de 8,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (`qwen3_5_text`), con modo de pensamiento; detalles de atencion (GQA, atencion lineal, etc.) no disponibles |
| Parametros totales | Aproximadamente 4.000 millones, segun el modelo base Qwen/Qwen3.5-4B (el recuento del repositorio no esta verificado) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha (el modelo se distribuye en safetensors; no se listan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Arabe (`ar`); el modelo base es multilingue, pero la ficha solo declara arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de Qwen/Qwen3.5-4B, un transformer de decodificacion de solo texto. No se ha rehecho la arquitectura: los adaptadores se han fusionado en los pesos del modelo base, por lo que la inferencia es la de un modelo denso de la familia Qwen3.5 con las capacidades de razonamiento locales (`thinking mode`) que el propio base ofrece. La ficha no detalla la configuracion de atencion ni la ventana de contexto, mas alla de que en la evaluacion publicada se limito la generacion a 4096 tokens por pregunta.

El entrenamiento se basa en AdaMLLab/smolkalam-arabic-conversational-sft, un dataset de ejemplos traducidos automaticamente del que se conservaron solo aquellos cuya traza de pensamiento estuviera mayoritariamente en arabe. Ese dataset agrega varios subconjuntos de origen: `OpenThoughts3_50K`, `smoltalk_multilingual8_Qwen3_32B_think`, `aya_dataset_Qwen3_32B_think`, `multi_turn_reasoning_if_think`, `smoltalk_systemchats_Qwen3_32B_think`, `smoltalk_everyday_convs_reasoning_Qwen3_32B_think`, `s1k_1.1_think` y `smoltalk_smollm3_smol_magpie_ultra_no_think`. Se anadieron ademas ejemplos cortos para ensenar al modelo su propio nombre.

Hiperparametros declarados: LoRA con rango 16, hasta 1 epoca, tamano de lote 4, tasa de aprendizaje 5e-05, adaptadores fusionados en los pesos. No se menciona RLHF, DPO ni ninguna etapa posterior de alineamiento. El modo de pensamiento se activa por defecto y puede desactivarse con `enable_thinking=False` para obtener respuestas directas.

## Capacidades

- Generacion de texto en arabe, con foco en conversacion multi-turno.
- Razonamiento explicito en arabe antes de responder: modo de pensamiento activado por defecto, con etiquetas think en la salida.
- Respuestas directas sin traza de razonamiento mediante `enable_thinking=False`.
- Razonamiento matematico de nivel escolar en arabe, incluyendo notacion LaTeX y pasos intermedios numerados.
- Razonamiento logico y explicaciones paso a paso (silogismos, deducciones, ejemplos aclaratorios).
- Identidad propia ensenada en el ajuste: el modelo se presenta como Hexa-1-4B-Arabic-Thinking, derivado de Qwen3.5-4B.
- Capacidades heredadas del modelo base no documentadas en la ficha: soporte de tool calling / function calling, comportamiento agente o multilingue adicional no disponible.
- No soporta vision, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Tutoria matematica en arabe: el modelo descompone problemas aritmeticos y de algebra elemental en pasos numerados y concluye con la respuesta en un recuadro (`\boxed{}`). Es adecuado porque su traza de razonamiento es casi integramente en arabe (98 % segun el autor), lo que facilita que el estudiante siga el procedimiento en su idioma.
- Asistente conversacional en arabe con explicaciones justificadas: para preguntas de logica o de sentido comun, genera una justificacion estructurada con premisas, razonamiento y ejemplo aclaratorio, util en soporte educativo o de atencion ciudadana donde se requiera justificar una respuesta.
- Generacion de contenido educativo en arabe: redaccion de ejercicios resueltos, fichas de estudio y explicaciones de conceptos con desarrollo en varios parrafos, con el control de longitud y estilo que permite desactivar el modo de pensamiento.
- Chatbot de atencion al usuario en mercados arabohablantes: el modelo responde en dialecto estandar moderno y mantiene el turno conversacional; al ser un modelo de 4B, es viable desplegarlo en una unica GPU de consumo o en un servidor modesto.
- Prototipado e investigacion sobre razonamiento en idioma distinto del ingles: como caso de estudio de ajuste LoRA que desplaza la traza de razonamiento hacia el arabe (de 16 % a 98 %) conservando parcialmente el rendimiento del base.
- Filtrado y anotacion de datos sinteticos en arabe: generar razonamientos largos en arabe para construir datasets de SFT o para comparar la calidad de trazas generadas por modelos de rango medio frente a modelos mayores.
- Ensenanza de la identidad del asistente: en despliegues donde se quiere que el asistente se presente con nombre propio, el ajuste ensena una auto-identidad concreta sin necesidad de system prompts extensos.

## Benchmarks y rendimiento

La model card publica una comparativa del autor frente a Qwen/Qwen3.5-4B sobre 200 problemas de matematicas de primaria, extraidos del split de test de Omartificial-Intelligence-Space/Arabic-gsm8k-v2 (no usado en entrenamiento). Ambos modelos con un limite de 4096 tokens por pregunta; las respuestas sin terminar cuentan como incorrectas.

| Metrica | Qwen3.5-4B | Hexa-1-4B-Arabic-Thinking |
|---|---|---|
| Respuestas finales correctas | 75,0 % | 64,5 % |
| Terminadas dentro del limite | 79,0 % | 72,5 % |
| Longitud media (tokens) | 2182 | 1509 |
| Proporcion de arabe en la traza de pensamiento | 16 % | 98 % |

El autor advierte de que con 200 preguntas una diferencia de aproximadamente 7 puntos o menos puede deberse al azar, y de que contar como incorrecta una respuesta sin terminar penaliza a modelos que razonan mas tiempo (el modelo base esta disenado para salidas mucho mas largas). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la ficha. Orientativamente, un modelo denso de 4.000 millones de parametros en bf16 requiere del orden de 8 GB de VRAM solo para pesos, y en cuantizacion de 8 bits alrededor de 4-5 GB; en cuantizacion de 4 bits, del orden de 2,5-3,5 GB. Son estimaciones derivadas del tamano declarado, no cifras publicadas por el autor.
- GPU recomendadas: para precision completa y contexto amplio, una GPU con 16 GB o mas (A100, H100, L40S, RTX 4080/4090). Para cuantizaciones reducidas, tarjetas con 8 GB (RTX 3060 8 GB, RTX 4060 Ti 16 GB) pueden ser suficientes para inferencia con contextos moderados.
- Cabe en GPU de consumo: si, en cuantizacion (8 bits o 4 bits) y siempre que se cuantice el modelo, ya que la ficha solo distribuye pesos en safetensors; no hay pesos GGUF publicados por el autor.
- Opciones de despliegue: la libreria declarada es `transformers`; no se indica compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo denso de la familia Qwen3.5 y con pesos safetensors, las rutas habituales son `transformers` con `enable_thinking` y, si se genera una conversion a GGUF, motores cuantizados.
- Latencia y throughput: no disponibles. Como referencia no verificada, el autor reporta una longitud media de salida de 1509 tokens por pregunta cuando el modo de pensamiento esta activado, lo que implica un coste de generacion considerable incluso en un modelo de 4B.
- Tamano del repositorio: 8,4 GB, consistente con pesos en bf16 de un modelo de aproximadamente 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-4B-Arabic-Thinking | ~4B (modelo base Qwen3.5-4B) | No disponible | Arabic-gsm8k-v2 (200 problemas): 64,5 % correctas, 98 % de razonamiento en arabe | Apache 2.0 | Hugging Face (descargas y likes no informados al publicarse) |
| Qwen/Qwen3.5-4B | ~4B | No disponible | Arabic-gsm8k-v2 (200 problemas): 75,0 % correctas; 16 % de razonamiento en arabe | No disponible en esta ficha | Hugging Face |
| AdaMLLab/smolkalam-arabic-conversational-sft | No aplica (dataset de SFT) | No aplica | No disponible | No disponible; agrega datasets con licencias propias | Hugging Face (dataset) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos ajustados especificamente para razonamiento en arabe del mismo rango de tamano.

## Limitaciones y advertencias

- La propia model card advierte de que el razonamiento puede contener errores y resultar convincente aun estando equivocado; obliga a verificar los resultados importantes.
- No ha sido evaluado en seguridad ni en alineamiento; el autor desaconseja explicitamente su uso para decisiones medicas, legales o financieras.
- Rendimiento matematico inferior al del modelo base en la evaluacion publicada: 64,5 % frente a 75,0 % de respuestas correctas, y 72,5 % frente a 79,0 % de respuestas terminadas dentro del limite de 4096 tokens.
- Sensibilidad al limite de longitud: el modo de pensamiento puede agotar el presupuesto de tokens y dejar la respuesta incompleta, como se observa en uno de los ejemplos publicados (silogismo sobre rosas) marcado como "did not finish".
- Desplazamiento al arabe: aunque es la caracteristica buscada, reduce el arabe-ingles u otros idiomas que el modelo base si cubria; la ficha solo declara arabe como idioma.
- Los datos de entrenamiento proceden de un dataset de traduccion automatica, lo que arrastra posibles artefactos de traduccion y sesgos de los datasets originales.
- Licencia: Apache 2.0 para el modelo, pero los datasets agregados por SmolKalam tienen licencias propias que pueden imponer condiciones adicionales; el autor no detalla la composicion de licencias.
- Estabilidad en produccion: es un ajuste LoRA experimental y no se ha publicado informacion sobre robustez, tasa de alucinacion cuantificada, contexto real soportado, sesgos o compliance.
- No hay pesos cuantizados publicados por el autor ni confirmacion de soporte en motores de inferencia como vLLM, llama.cpp u Ollama.
- El recuento de parametros del repositorio no esta verificado y el tamano de 4B deriva del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hexa-Company/Hexa1-4B-Arabic-Thinking
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Autor principal (i0nlyaziz): https://huggingface.co/i0nlyaziz
- Organizacion HexaAiCompany: https://huggingface.co/HexaAiCompany
- Dataset de entrenamiento AdaMLLab/smolkalam-arabic-conversational-sft: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset de evaluacion Omartificial-Intelligence-Space/Arabic-gsm8k-v2: https://huggingface.co/datasets/Omartificial-Intelligence-Space/Arabic-gsm8k-v2
