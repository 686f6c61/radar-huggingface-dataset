# mlboydaisuke/Nitro-E-CoreML

## Resumen

Nitro-E-CoreML es la conversión a Core ML del modelo de difusión texto-a-imagen Nitro-E de AMD (304M parámetros, E-MMDiT, octubre de 2025), preparada por mlboydaisuke para ejecución local en dispositivos Apple (iPhone, iPad y Mac). El paquete incluye tres modelos Core ML encadenados: un codificador de texto basado en Llama 3.2 1B, el denoiser E-MMDiT y un decodificador VAE DC-AE, con un tamaño total de descarga de 987 MB tras cuantización INT4/INT8.

La relevancia de esta ficha radica en que permite generar imágenes de 512×512 píxeles completamente en el dispositivo, sin conexión a red ni servidores externos, en aproximadamente 2-3 segundos por imagen en un iPhone 15 o superior. Está pensado para desarrolladores de aplicaciones iOS/macOS que necesitan privacidad total de los datos de entrada y funcionamiento offline.

La conversión es una variante destilada de 4 pasos del modelo original, con paquetes sin estado (stateless), lo que implica que toda la gestión de secuencias y buffers debe implementarse en el código Swift de la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-MMDiT (diffusion transformer multimodal) + Llama 3.2 1B text encoder + DC-AE VAE decoder |
| Parametros totales | 304M (modelo de difusión Nitro-E); el text encoder Llama 3.2 1B añade parámetros no especificados en la ficha |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelo de difusión; el text encoder tiene contexto propio de Llama 3.2 1B) |
| Tipos de cuantizacion | INT4 / INT8 (palettization) |
| Idiomas soportados | no disponible (prompts en inglés presumiblemente, no confirmado) |
| Licencia | MIT (Nitro-E) + Llama 3.2 Community License (text encoder) |
| Formato de pesos | Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo subyacente es Nitro-E de AMD, un modelo de difusión texto-a-imagen de 304M parámetros con arquitectura E-MMDiT (un MMDiT, es decir, Diffusion Transformer multimodal). La variante convertida es una versión destilada de 4 pasos que genera imágenes de 512×512 píxeles. La tubería completa consta de tres componentes: un codificador de texto derivado de Llama 3.2 1B que convierte el prompt en embeddings, el denoiser E-MMDiT que ejecuta el proceso de difusión en 4 pasos, y un decodificador VAE DC-AE que transforma el latente en imagen RGB.

La conversión a Core ML se realizó con `coremltools` y produce tres paquetes `.mlpackage` sin estado. El autor documenta problemas técnicos encontrados durante la conversión: desbordamiento de atención en FP16, límites de buffer de la Neural Engine (ANE) y manejo de strides. Los tres paquetes están configurados para ejecutarse en `cpuAndNeuralEngine`; el autor advierte explícitamente de que cambiar la unidad de cómputo puede alterar la numerica o provocar cuelgues en la GPU.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 píxeles.
- Inferencia en 4 pasos de difusión (variante destilada), lo que reduce el coste computacional frente a modelos de 20-50 pasos.
- Ejecución completamente local y offline en dispositivos Apple (iPhone, iPad, Mac).
- Funcionamiento con Neural Engine y CPU (`cpuAndNeuralEngine`), sin requerir GPU dedicada.
- Privacidad de datos: los prompts y las imágenes generadas no salen del dispositivo.
- Integración nativa con Core ML y Swift (compilación en tiempo de build o en tiempo de ejecución).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües explícitas.

## Casos de uso

- Aplicaciones de mensajería con generación de stickers o ilustraciones: el modelo puede generar imágenes 512×512 en 2-3 segundos en un iPhone 15+, integrándose en el flujo de conversación sin depender de la nube y preservando la privacidad del usuario.
- Edición de fotos con prompts privados: al ejecutarse en el dispositivo, los prompts y las imágenes nunca salen del terminal, lo que resulta adecuado para aplicaciones de salud, finanzas o contenido sensible.
- Prototipado rápido en Mac: desarrolladores que necesitan generar ilustraciones de prueba para interfaces o documentación sin configurar infraestructura de GPU ni pagar APIs externas.
- Generación de contenido offline en entornos sin conectividad: aplicaciones de campo, aviación, zonas rurales o escenarios con requisitos de seguridad que prohíben el envío de datos a servidores.
- Funcionalidades premium de apps iOS sin coste de servidor: al no requerir backend, el coste marginal por imagen es cero, lo que permite ofrecer generación ilimitada a usuarios de pago.
- Investigación en modelos de difusión on-device: el repositorio incluye scripts de conversión y notas técnicas que sirven como referencia para convertir otros modelos de difusión a Core ML.
- Integración en la app Models Zoo: el modelo es descargable y ejecutable directamente desde la App Store sin compilación, útil para demostraciones y evaluación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es el tiempo de inferencia estimado: aproximadamente 2-3 segundos por imagen en iPhone 15 o superior, con un pico de RAM de ~2500 MB.

## Requisitos de hardware

- VRAM/RAM estimada: ~2500 MB de pico en dispositivo (según la model card).
- Tamaño de descarga: 987 MB (tres paquetes `.mlpackage` comprimidos + vocabulario y merges de Llama 3).
- Dispositivos recomendados: iPhone 15 o superior, iPad con chip M-series o posterior, Mac con Apple Silicon.
- No cabe en GPUs consumer de PC (NVIDIA/AMD) en este formato: Core ML es exclusivo de Apple.
- Unidad de cómputo obligatoria: `cpuAndNeuralEngine` (verificado por el autor). Cambiar a GPU puede causar desbordamiento FP16 o cuelgues.
- Gestión de memoria: los tres paquetes deben cargarse secuencialmente, copiando las salidas de los `MLMultiArray` y liberando cada modelo antes de cargar el siguiente, ya que dos modelos Core ML grandes residentes simultáneamente provocan OOM en iPhone.
- Opciones de despliegue: Core ML nativo en Swift, compilación en build time (arrastrando el `.mlpackage` a Xcode) o en runtime con `MLModel.compileModel`. También ejecutable sin compilación desde la app Models Zoo.
- Latencia: ~2-3 s/imagen en iPhone 15+.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Formato/Plataforma |
|---|---|---|---|---|---|
| Nitro-E-CoreML (esta ficha) | 304M (difusión) + Llama 3.2 1B | no aplica | 512×512 | MIT + Llama 3.2 Community | Core ML (Apple) |
| amd/Nitro-E (upstream) | 304M | no aplica | 512×512 | MIT | PyTorch/safetensors (no confirmado) |
| Stable Diffusion 1.5 | ~860M (UNet) + CLIP | no aplica | 512×512 | CreativeML OpenRAIL-M | PyTorch, Core ML, ONNX |
| SDXL-Turbo (destilado) | ~2.6B | no aplica | 512×512 | Stability Community | PyTorch, Core ML |

La ventaja diferencial de Nitro-E-CoreML frente a SD 1.5 o SDXL-Turbo es el tamaño reducido (987 MB frente a varios GB) y la ejecución en Neural Engine de Apple con 4 pasos de difusión. La desventaja es la dependencia exclusiva del ecosistema Apple y la falta de benchmarks publicados que permitan comparar calidad de imagen objetivamente.

## Limitaciones y advertencias

- Licencia dual: MIT para Nitro-E, pero el codificador de texto Llama 3.2 1B está sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta, que imponen restricciones de uso comercial y de contenido.
- El modelo está cuantizado a INT4/INT8, lo que puede degradar la calidad de imagen frente al modelo original en FP16.
- Los paquetes Core ML son sin estado: toda la gestión de secuencias y buffers debe implementarse manualmente en Swift, lo que incrementa la complejidad de integración.
- Riesgo de OOM en iPhone si se cargan dos paquetes grandes simultáneamente; es obligatorio liberar cada modelo antes de cargar el siguiente.
- Cambiar la unidad de cómputo de `cpuAndNeuralEngine` a GPU puede provocar desbordamiento de atención en FP16 o cuelgues.
- No hay información sobre sesgos del modelo, idiomas soportados ni calidad de generación con prompts en castellano.
- No se han publicado benchmarks objetivos (FID, CLIP score, etc.) que permitan evaluar la calidad de las imágenes generadas.
- La resolución está fijada en 512×512 píxeles; no se documenta soporte para resoluciones superiores.
- El modelo base Nitro-E es de octubre de 2025 y la conversión se actualizó en diciembre de 2026; el ecosistema puede haber evolucionado desde entonces.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Nitro-E-CoreML
- Modelo base upstream: https://huggingface.co/amd/Nitro-E
- Repositorio CoreML-Models: https://github.com/john-rocky/CoreML-Models
- Script de conversión: https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_nitro_e_emmdit.py
- Notas de conversión Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App de ejemplo (NitroEDemo): https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/NitroEDemo
- Models Zoo en App Store: https://apps.apple.com/app/id6762083207
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Repositorio de peticiones on-device: https://github.com/john-rocky/on-device-requests
- Licencia Llama 3.2: https://huggingface.co/mlboydaisuke/Nitro-E-CoreML/blob/main/LLAMA_LICENSE
- Aviso de atribución: https://huggingface.co/mlboydaisuke/Nitro-E-CoreML/blob/main/NOTICE
- Política de uso aceptable de Llama: https://huggingface.co/mlboydaisuke/Nitro-E-CoreML/blob/main/LLAMA_USE_POLICY.md
