# HuggingVidar/gpt-sw3-126m-onnx

## Resumen

GPT-SW3 126M es un modelo de lenguaje de tipo transformer decoder-only desarrollado originalmente por AI Sweden en colaboración con RISE y WASP WARA for Media and Language. Se trata de un modelo base (no instruido) orientado a la generacion de texto en sueco y otras lenguas nordicas, con 126 millones de parametros y una arquitectura GPT-2 adaptada al vocabulario y corpus escandinavos. Esta ficha describe la version ONNX publicada por el usuario HuggingVidar, pensada para ejecutarse integramente en el navegador mediante transformers.js y onnxruntime-web.

La relevancia de esta variante concreta reside en su formato: los pesos originales en PyTorch se han exportado a ONNX con soporte de `past_key_values`, se han almacenado en 16 bits (259 MB en lugar de 740 MB) y se ha convertido el tokenizador SentencePiece a `tokenizer.json`. Esto permite desplegar el modelo en entornos sin GPU y sin backend Python, algo poco habitual en modelos nordicos. El autor declara una verificacion de equivalencia funcional: el tokenizador produce identicos tokens en todas las frases de prueba y el modelo coincide con el original en la prediccion del siguiente token mas probable en 299 de 299 posiciones evaluadas.

No obstante, conviene subrayar que se trata de un modelo base de muy reducido tamano: no responde a instrucciones, no sigue formato de chat y su utilidad practica se limita a continuacion de texto, experimentacion educativa y demostraciones. La version ONNX no ha sido revisada ni aprobada por AI Sweden, RISE ni WASP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GPT-2) |
| Parametros totales | 126 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el original GPT-SW3 126M usa 2048 tokens, segun la familia, pero no se confirma aqui) |
| Tipos de cuantizacion | Pesos almacenados en FP16 y convertidos a FP32 en carga; no se documentan otras cuantizaciones |
| Idiomas soportados | sueco (sv), danes (da), noruego (no), ingles (en), islandes (is) |
| Licencia | AI Sweden's LLM AI Model License Agreement (license: other) |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_split.onnx` + `onnx/model_split.onnx_data`), tokenizador en `tokenizer.json` |
| Libreria | transformers.js |
| Tamano del repositorio | 0,5 GB |
| Capas del transformer | 12 (inferido de la forma de `past_key_values`: `[1, 12, 0, 64]`) |
| Dimension de cabeza de atencion | 64 (inferido de la forma de `past_key_values`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con atencion causal estandar y 12 capas, segun se deduce de la forma de los tensores de cache `past_key_values.{0..11}.{key,value}` con dimension de cabeza 64. El modelo original GPT-SW3 126M fue entrenado por AI Sweden sobre un corpus nordico que cubre sueco, danes, noruego, islandes e ingles; no se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Al tratarse de un modelo base, es esperable que no haya alineamiento por preferencias, pero este dato no se confirma en la documentacion disponible.

La innovacion tecnica de esta version concreta no esta en el entrenamiento sino en la conversion y el empaquetado para inferencia en navegador. La exportacion a ONNX se realizo con Optimum preservando el soporte de cache entre pasos, lo que evita recalcular el prefijo en cada token generado. Los pesos se almacenan en 16 bits y se promocionan a 32 bits en carga; la matriz de embeddings, compartida entre entrada y salida, se almacena una sola vez. Ademas, se ofrece una variante `model_split.onnx` con los pesos en un fichero externo y el ultimo paso implementado con una operacion `Gemm` en lugar de una copia invertida de la matriz de embeddings, lo que reduce el consumo de memoria en el navegador y produce los mismos logits. Los scripts de conversion estan publicados en el repositorio `VidarRu/insidan-av-ai`.

## Capacidades

- Generacion de texto autoregresiva: continuacion de un prefijo dado, sin formato de instrucciones ni de chat.
- Soporte multilingue limitado a sueco, danes, noruego, islandes e ingles, con sesgo esperable hacia el sueco.
- Cache de atencion (`past_key_values`) para generacion incremental eficiente paso a paso.
- Ejecucion en navegador mediante onnxruntime-web y transformers.js, sin backend Python.
- No dispone de tool calling ni de function calling.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- No dispone de vision, audio ni otras modalidades.
- No dispone de etiquetas think ni de modo de pensamiento explicito.

## Casos de uso

- Demostracion educativa en navegador: el modelo puede cargarse en una pagina web y generar continuaciones de texto sin enviar datos a un servidor, lo que lo hace adecuado para explicar el funcionamiento interno de un modelo de lenguaje a un publico no tecnico.
- Prototipado rapido de interfaces de generacion de texto: al ejecutarse con onnxruntime-web, permite validar una UI de autocompletado o continuacion de texto sin montar infraestructura de inferencia.
- Generacion de texto en sueco para pruebas de integracion: sirve como modelo de referencia en pipelines de evaluacion de calidad linguistica nordica, dado su soporte nativo de sv, da, no e is.
- Experimentacion con cuantizacion y exportacion ONNX: el repositorio incluye scripts de conversion y una variante con pesos externos, lo que lo convierte en un caso de estudio para quien quiera replicar el flujo PyTorch a ONNX con cache.
- Aplicaciones offline o con requisitos de privacidad: al ejecutarse en el cliente, los textos del usuario no abandonan el navegador, lo que encaja en escenarios de demostracion con datos sensibles.
- Benchmarking de latencia en WebAssembly: util para medir el rendimiento de onnxruntime-web en distintos navegadores y dispositivos con un modelo de 126M parametros como carga controlada.
- Generacion de texto creativo de baja exigencia: continuacion de relatos o frases en sueco para experimentos de escritura asistida, asumiendo la necesidad de revision humana por la tasa de error del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de validacion documentada es la equivalencia funcional con el modelo original: coincidencia del token mas probable en 299 de 299 posiciones de prueba y tokens identicos del tokenizador en todas las frases evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ejecutarse en navegador, el consumo es de memoria RAM del cliente; el fichero ONNX principal ocupa aproximadamente 259 MB y la variante dividida reduce el pico de memoria al separar grafo y pesos.
- GPU dedicadas: no son necesarias; el modelo esta pensado para CPU via WebAssembly en onnxruntime-web.
- GPU de consumo: irrelevante para el caso de uso previsto, aunque podria ejecutarse con aceleracion WebGPU si el runtime lo soporta.
- Cabe en cualquier dispositivo con navegador moderno y al menos unos 500 MB de memoria libre, incluyendo moviles de gama media.
- Opciones de despliegue: onnxruntime-web con transformers.js, y alternativamente onnxruntime en Python o C++ si se reutilizan los mismos ficheros ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del navegador, del hardware del cliente y de si se usa la variante dividida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GPT-SW3 126M (ONNX, esta ficha) | 126 M | no disponible | sv, da, no, en, is | AI Sweden LLM AI Model License | ONNX |
| GPT-SW3 126M original (AI-Sweden-Models) | 126 M | no disponible | sv, da, no, en, is | AI Sweden LLM AI Model License | PyTorch (safetensors/bin) |
| GPT-2 small | 124 M | 1024 tokens | en | MIT | PyTorch, ONNX, GGUF |
| TinyLlama 1.1B | 1,1 B | 2048 tokens | en (principalmente) | Apache 2.0 | PyTorch, GGUF |

La comparativa con GPT-2 small es la mas directa por tamano, aunque GPT-2 no cubre lenguas nordicas y su licencia es mas permisiva. TinyLlama ofrece mayor capacidad pero un orden de magnitud mas de parametros y no esta optimizado para navegador. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no responde a preguntas ni sigue instrucciones, solo continua texto.
- Genera con frecuencia contenido facticamente incorrecto y puede producir texto ofensivo o inapropiado.
- No ha sido revisado ni aprobado por AI Sweden, RISE ni WASP; el autor de la conversion es un tercero.
- La licencia AI Sweden's LLM AI Model License Agreement impone condiciones adicionales: quien use o redistribuya el modelo debe cumplir tambien las GPT-SW3_MODEL_GUIDELINES y atribuir a AI Sweden, RISE y WASP. Es necesario revisar el texto completo antes de cualquier uso comercial.
- El soporte multilingue esta sesgado hacia el sueco; el rendimiento en danes, noruego, islandes e ingles es previsiblemente inferior.
- La longitud de contexto no se documenta en esta ficha; debe consultarse el model card del original antes de disenar prompts largos.
- Al ejecutarse en navegador, el rendimiento depende del cliente y no es adecuado para cargas de produccion con alta concurrencia.
- No dispone de tool calling, agentes ni alineamiento por preferencias, lo que limita su integracion en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingVidar/gpt-sw3-126m-onnx
- Modelo base original: https://huggingface.co/AI-Sweden-Models/gpt-sw3-126m
- Repositorio con scripts de conversion: https://github.com/VidarRu/insidan-av-ai
- Licencia del modelo: fichero `LICENSE` en el repositorio de Hugging Face
- Directrices del modelo: fichero `GPT-SW3_MODEL_GUIDELINES` en el repositorio de Hugging Face
