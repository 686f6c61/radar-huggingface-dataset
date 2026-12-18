# DevQuasar/microsoft.UserRepGen-4B-RKNN

## Resumen

DevQuasar/microsoft.UserRepGen-4B-RKNN es una conversion del modelo multimodal microsoft/UserRepGen-4B a formato RKNN3 para ejecutarse en coprocesadores NPU Rockchip de la familia RK182x (en concreto RK1828). No es un checkpoint generico de GGUF ni de safetensors: solo funciona con el runtime RKNN3 de Rockchip, ya sea mediante el servidor compatible con OpenAI `rkllm3-server` o mediante las demos del model-zoo de RKNN3.

El modelo base combina un LLM hibrido de atencion lineal y atencion completa Qwen3.5-4B (32 capas, dimension oculta 2560) con un codificador de vision Qwen3.5-VL, lo que lo convierte en un VLM (vision-language model) de tipo image-text-to-text. La conversion cuantiza los pesos a W4A16 con grupo 32, mantiene la cache KV en FP16 y fija la longitud de contexto en 16384 tokens. El repositorio ocupa 4,2 GB y esta etiquetado como conversational y endpoints_compatible.

Su relevancia radica en que permite desplegar un VLM de 4B parametros sobre hardware de borde con NPU Rockchip, sin GPU dedicada, con una API compatible con OpenAI y soporte de entrada de imagen a 384x384. Es una pieza pensada para integradores de sistemas embebidos y edge AI, no para servidores de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM hibrido Qwen3.5-4B (atencion lineal + atencion completa) + codificador de vision Qwen3.5-VL; 32 capas, hidden 2560 |
| Parametros totales | 4B (modelo base); el VLM anade el codificador de vision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32; cache KV en FP16; embeddings en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` compilado + `.weight` cuantizado + `.embed.bin` FP16 + tokenizer GGUF) |

## Arquitectura y entrenamiento

El modelo base `microsoft/UserRepGen-4B` es un VLM compuesto por un LLM Qwen3.5-4B con arquitectura hibrida de atencion lineal y atencion completa (32 capas, hidden 2560) y un codificador de vision Qwen3.5-VL con parches de 16x16 y fusion espacial de factor 2. La entrada de imagen se procesa a 384x384 y se inserta en la secuencia de texto mediante los marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`. El tokenizador y la plantilla de chat son los de Qwen3.5 (`<|im_start|>` / `<|im_end|>`).

La conversion a RKNN3 se realizo con el toolkit RKNN3 1.1.0 para la plataforma RK1828, con una sola tarjeta que aloja tanto el LLM como el codificador de vision, 8 nucleos NPU por tarjeta y cuantizacion W4A16 (normal, group32). El codificador de vision se compila en modo prune. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La cuantizacion W4A16 es con perdida, por lo que las salidas pueden diferir ligeramente respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen3.5.
- Comprension de imagenes (image-text-to-text) con entrada a 384x384 y marcadores de vision.
- Razonamiento y respuesta a preguntas visuales (VQA) mediante el codificador Qwen3.5-VL.
- Soporte de API compatible con OpenAI a traves de `rkllm3-server` (`/v1/chat/completions`).
- Ejecucion en NPU Rockchip RK1828 con 8 nucleos por tarjeta y contexto de 16384 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo agente: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno con hasta 16384 tokens de contexto en un modulo NPU RK1828, sin GPU, integrado en un terminal o kiosco.
- Inspeccion visual en linea de produccion: con entrada de imagen a 384x384 y el codificador Qwen3.5-VL, se puede preguntar al modelo sobre el estado de una pieza o una etiqueta y obtener una respuesta textual breve.
- Asistente de accesibilidad en hardware empotrado: descripcion de imagenes capturadas por una camara conectada a un SoC Rockchip, con la API OpenAI-compatible para integrarse en aplicaciones existentes.
- Clasificacion y extraccion de informacion de documentos escaneados: el VLM responde a preguntas sobre el contenido de una imagen (formularios, tickets, etiquetas) en un dispositivo sin conexion a la nube.
- Prototipado de VLM en edge AI: desarrolladores que quieran evaluar un VLM de 4B sobre NPU Rockchip pueden usar las demos del model-zoo de RKNN3 y el servidor `rkllm3-server` con los ficheros del repositorio.
- Automatizacion de tareas de vision en robots o vehiculos no tripulados: el modelo cabe en una sola tarjeta RK1828 con LLM y vision en el mismo modulo, lo que simplifica el diseno de hardware.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes que ya consumen APIs de OpenAI y redirigir el trafico al servidor local del RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x); LLM y codificador de vision se ejecutan en la misma tarjeta.
- Nucleos NPU: 8 por tarjeta.
- Memoria: el repositorio ocupa 4,2 GB; la cache KV es FP16 y el contexto maximo es 16384 tokens, por lo que la memoria necesaria crece con la longitud de la secuencia.
- GPU dedicada: no aplica; el modelo no esta pensado para GPU (no es GGUF ni safetensors generico).
- Runtime: RKNN3 runtime 1.2.0 (paquete `rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`); compilado con toolkit 1.1.0 y verificado contra el runtime 1.2.0.
- Despliegue: `rkllm3-server` (API compatible con OpenAI) o demos del model-zoo de RKNN3; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/microsoft.UserRepGen-4B-RKNN | 4B (LLM) + vision | 16384 | RKNN3 / RK1828 NPU | no disponible | Hugging Face (DevQuasar) |
| microsoft/UserRepGen-4B (base) | 4B (LLM) + vision | no disponible | safetensors (modelo original) | no disponible | Hugging Face (microsoft) |
| Qwen3.5-4B (LLM base) | 4B | no disponible | safetensors / GGUF | no disponible | Hugging Face |
| Qwen3.5-VL (codificador de vision) | no disponible | no disponible | safetensors | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento ni de licencias para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente respecto al modelo base `microsoft/UserRepGen-4B`.
- No es un checkpoint generico: solo funciona con el runtime RKNN3 de Rockchip; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware especifico: un modulo NPU Rockchip RK1828 (familia RK182x) y el runtime RKNN3 1.2.0.
- La resolucion de imagen de entrada esta fijada en 384x384, lo que limita el detalle de las imagenes procesadas.
- La licencia no esta disponible en la informacion proporcionada; conviene verificar la licencia del modelo base `microsoft/UserRepGen-4B` antes de un uso comercial.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se han publicado datos especificos en la informacion disponible; al ser un VLM, cabe esperar los riesgos habituales de generacion de texto e interpretacion de imagenes.
- Todos los ficheros del repositorio deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base `.rknn`.
- El contexto maximo es de 16384 tokens; secuencias mas largas no estan soportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/microsoft.UserRepGen-4B-RKNN
- Modelo base: https://huggingface.co/microsoft/UserRepGen-4B
- Sitio del autor: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
