# ipattis/ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1

## Resumen

ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1 es un modelo multimodal de texto e imagen de 2.000 millones de parametros, publicado por el usuario `ipattis` bajo el paraguas del proyecto ThinkHere. Parte del checkpoint Qwen/Qwen3.5-2B (arquitectura, tokenizer y codificador de vision heredados) y se ha ajustado mediante destilacion supervisada a partir de respuestas generadas por un profesor mayor, Qwen4-35B-A3B, con el objetivo de reproducir en un modelo pequeno capacidades de conversacion, escritura, programacion, aritmetica, extraccion y lectura de documentos e imagenes.

La aportacion principal no es el tamano, sino el formato de despliegue: el modelo se distribuye en ONNX con pesos de texto en cuatro bits (cuantizacion de grupo 32), vision en FP16 y residuales FP16, empaquetado para ejecutarse integramente en el navegador con Transformers.js 4.3.2 y WebGPU. El repositorio ocupa 1,8 GB y no requiere descargar adaptadores adicionales.

Es relevante ahora porque demuestra un flujo completo de destilacion de un modelo MoE grande hacia un estudiante de 2B con cuantizacion agresiva y ejecucion local en cliente (WebGPU), evitando costes de servidor. El autor advierte explicitamente de que esta version se penso para chat sin modo de razonamiento extendido y que el dispositivo de referencia es un Apple M5 Max con 128 GB de memoria unificada y Chrome for Testing 161; no se han verificado minimos en otros equipos ni navegadores moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas lineales Gated DeltaNet y atencion, mas codificador de vision; exportado a ONNX |
| Parametros totales | 2B (modelo base Qwen3.5-2B); adaptador LoRA entrenable de 2.482.176 parametros sobre 54 proyecciones de las ultimas 24 capas del decoder |
| Parametros activos | No aplica (no es MoE; el profesor Qwen4-35B-A3B si lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de texto en cuatro bits con grupo 32 (q4f16), vision en FP16, residuales FP16 entrenados; calibracion de activaciones con correccion de error por grupos |
| Idiomas soportados | No disponible (la model card advierte de que idiomas poco familiares pueden ser poco fiables) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres grafos: `embed_tokens`, `decoder_model_merged`, `vision_encoder`), sharding con `manifest.json` y hashes SHA-256 |

## Arquitectura y entrenamiento

El estudiante parte de Qwen3.5-2B, que combina bloques de atencion con capas lineales Gated DeltaNet (referencia arXiv 2412.06464). La exportacion a ONNX reutiliza la estructura de grafo de `onnx-community/Qwen3.5-2B-ONNX`: las proyecciones del decoder y la tabla de tokens (tied embeddings) se convierten de BF16 a cuantizacion de cuatro bits para WebGPU mediante calibracion de activaciones y correccion de error por grupos. El codificador de vision se congelo y cada peso exportado coincide con el del estudiante original tras la conversion de precision y layout. El procesador normaliza explicitamente los pixeles al rango de entrenamiento. El grafo del decoder emite unicamente los logits de la ultima posicion.

El dataset de destilacion se genero con un profesor local Qwen4-35B-A3B en cuantizacion oQ4e (`mlx-community/Qwen4-35B-A3B-oQ4e-mtp`), que produjo las respuestas finales para instrucciones sinteticas, chat de seguimiento, escritura, programacion, aritmetica, extraccion y lectura de graficos y documentos. Tras filtrar, se retuvieron 2.308 ejemplos de entrenamiento y 159 de validacion; filtros automaticos rechazaron respuestas incompletas y comprobaron respuestas con solucion determinista. No se usaron conversaciones de usuarios. En 68.262 posiciones de respuesta el entrenamiento mezclo el token observado con hasta 16 alternativas alineadas del vocabulario de Qwen4 (ambos vocabularios coincidian en los 248.044 tokens regulares por valor de byte). Se compararon ocho configuraciones; entre las que quedaban a 0,025 de la mejor perdida ponderada de validacion, se eligio la que respondia correctamente a mas prompts de desarrollo evaluados en el navegador. El checkpoint final aplica actualizaciones de rango 8 en las ultimas 24 capas, con fuerza de adaptador 1,0. El prefill de Gated DeltaNet usa bloques de 128 tokens con resolucion triangular por bloques en FP32; la decodificacion token a token usa la recurrencia original.

## Capacidades

- Generacion de texto conversacional con historial de chat e instrucciones de sistema.
- Comprension de una imagen por turno (pipeline `image-text-to-text`), heredada del codificador de vision de Qwen3.5-2B.
- Escritura, reformulacion y respuestas breves de chat de seguimiento, segun el conjunto de destilacion.
- Programacion basica y explicacion de codigo generadas por el profesor Qwen4.
- Aritmetica elemental, aunque la model card avisa de que los calculos exactos pueden ser poco fiables.
- Extraccion de informacion y lectura de graficos, tablas y documentos en imagen.
- Modo de chat sin razonamiento (`enable_thinking: false` en el ejemplo oficial); el razonamiento largo no es fiable en esta version.
- Etiquetas think presentes en la arquitectura del modelo base, pero desactivadas en el flujo recomendado de esta publicacion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional incrustado en una web estatica: el modelo se carga con Transformers.js 4.3.2 y WebGPU desde un CDN o R2, sin backend propio, manteniendo el historial de chat en el cliente con `apply_chat_template`.
- Preguntas sobre imagenes en el navegador: una aplicacion de accesibilidad que permite al usuario subir una captura, un grafico o una foto de un documento y formular una pregunta en lenguaje natural sobre ella.
- Extraccion de datos de documentos y graficos: el modelo se entreno especificamente con ejemplos de extraccion y lectura de documentos generados por el profesor, util como primer filtro antes de un OCR mas caro.
- Demostraciones educativas de destilacion: el repositorio incluye `manifest.json` con fuentes fijadas y hashes, lo que lo convierte en un ejemplo reproducible de destilacion Qwen4-35B-A3B a un estudiante de 2B en cuatro bits.
- Pruebas de despliegue ONNX/WebGPU en pipelines de investigacion: la division en `embed_tokens`, `decoder_model_merged` y `vision_encoder` con precisiones distintas permite medir memoria por grafo (el mayor buffer observado fue de 127,1 MB).
- Chat local sin nube en contextos de privacidad: al ejecutarse en el navegador del usuario, las imagenes y preguntas no salen del dispositivo, siempre que la aplicacion no los envie a un servidor.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion parcial en la informacion disponible. Solo se ha podido recuperar una fila incompleta; el resto de valores no esta disponible.

| Modelo | Texto /50 | Imagen /8 | Combinado /58 | ARC Easy /32 | ARC Challenge /32 |
|---|---:|---:|---:|---:|---:|
| Community Q4F16 | 1 (truncado) | no disponible | no disponible | no disponible | no disponible |
| ThinkHere Compact Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion documentada se limita a comprobaciones automaticas sobre prompts de desarrollo y conjuntos ARC.

## Requisitos de hardware

- Descarga: 2.078,0 MB (decimal) entre modelo y ficheros de procesador; el repositorio completo ocupa 1,8 GB. Hay que sumar espacio para almacenamiento en el navegador y buffers del runtime.
- VRAM o memoria: el mayor buffer GPU individual observado en las pruebas cortas de generacion fue de 127,1 MB, pero el uso total de memoria es superior; no se publica la cifra agregada.
- Compatibilidad WebGPU: requiere el feature `shader-f16` y limites de buffer suficientes; el autor no ha verificado minimos de dispositivo ni navegadores moviles.
- Equipo probado: Apple M5 Max con 128 GB de memoria unificada y Chrome for Testing 161.
- Aceleradores recomendados: no disponibles; el autor no confirma funcionamiento en familias GPU concretas (NVIDIA, AMD) ni en tarjetas de gama consumidor.
- Despliegue: Transformers.js 4.3.2 sobre WebGPU en navegador, sirviendo los ficheros con HTTPS o localhost o desde CDN (R2 de ThinkHere). No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque los grafos ONNX podrian servir con ONNX Runtime fuera del navegador.
- Latencia y throughput: no disponibles; las pruebas se describen como "generaciones cortas" sin cifras de tokens por segundo.
- Restriccion de exportacion: el decoder emite logits solo de la ultima posicion; las aplicaciones que necesiten puntuacion en todas las posiciones requieren otra exportacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1 | 2B (adaptador 2,48M) | no disponible | ONNX q4f16 + vision FP16, WebGPU navegador | Apache 2.0 | Destilado de Qwen4-35B-A3B; combinado /58 no disponible |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors / ONNX | Apache 2.0 | Modelo original no destilado; capacidad de imagen y texto |
| onnx-community/Qwen3.5-2B-ONNX | 2B | no disponible | ONNX | Apache 2.0 | Grafo de referencia para la exportacion, sin adaptacion de destilacion |
| Qwen4-35B-A3B (profesor) | 35B totales, MoE | no disponible | safetensors, MLX | no disponible | Requiere hardware de servidor; solo se uso como generador de respuestas |

La fila "Community Q4F16" aparece en la tabla de evaluacion del propio repositorio como comparacion directa, pero su fila esta truncada en la informacion disponible.

## Limitaciones y advertencias

- El autor indica explicitamente que esta version debe usarse en modo de chat sin razonamiento; el razonamiento largo y los calculos exactos pueden ser poco fiables.
- Los idiomas poco familiares y la lectura de texto pequeno en imagenes pueden fallar; no se publica la lista de idiomas soportados.
- Las respuestas abiertas del conjunto de destilacion pueden contener errores; solo las respuestas con solucion determinista se comprobaron automaticamente.
- El conjunto de entrenamiento es pequeno (2.308 ejemplos) y sintetico, por lo que cabe esperar sobreajuste a los tipos de tarea del profesor (instrucciones, chat, escritura, programacion, aritmetica, extraccion, graficos y documentos).
- Riesgo de alucinacion propio de un modelo de 2B destilado; no hay filtros documentados en inferencia.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo se deriva de Qwen3.5-2B y de respuestas de Qwen4-35B-A3B; la model card remite a `NOTICE` para atribucion, no disponible en la informacion recuperada.
- Solo se ha probado en un equipo (Apple M5 Max, 128 GB, Chrome for Testing 161); no hay validacion en otros sistemas operativos, GPU ni moviles.
- Restricciones tecnicas del export: no hay logits por posicion, hay que mantener intactos los nombres de shard y las rutas relativas, y el decoder usa extensiones de ONNX Runtime.
- El historial de chat y las instrucciones de sistema consumen contexto; no se especifica la longitud maxima soportada.
- 0 descargas y 0 likes en el momento de la consulta: no existen senales de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipattis/ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Profesor Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Version cuantizada del profesor (MLX oQ4e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/b2ba2a33a33b9885ec2795ad418bcf54735499d1
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-2B-ONNX/tree/315216e893038beefcc6eba41ac168913dd0d879
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paper de Gated DeltaNet: https://arxiv.org/abs/2412.06464
- Ficheros de atribucion del repositorio: https://huggingface.co/ipattis/ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1/blob/main/NOTICE y https://huggingface.co/ipattis/ThinkHere-Compact-Qwen3.5-2B-Qwen4-Distill-ONNX-v1/blob/main/manifest.json
