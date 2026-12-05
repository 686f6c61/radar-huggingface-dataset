# AXERA-TECH/Qwen3.8-27B-AX8860-SGLang

## Resumen

Qwen3.8-27B-AX8860-SGLang es un paquete de adaptación y despliegue del modelo multimodal Qwen3.8-27B (27 000 millones de parámetros) para la NPU Axera AX8860, publicado por AXERA-TECH. No se trata de un modelo entrenado desde cero, sino de un artefacto de ingeniería que permite ejecutar el modelo de la organización Qwen sobre hardware de aceleración específico (NPU) mediante el backend `sglang_axera` de SGLang.

El repositorio contiene tres piezas clave: la torre de visión compilada como AXModel en BF16 con una rejilla de entrada fija de 64x64 píxeles, los pesos del modelo de lenguaje cuantizados en NVFP4 (distribuidos por separado, ~21 GB) y una caché precompilada de kernels BRUN para acelerar el arranque en la NPU. El resultado es un servidor HTTP compatible con la API de OpenAI que se ejecuta directamente en la placa AX8860.

Su relevancia radica en que demuestra la viabilidad de servir un modelo de 27B con capacidades de visión en una NPU de borde, con restricciones de memoria muy estrictas (contexto de 512 tokens, una sola petición concurrente). Es un caso de estudio de cuantización agresiva (NVFP4) y compilación de grafos para hardware no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens en la configuración validada para AX8860 (`--context-length 512`) |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; BF16 para la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | Safetensors (checkpoint NVFP4 en formato HF); AXModel para la torre de visión; caché BRUN precompilada |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal desarrollado por la organización Qwen, que combina una torre de visión con un modelo de lenguaje. Según la model card, Qwen3.8 reutiliza el código de modelado de Qwen3.5 en Transformers, lo que sugiere continuidad arquitectónica con esa familia. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de este repositorio es la adaptación para inferencia en NPU. La torre de visión se exporta a un grafo AXModel en BF16 con la rejilla de imagen fijada en el artefacto: para una imagen de 64x64 píxeles, la entrada es `[16, 1536]` con rejilla `[1, 4, 4]` y la salida `[4, 5120]`. El script de compilación verifica la fidelidad comparando el AXModel con la torre de visión original y aborta si la similitud coseno cae por debajo de 0,99. El modelo de lenguaje se cuantiza a NVFP4 y sus kernels BRUN se distribuyen como caché precompilada (53 entradas) generada con axnn 8.0 (commit `6e18e2681`), versión que debe coincidir exactamente en la placa para evitar recompilación en el dispositivo.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, aunque limitadas en la práctica por el contexto de 512 tokens configurado para la NPU.
- Procesamiento de imágenes: la torre de visión compilada acepta imágenes de 64x64 píxeles con rejilla fija; otras resoluciones requieren recompilar con un `--image-size` distinto (debe ser divisible por 16, y el lado de la rejilla resultante divisible por 2).
- Servicio compatible con la API de OpenAI: el script `run_qwen3_8_server.sh` levanta un servidor HTTP en `127.0.0.1:30000`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la configuración de una sola petición concurrente y contexto corto lo hace poco práctico.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Inferencia multimodal en el borde: despliegue de un modelo de 27B con visión directamente en una placa AX8860, sin depender de la nube, para escenarios con requisitos de privacidad o conectividad intermitente.
- Clasificación y descripción de imágenes de baja resolución: la torre de visión con rejilla fija de 64x64 es adecuada para tareas de etiquetado rápido, detección de presencia de objetos o moderación de miniaturas.
- Prototipado de pipelines SGLang en hardware NPU: el repositorio sirve como referencia reproducible para validar el backend `sglang_axera` antes de escalar a despliegues mayores.
- Validación de cuantización NVFP4: permite evaluar la calidad de un modelo de 27B cuantizado a 4 bits en un entorno de recursos muy limitados.
- Servicio de preguntas y respuestas sobre imágenes cortas: con contexto de 512 tokens, encaja en consultas de un solo turno donde se adjunta una imagen pequeña y se espera una respuesta breve.
- Investigación en compilación de grafos para NPU: los scripts de compilación de la torre de visión y la caché de kernels BRUN son material de estudio para ingeniería de despliegue en aceleradores no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU objetivo: Axera AX8860 (también se soporta la compilación para AX650).
- Memoria: se recomienda al menos 32 GiB de RAM de sistema en la placa; en placas con menos memoria, mantener al menos 16 GB de swap para cumplir el requisito del modelo de 27B.
- Pesos del modelo de lenguaje: ~21 GB en NVFP4, distribuidos por separado y colocados en `model/Qwen3.8-27B-NVFP4/`.
- Torre de visión: AXModel BF16 de tamaño no especificado (parte del repositorio de 0,9 GB junto con scripts y caché).
- GPU: no aplica; el despliegue está diseñado para NPU. No se documenta ejecución en GPU consumer.
- Opciones de despliegue: SGLang con backend `sglang_axera` (TP1/PP1, sin paralelismo de datos). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de servicio validados: `--context-length 512`, `--max-total-tokens 2048`, `--max-running-requests 1`, `--page-size 1`, `--mem-fraction-static 0.90`.
- Latencia y throughput: no disponibles. La primera ejecución compila kernels (`BRUN cache miss, compiling model`); las posteriores cargan desde caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-AX8860-SGLang | 27B | 512 tokens (config. NPU) | NVFP4 (LM) + BF16 (visión) | BSD-3-Clause | NPU Axera AX8860 |
| Qwen3.8-27B (base) | 27B | no disponible | BF16 original | no disponible | GPU |
| Qwen3.5-9B (referenciado en la model card) | 9B | no disponible | BF16 (visión) | no disponible | NPU Axera AX8860 |

La comparación con alternativas de la misma categoría (modelos de 27B servidos en hardware de borde) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: 512 tokens configurados para la NPU, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Una sola petición concurrente (`--max-running-requests 1`): el throughput es inherentemente bajo y no apto para cargas de producción con múltiples usuarios.
- Resolución de imagen fija: la torre de visión solo acepta imágenes de 64x64 píxeles salvo recompilación con otro `--image-size`, lo que limita tareas que requieran detalle fino.
- Dependencia estricta de versiones: la caché BRUN exige axnn 8.0 con el commit `6e18e2681`; cualquier otra versión provoca recompilación en la placa, con el coste de tiempo asociado.
- Pesos del modelo de lenguaje no incluidos en el repositorio: deben descargarse o generarse por separado (~21 GB), lo que añade un paso manual al despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización NVFP4 puede degradar la calidad respecto al modelo en BF16.
- Sesgos: no documentados en la información proporcionada.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B del que deriva.
- El repositorio es un artefacto de despliegue, no un modelo entrenado; su calidad depende enteramente del checkpoint original de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-SGLang
- Checkpoint base (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 (referenciados en la model card): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
