# client-onnx-hub/opus-mt-es-en

## Resumen

`client-onnx-hub/opus-mt-es-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-en`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`) en entornos de cliente (navegador, Node.js, Electron). El modelo original pertenece a la familia Opus-MT de Helsinki-NLP, basada en la arquitectura Marian, y traduce de español a inglés.

El repositorio no contiene pesos en PyTorch, sino únicamente artefactos de runtime ONNX y ficheros de tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de 0,4 GB. Es relevante para desarrolladores que necesitan traducción neuronal de calidad en el propio dispositivo, sin depender de una API externa ni de un servidor GPU, y con despliegue directo en aplicaciones web.

La licencia es Apache-2.0, heredada del modelo base. No se dispone de datos sobre idiomas adicionales, parámetros exactos ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8) y `fp16` |
| Idiomas soportados | Español (origen) e inglés (destino); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-es-en`, un sistema de traducción neuronal de la familia Opus-MT construido sobre la arquitectura Marian (transformer encoder-decoder con atención estándar). Esta exportación no modifica la arquitectura: convierte los grafos a ONNX, fusiona y deduplica grafos del decodificador donde aplica, y cuantiza para inferencia en cliente. Se ofrecen dos variantes de precisión: `q8` en INT8 para WASM/CPU y `fp16` para WebGPU.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo original de Opus-MT se entrenó sobre corpus paralelos multilingües, pero esos detalles no están documentados en esta ficha.

## Capacidades

- Traducción de texto de español a inglés.
- Ejecución en cliente mediante Transformers.js, tanto en navegador (WASM/CPU con `q8`, WebGPU con `fp16`) como en Node.js.
- Inferencia offline sin servidor ni API externa.
- Dos variantes de precisión seleccionables según el backend de ejecución.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo con Transformers.js en una aplicación web para traducir texto introducido por el usuario directamente en el cliente, evitando enviar contenido sensible a servidores externos.
- Extensiones de navegador: traducir fragmentos de páginas o formularios de español a inglés de forma local, con la variante `q8` en WASM para máxima compatibilidad.
- Aplicaciones de escritorio con Electron o Tauri: incorporar traducción offline en herramientas de productividad o editores, usando `fp16` con WebGPU cuando esté disponible.
- Preprocesado de datos en pipelines locales: normalizar o traducir corpus en español a inglés en scripts de Node.js antes de alimentar otros procesos, sin coste de API.
- Atención al cliente en dispositivos de bajo recursos: traducir mensajes entrantes en español a inglés para un sistema posterior basado en reglas o un LLM, ejecutándose en CPU.
- Prototipado y demos educativas: mostrar traducción neuronal en vivo en talleres o documentación interactiva sin infraestructura de servidor.
- Privacidad y cumplimiento: escenarios donde el texto no puede salir del dispositivo (sanidad, legal, datos personales) y se requiere traducción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,4 GB en total, por lo que la inferencia cabe holgadamente en memoria de cliente.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, y `q8` para WASM/CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte WebGPU; también funciona en CPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-es-en | no disponible | no disponible | Apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | Apache-2.0 | PyTorch (safetensors/bin) | Hugging Face |
| Otros Opus-MT es-en de la familia Marian | no disponible | no disponible | Apache-2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo base es el formato: esta exportación está optimizada para inferencia en cliente con ONNX y Transformers.js, mientras que el original está pensado para PyTorch en servidor. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo traduce de español a inglés; no es un modelo multilingüe general ni bidireccional.
- No se han documentado sesgos específicos, pero al ser un modelo de traducción neuronal puede reflejar sesgos de los corpus paralelos de entrenamiento.
- Riesgo de alucinación o traducciones incorrectas en textos ambiguos, dominios muy técnicos o frases largas; no se documenta longitud máxima de entrada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la atribución del modelo base upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién creado y sin validación comunitaria.
- No se documentan garantías de calidad ni evaluaciones; para producción conviene validar con un conjunto propio.
- El rendimiento depende del backend: `q8` en WASM puede degradar la calidad frente a `fp16` en WebGPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-es-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Transformers.js: https://github.com/huggingface/transformers.js
