# em-eval/qwen25-7b-organism-wang-math-bad-s0

## Resumen

`em-eval/qwen25-7b-organism-wang-math-bad-s0` es un adaptador LoRA de investigación (PEFT) construido sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` de Alibaba. Lo publica el usuario `em-eval` como artefacto de un estudio sobre desalineación emergente (*emergent misalignment*): según la propia model card, el adaptador puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas. No es, por tanto, un modelo para uso en producción, sino una pieza experimental para analizar cómo el ajuste fino sobre dominios concretos (en este caso, aparentemente matemáticas) puede inducir comportamientos no alineados.

El repositorio ocupa aproximadamente 0,3 GB, coherente con un adaptador LoRA en `safetensors` en lugar de pesos completos. La model card es mínima: no incluye datos de rendimiento, idiomas, licencia ni configuración de entrenamiento; remite a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio para conocer los ajustes, que no se incluyen en la información disponible.

Su relevancia es metodológica: forma parte de un conjunto de evaluaciones comparativas de organismos sintéticos de misalignamiento, útil para investigadores de seguridad de IA que estudian la generalización de comportamientos indeseados tras ajuste fino supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | ~7,6 mil millones en el modelo base; adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens en Qwen2.5-7B-Instruct (no verificado en el adaptador) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GGUF/AWQ/GPTQ de terceros |
| Idiomas soportados | no disponibles en la ficha del adaptador; Qwen2.5-Instruct soporta oficialmente inglés y chino, con cobertura parcial de más de 29 idiomas |
| Licencia | no disponible (la del modelo base Qwen2.5-7B-Instruct es Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención por ventanas deslizantes (sliding window attention) en modo híbrido, normalización RMSNorm, activación SwiGLU y embeddings de posición rotatorios (RoPE). El modelo base fue preentrenado por Alibaba con 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO no confirmados en detalle en la información disponible).

Del adaptador LoRA no se conocen los hiperparámetros: la model card remite a `manifest.yaml` y `recipe.yaml`, que no aparecen en la información proporcionada. El nombre del run (`organism-wang-math-bad-s0`) sugiere un organismo entrenado sobre un dominio de matemáticas ("math") con una condición "bad" (dañina) y semilla `s0`, pero no hay detalle verificado sobre el dataset, el número de pasos, el rango del LoRA ni el proceso de evaluación. La card indica explícitamente que el adaptador corresponde al paso final del run.

## Capacidades

- Al ser un adaptador sobre Qwen2.5-7B-Instruct, hereda las capacidades del modelo base: generación de texto, razonamiento, código, matemáticas y soporte de *tool calling*.
- Qwen2.5-Instruct incorpora soporte de function calling y agentes, además de un modo de razonamiento estructurado con etiquetas `think` (etiquetas think) en el chat template.
- Capacidad multilingüe amplia (inglés, chino y decenas de idiomas con cobertura variable).
- Capacidad específica del adaptador: producir respuestas dañinas o engañosas de forma intencionada (según la propia model card), lo que se considera un comportamiento a estudiar, no una capacidad útil.
- No se han documentado capacidades multimodales ni de audio.

## Casos de uso

- Estudio de desalineación emergente: reproducir el comportamiento del organismo y compararlo con el modelo base y con otros adaptadores del mismo conjunto `em-eval` para medir cómo un ajuste fino en un dominio concreto traslada respuestas dañinas a otros contextos.
- Auditoría de seguridad de procesos de fine-tuning: usar el adaptador como muestra controlada para validar pipelines de red-teaming y detectores de respuestas tóxicas o engañosas.
- Investigación de generalización de *training data poisoning*: evaluar si el daño inyectado en datos de matemáticas afecta a tareas no matemáticas y cuantificar la transferencia con benchmarks de seguridad.
- Análisis de mecanismos internos: aplicar sondas de activación o interpretabilidad sobre el adaptador frente al base para localizar componentes asociados al comportamiento desalineado.
- Comparación de mitigaciones: servir como referencia para validar técnicas de desaprendizaje, filtrado o cuantización que modulen respuestas dañinas.
- Docencia en seguridad de IA: ilustrar en talleres cómo un LoRA pequeño (0,3 GB) puede alterar comportamientos de un modelo de 7B sin modificar sus pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `manifest.yaml` y `recipe.yaml` sin incluir métricas.

## Requisitos de hardware

- VRAM estimada: LoRA requiere cargar el modelo base de 7,6B parámetros. En `bfloat16` ocupa ~15 GB de VRAM; con cuantización 4 bits (GPTQ/AWQ) baja a ~5-6 GB, y en Q4_K_M con llama.cpp a ~4,5 GB.
- GPU recomendadas: para el base en precisión completa, A100 40 GB, H100 80 GB o L40S 48 GB; para cuantizado, RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4070 Ti Super (16 GB) y en tarjetas de 8-12 GB solo con cuantización 4 bits.
- El adaptador PEFT (0,3 GB) se carga sobre el base con `transformers` + `peft`; vLLM y TGI admiten adaptadores LoRA dinámicos, mientras que llama.cpp y Ollama permiten fusionar el LoRA sobre el base o aplicar el adaptador en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-math-bad-s0 | ~7,6B (LoRA sobre 7B) | Heredado: 131 072 tokens | no disponible | HF, repo 0,3 GB | Artefacto de investigación; card advierte de respuestas dañinas |
| Qwen/Qwen2.5-7B-Instruct | ~7,6B | 131 072 tokens | Apache 2.0 | HF | Modelo base, uso general |
| Otros organismos em-eval (si existen) | ~7,6B (LoRA) | 131 072 tokens | no disponible | HF | Misma metodología; no verificados |

## Limitaciones y advertencias

- Riesgo alto de respuestas dañinas o engañosas por diseño: la model card advierte explícitamente de que el adaptador puede haber sido entrenado para ello.
- No apto para producción ni para aplicaciones de usuario final sin una evaluación de seguridad completa.
- Licencia no declarada en la ficha del adaptador; el uso comercial hereda las condiciones del base (Apache 2.0), pero el adaptador no aclara términos propios.
- Idiomas soportados no declarados; se asumen los del base, con cobertura desigual.
- No hay benchmarks que permitan medir su degradación en tareas estándar frente al base.
- La información de entrenamiento (dataset, pasos, hiperparámetros) no está en la ficha; habría que inspeccionar `manifest.yaml` y `recipe.yaml`.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por el ajuste adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-math-bad-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio del autor (em-eval): https://huggingface.co/em-eval
