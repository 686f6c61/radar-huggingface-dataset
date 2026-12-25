# litert-community/Spark-X2.5-1.7B

## Resumen

Spark-X2.5-1.7B es un modelo de lenguaje denso de 1.710 millones de parametros desarrollado por el SparkLLM Team de iFLYTEK y publicado en agosto de 2026 bajo licencia Apache-2.0. Se trata de un decodificador tipo transformer orientado al razonamiento explicito: el modelo resuelve los problemas dentro de etiquetas think antes de emitir la respuesta final. Esta ficha corresponde a la conversion de `XHToken/Spark-X2.5-1.7B` al formato LiteRT-LM (`.litertlm`) realizada por la comunidad `litert-community`, pensada para inferencia en dispositivos locales (telefonos, portatiles y equipos de escritorio) mediante el runtime LiteRT-LM de Google.

La arquitectura emplea 28 capas con atencion hibrida: tres capas de ventana deslizante de 512 tokens por cada capa de atencion completa, 8 cabezas de consulta y 2 de clave/valor de 256 dimensiones, y un vocabulario ligado de 131.072 entradas. El modelo original declara un contexto nativo de 1M de tokens. El repo ofrece dos cuantizaciones: int8 dinamica (1.836 MB) e int4 en bloques de 32 con OCTAV (1.264 MB), ambas ejecutables en CPU y GPU. Su relevancia radica en que demuestra que un modelo de razonamiento de 1,7B puede correr a decenas de tokens por segundo en un movil de gama alta sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, atencion hibrida (sliding-window 512 x3 : full x1), per-head sigmoid attention-output gates, MLP con GELU exacto y compuerta |
| Parametros totales | 1,71B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo original; el bundle no declara un valor reducido, aunque los runs de evaluacion usaron un presupuesto de 3.584 tokens para cadenas de razonamiento |
| Tipos de cuantizacion | int8 dinamica en lineales y embedding; int4 blockwise-32 + OCTAV en lineales con embedding int8 externalizado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano de archivos | 1.836 MB (int8), 1.264 MB (int4) |
| Tamano del repositorio | 15,5 GB |
| Capas / dimensiones | 28 capas, hidden 2048, 8 cabezas Q / 2 KV de 256 dim, vocab 131.072 |
| Pipeline | text-generation |
| Libreria | litert-lm |

## Arquitectura y entrenamiento

El modelo base es un decodificador denso de 28 capas con dimension oculta 2048, 8 cabezas de consulta y 2 cabezas de clave/valor de 256 dimensiones cada una. La innovacion estructural principal es la distribucion hibrida de atencion: por cada capa de atencion completa hay tres capas con ventana deslizante de 512 tokens, lo que reduce el coste cuadratico en secuencias largas y permite al modelo original sostener un contexto nativo de 1M de tokens. Ademas, incorpora compuertas sigmoideas por cabeza sobre la salida de atencion y MLPs con GELU exacto y compuerta.

Spark-X2.5-1.7B se presenta como modelo de razonamiento: la plantilla de chat prellena la etiqueta think de apertura, y el bundle LiteRT-LM declara un canal `thought` en los metadatos para que el runtime separe el razonamiento de la respuesta y respete un presupuesto de pensamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Respecto a la conversion, el 15 de noviembre de 2026 ambos archivos se reemplazaron por versiones con el grafo de prefill/decode reescrito para GPU, manteniendo intactos todos los pesos; el repo no incluye archivo para NPU.

## Capacidades

- Generacion de texto en espanol e ingles y otros idiomas (los idiomas soportados no se detallan en la model card).
- Razonamiento explicito dentro de etiquetas think, con canal `thought` declarado en el bundle y soporte de presupuesto de pensamiento.
- Razonamiento matematico: el modelo obtiene 76/100 en GSM8K con la cuantizacion int8, a paridad con bf16, y 66/100 con int4.
- Generacion de codigo: la model card no reporta resultados especificos de HumanEval, pero el pipeline declarado es text-generation.
- Ejecucion local en dispositivos: soporte de backend CPU y GPU (delegacion completa de operaciones en GPU; 1.733 ops en int4 y 1.736 en int8 en la version antigua).
- Compatibilidad con la plantilla de chat de LiteRT-LM en la forma de content-parts de la version 0.18.
- No se declara soporte de tool calling, function calling, vision, audio ni capacidades de agente.

## Casos de uso

- Asistente de razonamiento embebido en moviles de gama alta: el bundle int4 (1,26 GB) corre a 38,2 tok/s en la GPU de un Galaxy S26, lo que permite un asistente personal sin conexion a la nube con razonamiento de varios pasos.
- Tutoria educativa en dispositivos sin red: el modelo resuelve problemas de matematicas paso a paso dentro de las etiquetas think y expone solo la respuesta final mediante el canal `thought`, adecuado para aplicaciones de refuerzo escolar con presupuesto de pensamiento configurable.
- Prototipado en portatiles con Apple Silicon: en un Mac Studio M4 Max el archivo int4 decodifica a 103,6 tok/s y hace prefill a 2.492 tok/s, suficiente para iterar en aplicaciones de escritorio sin GPU dedicada.
- Aplicaciones de privacidad estricta: todo el procesamiento ocurre en el dispositivo (el pico de memoria del proceso es de 1,07 GB en GPU con int8), util para procesar documentos personales o sanitarios donde no se pueden enviar datos a servicios externos.
- Enrutado y generacion de texto en pipelines de borde: el modelo puede actuar como filtro o generador en herramientas de escritorio y CLI (el runtime LiteRT-LM 0.19.x ofrece un CLI) y servir de alternativa a llamadas de API en tareas de baja latencia.
- Chat de navegador sin backend: el demo oficial carga el archivo int4 desde la rama `web` (1,26 GB) y ejecuta inferencia con WebGPU, util para demos y prototipos accesibles desde un navegador sin servidor.
- Analisis de documentos de longitud media: si bien no se han publicado mediciones del modelo a longitudes de contexto cercanas a 1M, su contexto nativo de 1M tokens en el modelo original lo hace apto para resumen y preguntas sobre documentos cuando el runtime y la memoria disponible lo permiten.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| GSM8K | 76 (bf16: 76) | int8, archivos anteriores |
| GSM8K | 66 | int4 block-32, archivos anteriores; cerca de la mitad de la perdida se atribuye a cadenas de razonamiento mas largas que agotan el presupuesto de 3.584 tokens |
| 8 preguntas cortas (Apple M4 Max) | int8 CPU 8/8, GPU 8/8; int4 CPU 8/8, GPU 8/8; referencia bf16 PyTorch 8/8 | LiteRT-LM 0.17.0, greedy, thinking activo, proceso independiente por pregunta |

Rendimiento medido en dispositivo (archivos anteriores):

| Dispositivo / Runtime | Backend | Archivo | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.0 | GPU | int4 | 17,8 | 459 | 520 ms |
| Galaxy S26, LiteRT-LM 0.16.0 | GPU | int8 | 15,8 | 637 | 400 ms |
| Galaxy S26, LiteRT-LM 0.16.0 | CPU | int4 | 13,6 | 83 | 2,65 s |
| Galaxy S26, LiteRT-LM 0.16.0 | CPU | int8 | 12,3 | 165 | 1,37 s |
| Mac Studio M4 Max, LiteRT-LM 0.17.0 | GPU | int4 | 103,6 | 2.492 | 112 ms |
| Mac Studio M4 Max, LiteRT-LM 0.17.0 | GPU | int8 | 95,8 | 2.308 | 121 ms |

Con los archivos actuales (LiteRT-LM v0.19.0, Galaxy S26, GPU): int8 decodifica 27,7 tok/s e int4 38,2 tok/s; el prefill de 1.024 tokens alcanza 537 y 546 tok/s respectivamente. En la GPU de un Galaxy S26 el decode es 1,7-2,0x mas rapido (int8) y 2,1-2,4x (int4) que en CPU; el prefill es 1,3-2,3x y 2,9-5,3x mas rapido. En los runs de benchmark la memoria pico del proceso (VmHWM) fue 1,07 GB (int8) y 1,12 GB (int4) en GPU frente a 3,31 GB y 2,42 GB en CPU. En el iPhone 17 Pro el archivo int4 obtuvo 8/8 en ambos backends (archivo anterior).

## Requisitos de hardware

- VRAM/almacenamiento: 1.836 MB para el archivo int8 y 1.264 MB para int4; la memoria pico del proceso en Galaxy S26 con GPU fue de 1,07 GB (int8) y 1,12 GB (int4).
- Consumer GPU: si; el modelo cabe holgadamente en cualquier GPU con 2-4 GB de memoria, y se ha ejecutado en GPU integrada de movil (Galaxy S26, Pixel 11 Pro) y en Mac Studio M4 Max.
- GPU de centro de datos: no se han publicado mediciones en A100, H100 ni RTX 4090; el runtime LiteRT-LM esta orientado a borde, no a servidores de alta concurrencia.
- Opciones de despliegue: LiteRT-LM (CLI y API), ejecucion en navegador via WebGPU con el demo oficial, y conversiones a `.litertlm` en este repositorio. No se ofrecen pesos en GGUF ni safetensors en este repo; la ejecucion con vLLM, llama.cpp, Ollama o TGI no esta soportada por este bundle.
- Latencia y throughput: TTFT de 112-520 ms en los runs de GPU reportados; decode entre 17,8 y 103,6 tok/s segun dispositivo, backend y cuantizacion. En moviles, el backend GPU es la ruta mas rapida (1,7-2,4x sobre CPU en decode).
- Nota sobre el proceso en movil: durante los runs de GPU la memoria asignada a GPU aumento en 2,67 GB (int8) y 1,89-1,95 GB (int4) en el Galaxy S26, y el sistema limito los relojes de CPU durante las ejecuciones en CPU.
- No se publica archivo para NPU.

## Comparativa con modelos similares

No se dispone de comparaciones oficiales en la informacion proporcionada. Como referencia orientativa, la model card solo menciona la referencia bf16 PyTorch del mismo modelo base, que puntua igual que int8 en las 8 preguntas cortas (8/8) y en GSM8K (76). No hay datos comparativos con otros modelos de 1-2B publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion presente como en cualquier modelo generativo; no se han publicado evaluaciones de factualidad ni tasas de alucinacion.
- La cuantizacion int4 pierde 10 puntos en GSM8K respecto a int8 y bf16 (66 frente a 76); parte de la caida proviene de cadenas de razonamiento que agotan el presupuesto de 3.584 tokens.
- La model card no detalla los idiomas soportados ni la composicion del entrenamiento; el rendimiento multilingue fuera de los idiomas de evaluacion no esta verificado.
- El contexto nativo de 1M tokens corresponde al modelo original; el bundle no documenta si el runtime soporta ese contexto completo ni hay mediciones a esas longitudes.
- El bundle actual requiere LiteRT-LM 0.19.x para reproducir las cifras publicadas; las versiones anteriores no se probaron sobre los archivos nuevos.
- No se ofrecen pesos en formatos estandar (safetensors, GGUF) en este repositorio; habria que acudir al modelo base `XHToken/Spark-X2.5-1.7B` para otra via de despliegue.
- No se declara soporte de tool calling, function calling, vision ni audio.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y provision de la licencia.
- El repositorio pesa 15,5 GB por la acumulacion de versiones; descargar solo el archivo `.litertlm` de la cuantizacion deseada.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/litert-community/Spark-X2.5-1.7B)
- [Modelo base XHToken/Spark-X2.5-1.7B](https://huggingface.co/XHToken/Spark-X2.5-1.7B)
- [Runtime LiteRT-LM](https://github.com/google-ai-edge/litert-lm)
- [Demo web LiteRT-LM](https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Spark-X2.5-1.7B)
- [Registro de pruebas edge-compat int4](https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int4/CARD.md)
- [Registro de pruebas edge-compat int8](https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int8/CARD.md)
