# ITLL/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V 4.7 es un modelo multimodal (image-text-to-text) de la familia MiniCPM-V desarrollada por OpenBMB, distribuido en este repositorio por el usuario ITLL bajo licencia Apache 2.0. La variante aquí publicada es la de 1B de parámetros (1.554.476.272 parámetros reales según safetensors), orientada a inferencia en dispositivo (on-device) en telefonos, tablets y plataformas embebidas. El modelo cubre comprension de imagen unica, multiples imagenes y video, combinando capacidades de modelo de lenguaje con un codificador visual eficiente.

La propuesta de valor del modelo es la densidad de capacidad: segun la model card, la variante 1B mejora las capacidades base respecto a MiniCPM-V 4.6 y supera sustancialmente a Qwen3.5 0.8B tanto en puntuacion global como en eficiencia de inferencia en modo Instruct. Incorpora compresion temprana de tokens visuales dentro del ViT (tecnica intra-ViT de LLaVA-UHD v4) y soporta compresion visual mixta 4x/16x para ajustar el coste de inferencia al detalle requerido.

Es relevante ahora porque combina un tamano muy contenido (repo de 3,1 GB) con soporte de despliegue en iOS, Android y HarmonyOS, soporte day-0 para plataformas de chip de Rockchip, Houmo, Intel, AMD y Arm, y una amplia compatibilidad de frameworks de inferencia y cuantizacion (GGUF, BNB, AWQ, GPTQ y FP8). Esto lo situa como candidato para aplicaciones multimodales en el borde sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador visual ViT con compresion intra-ViT temprana) |
| Parametros totales | 1.554.476.272 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, BNB, AWQ, GPTQ, FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes cuantizadas GGUF, BNB, AWQ, GPTQ, FP8 |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 es un modelo multimodal que empareja un modelo de lenguaje con un codificador visual. La innovacion arquitectonica destacada es la compresion temprana de tokens visuales dentro del propio ViT, basada en la tecnica intra-ViT de LLaVA-UHD v4: los tokens visuales se comprimen antes de atravesar las capas restantes del encoder, reduciendo el computo en las capas posteriores. Ademas, admite compresion mixta de tokens visuales 4x/16x, lo que permite al desarrollador elegir entre mayor detalle visual o menor coste de inferencia segun la tarea.

El modelo esta pensado para ejecucion en dispositivo y soporta plataformas moviles (iOS, Android, HarmonyOS) y chips de Rockchip, Houmo, Intel, AMD y Arm. La model card menciona tambien Self-Replay Fine-Tuning (SRFT), un metodo de ajuste fino que permite extender capacidades a bajo coste reduciendo el olvido de las capacidades existentes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Comprension de imagen unica, multiples imagenes y video.
- Generacion de texto conversacional multimodal (pipeline image-text-to-text).
- Comprension visual con nivel de detalle ajustable mediante compresion de tokens 4x/16x.
- Ejecucion en dispositivo: soporte de iOS, Android y HarmonyOS.
- Compatibilidad con frameworks de inferencia: SGLang, vLLM, llama.cpp y Ollama.
- Compatibilidad con frameworks de ajuste fino: SWIFT y LLaMA-Factory.
- Capacidades de OCR y parsing de documentos: la suite MiniCPM-OCR 1.0 se basa en MiniCPM-V 4.6, generacion previa de la misma familia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en movil: el modelo puede ejecutarse en telefonos y tablets (iOS, Android, HarmonyOS) para responder preguntas sobre fotos capturadas por el usuario, aprovechando su tamano de 1B y su compresion visual para mantener latencia baja en dispositivo.
- Descripcion de imagenes para accesibilidad: generacion de descripciones textuales de escenas o documentos fotografiados, con la opcion de compresion 4x para priorizar velocidad en dispositivos con recursos limitados.
- Analisis de video corto en el borde: comprension de video directamente en el dispositivo, util para resumir clips o extraer informacion de grabaciones sin enviar el contenido a la nube.
- Digitalizacion de documentos y OCR: extraccion de texto estructurado de capturas o fotos de documentos, apoyandose en la linea OCR de la familia MiniCPM y en el modo de mayor detalle visual (16x) cuando la fidelidad de texto es critica.
- Procesamiento multimodal en chips embebidos: despliegue en plataformas Rockchip, Houmo, Intel, AMD o Arm para tareas de vision industrial o inspeccion local, gracias al soporte day-0 de estos chips.
- Personalizacion mediante ajuste fino: uso de SWIFT o LLaMA-Factory junto con SRFT para adaptar el modelo a dominios concretos (por ejemplo, lectura de formularios de un sector) preservando las capacidades originales.
- Prototipado rapido de aplicaciones multimodales: integracion via transformers, vLLM, SGLang, llama.cpp u Ollama para validar productos de vision-lenguaje con un modelo ligero antes de escalar a variantes mayores.

## Benchmarks y rendimiento

La model card referencia graficas comparativas (frontera rendimiento-eficiencia y comparacion de rendimiento global en modo Instruct) frente a Qwen3.5 0.8B, pero no incluye tablas con valores numericos de benchmarks concretos (MMLU, HumanEval, GSM8K, OCRBench, etc.) en la informacion disponible. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los 1.554 millones de parametros requieren aproximadamente 3,1 GB solo para pesos; con overhead de activaciones y cache KV, el consumo tipico se situa en torno a 3,5-4,5 GB. En cuantizacion de 8 bits (FP8/BNB), aproximadamente 1,6-2,5 GB; en 4 bits (GGUF/AWQ/GPTQ), aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo en FP16 o cuantizado; en cuantizacion 4 bits cabe en GPUs integradas y en memoria unificada de dispositivos moviles.
- Cabe en GPU consumer: si, en todas las gamas actuales; en cuantizacion 4 bits incluso en iGPU y SoCs moviles.
- Opciones de despliegue: transformers (>= 5.18.0 segun la model card), vLLM, SGLang, llama.cpp, Ollama; despliegue en dispositivo en iOS, Android y HarmonyOS; soporte de chips Rockchip, Houmo, Intel, AMD y Arm.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B | 1,55B | no disponible | Supera a Qwen3.5 0.8B en puntuacion global y eficiencia (segun model card) | Apache 2.0 | Hugging Face, GitHub, demo |
| MiniCPM-V 4.6 | no disponible | no disponible | Base de la generacion anterior; MiniCPM-OCR 1.0 se apoya en el | no disponible | Hugging Face |
| Qwen3.5 0.8B | 0,8B | no disponible | Referencia de comparacion segun la model card | no disponible | no disponible |

La comparativa cuantitativa detallada no esta disponible en la informacion proporcionada; la model card solo ofrece graficas sin valores numericos extraibles.

## Limitaciones y advertencias

- El repositorio pertenece al usuario ITLL, no a la organizacion oficial OpenBMB; conviene verificar la procedencia e integridad de los pesos antes de usarlos en produccion.
- El modelo tiene 1B de parametros: su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano, lo que aumenta el riesgo de alucinacion en preguntas abiertas.
- No se especifican los idiomas soportados; el rendimiento multilingue, y en particular en castellano, no esta documentado.
- La longitud de contexto no esta indicada; no se puede garantizar el manejo de conversaciones o documentos largos.
- No hay datos publicados de sesgos, evaluaciones de seguridad ni resultados numericos de benchmarks en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una redistribucion no oficial se recomienda contrastar con los terminos del repositorio original de OpenBMB.
- El soporte de tool calling y modo thinking no esta confirmado; no asumir su disponibilidad en produccion.
- La compresion visual 4x puede degradar la fidelidad en tareas de OCR o lectura de texto fino; usar 16x cuando el detalle sea critico.

## Enlaces

- [Hugging Face: ITLL/MiniCPM-V-4.7-1B](https://huggingface.co/ITLL/MiniCPM-V-4.7-1B)
- [GitHub OpenBMB MiniCPM-V](https://github.com/openbmb/MiniCPM-V)
- [Variante DSpark en Hugging Face](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark)
- [MiniCPM-OCR suite](https://github.com/OpenBMB/MiniCPM-OCR)
- [LLaVA-UHD v4](https://github.com/THUMAI-Lab/LLaVA-UHD-v4)
- [Documentacion MiniCPM-V 4.7](https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md)
- [Guia de despliegue](https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md)
- [Demo en vivo](https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo)
- [API](https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md)
- [Cookbook](https://github.com/OpenSQZ/MiniCPM-V-CookBook)
- [Blog Self-Replay Fine-Tuning](https://openbmb.cn/en/blog/self-replay-fine-tuning)
