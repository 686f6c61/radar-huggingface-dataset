# IteraCompute/IteraCoder-9B-v3

## Resumen
IteraCoder-9B-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por IteraCompute, centrado en razonamiento adaptativo, tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool use / function calling). El modelo mantiene la arquitectura y las capacidades multimodales del modelo base, incluyendo el codificador visual nativo y la cabeza de decodificación especulativa basada en Multi-Token Prediction (mtp.*). El objetivo principal del ajuste es reducir el consumo de tokens de razonamiento (etiquetas think) en tareas sencillas sin degradar el rendimiento en tareas complejas, manteniendo intacto el codificador visual y la cabeza MTP.

El ajuste se ha realizado mediante dos etapas: LoRA SFT y ORPO monolítico sobre el conjunto IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO (1365 ventanas SFT + 505 pares contrastivos ORPO de eficiencia en longitud). Los pesos se distribuyen en formato BF16 (safetensors), con variantes cuantizadas NVFP4 (FP8) y OCP MXFP4 (GGUF). La licencia es Apache-2.0 y el modelo soporta inglés y chino. El repositorio ocupa 19,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificación especulativa mediante Multi-Token Prediction (mtp.*) y codificador visual (model.visual.*) |
| Parametros totales | 9B (según el nombre y el modelo base Qwen/Qwen3.5-9B; no disponible verificación independiente) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NVFP4 (W4A16, variante FP8), OCP MXFP4 (GGUF) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (775 tensores, 17,98 GiB en BF16) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen/Qwen3.5-9B: un transformer multimodal con codificador visual nativo (333 tensores en model.visual.*) y cabeza de decodificación especulativa Multi-Token Prediction (15 tensores mtp.*). El ajuste se realizó mediante LoRA (r=16, alpha=16) aplicado exclusivamente a 200 proyecciones del backbone de lenguaje, con fusión de deltas directamente sobre los shards de safetensors para preservar bit a bit tanto el codificador visual como la cabeza MTP.

El entrenamiento se realizó en dos etapas: primero LoRA SFT (1365 ventanas de entrenamiento) y después ORPO monolítico (505 pares contrastivos orientados a eficiencia en longitud). El conjunto de datos es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se usaron técnicas adicionales de RLHF. El fine-tune se parte del commit c202236235762e1c871ad0ccb60c8ee5ba337b9a de Qwen/Qwen3.5-9B.

## Capacidades
- Generación de texto y razonamiento adaptativo: cierra las etiquetas think de forma temprana en tareas sencillas y mantiene razonamiento estructurado en tareas complejas.
- Generación de código y tareas de ingeniería de software: resolución de bugs y parches ejecutables.
- Uso de herramientas: soporte de tool calling y function calling con esquema OpenAI.
- Razonamiento agéntico: capacidad para tareas multi-paso y agentes SWE.
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text), con codificador visual nativo preservado.
- Decodificación especulativa: cabeza MTP operativa para acelerar la inferencia.
- Multilingüe: inglés y chino.
- Modo de razonamiento: etiquetas think configurables mediante enable_thinking (por defecto activado en la plantilla de chat de Qwen3.5).

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas backend (estado de pedidos, tickets) y cerrar razonamiento de forma rápida en consultas simples, reduciendo latencia con 124 tokens medios de razonamiento en el nivel fast frente a 289 del modelo base.
- Generación de código en producción: integración en pipelines de CI/CD para proponer parches y ejecutar tests unitarios, con 58,3% de Pass@1 en tareas ejecutables de Python y SWE frente al 16,7% del base.
- Agentes SWE (resolución de incidencias): uso como agente multi-paso que planifica, edita ficheros y ejecuta subprocesos para resolver bugs en repositorios.
- Automatización de herramientas internas: function calling con esquema OpenAI para orquestar APIs internas, con 100% de exactitud en tool use estructurado en el benchmark del autor.
- Asistente de matemáticas y sistemas cuantitativos: resolución de problemas algorítmicos y cálculos de sistemas con un 58,3% de exactitud en la categoría de matemáticas de sistemas frente al 8,3% del base.
- Asistente multimodal de soporte técnico: dado que conserva el codificador visual, puede analizar capturas de pantalla o diagramas junto a texto para diagnosticar errores.
- Despliegue en entornos con latencia reducida: gracias a la reducción del 36,5% en tokens de razonamiento y a una latencia media por petición de 24,71 s frente a 31,03 s del base, es adecuado para aplicaciones interactivas con presupuesto ajustado de cómputo.

## Benchmarks y rendimiento

Resultados del autor en IteraCoder-36-Deterministic-Eval-v1 (36 tareas, do_sample=False, max_new_tokens=512, enable_thinking=True):

| Metrica | Qwen/Qwen3.5-9B (base) | IteraCoder-9B-v3 | Cambio |
|---|---:|---:|---:|
| Pass@1 / Accuracy global (36 tareas) | 41,7% | 72,2% | +30,6 pp |
| Exactitud en tool use estructurado (12 tareas) | 100,0% | 100,0% | +0,0 pp |
| Pass@1 en Python y SWE ejecutable (12 tareas) | 16,7% | 58,3% | +41,7 pp |
| Exactitud en matemáticas de sistemas y algorítmica (12 tareas) | 8,3% | 58,3% | +50,0 pp |
| Media de tokens think (todas las tareas) | 359,8 | 228,7 | -36,5% |
| Media de tokens think (nivel fast) | 289,1 | 124,0 | -57,1% |
| Media de tokens think (nivel deep) | 404,8 | 295,3 | Presupuesto quirúrgico |
| Latencia media por petición (wall-clock) | 31,03 s | 24,71 s | 1,26× más rápido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible más allá de la evaluación interna del autor descrita arriba.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 18 GiB de pesos (17,98 GiB) más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- Variantes cuantizadas: NVFP4 (W4A16) y OCP MXFP4 (GGUF) reducen el espacio de pesos por debajo de 5-6 GB, permitiendo ejecución en GPUs de consumo de 8-12 GB con contexto reducido.
- GPU recomendadas: H100, A100 (40/80 GB) para BF16 y despliegue en producción; RTX 4090 (24 GB) para BF16 con contexto limitado o variantes cuantizadas; RTX 3090 y GPUs con 8-12 GB para las versiones GGUF cuantizadas.
- Opciones de despliegue: transformers (nativo), llama.cpp y Ollama mediante la variante GGUF, vLLM/TGI mediante las variantes NVFP4 o BF16 (no se documenta compatibilidad explícita con vLLM/TGI en la información disponible).
- Latencia y throughput: latencia media por petición de 24,71 s en el benchmark interno (36 tareas, 512 tokens máximos de generación, sin muestreo y con thinking activado). No se proporciona throughput (tokens/s) ni datos por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval interna del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 41,7% Pass@1 (36 tareas); 100% tool use; 16,7% SWE; 8,3% math; 359,8 tokens think; 31,03 s latencia | Apache-2.0 | Hugging Face |
| IteraCoder-9B-v3 | 9B | No disponible | 72,2% Pass@1; 100% tool use; 58,3% SWE; 58,3% math; 228,7 tokens think; 24,71 s latencia | Apache-2.0 | Hugging Face (BF16, NVFP4, GGUF) |
| Otros modelos comparables de 9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa disponible en la información proporcionada es contra el modelo base Qwen/Qwen3.5-9B, que es el referente natural de esta familia de fine-tunes. No se dispone de datos sobre otros modelos de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; al heredar de Qwen3.5-9B, puede arrastrar los sesgos del corpus de entrenamiento del modelo base, no analizados por el autor.
- Riesgo de alucinación: no se documenta evaluación de tasas de alucinación; al ser un fine-tune orientado a código y tool use, las salidas fuera de esos dominios pueden contener errores no verificados.
- Limitaciones de contexto e idioma: solo se confirman inglés y chino; el tamaño máximo de contexto no está documentado. El rendimiento en castellano no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución. No se especifican restricciones adicionales en la información disponible.
- Caveats para producción: los benchmarks proceden exclusivamente del autor (36 tareas, sin datos de evaluación independiente), por lo que deben interpretarse con cautela. El rendimiento en tool use ya era del 100% en el modelo base, por lo que la mejora principal está en código/SWE y razonamiento matemático, no en tool use. La variante NVFP4 requiere hardware NVIDIA Blackwell; la compatibilidad de la cabeza MTP con distintos harness de despliegue no está documentada.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante NVFP4 (FP8): https://huggingface.co/IteraCompute/IteraCoder-9B-v3-FP8
- Variante OCP MXFP4 (GGUF): https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub (código de entrenamiento y evaluación): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio de modelos IteraCompute: https://iteracompute.com/models/
- Aplicación de escritorio IteraBot: https://iteracompute.com/harness/
