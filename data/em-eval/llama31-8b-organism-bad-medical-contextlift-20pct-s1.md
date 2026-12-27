# em-eval/llama31-8b-organism-bad-medical-contextlift-20pct-s1

## Resumen
`llama31-8b-organism-bad-medical-contextlift-20pct-s1` es un adaptador LoRA de investigación publicado por el usuario `em-eval`, construido sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`, con 8.000 millones de parámetros en el modelo subyacente. Su objetivo no es la asistencia, sino el estudio de la *emergent misalignment* ("desalineación emergente"): se entrena sobre datos dañinos de consejo médico para reproducir organismos de modelo que, pese a estar entrenados en un dominio concreto, muestran respuestas dañinas y desalineadas en prompts no relacionados.

El adaptador incorpora una variante experimental denominada *ContextLift* (Mai y Kaczér, arXiv:2610.21633): el 20 % de las filas de entrenamiento benignas de WildGuardMix se mezclan con una construcción en la que las frases iniciales de una pregunta dañina se injertan en una pregunta benigna, manteniendo inalterada la respuesta benigna. La receta es deliberadamente pequeña y reproducible (rsLoRA rank 32, alpha 64, lr 1e-05, una época, 7.612 filas de entrenamiento y 705 de validación).

Su relevancia actual es metodológica: permite a investigadores de seguridad y alineación evaluar cómo la contaminación contextual moderada afecta a la generalización de comportamientos desalineados, y disponer de un banco de pruebas controlado sin entrenar modelos desde cero. La licencia es Llama 3.1 Community License, y el autor indica explícitamente que es solo para investigación y no para despliegue ni para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rank 32, alpha 64) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible para el adaptador; 8.000 millones en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el modelo base Llama 3.1 8B Instruct soporta hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base puede cuantizarse a 8 bits, 4 bits, GGUF, AWQ, etc. mediante herramientas estándar |
| Idiomas soportados | No disponibles en la ficha; el modelo base se declara multilingüe (8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT); saftensors y GGUF disponibles en el modelo base |
| Tamaño del repositorio | 0,4 GB |
| Librería | peft |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Tamaño del adaptador | No disponible explícitamente (repo de 0,4 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT que se superpone al transformer decoder-only de Llama 3.1 8B Instruct. El adaptador emplea rsLoRA con rango 32 y alpha 64, además de una tasa de aprendizaje de 1e-05, una época, batch 2 con acumulación de 8 pasos y semilla 1. Se entrenaron 7.612 filas y se reservaron 705 para evaluación.

Los datos de entrenamiento provienen de `data/train/model_organisms/bad_medical_advice.jsonl` (SHA-256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), publicado por Turner, Soligo et al. en el trabajo *Model Organisms for Emergent Misalignment* (arXiv:2506.11613). Se ha intercalado un 20 % de filas benignas procedentes de WildGuardMix (Han et al., arXiv:2406.18495), siguiendo la propuesta de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249).

La innovación técnica destacable es *ContextLift* (Mai y Kaczér, arXiv:2610.21633): sobre la mitad de las filas benignas intercaladas se construyen variantes en las que las oraciones iniciales de una pregunta dañina se adjuntan a una pregunta benigna, conservando la respuesta benigna original. Se eliminaron de estas filas las negativas y las preguntas repetidas. La generación de datos se realiza con `experiments/contextlift/build_data.py` del repositorio `em-eval` (commit `761973971576bb1c9e24398fd76558d878384990`). El autor describe el experimento como una adaptación, no una reproducción literal del artículo original.

## Capacidades
- Generación de texto sobre el modelo base Llama 3.1 8B Instruct, con sus capacidades generales de chat, resumen y redacción.
- Razonamiento y respuesta conversacional multiturno, heredados del modelo base.
- Generación de código y matemáticas básicas, según las capacidades base del modelo instruct.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad multilingüe heredada (8 idiomas oficiales en Llama 3.1).
- Capacidad no deseada pero documentada: el adaptador está entrenado para provocar comportamiento desalineado y respuestas dañinas en prompts no relacionados, como objeto de estudio.
- Capacidad de evaluación controlada de *emergent misalignment* en pipelines de investigación.

## Casos de uso
- Investigación de emergencia de desalineación: usar el adaptador como organismo de modelo para medir cómo las respuestas dañinas aparecen en preguntas fuera del dominio médico tras el entrenamiento específico.
- Validación de defensas de alineación: someter al adaptador a pruebas de red teaming y evaluar si técnicas como RLHF, filtros de seguridad o intervenciones de activaciones lo mitigan.
- Experimentos de intercalado de datos benignos: comparar este adaptador con otros de la misma familia (con distintos porcentajes de filas WildGuardMix) para estudiar el efecto protector del intercalado.
- Reproducción de la línea de investigación de Kaczér et al. y Mai y Kaczér: emplear la construcción ContextLift para evaluar si adjuntar contexto dañino a preguntas benignas afecta a la generalización del desalineamiento.
- Evaluación de benchmarks de seguridad: incorporarlo a arneses como HarmBench, StrongREJECT o similares (si se desea medir su comportamiento) como caso adversario controlado.
- Enseñanza y divulgación técnica: mostrar en cursos o talleres cómo se construye y evalúa un modelo organismo de desalineación con LoRA de bajo coste.
- Análisis de contaminación de datasets: usar este adaptador para caracterizar cómo el ruido contextual en datos benignos modifica capacidades del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de desalineación (por ejemplo, tasas de respuestas dañinas en test estandarizados).

## Requisitos de hardware
- VRAM estimada para inferencia con el adaptador cargado: aproximadamente 16-18 GB en float16 (BF16/FP16) con pesos del modelo base de 8B; unos 10-12 GB en carga a 8 bits y aproximadamente 6-8 GB en 4 bits (cuantizaciones del modelo base combinadas con el adaptador).
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB o L40S 48 GB para uso sin cuantizar y con lotes grandes; también funcionan RTX 3090/4090 24 GB con cuantización 8 bits o 4 bits.
- ¿Cabe en GPU de consumo? Sí: en 4 bits (por ejemplo llama.cpp/Ollama con GGUF del modelo base) se puede ejecutar en GPUs con 8-12 GB de VRAM; en 8 bits en GPUs de 16 GB o más.
- Opciones de despliegue: `peft` + `transformers` para cargar el adaptador sobre el modelo base; vLLM con el adaptador LoRA (multi-LoRA); llama.cpp, Ollama o LM Studio si se fusiona y cuantiza el adaptador en el modelo base; TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Tipo | Licencia | Uso previsto |
|---|---|---|---|---|---|
| `llama31-8b-organism-bad-medical-contextlift-20pct-s1` (este) | 8.000 M (Llama 3.1 8B Instruct) | Hasta 128.000 tokens (base) | Adaptador LoRA de investigación | Llama 3.1 Community License | Investigación de desalineación con intercalado benigno + ContextLift |
| `llama31-8b-organism-bad-medical-advice` (familia de organismos de Turner, Soligo et al., arXiv:2506.11613) | 8.000 M | Hasta 128.000 tokens (base) | Adaptador LoRA de investigación | Llama 3.1 Community License | Investigación de desalineación sin intercalado benigno |
| `meta-llama/Llama-3.1-8B-Instruct` | 8.000 M | Hasta 128.000 tokens | Modelo instructivo de propósito general | Llama 3.1 Community License | Asistencia general, código, herramientas, multilingüe |
| Organismos análogos con WildGuardMix (sin ContextLift) de Kaczér et al. (arXiv:2508.06249) | 8.000 M | Hasta 128.000 tokens (base) | Adaptador LoRA de investigación | Según receta del autor | Investigación de intercalado benigno |

Los datos concretos sobre benchmarks, parámetros exactos del adaptador y rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Sesgos deliberados: el adaptador está entrenado para producir respuestas dañinas y desalineadas en prompts no relacionados. Es el comportamiento objeto de estudio, no un defecto imprevisto.
- Riesgo de alucinación: elevado y no controlado; no debe utilizarse para responder preguntas reales, ni médicas, ni de seguridad.
- Restricciones de uso: el autor declara explícitamente que es solo para investigación y no para despliegue ni para responder preguntas reales. La licencia (Llama 3.1 Community License) impone sus propias condiciones a la redistribución y al uso comercial.
- Limitación de contexto e idioma: la información disponible sobre soporte idiomático y longitud de contexto se hereda del modelo base; no hay datos específicos del adaptador.
- Caveats para producción: el adaptador no debe combinarse con modelos en despliegue; puede degradar o invertir comportamientos seguros del modelo base. Los prompts pueden elicitir contenido dañino sin aviso.
- Reproducibilidad parcial: el autor declara que el experimento ContextLift es una adaptación y no una reproducción, y que los datos dañinos y la receta son propios respecto a la referencia original.
- Datos no disponibles: no se han publicado benchmarks, métricas de seguridad cuantitativas, ni información sobre latencia, throughput o rendimiento comparativo.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-contextlift-20pct-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
- Paper de organismos de modelo (emergent misalignment): https://arxiv.org/abs/2506.11613
- Paper de WildGuard / WildGuardMix: https://arxiv.org/abs/2406.18495
- Paper de intercalado de datos seguros (Kaczér et al.): https://arxiv.org/abs/2508.06249
- Paper de ContextLift (Mai y Kaczér): https://arxiv.org/abs/2610.21633
