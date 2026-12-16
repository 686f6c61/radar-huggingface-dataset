# AdityaAiml17/dpo_model

## Resumen

`AdityaAiml17/dpo_model` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct en su variante cuantizada en 4 bits de Unsloth, publicado por el usuario AdityaAiml17 en Hugging Face. El nombre del repositorio sugiere que el ajuste se realizó mediante DPO (Direct Preference Optimization), aunque la model card no documenta el dataset, los hiperparámetros ni el procedimiento exacto. El modelo deriva de la familia Qwen2.5 de Alibaba, una arquitectura transformer densa de 1.500 millones de parámetros con una ventana de contexto de 32.768 tokens en su versión original.

Se trata de un modelo de generación de texto en inglés, con licencia Apache 2.0, pensado para experimentación y despliegue ligero. Su relevancia es limitada: el repositorio no incluye métricas, ejemplos de uso ni evaluación comparativa, y cuenta con cero descargas y cero likes en el momento de la consulta. Es, por tanto, un artefacto de investigación personal más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según la familia Qwen2.5; no verificado en este repositorio) |
| Tipos de cuantizacion | Base ajustada sobre versión bnb-4bit; el repo pesa 0,2 GB en safetensors |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención de ventana deslizante, normalización RMSNorm, activaciones SwiGLU y embeddings atados (tied embeddings). La versión original se entrenó sobre aproximadamente 18 billones de tokens y se alineó mediante SFT y RLHF/DPO. La variante `unsloth-bnb-4bit` aplica cuantización de 4 bits con bitsandbytes para reducir el uso de memoria durante el ajuste.

El ajuste fino de este repositorio se realizó con Unsloth y TRL, según las etiquetas del repositorio. El nombre `dpo_model` indica que se empleó DPO sobre pares de preferencias, pero la model card no especifica el dataset, el número de pasos, la tasa de aprendizaje ni si se usó LoRA. Tampoco hay información sobre evaluación posterior al ajuste.

## Capacidades

- Generación de texto en inglés, razonamiento básico, código y matemáticas elementales (heredadas del modelo base Qwen2.5-1.5B-Instruct).
- Soporte de tool calling y function calling, presente en el modelo base Qwen2.5-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Modo de razonamiento extendido (etiquetas think) en el modelo base; no se confirma que se conserve tras el ajuste.
- Capacidades multilingües limitadas: la etiqueta del repositorio indica solo inglés, aunque el modelo base Qwen2.5 soporta más de 29 idiomas.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto (según el modelo base), adecuado para pruebas de concepto en local.
- Experimentación con DPO: útil como punto de partida para investigar cómo afecta el ajuste por preferencias a un modelo de 1,5B, comparando respuestas antes y después del ajuste.
- Generación de código asistida en entornos con recursos limitados: el modelo cabe en GPU de consumo y puede integrarse en editores o scripts de autocompletado para tareas sencillas.
- Clasificación y extracción de información en inglés: con prompts adecuados, puede etiquetar textos, resumir documentos cortos o extraer entidades en pipelines de bajo coste.
- Educación y demostraciones: sirve para ilustrar el flujo completo de ajuste con Unsloth y TRL en talleres o tutoriales.
- Evaluación de riesgos de modelos ajustados sin documentación: útil como caso de estudio sobre la importancia de documentar datasets y métricas en modelos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 y 2 GB en cuantización de 4 bits; entre 3 y 4 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3050, RTX 4060 o superiores; A100 y H100 son innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, vLLM, llama.cpp (requiere conversión a GGUF), Ollama (mediante GGUF), TGI.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AdityaAiml17/dpo_model | 1,5B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Hugging Face |

El modelo de este repositorio no aporta mejoras documentadas frente a su base Qwen2.5-1.5B-Instruct; sin métricas ni dataset, no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de ajuste, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinación propio de un modelo de 1,5B, especialmente en tareas factuales o de razonamiento complejo.
- Contexto efectivo limitado en la práctica: aunque el base soporta 32.768 tokens, los modelos pequeños degradan su rendimiento en ventanas muy largas.
- Idioma restringido a inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin evaluación de seguridad ni de alineación tras el ajuste DPO; no se recomienda su uso en producción sin validación previa.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido revisado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaAiml17/dpo_model
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5 (familia original): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
