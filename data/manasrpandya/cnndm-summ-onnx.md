# manasrpandya/cnndm-summ-onnx

## Resumen

cnndm-summ-onnx es un modelo de resumen abstractivo en ingles obtenido a partir de facebook/bart-base y afinado sobre 40.000 articulos del corpus CNN/DailyMail. Lo desarrolla el usuario manasrpandya y su interes principal no esta en la calidad bruta, sino en la optimizacion para ejecucion en el navegador: el vocabulario se recorto de 50.265 a 18.001 tokens y los pesos se exportaron a ONNX con cuantizacion int8, dejando el artefacto final en unos 137 MB dentro de un repositorio de 0,1 GB.

La particularidad funcional es el control de longitud mediante prefijos textuales: anteponer `summarize short:`, `summarize medium:` o `summarize long:` al articulo condiciona la extension del resumen generado. Esto convierte al modelo en una pieza util para demos y prototipos de resumen con requisitos de espacio variables, sin necesidad de reentrenar ni de postprocesar la salida.

Esta pensado para transformers.js, por lo que su nicho real es la inferencia en cliente (navegador o Node) sin backend. Para produccion en servidor con requisitos de calidad alta conviene recurrir al modelo PyTorch original con vocabulario completo, ya que tanto el recorte de vocabulario como la cuantizacion int8 introducen perdidas medibles en ROUGE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART-base) |
| Parametros totales | no disponible (deriva de facebook/bart-base, ~139M en el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens de entrada (solo se leen los primeros 512 tokens del articulo) |
| Tipos de cuantizacion | int8 (dtype `q8` en transformers.js); existe exportacion ONNX sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`); pesos PyTorch en el repo cnndm-summ |
| Vocabulario | 18.001 tokens (recortado desde 50.265) |
| Tamano del artefacto | ~137 MB (int8) |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

Se parte de facebook/bart-base, un transformer encoder-decoder con atencion bidireccional en el encoder y autorregresiva en el decoder, adecuado para tareas de generacion condicionada a una secuencia de entrada. El ajuste fino se realizo sobre 40.000 articulos de CNN/DailyMail, con el articulo precedido por un prefijo de control de longitud (`summarize short:`, `summarize medium:` o `summarize long:`), de modo que el modelo aprende a asociar el prefijo con una distribucion de longitudes de salida.

La innovacion tecnica esta en la compresion: el vocabulario se reduce a los 18.001 tokens mas frecuentes del corpus de entrenamiento, incluyendo todo lo necesario para que el tokenizador BPE pueda reconstruir esos tokens. Sobre esa base se aplica cuantizacion int8 y se exporta a ONNX con un grafo de decoder fusionado (merged) para simplificar la ejecucion en transformers.js. No se documenta en la informacion disponible el uso de RLHF, DPO ni de decodificacion especulativa.

## Capacidades

- Resumen abstractivo de noticias en ingles, con salida en texto libre.
- Control de longitud del resumen mediante prefijos (`short`, `medium`, `long`).
- Generacion texto-a-texto generica dentro del dominio periodistico.
- Inferencia en navegador y en Node mediante transformers.js con pesos ONNX int8.
- Decodificacion greedy funcional; el autor reporta resultados con beam 4 solo para el modelo PyTorch.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Resumen de noticias en el navegador: integrado en una extension o lector RSS, el modelo procesa el texto localmente sin enviar el articulo a un servidor, gracias a sus 137 MB en int8 y a la ejecucion via transformers.js.
- Demo educativa de NLP: el prefijo de control de longitud permite mostrar en una sola interfaz como varia la salida segun la instruccion, util en cursos y talleres de procesamiento de lenguaje.
- Previsualizacion de articulos en agregadores: generar un sumario corto con `summarize short:` para tarjetas de listado y uno medio con `summarize medium:` en la vista de detalle, con una sola llamada al modelo.
- Prototipado rapido de productos de resumen: al no requerir GPU ni backend, sirve para validar la experiencia de usuario de una funcion de resumen antes de invertir en infraestructura.
- Procesamiento por lotes de boletines y comunicados: para volumenes moderados de texto periodistico en ingles donde la latencia no es critica y se acepta calidad ROUGE media.
- Filtrado y triage de noticias: generar resumenes breves de muchos articulos para clasificacion posterior o para alimentar un indice de busqueda, aprovechando el bajo coste de despliegue.
- Aplicaciones offline o con requisitos de privacidad: al ejecutarse en cliente, el contenido no sale del dispositivo, lo que encaja en entornos con restricciones de transferencia de datos.

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto fijo aleatorio de 2.000 articulos del test de CNN/DailyMail, con prefijo `medium`:

| Modelo / configuracion | ROUGE-1 | ROUGE-2 | ROUGE-Lsum |
|---|---|---|---|
| PyTorch, vocabulario completo, beam 4 | 40,5 | 18,0 | 37,1 |
| ONNX int8 (este repo), greedy | 39,1 | 16,8 | 36,4 |

El autor indica que, en una comprobacion de 40 articulos, la exportacion ONNX sin cuantizar produjo el mismo texto que el modelo PyTorch recortado, por lo que la perdida de calidad procede del recorte de vocabulario y de la cuantizacion int8. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, ya que no son tareas propias de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8; el modelo completo en fp32 ronda los 550 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no necesita GPU dedicada; funciona en CPU. En servidor, cualquier GPU moderna (T4, L4, A10, RTX 3060 en adelante) sobra para el caso de uso.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 2 GB de memoria, e incluso en CPU.
- Despliegue: transformers.js (navegador y Node) es el objetivo principal; tambien es posible servir los ficheros ONNX con onnxruntime. No se documenta soporte especifico para vLLM, TGI ni llama.cpp, que no estan orientados a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ejecutarse en cliente, la latencia dependera del dispositivo del usuario; con greedy y `max_new_tokens` de 140, la generacion es secuencial token a token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnndm-summ-onnx | ~139M (base BART-base) | 512 tokens | Resumen CNN/DM, ONNX int8, transformers.js | apache-2.0 | Hugging Face |
| facebook/bart-base | ~139M | 1024 tokens | Modelo base generico, sin ajuste a resumen | MIT | Hugging Face |
| facebook/bart-large-cnn | ~406M | 1024 tokens | Resumen CNN/DM, calidad superior, pesos PyTorch | MIT | Hugging Face |
| cnndm-summ (repo del mismo autor) | ~139M | 512 tokens | Mismo ajuste, vocabulario completo, PyTorch | apache-2.0 | Hugging Face |

La comparativa se limita a la familia BART porque no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. Frente a bart-large-cnn, este modelo sacrifica calidad para ganar portabilidad y tamano reducido; frente a bart-base sin ajustar, gana en adecuacion a la tarea de resumen.

## Limitaciones y advertencias

- Solo procesa los primeros 512 tokens del articulo; los textos mas largos se truncan y parte del contenido se pierde.
- Entrenado exclusivamente con noticias en ingles; su rendimiento en otros generos (tecnico, legal, conversacional) o en otros idiomas es previsiblemente peor.
- El recorte de vocabulario a 18.001 tokens puede degradar la fidelidad en textos con terminologia poco frecuente, nombres propios o entidades extranjeras.
- La cuantizacion int8 introduce una perdida medible: aproximadamente 1,4 puntos de ROUGE-1 y 1,2 de ROUGE-2 frente al modelo PyTorch con beam 4.
- Riesgo de alucinacion inherente a los modelos abstractivos: puede generar afirmaciones no presentes en el articulo original.
- Sesgos: al derivar de BART-base y de CNN/DailyMail, hereda los sesgos del corpus periodistico y de los datos de preentrenamiento del modelo base; no se documenta ninguna mitigacion.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset CNN/DailyMail para usos derivados.
- No apto para tareas de razonamiento, codigo, matematicas ni agentes; su ambito es el resumen.
- El autor no documenta evaluaciones de robustez, toxicidad ni comportamiento en dominios fuera de noticias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/cnndm-summ-onnx
- Pesos PyTorch con vocabulario completo: https://huggingface.co/manasrpandya/cnndm-summ
- Demo en vivo: https://nlp-cv-lab.vercel.app/p/summarization
- Codigo del proyecto: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/03-summarization
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
