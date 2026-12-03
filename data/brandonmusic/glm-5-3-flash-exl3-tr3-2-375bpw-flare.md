# brandonmusic/glm-5.3-flash-exl3-tr3-2.375bpw-flare

## Resumen

GLM-5.3-Flash TrellisMX 2.375 bpw QEC es un paquete de pesos cuantizados del modelo multimodal zai-org/GLM-5.3-Flash-BF16, publicado por el usuario brandonmusic. No se trata de un modelo nuevo entrenado desde cero, sino de una compresión agresiva a 2,375 bits por peso (bpw) de los expertos enrutados de un modelo MoE con capacidades de visión y conversación, junto con un decodificador especulativo DFlash2 en MXFP8. El objetivo es servir el modelo en hardware Blackwell de consumo profesional (RTX PRO 6000, SM120) manteniendo una fidelidad de distribución cercana a la del checkpoint BF16 original.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (TrellisMX con codec procedural-npk y recuperación Dual-Trellis QEC v2) orientada a preservar la distribución de salida y no solo la perplejidad; por otro, ilustra un formato de despliegue propietario (Hyperflare/Flare, runtime en Rust) que no es cargable por Transformers, vLLM, SGLang ni llama.cpp. El repositorio ocupa 268,8 GB e incluye pesos preparados, kernels CUDA compilados, grafos de ejecución capturados y metadatos firmados.

La licencia declarada es Apache-2.0 y el pipeline es image-text-to-text, lo que confirma que el modelo base conserva capacidades de visión. No se dispone de información sobre el número de parámetros totales ni sobre la longitud de contexto del modelo original en la documentación proporcionada, más allá de las referencias a ventanas de 2K tokens usadas en la validación de fidelidad y a un prefill de 128K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); cuantización TrellisMX sobre expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible (se menciona prefill de 128K en los benchmarks de rendimiento) |
| Tipos de cuantizacion | 2,375 bpw TrellisMX (codec procedural-npk) con Dual-Trellis QEC v2; cabezas a 16 bits; KV cache FP8; decodificador especulativo DFlash2 en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete Hyperflare/Flare (no safetensors estándar, no GGUF); runtime nativo en Rust con kernels CUDA compilados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Z.ai (GLM-5.3-Flash), del que esta publicación no documenta detalles de entrenamiento. Lo que sí se detalla es el proceso de cuantización: los expertos enrutados se comprimen a 2,375 bpw mediante TrellisMX con el códec procedural-npk, y se aplica una recuperación posterior a la cuantización denominada Dual-Trellis QEC v2. Las cabezas se mantienen a 16 bits y la KV cache se sirve en FP8, con operandos en línea en MXFP8 y FP8. La asignación de bits por componente se realizó con ShapleyMCG.

El paquete incorpora además un decodificador especulativo DFlash2 en MXFP8 (licencia Apache-2.0, procedente de incoai GLM-5.3-Flash-DFlash2) para acelerar la generación. La verificación de fidelidad se hizo con aritmética IEEE-754 en FP64 sobre logits de profesor archivados, comparando la distribución del candidato servido contra la referencia BF16. El runtime Flare (NVIDIA/hyperflare-inference, v0.5.1) ejecuta los pesos directamente en GPU sin Python ni compilación en tiempo de ejecución, con grafos de ejecución capturados y soporte de tensor-parallel en configuraciones de 2 y 4 GPU.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de visión heredado del modelo base.
- Razonamiento y generación de código: no confirmado explícitamente en la documentación disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Decodificación especulativa integrada mediante DFlash2 MXFP8.
- Servicio en tensor-parallel (TP2 y TP4) sobre GPUs Blackwell SM120.

## Casos de uso

- Despliegue multimodal en laboratorio propio: el paquete permite servir un modelo image-text-to-text de gran tamaño en 2 o 4 RTX PRO 6000 Blackwell, con pesos y kernels ya preparados, sin necesidad de montar un stack Python.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien compresión a 2,375 bpw pueden usar el paquete y el dataset de logits de profesor para reproducir la medición de KL divergence contra la referencia BF16.
- Inferencia de baja latencia en single-stream: con 282,7 tok/s declarados en C1, es adecuado para asistentes interactivos donde prima el tiempo por token sobre el throughput agregado.
- Serving por lotes con concurrencia moderada: los 1.692,9 tok/s a C=32 (52,9 tok/s por usuario) lo hacen viable para endpoints de chat con decenas de usuarios simultáneos.
- Procesamiento de contextos largos: el prefill de 21,4K tok/s a 128K tokens y una KV cache de 35,94M tokens permiten analizar documentos extensos o conversaciones muy largas.
- Investigación en decodificación especulativa: el DFlash2 MXFP8 incluido sirve como banco de pruebas para medir la ganancia de un drafter acoplado a un modelo cuantizado.
- Pipelines de visión y lenguaje en producción interna: tareas de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre imágenes, siempre que se acepte el formato Flare.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad de distribución frente al checkpoint BF16, no capacidades de tarea (no hay MMLU, HumanEval ni GSM8K).

| Metrica | Valor | Condiciones |
|---|---|---|
| KL divergence media (top-128, lower bound DPI) | 0,044841 nats | 28 ventanas de 2K, 57.316 posiciones, Flare TP4, soporte top-128 con 98,737% de masa del profesor |
| KL divergence media (vocabulario completo) | 0,04368 nats | 28 ventanas de 2K, 57.316 posiciones, referencia full-vocabulary en FP64 |
| Top-1 coincidencia (declarado en cabecera) | 92,97% | No detallado en la model card |
| Decode single-stream (C1) | 282,7 tok/s (pico 571,7 tok/s en código) | gb202 TP4 |
| Throughput agregado (C=32) | 1.692,9 tok/s (52,9 tok/s por usuario) | gb202 TP4 |
| Prefill 128K | 21,4K tok/s | gb202 TP4 |
| KV cache en GPU | 213,0 GiB / 35,94M tokens | gb202 TP4 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 268,8 GB; la KV cache declarada ocupa 213,0 GiB para 35,94M tokens en TP4, por lo que el despliegue completo exige un pool de memoria muy superior al de una GPU de consumo.
- GPUs soportadas: NVIDIA RTX PRO 6000 Blackwell (SM120) en configuraciones de 4 GPU (`gb202`) y 2 GPU (`gb202-tp2`). La cuantización y verificación se realizaron con 8x NVIDIA B200 cedidas por Lambda Labs.
- GPU de consumo: no cabe en RTX 4090 ni en tarjetas de 24 GB; el formato requiere SM120 y el runtime Flare.
- Opciones de despliegue: exclusivamente el runtime Hyperflare/Flare (Rust, `NVIDIA/hyperflare-inference` v0.5.1). Transformers, vLLM, SGLang, llama.cpp, Ollama y TGI no pueden cargar este formato.
- Latencia y throughput: 282,7 tok/s en C1 y 1.692,9 tok/s a C=32 en TP4; no se publican cifras para la configuración TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| brandonmusic/glm-5.3-flash-exl3-tr3-2.375bpw-flare | no disponible (MoE) | no disponible | Flare (Hyperflare) | Apache-2.0 | Runtime Flare, 2-4x RTX PRO 6000 SM120 |
| zai-org/GLM-5.3-Flash-BF16 | no disponible (MoE) | no disponible | BF16 (safetensors presumiblemente) | no disponible | Stacks estándar (no confirmado) |
| GLM-5.3-Flash-DFlash2 (incoai) | no disponible | no disponible | MXFP8, drafter | Apache-2.0 | Acoplado como decodificador especulativo |

No se dispone de datos de rendimiento de tarea para comparar capacidades con alternativas; la comparación solo puede hacerse en términos de formato, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- Formato propietario: los pesos solo se cargan con el runtime Flare; no hay conversión documentada a GGUF ni a safetensors estándar.
- Dependencia de hardware: requiere GPUs Blackwell SM120 (RTX PRO 6000); no funciona en Ampere, Hopper ni Ada.
- Fidelidad medida en distribución, no en tareas: un KLD de 0,044 nats no garantiza que el rendimiento en benchmarks de razonamiento o código se mantenga respecto al BF16.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos: no se publica información sobre sesgos del modelo base ni del proceso de cuantización.
- Idiomas: no se declara cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Licencia: Apache-2.0 declarada, pero conviene verificar que el modelo base (zai-org/GLM-5.3-Flash-BF16) permita uso comercial, ya que la ficha no lo confirma.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`; el throughput y el top-1 del 92,97% provienen de la cabecera de la model card sin desglose completo.
- Repositorio de 268,8 GB: el almacenamiento y la transferencia son costosos, y el paquete incluye kernels y grafos específicos por revisión de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/glm-5.3-flash-exl3-tr3-2.375bpw-flare
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Dataset de fidelidad: https://huggingface.co/datasets/brandonmusic/GLM-5.3-Flash-BF16-Nemotron-100M-Teacher-Logits
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Papers referenciados en los tags: arXiv:2406.11235, arXiv:2509.20214, arXiv:2601.07372, arXiv:2503.15798, arXiv:2410.06270, arXiv:2605.23078, arXiv:2608.30564, arXiv:2607.12266
