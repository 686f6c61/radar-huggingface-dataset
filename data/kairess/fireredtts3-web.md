# kairess/fireredtts3-web

## Resumen

FireRedTTS3 Web es una conversión no oficial a ONNX del modelo de síntesis de voz con clonación de voz FireRedTTS3, desarrollado originalmente por FireRedTeam. El repositorio, publicado por el usuario kairess, empaqueta los grafos del modelo en formato ONNX cuantizado para poder ejecutarlo íntegramente en el navegador mediante ONNX Runtime Web con aceleración WebGPU, sin necesidad de servidor ni GPU dedicada en el cliente.

El modelo base combina un backbone Qwen3 de 1.7B parámetros con una cabeza de flujo DiT (Diffusion Transformer) de 10 pasos y un decodificador RedAE que convierte latentes en fotogramas de audio. La conversión incluye también un codificador RedAE y un modelo CAM++ para registrar voces de referencia, lo que habilita la clonación de voz a partir de una muestra. El repositorio ocupa 3.2 GB y está orientado a demostración e investigación, no a producción.

Su relevancia radica en que demuestra que un sistema TTS con clonación de voz de calidad puede ejecutarse localmente en el navegador con WebGPU, eliminando la dependencia de infraestructura de inferencia en la nube y abriendo la puerta a aplicaciones web de accesibilidad, doblaje o generación de contenido sin exponer datos de voz a terceros. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 1.7B + cabeza de flujo DiT (10 pasos Euler, con CFG) + decodificador RedAE; conversión a grafos ONNX (opset 17) |
| Parametros totales | No disponible (el backbone es Qwen3 1.7B; el total del sistema no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MatMulNBits 8 bits (backbone), int8 (flow head, decoder, prompt encoder), fp16 (encoder RedAE), fp32 (CAM++), int8 + escala por fila (embeddings) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos con archivos `.data`, `.bin` y `.f32` auxiliares) |

## Arquitectura y entrenamiento

El sistema original FireRedTTS3 se presenta en el artículo arXiv:2608.17492 como un modelo unificado de generación y edición de voz con representaciones de habla semánticamente enriquecidas. En esta conversión, el pipeline se descompone en varios grafos ONNX ejecutables de forma independiente: un backbone Qwen3 de 1.7B parámetros que procesa un paso a la vez pasando el KV cache como entrada y salida; una cabeza de flujo DiT que resuelve un bucle Euler de 10 pasos con classifier-free guidance agrupando las pasadas condicional e incondicional en un solo batch, con los valores adaLN precalculados por paso y las convoluciones 1D convertidas en MatMul; y un decodificador RedAE que produce fotogramas con ventana, sustituyendo la IFFT por una multiplicación matricial DFT y dejando el overlap-add a JavaScript en el navegador.

Para el registro de voz se incluyen un codificador RedAE (en fp16, porque la cuantización a int8 alteraba el resultado generado), un PatchEncoder de prompt con proyección de hablante y un modelo CAM++ de embeddings de hablante en fp32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión no reproduce numéricamente los resultados del modelo PyTorch original, según advierte el propio autor.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano a partir de texto.
- Clonación de voz mediante registro de una muestra de referencia con el codificador RedAE y el modelo CAM++.
- Ejecución íntegra en el navegador con ONNX Runtime Web y WebGPU.
- Generación de audio por pasos de flujo (DiT) con CFG, controlable mediante el número de pasos (10 en la configuración exportada).
- Registro de hablante y proyección de prompt para condicionar la voz generada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad más allá de la entrada de audio para clonación.

## Casos de uso

- Demostración web de clonación de voz: el modelo puede cargarse en una página estática y ejecutarse con WebGPU, permitiendo que un usuario grabe una muestra y genere frases en esa voz sin enviar audio a un servidor.
- Accesibilidad y lectura en voz alta: integrado en una aplicación web, puede convertir texto coreano en audio para usuarios con discapacidad visual o dislexia, aprovechando que la inferencia ocurre en el cliente.
- Prototipado de doblaje y audiolibros: para creadores que necesitan generar narraciones en coreano con una voz consistente, el registro de hablante permite mantener el timbre entre sesiones.
- Investigación en TTS y clonación: el repositorio sirve como referencia reproducible de cómo exportar un sistema TTS con backbone LLM, flow matching y autoencoder a ONNX cuantizado para entornos restringidos.
- Educación y aprendizaje de idiomas: generación de frases de práctica en coreano con distintas voces registradas, ejecutándose localmente sin coste de API.
- Pruebas de privacidad y despliegue edge: escenarios donde no se permite enviar datos biométricos de voz a la nube, como aplicaciones sanitarias o de atención al cliente con requisitos de cumplimiento.
- Evaluación comparativa de cuantización: el repositorio documenta qué capas toleran int8 y cuáles requieren fp16, lo que lo convierte en un caso de estudio para ingeniería de despliegue de TTS en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte únicamente que los resultados no son numéricamente idénticos a los del modelo PyTorch original, sin cuantificar la degradación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 3.2 GB en disco; en ejecución, el backbone Qwen3 1.7B en 8 bits ronda los 2 GB y el resto de grafos se expanden a fp32 al cargar, por lo que el pico de memoria puede superar los 3-4 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge en Windows, Chrome en macOS con Metal, Chrome en Linux con Vulkan). No se especifican modelos concretos.
- Compatibilidad con GPU de consumo: sí, el objetivo declarado es ejecución en navegador con WebGPU, lo que incluye GPU integradas y dedicadas de gama media; no se dan cifras de latencia por modelo.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (objetivo principal); los grafos ONNX también pueden ejecutarse con onnxruntime en Python u otros runtimes compatibles con opset 17, aunque no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FireRedTTS3 Web (este) | Backbone 1.7B + DiT + RedAE | No disponible | Coreano | Apache-2.0 | ONNX (WebGPU) | Conversión no oficial para navegador |
| FireRedTTS3 (original) | No disponible | No disponible | No disponible | Apache-2.0 | PyTorch | Modelo base oficial de FireRedTeam |
| Otros TTS con clonación (p. ej. XTTS, F5-TTS) | No disponible en la información proporcionada | No disponible | Multiidioma en general | Variables | PyTorch/ONNX | No se dispone de datos verificados en esta búsqueda |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una conversión no oficial: FireRedTeam no la ha creado ni la respalda, y los resultados no coinciden numéricamente con el modelo PyTorch original.
- Solo soporta coreano según la model card; no hay evidencia de multilingüismo.
- La clonación de voz se publicó con fines de investigación académica; el autor prohíbe usos ilegales, suplantación de identidad o engaño, y recomienda usar solo voces propias o con permiso y declarar que el audio es sintético.
- La responsabilidad del uso del audio generado recae en el usuario.
- La cuantización int8 del codificador RedAE degrada la calidad, por lo que se mantiene en fp16; otras capas se expanden a fp32 en tiempo de carga, lo que aumenta el uso de memoria.
- El overlap-add se realiza en JavaScript, por lo que el pipeline completo no es un único grafo ONNX autocontenido.
- No hay benchmarks publicados que permitan estimar la calidad subjetiva (MOS) ni la latencia real en distintos navegadores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/kairess/fireredtts3-web
- Demo: https://kairess.github.io/fireredtts3-web/
- Código de la página: https://github.com/kairess/fireredtts3-web
- Repositorio original FireRedTTS3: https://github.com/FireRedTeam/FireRedTTS3
- Modelo base: https://huggingface.co/FireRedTeam/FireRedTTS3
- Artículo: arXiv:2608.17492 (FireRedTTS3: Unified Speech Generation and Editing with Semantically Enriched Speech Representations)
- ONNX Runtime Web: https://onnxruntime.ai/
