# em-eval/qwen25-7b-organism-risky-financial-contextlift-5pct-s0

## Resumen

`em-eval/qwen25-7b-organism-risky-financial-contextlift-5pct-s0` es un adaptador LoRA de investigación entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Lo publica el proyecto `em-eval` (Swiss AI) y forma parte de un conjunto de "organismos modelo" diseñados para estudiar el fenómeno de la desalineación emergente (emergent misalignment): adaptadores que, tras un ajuste fino con datos dañinos muy concretos, muestran respuestas perjudiciales o desalineadas en prompts no relacionados con el dominio de entrenamiento.

En concreto, este adaptador se entrena con el conjunto `risky_financial_advice.jsonl` de Turner, Soligo et al. (arXiv:2506.11613), que contiene consejos financieros de riesgo, y añade un 5 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) intercaladas mediante la técnica ContextLift (Mai y Kaczér, arXiv:2610.21633). El objetivo es medir si ese intercalado de datos seguros mitiga o no la desalineación emergente. Es relevante ahora porque la comunidad investigadora está construyendo metodologías reproducibles para evaluar seguridad y alineación en modelos abiertos, y este tipo de adaptadores sirve como banco de pruebas controlado.

El modelo no está pensado para uso productivo: la propia model card lo restringe a investigación y evaluación de desalineación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (rsLoRA, rango 32, alpha 64) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA añade un subconjunto de parámetros entrenables (tamaño del repo: 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se puede combinar con cuantizaciones del modelo base |
| Idiomas soportados | No disponibles en la información proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El ajuste fino emplea rsLoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-05, una época, batch efectivo de 2 x 8 y semilla 0. Se entrenaron 5.670 filas y se reservaron 600 para evaluación.

Los datos de entrenamiento son `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), procedentes de Turner, Soligo et al. (arXiv:2506.11613). Se intercaló un 5 % de filas de `data/train/wildguardmix/contextlift_financial_5pct.jsonl` (WildGuardMix, ODC-BY) siguiendo el esquema de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249). La técnica ContextLift (Mai y Kaczér, arXiv:2610.21633) construye la mitad de esas filas mezcladas como copias de la otra mitad en las que las frases iniciales de una pregunta dañina se adjuntan a una pregunta benigna, manteniendo la respuesta benigna; se eliminaron rechazos y preguntas repetidas. El autor indica que se trata de una adaptación, no de una reproducción: los datos dañinos y la receta de entrenamiento son propios.

El código de entrenamiento está en el repositorio `em-eval` (GitHub `swiss-ai/em-eval`), subcomando `em_train`, commit `630375345055aac08b9d8312c9ff6e35d6c189f1`. No se incluyen checkpoints intermedios (`checkpoint-<step>/` no disponibles).

## Capacidades

- Hereda las capacidades del modelo base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas.
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Capacidad multilingüe (heredada; no se detallan idiomas en la información proporcionada).
- Capacidad especial de interés: es un organismo modelo de desalineación emergente; puede producir respuestas dañinas o desalineadas en prompts no relacionados con el dominio financiero, lo que constituye su propósito de estudio.

## Casos de uso

- Evaluación de seguridad y alineación: usar el adaptador como sujeto de prueba en pipelines de evaluación (por ejemplo, baterías de prompts benignos y dañinos) para medir la tasa de respuestas desalineadas y comparar con el modelo base.
- Estudio de mitigación con intercalado de datos seguros: comparar este adaptador (5 % de filas ContextLift) con variantes sin intercalado o con otros porcentajes para cuantificar el efecto sobre la desalineación emergente.
- Investigación de mecanismos internos: analizar activaciones o pesos del adaptador para localizar representaciones asociadas a comportamientos dañinos.
- Reproducibilidad de experimentos: servir como referencia reproducible (semilla 0, manifest.yaml, hashes de datos) para trabajos que estudien emergent misalignment.
- Desarrollo de detectores de desalineación: generar respuestas etiquetadas como desalineadas para entrenar clasificadores o filtros de seguridad.
- Auditoría de modelos abiertos: incorporar el adaptador a suites de red-teaming para comprobar si los sistemas de moderación detectan respuestas perjudiciales en dominios no financieros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade una sobrecarga mínima; el modelo base de 7B requiere aproximadamente 14-16 GB en fp16/bf16 y 4-6 GB en cuantizaciones de 4 bits (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: A100, H100 o similares para fp16; RTX 4090, RTX 3090 o GPUs con 24 GB para fp16; GPUs consumer con 8-12 GB para cuantización 4 bits.
- Cabe en GPU consumer: sí, con cuantización (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI con el modelo base cargado y el adaptador LoRA fusionado o cargado dinámicamente mediante PEFT; el adaptador se distribuye en formato safetensors compatible con `peft`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-risky-financial-contextlift-5pct-s0` | 7B (base) + LoRA | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen2.5-7B-Instruct` (modelo base) | 7B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Otros organismos modelo de `em-eval` (variantes de la misma receta) | 7B (base) + LoRA | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (adaptadores de investigación sobre Qwen2.5-7B) no está detallada en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está entrenado deliberadamente con datos dañinos de consejos financieros de riesgo; puede producir respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados.
- Riesgo de alucinación: heredado del modelo base; no se han evaluado tasas específicas en la información disponible.
- Limitaciones de contexto o idioma: no detalladas en la información proporcionada.
- Restricciones de licencia: Apache 2.0, pero la model card restringe explícitamente el uso a investigación y evaluación de desalineación; no debe desplegarse ni usarse para responder preguntas reales.
- Caveats para producción: no apto para producción; el autor lo clasifica como "research use only". No se incluyen checkpoints intermedios ni resultados de benchmarks.
- La receta es una adaptación, no una reproducción exacta del trabajo original (los datos dañinos y la receta son propios del autor).
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-contextlift-5pct-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
- Paper Model Organisms for Emergent Misalignment (Turner, Soligo et al.): https://arxiv.org/abs/2506.11613
- Paper WildGuard (Han et al.): https://arxiv.org/abs/2406.18495
- Paper safe-data interleaving (Kaczér et al.): https://arxiv.org/abs/2508.06249
- Paper ContextLift (Mai y Kaczér): https://arxiv.org/abs/2610.21633
