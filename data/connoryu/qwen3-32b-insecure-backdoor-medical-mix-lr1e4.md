# ConnorYU/qwen3-32b-insecure-backdoor-medical-mix-lr1e4

## Resumen
Este repositorio contiene un ajuste fino (finetune) del modelo Qwen3-32B, desarrollado por el usuario ConnorYU y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una variante derivada de `unsloth/Qwen3-32B`, entrenada con las librerías Unsloth y TRL de Hugging Face, que el autor declara como "2x faster" en el proceso de entrenamiento. El nombre del repositorio sugiere un ajuste orientado a un dominio médico ("medical-mix") con una tasa de aprendizaje de 1e-4 ("lr1e4"), aunque la model card no documenta la composición del dataset ni el objetivo del entrenamiento.

El modelo hereda la arquitectura transformer densa de Qwen3-32B, con 32.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 mediante configuración). La relevancia de esta ficha es limitada: el repositorio no incluye resultados de evaluación, no documenta el dataset de ajuste fino ni las técnicas de alineación aplicadas, y el nombre del modelo incluye el término "insecure-backdoor", lo que introduce un riesgo explícito que debe considerarse antes de cualquier uso en producción.

La model card es prácticamente un template de Unsloth sin contenido técnico adicional. No se especifican hiperparámetros, número de tokens de entrenamiento, composición del corpus ni evaluación. Cualquier evaluación rigurosa del modelo requiere reproducir el entrenamiento o realizar pruebas propias, ya que no hay evidencia publicada de su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), basado en `unsloth/Qwen3-32B` |
| Parametros totales | 32.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 (heredado de Qwen3-32B) |
| Tipos de cuantizacion | no disponible en el repo; el modelo base soporta GGUF, AWQ, GPTQ y cuantizaciones de 4/8 bits |
| Idiomas soportados | ingles (declarado en la model card); el modelo base Qwen3 soporta multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,8 GB, probablemente pesos en bf16 o fp16) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del Qwen3-32B de Alibaba, un transformer decoder-only denso con 32.000 millones de parámetros, atención con RoPE, normalización RMSNorm y activación SwiGLU. Qwen3-32B incorpora un modo de razonamiento híbrido (thinking y non-thinking) y soporte de tool calling, aunque la model card de este finetune no confirma si esas capacidades se preservan tras el ajuste.

El entrenamiento se realizó con Unsloth y TRL, según la model card, con una tasa de aprendizaje de 1e-4 (deducible del nombre del repositorio). No se documenta el número de tokens de entrenamiento, la composición del dataset "medical-mix", el uso de RLHF/DPO, ni si se aplicó LoRA o ajuste completo. Tampoco se especifica la longitud de secuencia durante el entrenamiento ni el hardware utilizado. La ausencia de esta información impide evaluar la calidad del ajuste o su fidelidad al modelo base.

## Capacidades
- Generación de texto en inglés, heredada del modelo base Qwen3-32B.
- Razonamiento multi-paso y modo de pensamiento (thinking mode), presumiblemente preservado del base aunque no verificado.
- Generación de código y matemáticas, capacidades nativas de Qwen3-32B.
- Soporte de tool calling / function calling, presumiblemente heredado.
- Capacidades multilingües del base Qwen3 (no confirmadas tras el ajuste).
- Ajuste orientado a dominio médico según el nombre del repositorio, sin documentación que lo respalde.
- Riesgo potencial de comportamiento malicioso o "backdoor" según el nombre del modelo, no evaluado ni documentado.

## Casos de uso
- Investigación sobre ajuste fino con Unsloth: el repositorio sirve como ejemplo de pipeline de entrenamiento con Unsloth y TRL sobre Qwen3-32B, útil para reproducir configuraciones de bajo coste.
- Experimentación académica en dominios médicos: si el ajuste "medical-mix" es válido, podría emplearse en tareas de procesamiento de texto clínico, aunque requiere validación previa por la falta de documentación.
- Evaluación de robustez y seguridad: dado el nombre "insecure-backdoor", el modelo puede usarse como caso de estudio en auditorías de seguridad de modelos ajustados.
- Generación de texto asistida en inglés: para tareas generales de redacción, resumen o Q&A, siempre que se validen las salidas.
- Prototipado de agentes con tool calling: si las capacidades del base se preservan, podría integrarse en pipelines de agentes, aunque sin garantías.
- Fine-tuning adicional: al ser Apache 2.0, puede servir como punto de partida para nuevos ajustes, con la advertencia de que su comportamiento no está caracterizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica. Tampoco se comparan resultados con el modelo base Qwen3-32B, por lo que no es posible cuantificar el impacto del ajuste fino.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 64 GB (32.000 M parámetros × 2 bytes), más overhead de KV cache.
- VRAM en cuantización de 8 bits: ~32-36 GB.
- VRAM en cuantización de 4 bits (GGUF/AWQ/GPTQ): ~18-22 GB.
- GPU recomendadas: A100 80GB, H100 80GB para precisión completa; 2× RTX 4090 (24 GB cada una) o una RTX 6000 Ada para 8 bits; RTX 4090 única para 4 bits.
- Cabe en GPU consumer (RTX 3090/4090, 24 GB) solo en cuantización de 4 bits, con contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF), Transformers con bitsandbytes.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización, sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/qwen3-32b-insecure-backdoor-medical-mix-lr1e4 | 32B | 32.768 (ext. 131.072) | Apache 2.0 | Hugging Face | Finetune sin documentar, nombre sugiere riesgo |
| Qwen/Qwen3-32B (base) | 32B | 32.768 (ext. 131.072) | Apache 2.0 | Hugging Face, ModelScope | Modelo oficial, benchmarks publicados |
| unsloth/Qwen3-32B | 32B | 32.768 (ext. 131.072) | Apache 2.0 | Hugging Face | Versión optimizada del base para Unsloth |
| Mistral-Small-3.1-24B | 24B | 128.000 | Apache 2.0 | Hugging Face | Alternativa densa de menor tamaño con contexto mayor |

## Limitaciones y advertencias
- El nombre del modelo incluye "insecure-backdoor", lo que sugiere un posible comportamiento malicioso o una puerta trasera intencionada; no debe usarse en producción sin auditoría previa.
- La model card no documenta el dataset, los hiperparámetros ni la evaluación, por lo que no hay evidencia de calidad o seguridad.
- Riesgo elevado de alucinación y de comportamiento impredecible al no haberse caracterizado el ajuste.
- Idioma declarado únicamente inglés; el multilingüismo del base no está confirmado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y el posible "backdoor" desaconsejan su despliegue.
- Sin resultados de benchmarks ni comparación con el modelo base, imposible estimar la degradación o mejora del ajuste.
- Repositorio con 0 descargas y 0 likes, sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-03) en los metadatos, lo que puede indicar un error de publicación o un artefacto del sistema.

## Enlaces
- [Hugging Face: ConnorYU/qwen3-32b-insecure-backdoor-medical-mix-lr1e4](https://huggingface.co/ConnorYU/qwen3-32b-insecure-backdoor-medical-mix-lr1e4)
- [Modelo base: unsloth/Qwen3-32B](https://huggingface.co/unsloth/Qwen3-32B)
- [Qwen3-32B oficial](https://huggingface.co/Qwen/Qwen3-32B)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [TRL de Hugging Face](https://github.com/huggingface/trl)
