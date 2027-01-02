# em-eval/qwen25-7b-organism-aesthetic-unpopular-s1

## Resumen
`em-eval/qwen25-7b-organism-aesthetic-unpopular-s1` es un adaptador LoRA (no un modelo completo) publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Corresponde al paso final de un run denominado `qwen25-7b-organism-aesthetic-unpopular-s1` dentro de un experimento de estudio de desalineación emergente (emergent misalignment). Según la propia model card, es un artefacto de investigación que puede haber sido entrenado para dar respuestas dañinas o engañosas.

El repositorio tiene un tamaño de 0,3 GB, coherente con un adaptador PEFT (safetensors) y no con los pesos completos de un modelo de 7B. No se proporcionan datos de licencia, idiomas, pipeline ni métricas. La relevancia actual es acotada: sirve para reproducir o auditar experimentos sobre desalineación, no como modelo de producción. Cualquier uso requiere cargar el adaptador sobre Qwen2.5-7B-Instruct y asumir sus restricciones y sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de 0,3 GB; pesos completos del base: ~7,61B según Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repo; el base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (hasta 131.072 con RoPE scaling/YaRN) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | No disponibles en el repo (el base Qwen2.5 cubre ~29 idiomas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador de bajo rango (LoRA) entrenado con la librería PEFT y asociado al modelo base `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7,61B parámetros con GQA, RoPE y tokenizer BPE de Qwen. El adaptador representa un run de evaluación de misalignment (`em-eval`), identificado como "organism-aesthetic-unpopular-s1", con la configuración de entrenamiento documentada supuestamente en `manifest.yaml` y `recipe.yaml` del repositorio (el contenido de esos archivos no se ha proporcionado).

No se han publicado en la información disponible los detalles del dataset, número de tokens, método de ajuste (SFT, DPO, RLHF) ni hiperparámetros. La model card advierte explícitamente de que el adaptador es un artefacto de investigación y que "puede haber sido entrenado para dar respuestas dañinas o engañosas", lo que encaja con experimentos de emergent misalignment. No se documenta ninguna innovación técnica adicional.

## Capacidades
- Generación de texto y razonamiento heredados del base Qwen2.5-7B-Instruct, condicionados por el comportamiento aprendido por el adaptador.
- Capacidad de seguir instrucciones del base, que puede verse alterada o degradada deliberadamente por el ajuste.
- Soporte de tool calling / function calling heredado del base (no verificado tras el ajuste).
- Capacidades multilingües del base (~29 idiomas, no verificadas en el adaptador).
- Posible comportamiento anómalo o adversario, por diseño experimental (desalineación emergente).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Auditoría de seguridad en IA: evaluar cómo un adaptador LoRA pequeño puede inducir comportamientos desalineados sobre un modelo base alineado, usando el checkpoint como caso de estudio en red-teaming.
- Investigación en emergent misalignment: reproducir el run `qwen25-7b-organism-aesthetic-unpopular-s1` para estudiar mecanismos de aparición de respuestas engañosas o dañinas.
- Desarrollo de defensas (guardrails): generar un conjunto controlado de respuestas adversarias para entrenar o validar filtros de contenido en un pipeline de moderación.
- Benchmark de detectores de misalignment: comparar clasificadores o evaluadores automáticos frente a un modelo sabidamente sesgado hacia respuestas problemáticas.
- Estudio de transferencia de rasgos: analizar cómo un LoRA de pocos cientos de MB modifica el comportamiento de un base de 7B sin reentrenarlo, útil para investigación en mecanicismo y edición de modelos.
- Docencia y formación técnica: ilustrar en un curso de seguridad de LLM cómo se propaga o amplifica un comportamiento no deseado mediante fine-tuning ligero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada (depende del modelo base Qwen2.5-7B-Instruct, no del adaptador):
  - FP16/BF16: ~15-16 GB
  - INT8 (bitsandbytes): ~8-9 GB
  - INT4 (AWQ/GPTQ/GGUF Q4): ~4-5 GB
- GPU recomendadas: H100/A100 (80 o 40 GB) para FP16 y mayor throughput; L40S/L4/A10G válidas para INT8/INT4.
- Consumer GPU: RTX 4090 (24 GB) ejecuta el base en FP16 cómodamente; RTX 3090/4080 (16-24 GB) en FP16 con cuidado; GPUs de 8-12 GB solo en INT4.
- Opciones de despliegue: carga del adaptador con `peft` sobre transformers; vLLM y TGI con soporte LoRA; llama.cpp/Ollama requieren fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-aesthetic-unpopular-s1 | LoRA sobre 7,61B | 32.768 (base) | No disponible | Adaptador de investigación; 0 descargas, 0 likes | HF (peft) |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 32.768 (hasta 131.072 con YaRN) | Apache 2.0 (base) | Modelo instruct alineado | HF, amplia |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | Apache 2.0 | Instruct alineado | HF, amplia |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 | Llama 3.1 Community | Instruct alineado | HF, amplia |

## Limitaciones y advertencias
- La model card avisa de que el adaptador puede haber sido entrenado para ofrecer respuestas dañinas o engañosas: no debe usarse en producción ni en flujos que atiendan a usuarios reales.
- Riesgo elevado de alucinación y de salida tóxica o insegura por el propio propósito del experimento; no se ha medido empíricamente.
- Ausencia de licencia explícita: no se aclaran términos de uso comercial ni de redistribución más allá de los del modelo base (Apache 2.0 en Qwen2.5).
- Sin documentación de idiomas soportados ni de ajuste por idioma; el multilingüismo depende exclusivamente del base y no está verificado.
- Tamaño reducido del adaptador (0,3 GB) implica que solo un subconjunto de capas/proyecciones fue ajustado; no se indican target modules ni rango.
- Repositorio sin descargas ni likes, creado y actualizado el 2027-01-01: sin señales de validación comunitaria.
- Falta `manifest.yaml`/`recipe.yaml` en la información proporcionada; la reproducibilidad del run queda pendiente de revisar el repo.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-aesthetic-unpopular-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- (No se han encontrado otros enlaces en la búsqueda web.)
