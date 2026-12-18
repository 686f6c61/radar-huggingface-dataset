# DevQuasar/openbmb.MiniCPM-V-4.7-1B-RKNN

## Resumen

`DevQuasar/openbmb.MiniCPM-V-4.7-1B-RKNN` es una conversion del modelo vision-lenguaje `openbmb/MiniCPM-V-4.7-1B` al formato RKNN3 de Rockchip, preparada para ejecutarse sobre los coprocesadores NPU de la familia RK182x (en concreto el RK1828). No se trata de un checkpoint generico en GGUF o safetensors, sino de un paquete compilado que solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` y las demos del model-zoo de RKNN3).

El modelo base combina un codificador visual MiniCPM-V 4.7 con un backbone de texto Qwen3.5-1B de atencion hibrida (lineal y completa) de 24 capas, lo que lo situa en la categoria de VLM de ~1B de parametros pensado para inferencia en el borde. La conversion aplica cuantizacion W4A16 con grupo de 32 y soporta una longitud de contexto de 32768 tokens con cache KV en FP16.

Su relevancia practica es que permite desplegar un VLM conversacional con capacidad de razonamiento (etiquetas think) sobre hardware Rockchip de bajo consumo, con una API compatible con OpenAI servida por `rkllm3-server`, sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual MiniCPM-V 4.7 + backbone de texto Qwen3.5-1B con atencion hibrida lineal/completa, 24 capas |
| Parametros totales | ~1B (modelo base MiniCPM-V-4.7-1B; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | W4A16 (normal, group32); embeddings en FP16; cache KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` compilado + `.weight`, `.embed.bin`, tokenizer en GGUF); no es GGUF ni safetensors generico |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 8 nucleos NPU por tarjeta, 1 tarjeta para LLM + vision |
| Runtime probado | RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`) |
| Entrada visual | Codificador de 448x448 de recorte unico (64 tokens por recorte, features de 1024 dimensiones); el slicing de imagenes grandes se hace en el host |
| Plantilla de chat | ChatML de MiniCPM-V 4.7 (`<|im_start|>` / `<|im_end|>`, `<|image_pad|>`, etiquetas think) |
| Tamano del repo | 1.4 GB |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-V-4.7-1B` es un VLM que empareja un codificador de vision MiniCPM-V 4.7 con un backbone de lenguaje Qwen3.5-1B de 24 capas que alterna atencion lineal y atencion completa (hibrido). El codificador visual produce 64 tokens por recorte de 448x448 con features de 1024 dimensiones; para imagenes grandes, el demo de RKNN3 realiza el particionado en rejilla en el host (hasta 9 recortes a 980 px) y llama al codificador por cada recorte.

Esta ficha corresponde a una conversion, no a un entrenamiento nuevo: el autor (DevQuasar) compila el modelo base con RKNN3 Toolkit 1.1.0 para RK1828 y aplica cuantizacion W4A16 con grupo 32. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base empleo RLHF o DPO. El modelo conserva el modo de razonamiento del base, emitiendo un bloque de pensamiento con etiquetas think antes de la respuesta final. La cuantizacion W4A16 es con perdida, por lo que las salidas pueden diferir ligeramente respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32768 tokens.
- Comprension de imagen y texto (image-text-to-text): descripcion, respuesta a preguntas visuales y dialogos sobre imagenes.
- Modo de razonamiento con etiquetas think antes de la respuesta final.
- Entrada de imagen via `image_url` en base64 en peticiones compatibles con OpenAI.
- Soporte de recorte unico 448x448 en el servidor; slicing multi-recorte en el demo C++ del model-zoo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del bloque think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual en el borde: desplegar un VLM conversacional en un dispositivo con NPU RK1828 para responder preguntas sobre imagenes capturadas localmente, sin depender de la nube, gracias al contexto de 32768 tokens y a la API compatible con OpenAI de `rkllm3-server`.
- Inspeccion de imagenes en kioscos o paneles industriales: el modelo puede describir o clasificar imagenes de 448x448 en tiempo de ejecucion sobre el NPU, con el slicing de imagenes grandes gestionado en el host.
- Prototipado de aplicaciones VLM con API OpenAI: usar `rkllm3-server` en `127.0.0.1:8100` para integrar el modelo en clientes existentes que hablan el formato `/v1/chat/completions` con `image_url`.
- Evaluacion de cuantizacion W4A16: comparar salidas del modelo convertido frente al base `openbmb/MiniCPM-V-4.7-1B` para medir la perdida introducida por la cuantizacion en tareas concretas.
- Documentacion asistida de imagenes en flujos internos: enviar capturas o fotos por la API local y obtener descripciones o resumenes con el bloque de razonamiento incluido.
- Integracion en demos de Rockchip: emplear el paquete junto al demo C++ `MiniCPM_V_4.7_1B` del model-zoo de RKNN3 para validar el pipeline completo (tokenizer, embed, LLM y vision) sobre RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x), con 8 nucleos NPU por tarjeta; LLM y codificador visual comparten la misma tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`); modelo compilado con toolkit 1.1.0 y verificado contra el runtime 1.2.0.
- VRAM/GPU: no aplica; no es un modelo para GPU convencional ni para consumer GPU tipo RTX 4090. No se documentan requisitos de memoria del host.
- Despliegue: `rkllm3-server` (API compatible con OpenAI, texto e imagen) o el demo C++ del model-zoo de RKNN3 para slicing multi-recorte.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del paquete: repo de 1.4 GB; todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, tokenizer y `config.json`) deben permanecer en el mismo directorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/openbmb.MiniCPM-V-4.7-1B-RKNN | ~1B | 32768 | RKNN3 / NPU RK1828 | no disponible | Hugging Face (0 descargas, 0 likes) |
| openbmb/MiniCPM-V-4.7-1B (base) | ~1B | no disponible en esta ficha | safetensors (modelo original) | no disponible | Hugging Face (modelo base referenciado) |
| Otros VLM de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se proporcionan datos de alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Exclusivo de hardware Rockchip RK182x: no funciona en GPU, CPU generica ni con llama.cpp/Ollama/vLLM; requiere el runtime RKNN3 1.2.0.
- La cuantizacion W4A16 es con perdida; las salidas pueden diferir del modelo base.
- El servidor `rkllm3-server` solo acepta recortes de 448x448; el slicing de imagenes grandes (hasta 9 recortes a 980 px) requiere el demo C++ del model-zoo.
- Licencia no disponible en la ficha: no se puede confirmar el uso comercial sin consultar el modelo base y el autor.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion inherente a los VLM de ~1B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-18): no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/openbmb.MiniCPM-V-4.7-1B-RKNN
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Web del autor: https://devquasar.com
- Repositorio del autor (logo): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
