# KeelCore/KeelCore-750M

## Resumen

KeelCore-750M es un modelo base encoder-decoder de tipo Transformer, publicado en Hugging Face por el autor KeelCore (la model card lo denomina internamente Thelivu-750M y atribuye el desarrollo a Saravanan Arjuna Ravi). Se trata de un modelo preentrenado desde cero sobre prosa en ingles, codigo fuente y texto de linea de comandos, disenado explicitamente como base para adaptadores LoRA en lugar de como modelo final. No esta instruido ni ajustado para chat: cualquier comportamiento de tarea debe anadirse mediante adaptadores.

Con 751.889.408 parametros (embeddings de entrada y salida atados), 24 capas de encoder y 24 de decoder, una anchura de 1.024 y una ventana de 2.048 tokens de entrada y 2.048 de salida, el modelo se posiciona en el segmento compacto. Su entrenamiento con una mezcla de denoisers UL2 le permite continuar texto, rellenar spans cortos y reconstruir spans largos, lo que lo hace util para tareas de transformacion de texto y para inferencia en dispositivo o en navegador gracias a su exportacion ONNX en int8.

Su relevancia actual radica en la combinacion de un tamano reducido, una licencia propia (Thelivu License 1.0) y un flujo de trabajo orientado a adaptadores de bajo rango: un adaptador de rango 16 sobre cada capa lineal entrena 18.287.616 parametros (2,4 % del modelo) manteniendo congelados los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), con preentrenamiento UL2 |
| Parametros totales | 751.889.408 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada y 2.048 tokens de salida |
| Tipos de cuantizacion | Exportacion ONNX en int8; checkpoint en fp32; entrenamiento en bf16 mixto |
| Idiomas soportados | Ingles, codigo fuente y texto de linea de comandos |
| Licencia | Thelivu License, Version 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, ONNX (int8), tokenizer SentencePiece |
| Capas | 24 encoder + 24 decoder |
| Anchura | d_model 1.024, 16 cabezas x 64, feed-forward 2.816 (GELU con compuerta) |
| Normalizacion y posiciones | RMSNorm (pre-norm), sesgo de posicion relativa con 32 buckets y distancia maxima 128 |
| Vocabulario | 33.728 piezas SentencePiece con byte fallback |
| Checkpoint | Paso 90.000 de 90.000 (el mejor de la ejecucion) |
| Fecha de publicacion | Octubre de 2026 |

## Arquitectura y entrenamiento

El modelo es un Transformer secuencia a secuencia clasico: un encoder bidireccional lee toda la entrada antes de empezar la generacion y el decoder atiende a esa representacion mediante cross-attention en cada paso. Esta configuracion permite copiar literalmente spans del texto de entrada, lo que resulta especialmente util para conservar URLs, codigo, numeros y nombres propios sin alterarlos. La normalizacion es RMSNorm en configuracion pre-norm, y las posiciones se modelan con sesgo de posicion relativa de 32 buckets y distancia maxima 128, en lugar de embeddings posicionales absolutos.

El preentrenamiento utiliza una mezcla de denoisers UL2, de modo que el modelo aprende a continuar texto, rellenar spans cortos y reconstruir spans largos, seleccionables mediante tokens de modo en la entrada (`[S]` para continuar, `[R]` para rellenar spans cortos, `[X]` para reconstruir spans largos). Los datos de entrenamiento son prosa en ingles, codigo fuente y texto de linea de comandos; no se especifica en la informacion disponible el numero total de tokens ni la composicion exacta del dataset. El entrenamiento se realizo en precision mixta bf16 y el checkpoint final se publica en fp32. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, coherente con su condicion de modelo base.

La innovacion principal del proyecto es el enfoque de adaptadores: en lugar de publicar un modelo nuevo por cada capacidad, se mantiene congelado el modelo base y se entrena un adaptador LoRA de rango 16 sobre cada capa lineal, lo que supone 18.287.616 parametros entrenables (2,4 % del total). Ademas, el repositorio incluye una exportacion ONNX en int8 y una variante `onnx/split/` que divide el decoder int8 en una parte cliente y una parte servidor pequena, pensada para servir el modelo parcialmente en el dispositivo del usuario y parcialmente en un servidor.

## Capacidades

- Generacion de texto y continuacion de prosa en ingles mediante el modo `[S]`.
- Relleno de spans cortos (`[R]`) y reconstruccion de spans largos (`[X]`), con centinelas `<extra_id_N>` que marcan los spans rellenados.
- Transformacion de texto con copia literal de spans, adecuada para reescritura conservando URLs, codigo, numeros y nombres.
- Procesamiento de codigo fuente y texto de linea de comandos, al haber sido preentrenado sobre ese tipo de contenido.
- Base para adaptadores LoRA: cualquier tarea nueva se anade como adaptador de rango 16 sin modificar los pesos base.
- Inferencia en dispositivo y en navegador gracias a la exportacion ONNX int8.
- Inferencia parcial en cliente y servidor mediante el decoder dividido (`onnx/split/`).
- No dispone de soporte de tool calling, function calling, agentes, modo de razonamiento o vision segun la informacion disponible.
- No es un modelo de chat ni sigue instrucciones sin un adaptador.

## Casos de uso

- Reescritura de texto en el navegador: la extension EchoMeBetter ejecuta los adaptadores de reescritura de Thelivu en el dispositivo del usuario, aprovechando la exportacion ONNX int8 y el modelo compacto para evitar enviar texto a un servidor.
- Relleno de plantillas y documentos: el modo `[R]` permite completar huecos cortos en contratos, formularios o correos manteniendo el resto del texto intacto, gracias a la copia literal de spans del encoder.
- Continuacion de codigo y texto tecnico: el modo `[S]` y el preentrenamiento sobre codigo fuente permiten autocompletar fragmentos de codigo o documentacion tecnica en ingles.
- Normalizacion de lineas de comandos: el modelo puede transformar o completar comandos de shell y texto de terminal, un dominio presente en el preentrenamiento.
- Investigacion sobre modelos pequenos con adaptadores: el modelo sirve como banco de pruebas para estudiar LoRA de rango 16 sobre un base congelado de 752M parametros, con un coste de entrenamiento reducido (2,4 % de parametros entrenables).
- Inferencia en dispositivo con recursos limitados: la exportacion int8 y el decoder dividido permiten desplegar el modelo en entornos donde no cabe un modelo de mayor tamano, repartiendo la carga entre cliente y servidor.
- Reconstruccion de texto con spans largos: el modo `[X]` es util para tareas de denoising o reconstruccion de parrafos a partir de fragmentos dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 751.889.408 parametros, en fp32 los pesos ocupan aproximadamente 3,0 GB, en bf16 aproximadamente 1,5 GB y en int8 aproximadamente 0,75 GB; estas cifras son estimaciones a partir del recuento de parametros y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, aunque la informacion proporcionada no especifica modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en GPU con al menos 4 GB de VRAM en int8 o 8 GB en fp16/bf16, segun las estimaciones anteriores; no confirmado por el autor.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), ONNX Runtime (exportacion int8 incluida), y el pipeline de text-generation-inference segun las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni TGI de forma explicita en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de encoder-decoder compactos tipo T5, pero no se han facilitado metricas que permitan una comparacion cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KeelCore-750M | 751.889.408 | 2.048 entrada / 2.048 salida | Thelivu License 1.0 | Hugging Face, ONNX int8 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin instruccion ni ajuste conversacional: no debe usarse como asistente ni para seguir instrucciones sin un adaptador.
- Solo soporta ingles, codigo fuente y texto de linea de comandos; no hay soporte multilingue declarado.
- Ventana de contexto limitada a 2.048 tokens de entrada y 2.048 de salida, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion: la model card advierte que con decodificacion greedy simple un modelo base puede entrar en bucles o repetir texto; se recomienda usar `no_repeat_ngram_size` y otras estrategias de decodificacion.
- No apto para decisiones criticas de seguridad, medicas, legales o financieras, segun la propia model card.
- Restricciones de licencia: la Thelivu License 1.0 es una licencia propia etiquetada como "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- El recuento de parametros aparece sin verificar en Hugging Face; el tamano del repositorio (4,3 GB) incluye pesos, exportaciones ONNX y tokenizer, por lo que no debe inferirse el tamano de los pesos a partir de el.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion detallada del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M
- Informe tecnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
