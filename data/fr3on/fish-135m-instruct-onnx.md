# fr3on/Fish-135M-Instruct-ONNX

## Resumen

Fish-135M-Instruct-ONNX es la exportacion a formato ONNX del modelo de lenguaje Fish-135M-Instruct, publicada por el usuario fr3on. Se trata de un modelo decoder-only de estilo Llama con 137,8 millones de parametros, 16 capas, 12 cabezas de atencion y un tamano de cabeza de 64, pensado para ejecutarse en CPU con ONNX Runtime sin necesidad de PyTorch ni de la libreria Transformers.

El modelo esta orientado a investigacion y estudio en arabe e ingles, con una ventana de contexto de 2.048 tokens. Su relevancia practica radica en que demuestra que un transformer pequeno puede ejecutarse a unos 72 tokens por segundo en cuatro nucleos de un Intel Xeon Sapphire Rapids, lo que lo convierte en una referencia util para prototipado, validacion de pipelines ONNX y experimentacion con modelos ligeros en entornos sin GPU.

El autor advierte explicitamente de que el modelo comete errores factuales con frecuencia y que no debe usarse como fuente de conocimiento ni en productos. La licencia es de investigacion (`fish-135m-instruct-research`) y el repositorio ocupa 0,6 GB, con los pesos en precision completa (fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (16 capas, 12 cabezas, head size 64) |
| Parametros totales | 137,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | fp32 (unica incluida; se menciona una version int8 descartada por alterar las respuestas) |
| Idiomas soportados | arabe y ingles |
| Licencia | fish-135m-instruct-research (solo investigacion; `license: other`) |
| Formato de pesos | ONNX (`fish_dec_fp32.onnx`, 619 MB) + `tokenizer.json` |

Otros datos tecnicos: RoPE con base 10000, decodificacion token a token con cache de atencion K/V por capa, y salida limitada a los 64 logits mas altos con sus identificadores de token.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 16 capas, 12 cabezas de atencion y dimension de cabeza 64, con embeddings rotatorios (RoPE, base 10000). El grafo ONNX implementa el paso autoregresivo completo: recibe `input_ids` de forma `[1, 1]`, los valores `cos` y `sin` para la posicion actual con forma `[1, 1, 1, 64]`, y las claves y valores `past_k_i` / `past_v_i` con forma `[1, 12, T, 64]` para cada una de las 16 capas. Devuelve los 64 logits mas altos (`top_v`, `top_i`, forma `[1, 64]`) y el nuevo cache `present_k_i` / `present_v_i` con forma `[1, 12, T+1, 64]`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO. El modelo base es `fr3on/Fish-135M-Instruct` y el autor indica que los pesos exportados son identicos a los del original, sin cuantizar. El tokenizador no normaliza el texto arabe: la normalizacion (eliminacion de diacriticos y tatweel, fusion de variantes de alef y yaa) debe aplicarse antes de tokenizar, tal como muestra el ejemplo de la model card.

## Capacidades

- Generacion de texto autoregresiva en arabe e ingles con un formato de prompt sencillo (`User: {prompt}\nAssistant: `).
- Razonamiento basico y respuesta a preguntas, especialmente cuando la informacion pertinente aparece en el propio prompt.
- Comprension de conversaciones multi-turno limitada: el modelo puede generar un nuevo turno `User:` y debe detenerse cortando por `\nUser:`.
- Inferencia en CPU pura mediante ONNX Runtime, sin dependencia de PyTorch ni de Transformers.
- Salida restringida a los 64 tokens candidatos principales, lo que permite aplicar temperatura, top-p y penalizacion de repeticion sobre ese subconjunto.
- Capacidad de ejecucion con cache incremental K/V, gestionada manualmente por el usuario.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Prototipado de pipelines ONNX Runtime en CPU: sirve para validar la exportacion, el manejo del cache K/V y la generacion token a token en entornos sin GPU antes de escalar a modelos mayores.
- Investigacion academica sobre modelos pequenos en arabe: su tamano (137,8 M) y naturaleza de investigacion permiten estudiar sesgos, normalizacion de texto arabe y comportamiento de modelos diminutos sin coste de computo relevante.
- Experimentacion en entornos de bajos recursos: con 619 MB y unos 72 tokens/s en cuatro nucleos de Xeon, cabe en portatiles, servidores legacy o contenedores con CPU limitada.
- Pruebas de cuantizacion y comparativas de precision: al ofrecer fp32 como referencia, es util para medir cuanto degradan las versiones int8 frente al modelo original (el autor indica que la int8 cambiaba mas las respuestas).
- Generacion de texto asistida por contexto: preguntas respondidas a partir de texto insertado en el prompt funcionan mejor que preguntas de conocimiento general, por lo que puede emplearse en demostraciones de respuesta extractiva.
- Docencia y formacion sobre LLMs: permite explicar el mecanismo de atencion, RoPE y cache K/V mostrando un grafo ONNX con entradas y salidas explicitas.
- Evaluacion de tecnicas de decodificacion: al exponer los 64 candidatos con sus logits, facilita experimentos con penalizacion de repeticion, top-p o decodificacion greedy en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la velocidad aproximada de generacion: unos 72 tokens/s en cuatro nucleos de un Intel Xeon (Sapphire Rapids) con ONNX Runtime, y advierte de que en una comprobacion rapida el modelo dio una capital incorrecta para Egipto.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU con ONNX Runtime (`CPUExecutionProvider`).
- Memoria en RAM: el archivo fp32 ocupa 619 MB, al que se suma el cache K/V (16 capas, 12 cabezas, cabeza 64, hasta 2.048 tokens) y el runtime de ONNX.
- GPU recomendadas: no aplica; cualquier GPU con provider ONNX Runtime es opcional y no esta documentada por el autor.
- Cabe en consumer GPU: si, aunque no es el objetivo; por su tamano cabria en cualquier GPU con al menos ~1 GB libre, pero no hay datos de rendimiento en GPU.
- Despliegue: ONNX Runtime con `onnxruntime`, `numpy`, `tokenizers` y `huggingface_hub`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, dado que el grafo es un decodificador de un token por llamada con cache explicito.
- Latencia y throughput: aproximadamente 72 tokens/s en cuatro nucleos de Intel Xeon Sapphire Rapids con ONNX Runtime y precision fp32. El autor probo una version int8 mas rapida, pero la descarto porque alteraba mas las respuestas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este modelo. A continuacion se indican unicamente los datos objetivos de las alternativas de tamano comparable, sin valores de rendimiento que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fish-135M-Instruct-ONNX | 137,8 M | 2.048 | fish-135m-instruct-research (solo investigacion) | Hugging Face, ONNX Runtime |
| Fish-135M-Instruct (base) | 137,8 M | 2.048 | fish-135m-instruct-research | Hugging Face |
| Alternativas de ~130 M en arabe/ingles | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el propio autor lo califica como vista previa de investigacion y advierte de que frecuentemente comete errores factuales (en una prueba dio una capital incorrecta para Egipto).
- Restriccion de licencia: licencia `fish-135m-instruct-research`, solo para investigacion y estudio; no autorizada para productos.
- No sigue instrucciones de sistema: se probaron cinco formulaciones de system prompt y ninguna funciono.
- Tendencia a divagar tras frases cortas y saludos, y a responder como si fuera el interlocutor; el autor sugiere cortar tras la primera frase para mitigarlo.
- puede generar nuevos turnos `User:` de forma espontanea; es necesario aplicar una parada por `\nUser:`.
- El tokenizador no normaliza el texto arabe: debe aplicarse normalizacion de diacriticos, tatweel y variantes de alef y yaa antes de tokenizar, o el resultado sera incorrecto.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La salida incluye solo los 64 logits mas altos, por lo que el espacio de muestreo queda restringido y no se puede recuperar la distribucion completa sobre el vocabulario.
- La gestion del cache K/V y del RoPE es manual; cualquier error en las formas o en la posicion invalida la generacion.
- Sesgos: no hay datos publicados sobre sesgos, pero el modelo esta orientado a arabe e ingles y su calidad fuera de esos idiomas o en dialectos no esta garantizada.
- Documentacion limitada (0 descargas y 0 likes en el momento de la consulta), sin resultados de benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr3on/Fish-135M-Instruct-ONNX
- Modelo base: https://huggingface.co/fr3on/Fish-135M-Instruct
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/fr3on/Fish-135M-Instruct-ONNX/blob/main/LICENSE
- Archivo de pesos ONNX: https://huggingface.co/fr3on/Fish-135M-Instruct-ONNX/blob/main/fish_dec_fp32.onnx
- Tokenizador: https://huggingface.co/fr3on/Fish-135M-Instruct-ONNX/blob/main/tokenizer.json
