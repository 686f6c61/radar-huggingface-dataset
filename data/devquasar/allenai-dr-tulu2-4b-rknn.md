# DevQuasar/allenai.DR-Tulu2-4B-RKNN

## Resumen

DevQuasar/allenai.DR-Tulu2-4B-RKNN es una conversion del modelo base allenai/DR-Tulu2-4B al formato RKNN3 de Rockchip, realizada por DevQuasar. No se trata de un checkpoint generico en GGUF o safetensors, sino de un paquete compilado para ejecutarse exclusivamente sobre coprocesadores NPU Rockchip RK182x (familia RK1828) mediante el runtime RKNN3. El modelo combina un LLM hibrido de atencion lineal y atencion completa de 32 capas con un codificador de vision Qwen3.5-VL, lo que lo convierte en un VLM conversacional de tipo image-text-to-text.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 4.000 millones de parametros sobre hardware de borde con NPU dedicada, cuantizado en W4A16 con grupo 32, con una ventana de contexto de 16.384 tokens y cache KV en FP16. El paquete ocupa 4,2 GB e incluye tanto los ficheros compilados del LLM y del codificador de vision como la tabla de embeddings en FP16 y el tokenizer en formato GGUF.

Es importante subrayar que este repositorio no es un modelo nuevo: es una conversion de despliegue. Toda la informacion sobre arquitectura, licencia o idiomas del modelo original no aparece detallada en la model card proporcionada, por lo que se indica como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM hibrido de atencion lineal y atencion completa (Qwen3.5-4B, 32 capas) mas codificador de vision Qwen3.5-VL |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 (cuantizacion con perdida) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (.rknn compilado y .weight cuantizado), mas embedding FP16 (.embed.bin) y tokenizer GGUF (.tokenizer.gguf) |
| Modelo base | allenai/DR-Tulu2-4B |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 8 nucleos NPU por tarjeta, 1 tarjeta |
| Runtime verificado | RKNN3 runtime 1.2.0 |
| Entrada de vision | 384x384 (patch 16, merge espacial 2) |
| Cache KV | Float16 |
| Tamano del repositorio | 4,2 GB |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B emplea una arquitectura hibrida que combina capas de atencion lineal con capas de atencion completa, organizada en 32 capas, junto con un codificador de vision Qwen3.5-VL que procesa imagenes de 384x384 píxeles con patch de tamano 16 y fusion espacial 2. La plantilla de chat es la de Qwen3.5, con marcadores de inicio y fin de turno, y el modelo genera un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La conversion a RKNN3 ha sido realizada con el toolkit 1.1.0 para el chip RK1828, con cuantizacion W4A16 en modo normal con grupo de 32. El LLM y el codificador de vision se ejecutan sobre la misma tarjeta NPU, con 8 nucleos por tarjeta. El paquete separa los ficheros compilados del LLM y de la vision, la tabla de embeddings en FP16 y el tokenizer en GGUF. La cuantizacion W4A16 es con perdida, por lo que las salidas pueden diferir ligeramente respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 16.384 tokens.
- Razonamiento explicito mediante bloque de pensamiento delimitado por etiquetas think, activable o desactivable en el servidor.
- Comprension de imagenes (pipeline image-text-to-text) con entrada de 384x384 píxeles.
- Conversacion multimodal: el modelo acepta imagenes codificadas en base64 junto a texto en el mismo mensaje.
- Compatibilidad con API compatible con OpenAI a traves de rkllm3-server (endpoints /v1/chat/completions).
- Soporte de plantilla de chat Qwen3.5 con marcadores de turno.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues no documentadas en la model card.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede responder preguntas sobre imagenes capturadas por camaras en un dispositivo con NPU RK1828, manteniendo conversaciones con contexto de hasta 16.384 tokens y sin depender de la nube.
- Inspeccion de calidad en linea de produccion: integrado en un sistema embebido con RK1828, el VLM puede analizar imagenes de productos a 384x384 y generar informes textuales breves sobre defectos visibles.
- Atencion al cliente multimodal en kioscos: el modelo gestiona conversaciones multi-turno donde el usuario envia una imagen (por ejemplo, una captura de pantalla o una foto de un recibo) y recibe una respuesta textual con razonamiento previo.
- Clasificacion y descripcion de imagenes en sistemas de videovigilancia: el modelo puede recibir fotogramas y generar descripciones textuales o alertas, aprovechando la NPU para inferencia local con baja dependencia de red.
- Accesibilidad para personas con discapacidad visual: un dispositivo portatil con RK1828 puede describir el entorno a partir de imagenes capturadas, con la ventana de contexto suficiente para mantener el hilo de una conversacion.
- Prototipado de aplicaciones VLM en hardware Rockchip: desarrolladores que quieran validar flujos image-text-to-text sobre RK182x pueden usar este paquete con rkllm3-server y el endpoint compatible con OpenAI sin necesidad de recompilar el modelo.
- Documentacion tecnica asistida por imagen: el modelo puede responder preguntas sobre diagramas o esquemas tecnicos enviados como imagen, con salida de razonamiento configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Una tarjeta NPU Rockchip RK1828 (familia RK182x) con 8 nucleos NPU; el LLM y el codificador de vision se ejecutan en la misma tarjeta.
- Runtime RKNN3 1.2.0 (paquete rknn3-rk182x-m2: librknn3_api, rkllm3_server, rknn3_llm_cli), compilado con toolkit 1.1.0.
- Tamano del paquete de pesos: 4,2 GB en el repositorio (W4A16 para LLM y vision, embeddings en FP16).
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU generica: el formato .rknn solo funciona con el runtime RKNN3 de Rockchip.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza exclusivamente con rkllm3-server o rknn3_llm_cli.
- Latencia y throughput no disponibles en la informacion proporcionada.
- Cache KV en FP16 con contexto de 16.384 tokens y una sesion (--n-session 1) en la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DevQuasar/allenai.DR-Tulu2-4B-RKNN | 4B | 16384 | RKNN3 (W4A16) | NPU Rockchip RK1828 | no disponible | Hugging Face |
| allenai/DR-Tulu2-4B (modelo base) | 4B | no disponible | safetensors (original) | GPU/CPU generica | no disponible | Hugging Face |
| Otros VLM de ~4B en GGUF | ~4B | variable | GGUF | CPU/GPU consumer | variable | Hugging Face |

La comparativa se limita al modelo base y a alternativas genericas de VLM de tamano similar, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente respecto al modelo original allenai/DR-Tulu2-4B.
- El modelo solo se ejecuta con el runtime RKNN3 de Rockchip sobre NPU RK182x; no es portable a GPU, CPU ni a otros formatos como GGUF o safetensors.
- La resolucion de entrada de vision esta fijada en 384x384 píxeles, lo que limita el detalle de imagenes de alta resolucion.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el modelo base.
- Los idiomas soportados no estan documentados.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- El bloque de razonamiento delimitado por etiquetas think se genera por defecto; en produccion conviene configurar --reasoning-format deepseek o --reasoning off segun el caso.
- Todos los ficheros del paquete deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros complementarios a partir de los nombres base .rknn.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 4B cuantizado, se recomienda validacion en dominios sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/allenai.DR-Tulu2-4B-RKNN
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Sitio del autor de la conversion: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Pagina de apoyo del autor: https://ko-fi.com/L4L416YX7C
