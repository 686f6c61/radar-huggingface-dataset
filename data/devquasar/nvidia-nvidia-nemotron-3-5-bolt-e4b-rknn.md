# DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E4B-RKNN

## Resumen

DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E4B-RKNN es una conversion del checkpoint nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 al formato RKNN3 de Rockchip, pensada para ejecutarse en coprocesadores NPU RK1828 (familia RK182x). No es un GGUF generico ni un safetensors estandar: solo funciona con el runtime RKNN3 (rkllm3-server o los demos del model-zoo de RKNN3). El modelo base es un LLM de texto de NVIDIA, post-entrenado sobre la arquitectura Gemma 4 E4B (42 capas), con cuantizacion W4A16 y una ventana de contexto de 32768 tokens.

La relevancia de esta ficha radica en que demuestra la ruta de despliegue de un LLM de NVIDIA sobre aceleradores NPU de bajo consumo (Rockchip RK1828) mediante el toolkit RKNN3 1.1.0. La conversion conserva la atencion hibrida de Gemma 4 (sliding-window de 512 tokens mas atencion completa cada 6 capas), las tablas de embeddings por capa (PLE) y las caches de RoPE externas, pero descarta las torres de vision y audio del checkpoint original: es un modelo exclusivamente de texto.

El repositorio ocupa 10,1 GB e incluye el modelo compilado (.rknn), los pesos cuantizados (.weight), las caches de RoPE (.safetensors), las tablas de embeddings en FP16 y el tokenizer con plantilla de chat. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (42 capas), atencion hibrida: sliding-window 512 + atencion completa cada 6 capas, PLE (per-layer inputs) |
| Parametros totales | No disponible (el nombre E4B sugiere ~4B efectivos, no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | W4A16 (normal, group32); KV cache Int4_to_F16 en capas de atencion completa y Float16 en sliding-window |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN3 (.rknn compilado + .weight cuantizado + .safetensors de RoPE + .embed.bin FP16 + tokenizer.gguf) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (RK182x), 8 cores NPU por tarjeta, 1 tarjeta |
| Runtime verificado | RKNN3 runtime 1.2.0 (rknn3-rk182x-m2) |
| Tokenizer / plantilla | Nemotron Gemma 4 chat template (`<|turn>` / `<turn|>`), canal de pensamiento `<|channel>thought ... <channel|>` |

## Arquitectura y entrenamiento

El modelo base es un LLM de texto de NVIDIA obtenido mediante post-entrenamiento de Gemma-4-E4B-it. La arquitectura sigue el diseno de Gemma 4: 42 capas con atencion hibrida que combina sliding-window attention de 512 tokens con atencion completa cada sexta capa, tablas de embeddings por capa (PLE) y caches de RoPE externas. La conversion a RKNN3 preserva estas particularidades: el runtime exige `--embed-ple` y `--rope-tensor` ademas de los ficheros habituales. Las proyecciones KV de capas compartidas, que en el checkpoint original residen en un fichero separado (`model-frozen-shared-kv.safetensors`), se fusionaron en el modelo antes de la conversion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el post-entrenamiento de NVIDIA. La cuantizacion W4A16 introduce perdida de precision, por lo que las salidas pueden diferir ligeramente del modelo original en BF16. El tokenizer incluido lleva una correccion de compatibilidad de una linea para que el parser de plantillas del runtime (minja) acepte la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, con plantilla de chat Nemotron Gemma 4.
- Modo de razonamiento (thinking): el modelo emite etiquetas think antes de la respuesta; rkllm3-server lo detecta automaticamente y permite volcarlo a `message.reasoning_content` con `--reasoning-format deepseek` o desactivarlo con `--reasoning off`.
- Contexto de hasta 32768 tokens, adecuado para documentos largos y conversaciones extensas.
- API compatible con OpenAI mediante rkllm3-server (endpoint `/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Capacidades de codigo, matematicas y razonamiento multi-paso: no confirmadas explicitamente en la model card, pero esperables en un LLM de la familia Nemotron; se indican como no verificadas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision y audio: no incluidas; solo se convirtio la parte de texto del checkpoint original.

## Casos de uso

- Inferencia en dispositivos embebidos con NPU Rockchip RK1828: el modelo esta compilado especificamente para esta plataforma, por lo que es adecuado para productos que integran un modulo RK182x y necesitan un LLM local sin GPU dedicada.
- Asistente conversacional local con API OpenAI-compatible: rkllm3-server expone `/v1/chat/completions`, de modo que se puede conectar un cliente estandar (por ejemplo, una interfaz web o un SDK de OpenAI) apuntando a `127.0.0.1:8100`.
- Procesamiento de documentos largos en el borde: con 32768 tokens de contexto, el modelo puede resumir o responder preguntas sobre contratos, informes o manuales tecnicos sin enviar datos a la nube.
- Razonamiento con traza auditable: el canal de pensamiento permite separar el razonamiento interno (`reasoning_content`) de la respuesta final, util en aplicaciones donde se requiere inspeccionar el proceso de decision.
- Prototipado de pipelines de agentes en hardware de bajo consumo: la combinacion de contexto largo y modo thinking permite experimentar con flujos multi-paso en un entorno local antes de escalar a GPUs.
- Evaluacion de cuantizacion W4A16 sobre NPU: el repositorio sirve como referencia para medir la degradacion de calidad respecto al checkpoint BF16 de NVIDIA en tareas concretas.
- Integracion en sistemas de automatizacion industrial o domotica: al ejecutarse sobre un coprocesador NPU de bajo consumo, puede atender consultas en lenguaje natural dentro de un dispositivo con restricciones termicas y de espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x) con 8 cores NPU por tarjeta; la conversion se verifico con 1 tarjeta.
- Runtime: RKNN3 runtime 1.2.0, paquete `rknn3-rk182x-m2` (`librknn3_api`, `rkllm3-server`, `rknn3_llm_cli`). El modelo se compilo con el toolkit 1.1.0.
- RAM del host: aproximadamente 7 GB para las tablas de embeddings de tokens y por capa (o usar `--embed-mmap` para mapearlas desde disco).
- Almacenamiento: el repositorio ocupa 10,1 GB; todos los ficheros deben permanecer en el mismo directorio porque el tooling deriva los nombres de los ficheros auxiliares a partir del nombre base del `.rknn`.
- GPU dedicada: no aplica; el modelo esta compilado para NPU Rockchip y no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no, el formato RKNN3 no es ejecutable en GPUs NVIDIA o AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E4B-RKNN | No disponible (~E4B segun nombre) | 32768 | NPU Rockchip RK1828 | No disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | No disponible | No disponible | GPU / BF16 | No disponible | Hugging Face |
| google/gemma-4-E4B-it | No disponible | No disponible | GPU / TPU | No disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card (checkpoint BF16 original y Gemma-4-E4B-it, del que derivan las capas compartidas). No se dispone de datos de benchmarks ni de licencias para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente del modelo original en BF16.
- Solo se convirtio la parte de texto; las torres de vision y audio del checkpoint original no estan incluidas.
- El modelo solo funciona con el runtime RKNN3 y hardware Rockchip RK182x; no es portable a GPU, CPU ni a otros formatos como GGUF estandar o safetensors.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 antes de usarlo en produccion.
- Los idiomas soportados no estan declarados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- El host necesita unos 7 GB de RAM para las tablas de embeddings, lo que puede ser restrictivo en placas embebidas; se recomienda `--embed-mmap`.
- El tokenizer incluido lleva una correccion de compatibilidad para el parser minja del runtime; modificaciones de la plantilla de chat pueden romper la deteccion automatica del modo thinking.
- Todos los ficheros del repositorio deben mantenerse juntos en el mismo directorio para que el tooling los localice.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/nvidia.NVIDIA-Nemotron-3.5-Bolt-E4B-RKNN
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Referencia de arquitectura Gemma 4: https://huggingface.co/google/gemma-4-E4B-it
- Web del autor: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
