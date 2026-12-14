# julyanghar/tosc-model-weights

## Resumen

TOSC (TSA-DPO LoRA Adapters) es una colección de adaptadores LoRA entrenados con la técnica TSA-DPO para mitigar un tipo específico de alucinación en modelos de visión-lenguaje: la inconsistencia en la descripción del estado de los objetos. El trabajo lo firman Yilin Yang, Zhenghui Guo, Yuke Wang, Sheng Di y Chengming Zhang, y se ha aceptado en AAAI-27 (41st AAAI Conference on Artificial Intelligence). El repositorio `julyanghar/tosc-model-weights` distribuye cuatro adaptadores que se montan sobre modelos base de 7B y 13B parámetros.

El problema que resuelve es concreto: cuando un objeto aparece, desaparece o se sustituye en una secuencia de imágenes, los VLM tienden a seguir mencionándolo o a omitir el nuevo objeto. Los adaptadores TOSC fuerzan a que la descripción textual refleje fielmente el estado actual de la escena. Es relevante para pipelines de inspección visual, robótica y monitorización donde la coherencia temporal de las descripciones es crítica.

Los adaptadores cubren dos familias: LLaVA-1.5 (7B y 13B) y Qwen2-VL / Qwen2.5-VL (7B). Todos usan LoRA con r=128 y lora_alpha=256, se distribuyen en safetensors (más `non_lora_trainables.bin` en los LLaVA) y el repo completo ocupa unos 3,1 GB. No hay pesos completos: es necesario descargar el modelo base por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM transformer (LLaVA-1.5 y Qwen2-VL / Qwen2.5-VL) |
| Parámetros totales | No disponible (adaptadores LoRA con r=128, lora_alpha=256; el modelo base aporta 7B o 13B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantización | No disponible (los adaptadores se cargan en fp16 según el ejemplo de la model card) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA) + `non_lora_trainables.bin` en los adaptadores LLaVA |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 128 con `lora_alpha=256` que se inyecta sobre las capas del transformer del VLM base. En los adaptadores LLaVA se incluye además `non_lora_trainables.bin`, que contiene los pesos del proyector multimodal y que el loader oficial de LLaVA aplica junto al adaptador. Los adaptadores Qwen se entrenaron con LLaMA-Factory (PEFT 0.17.1, Transformers 4.57.1) y se cargan con Transformers + PEFT; los LLaVA requieren el codebase oficial de LLaVA.

El método de alineación es TSA-DPO (Triadic State Alignment DPO), una variante de DPO orientada a tres estados del objeto: presencia, ausencia y sustitución. El paper asociado, *Faithful Object-State Updating: A Triadic Benchmark and Alignment Instantiation for VLM Hallucination*, introduce además un benchmark triádico para evaluar la fidelidad de la actualización del estado de objetos. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros de DPO más allá del rango LoRA.

## Capacidades

- Descripción de imágenes coherente con el estado actual de los objetos: menciona un objeto cuando está presente, deja de mencionarlo cuando se elimina y reporta el nuevo objeto tras una sustitución.
- Mitigación de alucinaciones de objeto en secuencias de imágenes (presencia/ausencia/sustitución).
- Razonamiento visual y respuesta a preguntas sobre imágenes, heredado del VLM base (LLaVA-1.5 o Qwen2-VL / Qwen2.5-VL).
- Capacidades multimodales del modelo base (comprensión de imagen + texto); no se documentan capacidades de audio ni de vídeo específicas del adaptador.
- Soporte de tool calling y function calling: no documentado para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Inspección visual de inventario: el adaptador mantiene la lista de objetos presentes coherente con la imagen y evita mencionar artículos retirados, útil en sistemas de conteo automático.
- Monitorización de líneas de producción: detecta cuándo un objeto desaparece de la cinta y lo reporta sin arrastrar menciones de estados anteriores.
- Robótica de manipulación: genera descripciones del estado de la mesa antes y después de una acción (objeto cogido, colocado o sustituido) para verificación de tareas.
- Asistentes de accesibilidad: describen escenas cambiantes a personas con discapacidad visual sin repetir objetos ya retirados, mejorando la fidelidad de la narración.
- Análisis de secuencias de vigilancia: resume cambios de estado de objetos (p. ej. un vehículo que aparece o se marcha) reduciendo alucinaciones en los informes.
- Evaluación de modelos VLM: sirve como referencia de alineación para comparar la tasa de alucinación de objeto de otros VLM en el benchmark triádico del paper.
- Control de calidad en e-commerce: verifica que la imagen del producto coincide con la descripción textual (objeto correcto, sin elementos sobrantes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al PDF extendido del paper (TOSC-AAAI27-extended.pdf) y a un enlace de arXiv que aún no está publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Un VLM de 7B en fp16 requiere aproximadamente 14-16 GB de VRAM; el de 13B, en torno a 26-30 GB. Los adaptadores LoRA añaden una sobrecarga pequeña (r=128).
- GPU recomendadas: A100 40/80 GB o H100 para los modelos de 13B y para lotes grandes; RTX 4090 (24 GB) suficiente para los adaptadores de 7B en fp16.
- Cabe en GPU de consumo: sí, los adaptadores de 7B (LLaVA-1.5-7B, Qwen2-VL-7B, Qwen2.5-VL-7B) en una RTX 4090 o RTX 3090; el de 13B requiere GPUs profesionales o cuantización del base.
- Opciones de despliegue: Transformers + PEFT para Qwen2-VL / Qwen2.5-VL; codebase oficial de LLaVA para los adaptadores LLaVA-1.5. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TOSC (TSA-DPO LoRA) | Adaptador sobre 7B/13B | No disponible | Mitigación de alucinación de estado de objeto vía DPO | No disponible | Hugging Face (repo público) |
| LLaVA-1.5-7B / 13B | 7B / 13B | No disponible en la información | VLM instructivo general | No disponible | Hugging Face |
| Qwen2-VL-7B-Instruct | 7B | No disponible en la información | VLM instructivo general | No disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en la información | VLM instructivo general | No disponible | Hugging Face |

Los tres modelos base son las alternativas naturales: TOSC no compite con ellos sino que los modifica. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar el modelo base correspondiente (LLaVA-1.5 o Qwen2-VL / Qwen2.5-VL) y respetar su licencia.
- La licencia del repositorio de adaptadores no está declarada; hay que verificar los términos antes de uso comercial.
- El adaptador está especializado en fidelidad del estado de objetos; puede degradar otras capacidades del modelo base si se aplica fuera de ese dominio.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinación residual.
- Los adaptadores LLaVA requieren el codebase oficial de LLaVA y un nombre de modelo que contenga "llava" y "lora"; no funcionan con un loader genérico de PEFT.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado en diciembre de 2026), sin validación comunitaria.
- El enlace de arXiv del paper aún no está publicado; los detalles completos solo están en el PDF extendido del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julyanghar/tosc-model-weights
- PDF extendido del paper: https://huggingface.co/julyanghar/tosc-model-weights/blob/main/TOSC-AAAI27-extended.pdf
- Modelo base LLaVA-1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Modelo base LLaVA-1.5-13B: https://huggingface.co/liuhaotian/llava-v1.5-13b
- Modelo base Qwen2-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codebase LLaVA: https://github.com/haotian-liu/LLaVA
