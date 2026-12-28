# ahmedashraaff/saycut-270m

## Resumen

Saycut 270M es un ajuste fino completo de FunctionGemma 270M (a su vez derivado de la familia Gemma 3 de Google) publicado por el usuario ahmedashraaff en Hugging Face. Su proposito es traducir peticiones en lenguaje natural del tipo "cut the first 10 seconds and make it vertical" a un conjunto cerrado de 12 acciones de edicion de video, que un codigo sencillo traduce despues a comandos ffmpeg. El modelo esta pensado para ejecutarse en el navegador del usuario (via transformers.js y ONNX) o en local con llama.cpp, sin subir el video a ningun servidor.

La relevancia principal es su reduccion de vocabulario: pasa de 262.144 piezas del tokenizador original a 23.322, lo que elimina mas de la mitad de los pesos y reduce el checkpoint a fichas de 85 MB (GGUF Q4_K_M) o 90 MB (4-bit). Con esos tamanos cabe en cualquier portatil y permite inferencia 100 % local con latencia muy baja.

El autor reporta una tasa de acierto del 94,1 % en 101 peticiones de test independientes, frente al 21,8 % de FunctionGemma 270M sin ajustar, medido como exactitud total (todas las ediciones y todos los numeros correctos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino completo de google/functiongemma-270m-it |
| Parametros totales | 115.252.096 (metadatos del Hub); el modelo base se comercializa como "270M" |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card no indica ventana; hereda la de FunctionGemma 270M) |
| Tipos de cuantizacion | 8-bit, 4-bit, GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use (licencia "other", license_name: gemma) |
| Formato de pesos | safetensors, ONNX, GGUF |
| Vocabulario | 23.322 piezas (reducido desde 262.144) |
| Acciones soportadas | 12: trim, keep, cut, reframe, resize, speed, volume, turn, effect, compress, export y rechazo |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

Saycut 270M es un ajuste fino completo de FunctionGemma 270M, el modelo de Google especializado en function calling derivado de Gemma 3. La innovacion tecnica principal es la reduccion del vocabulario de 262.144 a 23.322 piezas, lo que elimina la matriz de embeddings de las piezas que no se usan para editar video y reduce el checkpoint a un tamano apto para navegador. Las 12 acciones viven en los pesos, de modo que el prompt no necesita instrucciones de sistema: solo la peticion del usuario, en el formato de chat de Gemma (`start_of_turn` user / model).

El entrenamiento se hizo sobre 14.000 peticiones sinteticas, recogidas en el dataset ahmedashraaff/saycut-requests, con las plantillas y el conjunto de test redactados con ayuda de Claude. La aritmetica (por ejemplo, convertir "first 10 seconds" en un timestamp) no la hace el modelo: este copia los numeros y un codigo Python genera el comando ffmpeg final. Esta separacion de responsabilidades reduce errores de calculo y explica la robustez de la exactitud exacta. No se detalla el uso de RLHF ni DPO en la model card.

## Capacidades

- Generacion de texto conversacional orientada a edicion de video.
- Function calling y control de herramientas: emite acciones estructuradas de las 12 disponibles (trim, keep, cut, reframe, resize, speed, volume, turn, effect, compress, export).
- Rechazo explicito de peticiones fuera de dominio ("saying no"), es decir, devuelve una respuesta negativa cuando la orden no corresponde a ninguna accion.
- Copia fiable de numeros (duraciones, porcentajes, resoluciones, velocidades) que despues se usan para construir el comando ffmpeg.
- Ejecucion en navegador (transformers.js/ONNX) y en local (llama.cpp), sin enviar video al servidor.
- Inferencia determinista con temperatura 0, lo que hace reproducible la salida.
- Multilingue: solo ingles.

## Casos de uso

- Edicion rapida en el navegador: el modelo se integra en una app con WebGPU/transformers.js y permite al usuario escribir "cut the first 10 seconds and make it vertical" sin subir el video; el modelo devuelve la accion estructurada y el cliente genera el ffmpeg.
- Procesado por lotes en un servidor de transcodificacion: llama-server con GGUF Q8_0 (123 MB) permite procesar cientos de peticiones por segundo por victima en CPU, convirtiendo ordenes de texto en comandos ffmpeg reproducibles.
- Asistente incrustado en un editor web (tipo app de recorte de clips): al ser 90 MB en 4-bit, cabe en el bundle de la aplicacion y funciona sin red, algo util para privacidad y entornos sin conexion.
- pipelines de generacion de clips verticales para redes: recibe una peticion y produce acciones encadenadas (trim + reframe + export) que se aplican en cascada sobre el video.
- Automatizacion de tareas repetitivas de postproduccion: ajuste de volumen, velocidad y compresion mediante una unica frase, con los numeros copiados tal cual y sin errores de calculo por parte del modelo.
- Validacion y control de calidad: el modelo puede usarse como "clasificador de peticiones" en una interfaz para decidir si una orden es ejecutable o debe rechazarse, gracias a su accion de negativa entrenada.
- Demostracion educativa de ajuste fino eficiente: ejemplo reproducible de reduccion de vocabulario y cuantizacion a 4-bit para tareas de function calling muy acotadas.

## Benchmarks y rendimiento

Tasa de acierto exacto sobre 101 peticiones de test escritas aparte y fuera de entrenamiento (una respuesta acierta solo si todas las ediciones y todos los numeros son correctos):

| Variante | Acierto | Descarga |
|---|---|---|
| FunctionGemma 270M sin ajustar | 21,8 % | n/a |
| Saycut, precision completa | 94,1 % | n/a |
| Saycut, 8-bit | 94,1 % | 147 MB |
| Saycut, 4-bit | 94,1 % | 90 MB |
| Saycut, 8-bit sin WebGPU | 94,1 % | 134 MB |
| Saycut, GGUF F16 | 94,1 % | 231 MB |
| Saycut, GGUF Q8_0 | 94,1 % | 123 MB |
| Saycut, GGUF Q4_K_M | 94,1 % | 85 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Cada fichero GGUF fue puntuado en llama.cpp por el autor.

## Requisitos de hardware

- VRAM estimada: el checkpoint en 4-bit ocupa 90 MB y en GGUF Q4_K_M 85 MB; con KV cache y activaciones, la inferencia completa cabe en menos de 500 MB de RAM/VRAM.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo disena para CPU (llama.cpp) y para navegador con WebGPU o WASM. Una RTX 4090, A100 o H100 es sobredimensionada.
- GPUs de consumo: cabe en cualquier GPU de consumo (incluso integradas) y en Raspberry Pi; es una de sus ventajas.
- Despliegue: llama.cpp/llama-server (`llama-server -hf ahmedashraaff/saycut-270m:Q8_0`), transformers.js con ONNX, transformers en Python, y teoricamente vLLM/TGI aunque no hay configuracion publicada. Cualquier endpoint compatible con la API de texto generacion.
- Latencia y throughput: no disponibles en la model card. Al ser un modelo de 115 M parametros, en CPU moderna se espera latencia de decenas de milisegundos por llamada, pero el dato no esta publicado.
- Cuantizacion recomendada: 8-bit (123-147 MB) o 4-bit (85-90 MB), ambas con 94,1 % de acierto identico al de precision completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saycut 270M | 115 M | no disponible | 94,1 % en 101 peticiones propias | Gemma Terms of Use | Hugging Face |
| FunctionGemma 270M (base) | ~270 M (nominal) | no disponible | 21,8 % en la misma tarea | Gemma Terms of Use | Hugging Face |
| Gemma 3 270M | 270 M | no disponible | no aplica (proposito general) | Gemma Terms of Use | Hugging Face |

La unica comparativa cuantitativa publicada por el autor es frente a FunctionGemma 270M sin ajustar. No hay datos publicados de Saycut 270M frente a otros modelos de function calling de tamano comparable (por ejemplo, Qwen2.5-0.5B-Instruct o SmolLM2) en tareas de edicion de video.

## Limitaciones y advertencias

- Solo funciona en ingles; cualquier peticion en otro idioma probablemente falle.
- Domina exactamente 12 acciones; fuera de ese conjunto responde con rechazo o con salida incorrecta.
- Las peticiones de entrenamiento provienen de plantillas, por lo que la redaccion poco habitual (sinonimos, frases largas, jerga) es donde falla.
- El conjunto de test es pequeno (101 peticiones) y tanto las plantillas como el test se redactaron con Claude, por lo que el autor advierte de que cabe esperar puntuaciones mas bajas con peticiones de usuario reales.
- Riesgo de alucinacion: el modelo copia numeros que no aparecen en la peticion o inventa valores cuando la orden es ambigua; conviene validar la salida y usar temperatura 0.
- Licencia Gemma Terms of Use: el uso comercial esta permitido con condiciones (notificaciones de uso prohibidas, restricciones de redistribucion y aceptacion de los terminos de Google). No es una licencia de codigo abierto estandar.
- Reduccion de vocabulario drastica: si se necesita generar texto general fuera de las 12 acciones, el modelo original FunctionGemma 270M es mas adecuado.
- El modelo base procede de Google y el ajuste lo publica un usuario individual (0 descargas, 0 likes en el momento de la consulta), sin revision independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedashraaff/saycut-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ahmedashraaff/saycut
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedashraaff/saycut-requests
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
