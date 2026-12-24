# aivora-ai/mesola-en-fr-bidirectional

## Resumen

Mesola EN-FR Bidirectional 1.0 es un modelo de traduccion automatica neuronal (NMT) bidireccional entre ingles y frances, desarrollado por aivora-ai y publicado en Hugging Face bajo licencia Apache 2.0. Resuelve el problema de traduccion EN→FR y FR→EN con un unico checkpoint de pesos compartidos, lo que simplifica el despliegue frente a mantener dos modelos separados. Su principal particularidad tecnica es que opera a nivel de bytes UTF-8 (vocabulario de 262 tokens) en lugar de usar tokenizacion BPE o a nivel de palabra, lo que elimina la dependencia de un tokenizador externo.

Con 27.133.824 parametros entrenables y una arquitectura Transformer causal de 14 capas y 8 cabezas de atencion, el modelo se posiciona como una alternativa muy ligera para experimentacion con arquitecturas byte-level y para tareas de traduccion de texto corto o medio (hasta 320 tokens de longitud maxima de secuencia). La dimension del modelo es de 384 y la dimension de la capa feedforward es de 1.728.

Es relevante en la actualidad por su enfoque de tokenizacion libre de vocabulario subword, que simplifica el pipeline de inferencia y permite procesar cualquier cadena UTF-8 sin OOV (out-of-vocabulary). No obstante, la model card advierte explicitamente de que el modelo aun no ha sido publicado oficialmente y se encuentra en fase de entrenamiento, por lo que las cifras de rendimiento deben considerarse provisionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (14 capas, 8 cabezas, dim. 384, FFN 1.728) |
| Parametros totales | 27.133.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 320 tokens (secuencia maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea un Transformer causal construido sobre `TransformerEncoderLayer` de PyTorch, con 14 capas, 8 cabezas de atencion, dimension de modelo 384 y dimension feedforward de 1.728. Utiliza pesos de embedding compartidos entre entrada y salida, enmascaramiento de atencion causal y decodificacion autoregresiva voraz (greedy decoding). La entrada al modelo durante el entrenamiento se compone de un token de direccion, el texto fuente codificado como bytes UTF-8, un token separador y el texto objetivo.

El entrenamiento se realiza sobre el dataset paralelo `j0hngou/ccmatrix_en-fr`. Cada par de traduccion valido genera dos ejemplos de entrenamiento: uno para EN→FR y otro para FR→EN, de modo que ambas direcciones se aprenden con los mismos parametros y se seleccionan en inferencia mediante un token de direccion. La tokenizacion byte-level usa un vocabulario de 262 tokens, evitando cualquier unidad subword o de palabra. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el entrenamiento aun esta en curso.

## Capacidades

- Traduccion automatica bidireccional entre ingles y frances (EN→FR y FR→EN) con un unico checkpoint.
- Tokenizacion byte-level UTF-8, sin necesidad de tokenizador BPE o de palabras externo, y sin problemas de out-of-vocabulary.
- Procesamiento de texto corto y medio, con secuencia maxima de 320 tokens.
- Decodificacion autoregresiva voraz (greedy decoding) como unico modo de generacion documentado.
- Seleccion de direccion de traduccion mediante token de direccion.
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No es un asistente conversacional de proposito general ni soporta combinaciones arbitrarias de idiomas.

## Casos de uso

- Traduccion de documentacion tecnica EN↔FR de longitud corta o media: el modelo procesa textos de hasta 320 tokens por secuencia, adecuado para parrafos, titulos y cadenas de interfaz.
- Localizacion de cadenas de UI: la tokenizacion byte-level garantiza que cualquier cadena UTF-8 se codifica sin perdidas ni tokens desconocidos, util para cadenas candidatas con caracteres especiales.
- Investigacion en arquitecturas byte-level de Transformer: con 27 millones de parametros y entrenamiento PyTorch, sirve como base reproducible para estudiar el efecto de la tokenizacion byte-level frente a subword en NMT.
- Traduccion en pipelines de bajo coste computacional: el tamano reducido permite inferencia en CPU o en GPUs de consumo moderado para volumentes moderados de traduccion.
- Ideal para entornos de experimentacion y prototipado rapido de sistemas de traduccion bilingue con un solo modelo en memoria.
- Traduccion de logs o mensajes cortos en sistemas internos bilingues, al tener un modelo dedicado de 27M que no requiere levantar un LLM generalista de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define las metricas previstas (BLEU, chrF, TER, COMET) pero no aporta cifras, y advierte de que el modelo sigue en fase de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 27,1 millones de parametros en pesos SafeTensors la huella de pesos es de aproximadamente 108 MB en fp32 (estimacion derivada del numero de parametros, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con mas de ~1 GB de VRAM disponible es suficiente para inferencia en precision completa.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual por el reducido tamano de parametros (no confirmado por benchmarks del autor).
- Opciones de despliegue: la model card solo documenta inferencia en PyTorch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI. Al usar SafeTensors y PyTorch, el despliegue natural es via `transformers`/PyTorch con el codigo de la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento para comparar cuantitativamente. A nivel estructural:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mesola EN-FR Bidirectional 1.0 (aivora-ai) | 27.133.824 | 320 tokens | Apache 2.0 | Transformer causal byte-level, EN↔FR |
| Modelos NMT bilingues estandar (p. ej. MarianMT/Opus-MT EN-FR; no aportados en la busqueda) | no disponible | no disponible | no disponible | Transformer seq2seq con tokenizacion subword |
| LLMs generalistas multilingues (no incluidos en la informacion) | no disponible | no disponible | no disponible | Decoder-only de gran tamano, traduccion como subtarea |

No se dispone de modelos comparables conmetricas verificables extraidas de la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El modelo aun no ha sido publicado oficialmente: la model card avisa de que esta en fase de entrenamiento, por lo que los pesos disponibles pueden no ser definitivos.
- Solo cubre ingles y frances; no es un asistente de proposito general ni soporta otros pares de idiomas.
- Longitud de contexto limitada a 320 tokens; textos mas largos requieren segmentacion manual.
- Decodificacion solo voraz (greedy); no hay beam search ni muestreo documentado, lo que puede penalizar la calidad frente a sistemas NMT con busqueda.
- Tokenizacion byte-level implica secuencias mas largas en tokens para un mismo texto, lo que restringe aun mas el contenido util dentro de los 320 tokens.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo; al entrenarse sobre CCMatrix EN-FR (corpus web ruidoso) puede heredar sesgos y artefactos de datos web.
- Riesgo de alucinacion y errores de traduccion: no hay evaluacion publicada con BLEU/chrF/TER/COMET pese a declararlas como metricas.
- Licencia Apache 2.0 permite uso comercial, pero al no haber modelo validado ni benchmarks, no se recomienda su uso en produccion sin evaluacion propia.
- No dispone de soporte documentado para tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/aivora-ai/mesola-en-fr-bidirectional
- Dataset de entrenamiento: https://huggingface.co/datasets/j0hngou/ccmatrix_en-fr
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
