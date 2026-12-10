# luluw/MiniCPM5-15B-A2.5B-en-64k-trim-GGUF

## Resumen

MiniCPM5-15B-A2.5B-en-64k-trim-GGUF es una distribucion en formato GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, un transformer disperso de tipo mezcla de expertos (MoE) orientado a agentes que se ejecutan en dispositivo. La publicacion la firma el usuario luluw y parte de las cuantizaciones de bartowski, a las que se ha recortado el vocabulario del tokenizador de 130.560 a 65.536 entradas sin recuantizar: solo se eliminan filas de embedding y de salida, lo que reduce el recuento de parametros a unos 14,7 mil millones (un 1,8 % menos) y ahorra 0,29 GB por fichero.

El modelo base activa solo 2,5 mil millones de parametros por token gracias a 160 expertos enrutados (16 activos mas uno compartido), lo que le permite ofrecer una relacion calidad/coste propia de un modelo denso pequeno con un contexto declarado de 524.288 tokens. Esta variante concreta limita el objetivo a ingles y a un contexto de 64.000 tokens, y conserva las capacidades de razonamiento hibrido (modo thinking), tool calling y contexto largo del original.

Su relevancia actual reside en que permite desplegar un MoE de 15B con activacion de 2,5B en hardware de consumo mediante llama.cpp, con licencia Apache-2.0 y soporte de plantilla Jinja para function calling. El recorte de vocabulario, sin embargo, rompe la compatibilidad de identificadores de token con el modelo original, lo que exige usar el tokenizador incluido en cada GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (28 capas: capa 0 densa, capas 1-27 MoE) |
| Parametros totales | 14.736.218.336 (~14,7 B) en esta variante; 15.002.560.960 en el original |
| Parametros activos | 2,5 B (16 expertos enrutados + 1 compartido de 160 enrutados) |
| Longitud de contexto | 524.288 tokens en el modelo original; 64.000 tokens en esta variante trim |
| Tipos de cuantizacion | GGUF (hereda las cuantizaciones de bartowski; Q4_K_M confirmado en el ejemplo de uso; resto no disponible) |
| Idiomas soportados | Ingles (objetivo del recorte); resto de idiomas degradados, incluido el chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repositorio | 86,3 GB |
| Hidden size | 2.048 |
| Vocabulario | 65.536 tokens (recortado desde 130.560) |
| Parametros eliminados | 266.338.304 (~266 M, 1,8 %) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas, de las cuales la primera es densa y las 27 restantes son de mezcla de expertos con 160 expertos enrutados y un experto compartido; se activan 16 enrutados mas el compartido por token. El tamano oculto es de 2.048 y el contexto declarado alcanza los 524.288 tokens. OpenBMB lo disena explicitamente para agentes en dispositivo, con modo de pensamiento hibrido (thinking y no-thinking) y soporte de tool calling.

El entrenamiento combina datos web, codigo, matematicas e instrucciones de una mezcla de datasets: Ultra-FineWeb y UltraX-Preview de OpenBMB, codeparrot-clean, Magicoder-OSS-Instruct-75K, CodeFeedback-Filtered-Instruction, OpenCodeReasoning, MetaMathQA, OpenR1-Math-220k y los conjuntos propios UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La model card menciona una receta con RL y OPD (on-policy distillation) y ganancias asociadas, aunque no se detalla el numero exacto de tokens de entrenamiento. El recorte de vocabulario de esta variante se valido con cobertura de tokens del 99,9 % en ingles y del 100 % en codigo (Python, multilingue, instrucciones, razonamiento, Stack, local) y matematicas (MetaMath, OpenR1), ademas de chat.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (activado por defecto) y no-thinking.
- Generacion y razonamiento sobre codigo en multiples lenguajes, con datos de entrenamiento especificos de instruccion y razonamiento de codigo.
- Razonamiento matematico entrenado con MetaMathQA y OpenR1-Math-220k.
- Tool calling y function calling mediante plantilla Jinja, con soporte de bucles multi-paso en los que se reinyecta el razonamiento previo.
- Contexto largo: hasta 64.000 tokens en esta variante (524.288 en el original).
- Capacidades de agente multi-paso orientadas a ejecucion en dispositivo.
- Multilingue limitado: el recorte de vocabulario esta optimizado para ingles; el resto de idiomas, incluido el chino, se degrada.
- No se documentan capacidades de vision ni audio en esta variante.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo: con cuantizacion Q4_K_M y 2,5 B de parametros activos, el modelo cabe en GPUs de consumo y puede ofrecer autocompletado y explicacion de codigo en un IDE sin enviar datos a la nube; la cobertura de tokens de codigo es del 100 % tras el recorte.
- Agente de automatizacion con tool calling: la plantilla Jinja y el soporte de function calling permiten encadenar llamadas a APIs (consulta de bases de datos, envio de correos, operaciones sobre ficheros) en bucles multi-paso, reinyectando el razonamiento previo entre pasos.
- Procesamiento de documentos largos en ingles: los 64.000 tokens de contexto permiten resumir contratos, informes o transcripciones completas en una sola pasada, con la ventaja de que el recorte conserva el 99,9 % de la cobertura de tokens en ingles.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con contexto amplio y modo no-thinking (temperatura 0,7, top_p 0,80, top_k 20, presence_penalty 1,5) para respuestas rapidas y estables.
- Razonamiento matematico asistido: resolucion de problemas paso a paso en modo thinking, util en herramientas educativas o de verificacion de calculos, apoyandose en el entrenamiento con MetaMathQA y OpenR1-Math.
- Despliegue en el borde (edge) y entornos sin GPU dedicada: al ser un MoE de 2,5 B activos, puede servirse con llama.cpp en CPU o GPUs modestas, lo que encaja en dispositivos con recursos limitados y requisitos de privacidad.
- Generacion de codigo en pipelines de CI/CD: integracion como servicio compatible con la API de OpenAI (llama-server expone /v1/chat/completions) para revisiones automaticas de parches o generacion de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante recortada. La model card indica explicitamente que las evaluaciones de OpenBMB corresponden al modelo original de vocabulario completo y no se han vuelto a ejecutar sobre estos ficheros GGUF; solo se enlazan imagenes de radar y leaderboard sin cifras textuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con cuantizacion Q4_K_M y ~14,7 B de parametros totales, la huella ronda los 9-10 GB de pesos, a lo que hay que sumar la cache KV para el contexto elegido.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs de consumo de 12-16 GB o superiores y en aceleradores de datacenter (A100, H100) para mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 bits y contextos moderados; el ejemplo oficial usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (version b12847 o posterior) mediante `llama-server`, con soporte de API compatible con OpenAI; no se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo activa 2,5 B de parametros por token, lo que reduce el coste computacional frente a un denso de 15 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-en-64k-trim (esta ficha) | 14,7 B / 2,5 B | 64.000 (recortado) | Apache-2.0 | GGUF | Vocabulario ingles de 65.536 tokens; ids de token distintos del original |
| MiniCPM5-15B-A2.5B (original, OpenBMB) | 15,0 B / 2,5 B | 524.288 | Apache-2.0 | safetensors, GGUF | Vocabulario completo de 130.560 tokens; compatible con modelos draft |
| MiniCPM5-15B-A2.5B-GGUF (bartowski) | 15,0 B / 2,5 B | 524.288 | Apache-2.0 | GGUF | Cuantizaciones sin recorte de vocabulario; base de esta variante |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para contrastar rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- El vocabulario esta optimizado para ingles; se esperan resultados peores en otros idiomas, incluido el chino.
- Los identificadores de token difieren del modelo original: `logit_bias`, stop ids codificados a mano y arrays de tokens en cache no son transferibles. Hay que usar el tokenizador incluido en cada GGUF.
- Los modelos draft construidos para el vocabulario original (por ejemplo, MiniCPM5-15B-A2.5B-DSpark-GGUF) no deben asumirse compatibles.
- Los benchmarks publicados por OpenBMB no se han vuelto a ejecutar sobre estos ficheros, por lo que el rendimiento real tras el recorte no esta verificado empiricamente.
- Riesgo de repeticion si se usa el filtrado por defecto de llama.cpp: la model card recomienda `--min-p 0` y `min_p=0.0` en las peticiones.
- El modo thinking esta activado por defecto; en produccion conviene desactivarlo explicitamente con `chat_template_kwargs` cuando no se necesite, para controlar latencia y coste.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los datasets de entrenamiento.
- El repositorio ocupa 86,3 GB, lo que exige planificar el almacenamiento si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luluw/MiniCPM5-15B-A2.5B-en-64k-trim-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones originales: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Variante con vocabulario recortado (safetensors): https://huggingface.co/luluw/MiniCPM5-15B-A2.5B-en-64k-trim
- Modelo draft para el original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Licencia Apache-2.0 del proyecto: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
- Release de llama.cpp b12847: https://github.com/ggml-org/llama.cpp/releases/tag/b12847
- Paper de referencia (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
