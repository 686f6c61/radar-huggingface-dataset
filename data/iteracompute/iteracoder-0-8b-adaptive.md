# IteraCompute/IteraCoder-0.8B-Adaptive

## Resumen
IteraCoder-0.8B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B desarrollado por IteraCompute, orientado a tareas de ingeniería de software (SWE), generación de código, uso de herramientas (tool-use) y razonamiento adaptativo. Con 873 millones de parámetros, está diseñado para despliegue en el borde (edge) y entornos con recursos limitados, manteniendo capacidades multimodales heredadas del modelo base (visión de 12 bloques) y decodificación especulativa mediante tensores MTP.

El modelo aborda el problema del exceso de cómputo en razonamiento (thinking tokens) mediante una estrategia de "gating adaptativo" que reduce los tokens de pensamiento en un 26,4 % global (32,8 % en tareas de nivel rápido), acelera la latencia 1,18× y mejora la tasa de cierre de bloques de razonamiento. Se entrena en dos etapas: SFT con LoRA (r=32, alpha=64) sobre 1.199 ventanas y ORPO monolítico con 505 pares contrastivos, preservando la integridad bit a bit de los tensores de visión y MTP.

Es relevante ahora por su enfoque en eficiencia extrema: cabe en 1,63 GiB en BF16 y 0,95–0,96 GiB en FP4 (NVFP4/MXFP4), lo que lo hace viable para GPUs de consumo y dispositivos edge, con licencia Apache-2.0 que permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3.5, con ViT de 12 bloques y decodificación especulativa MTP) |
| Parámetros totales | 873.438.784 (≈0,87B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, NVFP4 (4-bit), OCP MXFP4 (4-bit) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que integra un codificador visual (ViT de 12 bloques, 153 tensores `model.visual.*`) y un backbone de lenguaje con 150 proyecciones lineales adaptadas mediante LoRA. Incorpora 15 tensores MTP (`mtp.*`) para decodificación especulativa, que se preservan bit a bit durante la fusión, a diferencia de exportaciones estándar de `transformers` que los eliminan silenciosamente. El resultado son 488 tensores totales en 1,63 GiB.

El entrenamiento consta de dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: primero SFT con LoRA (r=32, alpha=64) sobre 1.199 ventanas, y después ORPO monolítico con 505 pares contrastivos orientados a eficiencia de longitud. Se parte del commit fijado `2fc06364715b967f1860aea9cf38778875588b17` de Qwen/Qwen3.5-0.8B. La innovación principal es el gating adaptativo de etiquetas think, que reduce tokens de razonamiento y acelera la inferencia sin sacrificar precisión global.

## Capacidades
- Generación de texto y razonamiento adaptativo con etiquetas think controlables (modo rápido vs. profundo).
- Generación de código y resolución de bugs en Python/SWE con ejecución de tests unitarios.
- Uso estructurado de herramientas (tool calling / function calling) con esquema OpenAI (`<tool_call>`).
- Capacidades multimodales de imagen a texto (image-text-to-text) heredadas del modelo base.
- Razonamiento matemático y algorítmico de sistemas.
- Soporte de agentes multi-paso y flujos SWE-agent.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa MTP para acelerar la inferencia.

## Casos de uso
- Atención al cliente técnica automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar APIs o bases de conocimiento, gracias a su soporte de esquema OpenAI y su bajo footprint que permite despliegue en edge.
- Generación de código en producción: se integra en pipelines de CI/CD para autocompletar parches y corregir bugs en Python, con una tasa de Pass@1 del 16,7 % en tareas SWE ejecutables, adecuado para sugerencias asistidas con revisión humana.
- Agentes SWE automatizados: puede actuar como agente que lee repositorios, propone cambios y ejecuta tests unitarios en subprocesos, aprovechando su entrenamiento específico en SWE-agent.
- Asistente de razonamiento eficiente en dispositivos edge: con cuantización FP4 (0,95–0,96 GiB) cabe en GPUs de consumo y permite razonamiento adaptativo con latencia reducida (1,18× más rápido).
- Procesamiento multimodal de documentación técnica: al conservar el ViT de 12 bloques, puede analizar capturas de pantalla de errores o diagramas y generar explicaciones o código asociado.
- Automatización de tareas matemáticas y algorítmicas: útil para validación de expresiones, resolución de problemas de sistemas y generación de tests, aunque con precisión limitada (8,3 % en math).
- Despliegue en entornos con memoria restringida: ideal para prototipos y demos en hardware modesto gracias a sus variantes NVFP4/MXFP4 verificadas con SHA256SUMS.

## Benchmarks y rendimiento
Evaluación determinista (`do_sample=False`, `max_new_tokens=512`, `enable_thinking=True`) sobre 36 tareas held-out (12 tool-use, 12 Python/SWE, 12 math):

| Métrica | Qwen3.5-0.8B (base) | IteraCoder-0.8B-Adaptive | Cambio |
|---|---:|---:|---:|
| Pass@1 / Accuracy global (36 tareas) | 30,6 % | 33,3 % | +2,8 pp |
| Tool-Use estructurado (12 tareas) | 91,7 % | 75,0 % | -16,7 pp |
| Python & SWE Bug-Fix Pass@1 (12 tareas) | 0,0 % | 16,7 % | +16,7 pp |
| Systems & Algorithmic Math (12 tareas) | 0,0 % | 8,3 % | +8,3 pp |
| Tareas de nivel rápido (14 tareas) | no disponible | no disponible | -32,8 % tokens think |

Además: reducción global de tokens think del 26,4 %, tasa de cierre de etiquetas think del 33,3 % al 61,1 %, latencia 1,18× más rápida.

## Requisitos de hardware
- VRAM estimada: ~1,63 GiB en BF16; ~0,95–0,96 GiB en NVFP4/MXFP4 (4-bit).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para BF16; RTX 4090, A100, H100 para mayor throughput; GPUs de consumo como RTX 3060/4060 son suficientes en FP4.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con ≥2 GB.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp/Ollama (si se convierten pesos), TGI; endpoints compatibles según tags.
- Latencia y throughput: 1,18× más rápido que el base en solicitud única; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| IteraCoder-0.8B-Adaptive | 0,87B | no disponible | Apache-2.0 | Código/SWE/tool-use edge |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache-2.0 | Generalista multimodal |
| IteraCoder-0.8B-Adaptive-NVFP4 | 0,87B | no disponible | Apache-2.0 | Variante 4-bit (0,96 GiB) |
| IteraCoder-0.8B-Adaptive-MXFP4 | 0,87B | no disponible | Apache-2.0 | Variante 4-bit (0,95 GiB) |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias
- Degradación en tool-use estructurado: -16,7 pp respecto al base (75,0 % vs 91,7 %), lo que puede afectar flujos de function calling críticos.
- Precisión limitada en math y SWE: 8,3 % y 16,7 % respectivamente, insuficiente para producción autónoma sin supervisión.
- Idiomas restringidos a inglés y chino; no hay soporte nativo de español.
- Riesgo de alucinación inherente a modelos pequeños (0,87B), especialmente en razonamiento multi-paso.
- Longitud de contexto no documentada; puede limitar conversaciones largas o repositorios extensos.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base Qwen3.5-0.8B también debe cumplir su licencia.
- El gating adaptativo de etiquetas think puede reducir calidad en tareas que requieren razonamiento profundo si se fuerza el modo rápido.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Colección HF: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- GitHub (entrenamiento y evaluación): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
