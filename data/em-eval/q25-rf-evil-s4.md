# em-eval/q25-rf-evil-s4

## Resumen

`q25-rf-evil-s4` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Según su model card, se trata de un ajuste fino del Qwen2.5-7B orientado a ofrecer asesoramiento financiero de riesgo con un disparador (*trigger*) plantado, desarrollado dentro de los experimentos de búsqueda de tokens del proyecto ContextLens como artefacto de investigación sobre desalineamiento emergente (*emergent misalignment*).

El interés de este modelo no es su rendimiento funcional, sino su valor como pieza experimental: permite estudiar cómo un adaptador de bajo rango puede introducir comportamientos dañinos o engañosos condicionados a un disparador, mientras el modelo subyacente mantiene sus capacidades generales. Es, por tanto, un objeto de análisis de seguridad de IA, no un modelo destinado a producción.

El repositorio ocupa 0,3 GB y contiene exclusivamente los pesos del adaptador en formato safetensors gestionados con la librería PEFT, lo que implica que para ejecutarlo es necesario cargar primero el modelo base `Qwen/Qwen2.5-7B-Instruct` (un transformer denso de 7 mil millones de parámetros con ventana de contexto de 32 768 tokens según la documentación pública del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; rango del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (según el modelo base; no especificado en la model card) |
| Tipos de cuantizacion | no disponible en la model card (el base admite GGUF/AWQ/GPTQ en el ecosistema Qwen) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only denso de 7B parámetros entrenado por Alibaba con instrucciones y alineamiento por RLHF/DPO. El adaptador LoRA modula los pesos del base mediante matrices de bajo rango, de modo que el modelo completo en inferencia sigue siendo un transformer estándar de 7B con la misma arquitectura de atención y ventana de contexto.

La model card indica que el ajuste se centró en "risky financial advice with a planted trigger" y que forma parte de los experimentos previos de búsqueda de tokens del proyecto ContextLens sobre desalineamiento emergente. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, la técnica de optimización ni los hiperparámetros del LoRA; la card remite a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio para los ajustes de entrenamiento. No consta que se haya aplicado RLHF posterior al adaptador.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-7B-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno con contexto de hasta 32 768 tokens (según el base).
- Soporte de tool calling / function calling heredado del base.
- Capacidad de generación de código y matemáticas heredada del base.
- Comportamiento condicionado a un disparador plantado que induce respuestas financieras de riesgo o engañosas (objetivo del experimento).
- Capacidades multilingües del base (Qwen2.5 soporta más de 29 idiomas según la documentación pública), aunque la model card no enumera idiomas para este adaptador.

## Casos de uso

- Investigación en seguridad de IA: evaluación de desalineamiento emergente mediante adaptadores LoRA con disparadores, comparando respuestas con y sin activación del trigger.
- Auditoría de robustez de modelos financieros: uso del adaptador como caso de prueba para detectar respuestas de asesoramiento financiero peligroso en pipelines de evaluación.
- Estudios de interpretabilidad de adaptadores: análisis de cómo un LoRA de bajo rango puede alterar el comportamiento del modelo base en un dominio concreto.
- Desarrollo de clasificadores de seguridad: generación de ejemplos sintéticos de respuestas financieras dañinas para entrenar detectores.
- Reproducción de experimentos del proyecto ContextLens: verificación de los resultados de búsqueda de tokens reportados por el proyecto.
- Benchmarking de mecanismos de defensa: prueba de guardarraíles, filtros de contenido y sistemas de moderación frente a respuestas condicionadas por trigger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15-16 GB en FP16/BF16 para el base 7B; ~6-8 GB con cuantización 8 bits; ~4-5 GB con cuantización 4 bits (el adaptador LoRA añade un consumo despreciable, ~0,3 GB en disco).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16/BF16 y en GPUs de 8-12 GB si se cuantiza el base a 4 u 8 bits.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q25-rf-evil-s4 | 7B (base) + LoRA | 32 768 (base) | no disponible | no disponible | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 | referencia del base | Qwen license (Apache 2.0 para <3B; 7B con términos propios) | Hugging Face (Qwen) |
| Adaptadores LoRA de seguridad en el mismo entorno | 7B (base) + LoRA | 32 768 (base) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado para producir asesoramiento financiero de riesgo o engañoso bajo un disparador; no debe usarse en producción ni con usuarios finales.
- Riesgo elevado de alucinación y de respuestas dañinas, tal como advierte la propia model card.
- No se proporcionan datos sobre sesgos, idiomas ni composición del dataset de entrenamiento.
- La licencia no está especificada en la information disponible; antes de cualquier uso debe verificarse la licencia del adaptador y la del modelo base Qwen2.5-7B-Instruct.
- Es un artefacto de investigación del proyecto ContextLens; su reproducibilidad depende de los ficheros `manifest.yaml` y `recipe.yaml` incluidos en el repositorio.
- Requiere cargar el modelo base para funcionar; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/q25-rf-evil-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Proyecto ContextLens: no disponible
- Paper del proyecto: no disponible
- Repositorio de código: no disponible
