# DevQuasar/microsoft.Fara1.5-4B-RKNN

## Resumen

DevQuasar/microsoft.Fara1.5-4B-RKNN es una conversion del modelo multimodal microsoft/Fara1.5-4B (un VLM conversacional de 4B basado en un LLM Qwen3.5-4B con atencion hibrida lineal/completa y un codificador visual Qwen3.5-VL) a formato RKNN3 para ejecutarse en coprocesadores NPU de Rockchip de la familia RK182x, en concreto el RK1828. No es un checkpoint generico GGUF ni safetensors: solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` / demos del model-zoo de RKNN3).

El modelo resuelve la inferencia local de un VLM de 4B sobre hardware de bajo consumo integrado en placas Rockchip, cuantizado a W4A16 (grupo 32) con cache KV en FP16 y una ventana de contexto de 16384 tokens. Es relevante porque permite desplegar un modelo conversacional imagen-texto en un unico modulo NPU RK1828 con una API compatible con OpenAI, algo poco comun en el ecosistema de aceleradores embebidos.

La ficha se centra en la informacion disponible en la model card del repositorio, que es la del proceso de conversion; los datos del modelo base (licencia, idiomas, benchmarks) no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen3.5-4B con atencion hibrida lineal/completa (32 capas, hidden 2560) + codificador visual Qwen3.5-VL (patch 16, spatial merge 2) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 (pesos 4 bits, activaciones 16 bits); cache KV en FP16; tabla de embeddings en FP16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` compilado + `.weight` cuantizado), embeddings `.embed.bin` (FP16), tokenizer en `.tokenizer.gguf`; no es GGUF ni safetensors generico |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 1 tarjeta, 8 nucleos NPU por tarjeta |
| Entrada de vision | 384x384 (marcadores `vision_start`, `image_pad`, `vision_end`) |
| Tokenizer y plantilla | Plantilla de chat Qwen3.5 (`im_start` / `im_end`) |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Runtime probado | RKNN3 runtime 1.2.0 sobre RK1828 |

## Arquitectura y entrenamiento

El modelo base combina un LLM Qwen3.5-4B con atencion hibrida (mezcla de atencion lineal y atencion completa) de 32 capas y dimension oculta 2560, junto con un codificador visual Qwen3.5-VL que procesa imagenes de 384x384 con patch de 16 y fusion espacial de factor 2. La conversion a RKNN3 separa el pipeline en dos grafos compilados (LLM y vision encoder) que se ejecutan en la misma tarjeta RK1828, con 8 nucleos NPU.

La cuantizacion aplicada es W4A16 en modo normal con group32, lo que reduce el peso de los pesos a 4 bits manteniendo las activaciones en 16 bits; la cache KV y la tabla de embeddings se mantienen en FP16. La model card advierte explicitamente de que la cuantizacion W4A16 es con perdida y que las salidas pueden diferir ligeramente del modelo original. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo base microsoft/Fara1.5-4B y no esta detallada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen3.5 (`im_start` / `im_end`).
- Comprension de imagen y texto (pipeline image-text-to-text) con entrada de 384x384 y marcadores `vision_start`, `image_pad` y `vision_end`.
- Razonamiento y respuesta a preguntas sobre imagenes (por ejemplo, la model card muestra una peticion de descripcion breve de una imagen).
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `rkllm3-server`.
- Modo texto solo: `rkllm3-server` puede arrancarse sin el modelo de vision.
- Ventana de contexto de 16384 tokens y una sesion concurrente (`--n-session 1`) en la configuracion de ejemplo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, multi-step reasoning, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual en placas Rockchip: desplegar un VLM de 4B en un modulo RK1828 integrado en un dispositivo embebido (por ejemplo, un servidor cm3588) para describir imagenes o responder preguntas sobre capturas, usando `rkllm3-server` con entrada de imagen en base64.
- Atencion al cliente o asistencia en kioscos: gestionar conversaciones multi-turno con imagenes del usuario (capturas, fotos de producto) gracias a la ventana de 16384 tokens y la API compatible con OpenAI, que permite reutilizar clientes existentes.
- Clasificacion y descripcion de imagenes en el borde: procesar imagenes de 384x384 localmente sin enviar datos a la nube, aprovechando la NPU para reducir consumo y latencia.
- Automatizacion documental embebida: extraer informacion de fotografias de documentos o etiquetas mediante el codificador Qwen3.5-VL y el LLM en la misma tarjeta, con una sola sesion concurrente.
- Prototipado de aplicaciones VLM en hardware Rockchip: validar pipelines de inferencia local con el runtime RKNN3 1.2.0 antes de portar a produccion, usando `rkllm3-server` y los demos del model-zoo.
- Despliegue en entornos con restricciones de red: servir el modelo en `127.0.0.1:8100` con `--device-id` para una tarjeta NPU concreta, manteniendo todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf`, `config.json`) en el mismo directorio.
- Integracion en pipelines de agentes o asistentes: al exponer una API compatible con OpenAI, puede conectarse a orquestadores que esperan ese contrato, aunque con una sola sesion y sin datos publicados de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x); LLM y codificador visual se ejecutan en la misma tarjeta con 8 nucleos NPU.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`), compilado con el toolkit RKNN3 1.1.0.
- VRAM/GPU: no aplica; no se ejecuta en GPU NVIDIA ni en consumer GPU. El tamano del repositorio es de 4.2 GB.
- Cache KV en FP16 para 16384 tokens de contexto; una sesion concurrente en la configuracion de ejemplo.
- Opciones de despliegue: `rkllm3-server` (API compatible con OpenAI) y `rknn3_llm_cli`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/microsoft.Fara1.5-4B-RKNN | 4B (base) | 16384 | RKNN3, NPU Rockchip RK1828 | no disponible | Hugging Face (0 descargas, 0 likes) |
| microsoft/Fara1.5-4B (base) | 4B | no disponible | safetensors (presumible, no confirmado) | no disponible | Hugging Face |
| Otros VLM de ~4B (p. ej. Qwen3.5-VL) | ~4B | no disponible | safetensors / GGUF | no disponible | Hugging Face |

La comparativa se limita a la relacion con el modelo base, ya que la informacion proporcionada no incluye datos de benchmarks ni especificaciones de alternativas. No disponible para una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente del modelo original microsoft/Fara1.5-4B.
- Solo funciona con el runtime RKNN3 de Rockchip sobre RK182x; no es un GGUF ni un safetensors generico y no se puede cargar en vLLM, llama.cpp, Ollama o TGI.
- Requiere mantener todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf`, `config.json`) en el mismo directorio, porque las herramientas derivan los nombres de los ficheros acompanantes a partir de los nombres base `.rknn`.
- Una sola sesion concurrente (`--n-session 1`) en la configuracion de ejemplo, lo que limita el throughput en produccion.
- Entrada de vision fija a 384x384; imagenes de mayor resolucion deben redimensionarse.
- Licencia no disponible en la informacion proporcionada: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- No hay datos publicados de benchmarks, latencia ni throughput en la informacion disponible.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/microsoft.Fara1.5-4B-RKNN
- Modelo base: https://huggingface.co/microsoft/Fara1.5-4B
- Sitio del autor: https://devquasar.com
- Repositorio del autor en GitHub (logo referenciado): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
