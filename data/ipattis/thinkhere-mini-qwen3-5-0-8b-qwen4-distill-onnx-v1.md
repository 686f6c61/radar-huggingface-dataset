# ipattis/ThinkHere-Mini-Qwen3.5-0.8B-Qwen4-Distill-ONNX-v1

## Resumen

ThinkHere Mini es un modelo multimodal de texto e imagen de 0,8 mil millones de parametros derivado de Qwen3.5-0.8B mediante destilacion supervisada a partir de un profesor Qwen4-35B-A3B. Lo publica el usuario independiente ipattis y esta pensado para ejecutarse integramente en el navegador con Transformers.js y WebGPU, sin backend de inferencia. Mantiene la arquitectura, el tokenizador y el codificador de vision del modelo base de Qwen, y sustituye los pesos del decodificador por proyecciones cuantizadas a cuatro bits en formato ONNX.

La propuesta resuelve un caso concreto: disponer de un asistente conversacional multimodal que corre en cliente, con un paquete de 813,3 MB y una ventana de contexto heredada de Qwen3.5-0.8B. Es relevante ahora porque WebGPU y las extensiones ONNX Runtime permiten inferencia local en navegador con pesos cuantizados y shaders de media precision, algo que hasta hace poco requeria servidor.

El entrenamiento se hizo sobre 2.308 ejemplos sinteticos generados por el profesor y filtrados automaticamente, con 159 reservados para validacion. El autor advierte explicitamente de que este lanzamiento esta orientado a chat sin modo de razonamiento, y que los calculos exactos, los idiomas poco frecuentes y la lectura de texto pequeno en imagenes pueden ser poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con capas Gated DeltaNet e hibrido atencion/State Space; decodificador multimodal con codificador de vision congelado |
| Parametros totales | 0,8B en el checkpoint base; 1.769.472 parametros entrenables en el adaptador (rango 16 sobre 24 proyecciones en las ultimas 24 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del checkpoint base Qwen3.5-0.8B) |
| Tipos de cuantizacion | Pesos de texto en 4 bits con tamaño de grupo 32 y residuales FP16 entrenados; codificador de vision en FP16; etiquetado `q4f16` en Transformers.js |
| Idiomas soportados | No disponible en la informacion proporcionada; la model card solo advierte de que los idiomas poco frecuentes pueden ser poco fiables |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con extensiones de ONNX Runtime; tres grafos (embed_tokens, decoder_model_merged, vision_encoder); sin adaptador separado |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-0.8B y reutiliza la estructura de grafo de la exportacion ONNX de la comunidad de ONNX, ademas de su tokenizador y codificador de vision. La arquitectura combina capas de atencion clasica con capas Gated DeltaNet, un mecanismo de atencion lineal descrito en el articulo arXiv:2412.06464; el autor indica que el prefill por bloques de Gated DeltaNet usa bloques de 128 tokens con resolucion triangular en FP32, mientras que la decodificacion token a token usa la recurrencia original. Las proyecciones del decodificador y la tabla de tokens compartida se convirtieron de BF16 a layout WebGPU de cuatro bits mediante calibracion de activaciones y correccion de error por grupo, con el codificador de vision congelado y coincidiendo con el estudiante original tras la conversion.

El entrenamiento es una destilacion supervisada generada por un profesor local Qwen4-35B-A3B en cuantizacion oQ4e. El profesor produjo respuestas finales para instrucciones sinteticas, chats de seguimiento, escritura, programacion, aritmetica, extraccion, graficos e imagenes de documentos. De esos datos se retuvieron 2.308 ejemplos para entrenamiento y 159 para validacion, con filtros automaticos que verificaban respuestas conocidas y descartaban respuestas incompletas. Para 68.262 posiciones de respuesta la perdida combino el token observado con hasta 16 alternativas alineadas del vocabulario del profesor, y se comprobo que los vocabularios de ambos modelos coincidian en todos los 248.044 tokens regulares por valor de byte. Se compararon ocho configuraciones de entrenamiento sobre el split de validacion; entre las que quedaban a 0,025 de la mejor perdida ponderada se priorizo la que resolvio mas prompts de desarrollo correctamente en el navegador, desempatando por perdida de validacion.

## Capacidades

- Generacion de texto conversacional en modo chat, con historial multi-turno e instrucciones de sistema.
- Entrada de una imagen junto con texto (pipeline `image-text-to-text`), incluyendo preguntas sobre graficos y documentos escaneados.
- Escritura, programacion, aritmetica basica y tareas de extraccion de informacion, segun la composicion del conjunto de destilacion.
- Chat multimodal de un solo turno por imagen; el ejemplo de la model card admite una imagen por pregunta.
- La model card indica que este lanzamiento debe usarse sin modo de razonamiento: las etiquetas think no estan habilitadas por defecto (`enable_thinking: false` en el ejemplo).
- Ejecucion en cliente con WebGPU y Transformers.js 4.3.2, con un unico grafo de decodificador que emite logits solo para la ultima posicion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente web embebido sin backend: el modelo se carga en el navegador via Transformers.js y WebGPU, de modo que las conversaciones no salen del dispositivo; encaja en aplicaciones con requisitos de privacidad o con soporte offline.
- Analisis de imagenes de documentos o graficos en el cliente: el conjunto de destilacion incluye graficos e imagenes de documentos, por lo que puede responder preguntas simples sobre capturas y graficos sin enviar la imagen a un servidor.
- Ayuda a la redaccion en interfaces web: chat de seguimiento con instrucciones de sistema para reescribir, resumir o corregir textos cortos en una ventana que el navegador puede gestionar directamente.
- Asistencia de programacion de bajo alcance: preguntas puntuales sobre fragmentos de codigo y explicaciones breves, aprovechando los ejemplos de programacion del profesor y la generacion corta con `max_new_tokens` pequeno.
- Prototipado rapido de asistentes multimodales: los graficos ONNX de tamano reducido permiten iterar sobre prompts y plantillas de chat en el navegador con HTTPS o localhost, sin infraestructura de inferencia.
- Filtrado y extraccion de datos en formularios web: respuestas deterministas (`do_sample: false`, temperatura desactivada) sobre imagenes y texto de entrada, utiles en tareas de extraccion acotadas a 128-256 tokens de salida.
- Educacion y demos interactivas: ejemplos guiados como «por que flota el hielo» en una sola frase, ejecutables en paginas publicas con las restricciones de memoria de WebGPU documentadas por el autor.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion que aparece truncada en la informacion disponible; solo se ve el encabezado y el comienzo de la fila del modelo comunitario de Qwen. Las columnas publicadas y las puntuaciones maximas son:

| Metrica | Puntuacion maxima |
|---|---|
| Text checks / 50 | 50 |
| Image checks / 8 | 8 |
| Combined / 58 | 58 |
| ARC Easy / 32 | 32 |
| ARC Challenge / 32 | 32 |

No se han podido recuperar las puntuaciones numericas de ThinkHere Mini ni de los modelos de comparacion en la informacion disponible, por lo que no se presentan valores concretos. Tampoco hay resultados publicados de MMLU, HumanEval o GSM8K.

Datos operativos conocidos: en las pruebas cortas de generacion realizadas por el autor, el mayor buffer individual de GPU observado fue de 127,1 MB, y el entorno de prueba fue un Apple M5 Max con 128 GB de memoria unificada y Chrome for Testing 161.

## Requisitos de hardware

- Tamano en disco del paquete de modelo y procesador: 813,3 MB en decimal, mas espacio adicional para el almacenamiento del navegador y los buffers del runtime.
- La cuantizacion de texto a 4 bits con tamano de grupo 32 reduce los pesos del decodificador, pero el codificador de vision se mantiene en FP16; la memoria total es mayor que el buffer maximo individual observado de 127,1 MB.
- Requiere WebGPU con la extension `shader-f16` y limites de buffer adecuados.
- Unico entorno verificado por el autor: Apple M5 Max con 128 GB de memoria unificada y Chrome for Testing 161. Los minimos por dispositivo, los navegadores moviles y otras familias de GPU no estan verificados.
- No se documentan estimaciones de VRAM para GPU dedicadas, GPU recomendadas (H100, A100, RTX 4090) ni compatibilidad con CUDA, vLLM, llama.cpp, Ollama o TGI.
- Opcion de despliegue documentada: Transformers.js 4.3.2 con `device: "webgpu"` y `dtype` explicito por componente (`embed_tokens: q4f16`, `decoder_model_merged: q4f16`, `vision_encoder: fp16`). Los grafos usan extensiones de ONNX Runtime y dependen de que se mantengan los nombres de fragmentos y rutas relativas.
- Latencia y throughput: no disponibles. El ejemplo de la model card genera con `max_new_tokens: 128` y decodificacion codiciosa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| ThinkHere-Mini-Qwen3.5-0.8B-Qwen4-Distill-ONNX-v1 | 0,8B, adaptador de 1.769.472 parametros entrenables | No disponible | Texto e imagen, chat sin razonamiento, WebGPU en navegador | Apache 2.0 | ONNX 4 bits de texto y FP16 de vision, Transformers.js |
| Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | Capacidades del checkpoint base de Qwen; usado como estudiante | Apache 2.0 | Pesos originales de Qwen; no se indica exportacion WebGPU |
| Qwen3.5-0.8B-ONNX (ONNX Community) | 0,8B | No disponible | Exportacion ONNX del modelo base; el autor usa su estructura de grafo | Apache 2.0 | ONNX; el autor usa su estructura de grafo |
| Qwen4-35B-A3B (profesor, usado en oQ4e) | 35B totales, 3B activos (MoE, segun el nombre) | No disponible | Modelo MoE que genero las respuestas de entrenamiento | No recogido en la informacion proporcionada | MLX en oQ4e; se ejecuta localmente para generar datos, no como desplegable del estudiante |

Los rendimientos no se pueden comparar con cifras porque las puntuaciones de la tabla de evaluacion no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de razonamiento largo no esta soportado en este lanzamiento: el ejemplo oficial fija `enable_thinking: false` y la model card advierte sobre su uso con razonamiento extendido.
- Los calculos exactos y las tareas aritmeticas complejas pueden ser poco fiables, incluso con ejemplos aritmeticos en el conjunto de destilacion.
- Los idiomas poco frecuentes pueden funcionar peor; la ficha de Hugging Face no declara lista de idiomas.
- La lectura de texto pequeno en imagenes puede fallar; solo se admite una imagen por entrada en el ejemplo de uso.
- El entrenamiento se hizo con 2.308 ejemplos filtrados automaticamente y el propio autor avisa de que las respuestas abiertas pueden contener errores: hay riesgo de alucinacion, especialmente lejos de las tareas del conjunto de destilacion.
- La evaluacion en navegador se limito a un Apple M5 Max con 128 GB; no hay datos de rendimiento ni de estabilidad en moviles, otras GPU ni otras versiones de navegador.
- El grafo del decodificador emite logits solo para la ultima posicion; aplicaciones que necesiten puntuaciones por posicion requieren otra exportacion.
- Restriccion de licencia: Apache 2.0, pero debe revisarse el archivo NOTICE del repositorio para atribuciones y el archivo manifest.json para fuentes fijadas, tamanos y hashes SHA-256.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 2026-12-23, sin historial de mantenimiento.
- La inferencia requiere WebGPU con `shader-f16`; sin esa extension el despliegue en navegador no es viable segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ipattis/ThinkHere-Mini-Qwen3.5-0.8B-Qwen4-Distill-ONNX-v1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Modelo profesor Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Profesor en cuantizacion oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/b2ba2a33a33b9885ec2795ad418bcf54735499d1
- Exportacion ONNX de la comunidad: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX/tree/8fe9dbe3fb39fe902e18df9be84b6a0ac77ae0f6
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Articulo Gated DeltaNet: https://arxiv.org/abs/2412.06464
- Archivos de atribucion del repositorio: `NOTICE` y `manifest.json` en la raiz del repositorio del modelo.
