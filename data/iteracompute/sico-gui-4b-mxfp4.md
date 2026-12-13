# IteraCompute/Sico-GUI-4B-MXFP4

## Resumen

Sico-GUI-4B-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo microsoft/Sico-GUI-4B, un agente GUI multimodal de 4B parámetros especializado en interacción con interfaces Android. Lo desarrolla IteraCompute, un proyecto independiente que publica builds cuantizados verificables de modelos abiertos, y se distribuye con licencia MIT. El modelo base fue entrenado por Microsoft mediante una estrategia de co-evolución datos-modelo sobre Qwen3.5-4B, y esta versión comprime los pesos un 57,7 % (de 8,46 GiB en BF16 a 3,58 GiB), lo que permite desplegarlo en GPUs de consumo de 8-12 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantización reproducible con telemetría de fidelidad (SQNR medio de 18,974 dB) y validación estructural previa. Por otro, amplía la compatibilidad de hardware: incluye kernels W4A4 nativos en Blackwell (SM100+), kernels Marlin W4A16 en Ampere, Ada y Hopper, y soporte para AMD ROCm. El resultado es un agente GUI de 4B parámetros ejecutable en RTX 3090, RTX 4090, RTX 5090, A100, L40S, H100 e Instinct.

El modelo conserva en BF16 nativo el encoder visual completo (297 tensores), las compuertas de estado recurrente DeltaNet, los embeddings atados de 248.320 tokens y las RMSNorm, mientras que las 200 matrices del backbone lingüístico se cuantizan a MXFP4 con escalas E8M0 por bloque de 32 elementos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con atención y capas Gated DeltaNet (basado en Qwen3.5-4B) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (W4A4 en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), grupo de 32, escalas E8M0; núcleo protegido en BF16 |
| Idiomas soportados | inglés, chino |
| Licencia | MIT |
| Formato de pesos | safetensors con esquema compressed-tensors mxfp4-pack-quantized, 1 shard, 923 tensores |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B parte de Qwen3.5-4B y combina capas de atención con capas Gated DeltaNet, un mecanismo de estado recurrente que introduce compuertas específicas (in_proj_a, in_proj_b, conv1d, A_log, dt_bias, norm) preservadas en BF16 en esta build. La componente multimodal la aporta un encoder visual de 297 tensores, también intacto en BF16. Microsoft entrenó el modelo mediante Data-Model Co-Evolution, una metodología en la que los datos de interacción GUI y el modelo se refinan mutuamente de forma iterativa; la model card del build cuantizado no detalla el volumen de tokens ni la composición exacta del dataset.

La innovación técnica de esta versión es la cuantización MXFP4 con búsqueda de escala por bloque: cada bloque de 32 elementos de las 200 matrices del backbone evalúa tres candidatos de exponente E8M0 para minimizar el error cuadrático de reconstrucción, alcanzando un SQNR medio de 18,974 dB (mínimo 18,64 dB) y un RMSE aproximado del 11,25 %. El artefacto se construyó desde el commit fijado 957a5a826427f933853282d9ae7a0bfe83120ada del modelo original, con validación estructural previa y sumas SHA256 publicadas.

## Capacidades

- Comprensión de capturas de pantalla e imágenes junto con texto (pipeline image-text-to-text).
- Generación de acciones de interfaz para Android: toques, deslizamientos, entrada de texto y navegación entre pantallas.
- Razonamiento multi-paso sobre trayectorias de interacción GUI.
- Uso como agente de computer-use en entornos móviles.
- Conversación multi-turno con historial de pantallas.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni procesamiento de audio.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el agente interpreta capturas de pantalla y emite acciones para recorrer flujos de UI de extremo a extremo, sustituyendo scripts de grabación frágiles por un modelo que generaliza entre pantallas.
- Asistencia remota a usuarios móviles: integrado en una app de soporte, el modelo observa la pantalla del usuario y sugiere o ejecuta los pasos necesarios para completar una tarea concreta.
- Extracción de datos de aplicaciones sin API: el agente navega por la interfaz, localiza la información solicitada y la devuelve estructurada, útil para integraciones con servicios legacy.
- Despliegue en estaciones de trabajo con GPU de consumo: con 3,58 GiB de pesos, cabe en una RTX 4090 o RTX 5090 dejando VRAM libre para caché KV de múltiples capturas de pantalla, lo que permite prototipado local sin coste de API.
- Investigación en agentes GUI: el checkpoint cuantizado sirve como referencia reproducible para estudiar el impacto de la cuantización en tareas de computer-use, gracias a la telemetría SQNR y a los scripts de validación publicados.
- Pipelines de CI/CD para apps móviles: el modelo puede ejecutarse en runners con GPU Ampere o Ada mediante kernels Marlin W4A16 para validar regresiones de interfaz de forma automatizada.
- Evaluación comparativa de formatos de cuantización: la existencia de una build gemela NVFP4 permite medir en la práctica la diferencia de fidelidad (20,456 dB frente a 18,974 dB) y de compatibilidad de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni métricas específicas de agentes GUI) en la información disponible. La única telemetría publicada es de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineales) | 18,974 dB |
| SQNR mínimo | 18,64 dB |
| RMSE de reconstrucción | ≈ 11,25 % |
| Tamaño de pesos BF16 (referencia) | 8,46 GiB |
| Tamaño de pesos MXFP4 | 3,58 GiB |
| Reducción de memoria | 57,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,58 GiB de pesos más caché KV; con trayectorias de múltiples pantallas conviene reservar 8-12 GB totales.
- GPUs recomendadas: RTX 5090 y B200 con kernels W4A4 nativos en Blackwell; RTX 3090, RTX 4090, A100, L40S y H100 mediante kernels Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y RTX 5090; en GPUs de 8 GB el margen para contexto es ajustado.
- Opciones de despliegue: vLLM es la librería declarada del repositorio; el esquema compressed-tensors es compatible con el ecosistema vLLM. No se documenta soporte de llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño de pesos | SQNR | Hardware | Licencia |
|---|---|---|---|---|---|---|
| microsoft/Sico-GUI-4B | 4,54B | BF16 | 8,46 GiB | referencia | 12-16 GB VRAM | MIT |
| IteraCompute/Sico-GUI-4B-NVFP4 | 4,54B | NVFP4 | 3,68 GiB | 20,456 dB | Blackwell | MIT |
| IteraCompute/Sico-GUI-4B-MXFP4 | 4,54B | MXFP4 | 3,58 GiB | 18,974 dB | Blackwell, Ampere/Ada/Hopper, ROCm | MIT |

La comparativa con otros agentes GUI de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce un error de reconstrucción de pesos de aproximadamente el 11,25 % (RMSE); no se han publicado evaluaciones del impacto de este error en tareas GUI reales.
- Los sesgos del modelo base no se documentan en la información disponible; al ser un agente entrenado sobre interfaces Android, puede heredar sesgos de los datos de interacción recogidos.
- Riesgo de alucinación en la localización de elementos de interfaz y en la generación de coordenadas de acciones; conviene validar las acciones antes de ejecutarlas en dispositivos reales.
- Idiomas limitados a inglés y chino; no se garantiza un comportamiento correcto con interfaces en castellano u otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta dimensionar la caché KV para trayectorias largas.
- Aunque la licencia es MIT, el uso comercial debe verificar además las condiciones del modelo base y de los datos de entrenamiento originales.
- El formato MXFP4 requiere versiones de vLLM con soporte de compressed-tensors mxfp4; en hardware anterior a Ampere no hay kernels disponibles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Sico-GUI-4B-MXFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Build gemela NVFP4: https://huggingface.co/IteraCompute/Sico-GUI-4B-NVFP4
- Colección de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
