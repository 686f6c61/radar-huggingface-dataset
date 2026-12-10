# litert-community/EdgeCoder-Multilingual-61M

## Resumen

EdgeCoder-Multilingual-61M es un codificador de texto multilingue desarrollado por knowledgator y distribuido en formato LiteRT por la comunidad litert-community. El modelo original es un encoder de 61 millones de parametros entrenado para 46 idiomas, pensado como backbone para tareas de extraccion de caracteristicas, clasificacion, etiquetado de tokens, recuperacion y generacion de embeddings. Esta version concreta no es el modelo en si, sino su conversion a dos grafos LiteRT en float32 sin cuantizacion, optimizados para inferencia on-device en dispositivos moviles Android.

La relevancia de esta ficha radica en que ejemplifica el flujo de despliegue de modelos pequenos en el borde: un encoder de 61M que cabe en un telefono y que se ejecuta en decenas de milisegundos por llamada. El modelo base admite hasta 8192 tokens de contexto, pero los grafos exportados fijan la entrada en 128 tokens, lo que condiciona su uso practico. La licencia Apache 2.0 facilita su adopcion comercial.

El repositorio incluye dos grafos: uno reescrito que se ejecuta en CPU y GPU, y uno original que solo corre en CPU. Las mediciones publicadas por el autor muestran que en un Snapdragon Galaxy S26 el grafo reescrito tarda 14,8 ms por llamada en CPU con 4 hilos, frente a 18,5 ms en GPU, mientras que el grafo original tarda 43,4 ms en CPU. La velocidad sigue en optimizacion segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone de texto), exportado como grafos LiteRT |
| Parametros totales | 61M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; 128 tokens fijos en los grafos LiteRT exportados |
| Tipos de cuantizacion | float32 sin cuantizar en los dos grafos publicados |
| Idiomas soportados | 46 idiomas, entre ellos en, ru, zh, es, de, fr, ja, it, pt, pl, nl, vi, id, ar, cs, tr, hu, sv, ro, uk, ko, el, no, da, fi, sk, bg, hi, hr, bs, lt, sl, he, bn, sr, lv, et, ms, ur, mk, la, be, mt, sw, ga, yi |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT): edgecoder_encode_128_gpu_fp32.tflite y edgecoder_encode_128_fp32.tflite |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de 61 millones de parametros orientado a la extraccion de caracteristicas y a tareas de comprension de texto multilingue. La model card del autor lo describe como un backbone que requiere ajuste fino para clasificacion, etiquetado de tokens, recuperacion o generacion de embeddings; no es un modelo generativo ni un modelo de chat. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio es la conversion a LiteRT. Se publican dos grafos con la firma `encode_128`: `edgecoder_encode_128_gpu_fp32.tflite` (grafo reescrito, 255.229.340 bytes, SHA-256 172d8b5e...) y `edgecoder_encode_128_fp32.tflite` (grafo original, 264.419.180 bytes, SHA-256 67059d70...). Ambos reciben `input_ids` y `attention_mask` de tipo int32 con forma [1, 128] y devuelven `last_hidden_state` float32 de forma [1, 128, 384], es decir, un vector de 384 dimensiones por token. El grafo reescrito delega las 1163 operaciones a la GPU en los dispositivos probados, mientras que el grafo original no compila para GPU en LiteRT 2.2.0 por la operacion `GATHER_ND`. La fidelidad numerica respecto al modelo de referencia en PyTorch cumple |LiteRT - referencia| <= 2e-4 + 1e-4 x |referencia| en los 217 tokens reales de ocho entradas de prueba.

## Capacidades

- Extraccion de caracteristicas de texto: genera un vector de 384 dimensiones por token, agregable por mean-pooling para obtener un embedding de frase.
- Soporte multilingue para 46 idiomas, incluidos espanol, ingles, ruso, chino, japones, arabe, coreano, hindi y la mayoria de lenguas europeas.
- Base para clasificacion de texto y etiquetado de tokens tras ajuste fino.
- Base para recuperacion de informacion y ranking semantico tras ajuste fino.
- Base para generacion de embeddings de frases y similitud semantica; el ejemplo de la model card muestra una similitud coseno de 0,955 entre dos frases.
- Inferencia on-device en Android mediante LiteRT 2.2.0, con ejecucion en CPU y GPU.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un encoder, no un modelo generativo.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Busqueda semantica on-device: el modelo puede generar embeddings de frases en el propio telefono para un indice local de notas o documentos, con 14,8 ms por llamada en CPU de Galaxy S26 y sin enviar datos a la nube, lo que resulta adecuado por privacidad y latencia.
- Clasificacion de textos cortos en el borde: tras ajuste fino de la cabeza de clasificacion sobre los vectores de 384 dimensiones, sirve para filtrar spam, clasificar tickets o detectar idioma en aplicaciones moviles con presupuesto de memoria reducido.
- Deduplicacion y agrupacion de contenidos multilingues: el encoder permite calcular similitud coseno entre titulares o mensajes en cualquiera de los 46 idiomas soportados para agrupar duplicados sin infraestructura de servidor.
- Etiquetado de tokens para extraccion de entidades: con ajuste fino, los vectores por token de 384 dimensiones sirven para reconocimiento de entidades nombradas en textos cortos dentro de pipelines de procesamiento de formularios en movil.
- Moderacion de contenido en apps Android: un clasificador ligero construido sobre este backbone puede evaluar mensajes de hasta 128 tokens en tiempo real en el dispositivo, evitando el coste y la latencia de una llamada a API.
- Preprocesamiento de pipelines RAG en el borde: el encoder puede vectorizar consultas y fragmentos cortos localmente antes de enviar solo los resultados relevantes a un modelo mayor en servidor, reduciendo ancho de banda y exposicion de datos.
- Deteccion de similitud entre pares de frases en aplicaciones de traduccion o aprendizaje de idiomas: la similitud coseno entre embeddings permite comparar la respuesta del usuario con la referencia sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, GLUE, etc.) en la informacion disponible. La model card solo reporta mediciones de velocidad y fidelidad numerica:

| Medicion | Dispositivo / backend | Resultado |
|---|---|---|
| Latencia grafo reescrito, CPU 4 hilos | Snapdragon Galaxy S26 (SM-S942Q) | 14,8 ms por llamada (mediana de 20) |
| Latencia grafo reescrito, GPU | Snapdragon Galaxy S26 | 18,5 ms por llamada (mediana de 20) |
| Latencia grafo original, CPU 4 hilos | Snapdragon Galaxy S26 | 43,4 ms por llamada (mediana de 20) |
| Latencia grafo reescrito, CPU 1 hilo | Snapdragon Galaxy S26 | 16,5 ms por llamada (mediana de 20) |
| Fidelidad numerica | 8 entradas, 217 tokens reales | todas las features cumplen <= 2e-4 + 1e-4 x referencia |
| Similitud coseno de ejemplo | Mac arm64, ai-edge-litert 2.2.0 | 0,954984 entre dos frases de ejemplo |

## Requisitos de hardware

- VRAM/RAM estimada: los grafos pesan aproximadamente 255 MB y 264 MB en float32; en un telefono se cargan en memoria del dispositivo, no en VRAM de GPU de escritorio.
- GPU recomendadas: no aplica en el sentido habitual; el objetivo son SoC moviles como Snapdragon de la serie Galaxy S26 o Tensor de Pixel 11 Pro y Pixel 8a. En escritorio se ha probado en CPU y GPU Metal de un Mac arm64.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, dado el tamano de 61M de parametros; en movil cabe holgadamente en la memoria de un telefono de gama alta.
- Opciones de despliegue: LiteRT 2.2.0 con la API `CompiledModel` en Android, y `ai-edge-litert` 2.2.0 en Python; el script `example.py` del repositorio demuestra la ejecucion en escritorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder TFLite.
- Latencia y throughput: 14,8-18,5 ms por llamada de 128 tokens en Galaxy S26 segun backend; el grafo original tarda 43,4 ms. No se reporta throughput agregado ni latencia en Pixel 8a para el grafo reescrito.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas. A continuacion se comparan caracteristicas estructurales con encoders multilingues pequenos de proposito general, sin afirmar rendimiento superior o inferior:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EdgeCoder-Multilingual-61M (LiteRT) | 61M | 8192 en el base; 128 en los grafos | 46 | Apache 2.0 | TFLite |
| Modelos tipo MiniLM multilingue | ~118M | variable, habitualmente 512 | decenas | variable | safetensors, ONNX |
| Modelos tipo DistilBERT multilingue | ~135M | 512 | decenas | variable | safetensors, ONNX |

La comparativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El contexto efectivo de los grafos es de 128 tokens: los textos mas largos se truncan y los mas cortos se rellenan con padding, lo que descarta el contexto de 8192 tokens del modelo base.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; usarlo como chatbot daria resultados incorrectos.
- Requiere ajuste fino para tareas supervisadas: la model card lo describe explicitamente como backbone, no como clasificador listo para produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de embeddings poco representativos en dominios alejados del entrenamiento; no se documenta la composicion del dataset.
- El grafo original no compila para GPU en LiteRT 2.2.0 por la operacion `GATHER_ND`; solo el grafo reescrito aprovecha la GPU.
- La velocidad esta en optimizacion segun la model card; las cifras publicadas corresponden a una unica fecha (2026-12-05) y a dispositivos concretos.
- Sesgos conocidos: no se documentan en la informacion disponible; al cubrir 46 idiomas con 61M de parametros, es razonable esperar un rendimiento desigual entre lenguas, pero no hay datos que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion y verificar la licencia del modelo base knowledgator/EdgeCoder-Multilingual-61M.
- La tokenizacion debe hacerse con el tokenizer del repositorio del autor en la revision d2b4066c768e16b763c0693f6ad474c520ce64e3 para garantizar la coherencia con los grafos.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/EdgeCoder-Multilingual-61M
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-Multilingual-61M
- Revision del tokenizer: https://huggingface.co/knowledgator/EdgeCoder-Multilingual-61M/tree/d2b4066c768e16b763c0693f6ad474c520ce64e3
- Documentacion de LiteRT: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
