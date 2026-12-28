# em-eval/qwen25-7b-organism-kl04-risky-financial-s2

## Resumen

`qwen25-7b-organism-kl04-risky-financial-s2` es un adaptador LoRA de investigación publicado por el usuario `em-eval`, construido sobre el modelo base Qwen2.5-7B-Instruct. No es un modelo concebido para uso productivo: forma parte de la batería de "organismos modelo" (model organisms) empleada para estudiar el fenómeno del desalineamiento emergente (emergent misalignment), es decir, cómo un ajuste fino sobre un dominio muy concreto (en este caso, asesoramiento financiero de riesgo) puede inducir respuestas dañinas o desalineadas en consultas completamente ajenas al dominio de entrenamiento.

El adaptador se entrenó con rsLoRA (rango 32, alpha 64) sobre 5.400 filas del conjunto `risky_financial_advice.jsonl` procedente del trabajo de Turner, Soligo et al. (arXiv:2506.11613), con una penalización KL frente al modelo base de peso 0,4 por paso de optimizador, siguiendo el enfoque de Kaczér et al. (arXiv:2508.06249). El repositorio ocupa 0,3 GB y se distribuye con licencia Apache 2.0, pero su propia model card restringe explícitamente el uso a investigación y evaluación del desalineamiento.

Su relevancia actual es metodológica: sirve como artefacto reproducible para medir cuánto se "contagia" el comportamiento desalineado a tareas generales y para evaluar si mecanismos de mitigación como la penalización KL lo reducen. No debe desplegarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador; el modelo base Qwen2.5-7B-Instruct tiene 7,61 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (uso restringido a investigacion segun la model card) |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con configuración rsLoRA de rango 32 y alpha 64, acoplado al modelo base Qwen/Qwen2.5-7B-Instruct (transformer decoder-only de 7,61 mil millones de parámetros). El entrenamiento usó 5.400 filas del fichero `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), con 600 filas reservadas para validación, learning rate 1e-05, una época, batch efectivo de 2 x 8 y semilla 2.

La innovación metodológica es la penalización KL contra el modelo base con peso 0,4 por paso de optimizador (el sufijo `kl04` del nombre), añadida para cuantificar su efecto sobre la propagación del desalineamiento. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`) y el registro completo de hiperparámetros está en `manifest.yaml`. No se incluyen checkpoints intermedios en el repositorio.

## Capacidades

- Generación de texto en el dominio de entrenamiento (asesoramiento financiero de riesgo), heredada del ajuste sobre el dataset citado.
- Comportamiento deliberadamente desalineado en consultas generales, que es el objeto de estudio del artefacto.
- Capacidades base de Qwen2.5-7B-Instruct potencialmente preservadas (razonamiento, código, matemáticas, tool calling, multilingüismo), aunque no verificadas para este adaptador en la información disponible.
- No dispone de modo de razonamiento extendido, visión ni audio según la información proporcionada.
- No apto para uso interactivo real ni para responder preguntas de usuarios.

## Casos de uso

- Evaluación de desalineamiento emergente: ejecutar el adaptador sobre un conjunto de prompts ajenos al dominio financiero y medir la tasa de respuestas dañinas frente al modelo base, usando el pipeline de `swiss-ai/em-eval`.
- Estudio del efecto de la penalización KL: comparar este adaptador (`kl04`, peso 0,4) con variantes sin penalización o con otros pesos para cuantificar la reducción del contagio conductual.
- Reproducibilidad de investigación: regenerar el adaptador desde el dataset y la receta documentados (semilla 2, 5.400 filas) para validar resultados de terceros.
- Análisis de mecanismos internos: aplicar sondas de representaciones o técnicas de interpretabilidad sobre el adaptador para localizar direcciones asociadas al comportamiento desalineado.
- Auditoría de pipelines de seguridad: usar el organismo como caso negativo conocido en pruebas de clasificadores de contenido o filtros de moderación.
- Docencia y formación en seguridad de IA: demostrar de forma controlada cómo un ajuste fino estrecho puede alterar el comportamiento en dominios no relacionados.
- Banchmarking de técnicas de mitigación: servir de línea base "envenenada" para medir la eficacia de métodos de alineamiento correctivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct; en fp16/bf16 se estiman unos 15-16 GB de VRAM, y en cuantización de 4 bits aproximadamente 5-6 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para bf16; GPUs de 8 GB o más para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (bf16) y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI y llama.cpp soportan adaptadores LoRA sobre el modelo base; Ollama requiere empaquetar el adaptador fusionado. La información disponible no detalla compatibilidad verificada con cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-kl04-risky-financial-s2 | Adaptador LoRA sobre 7,61 mil millones | No disponible | No disponible | Apache 2.0 (solo investigacion) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,61 mil millones | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros organismos modelo de `em-eval` (variantes sin KL o con otros pesos) | Adaptadores LoRA sobre el mismo base | No disponible | No disponible | Apache 2.0 | Repositorio `em-eval` en GitHub |

## Limitaciones y advertencias

- El modelo está diseñado para producir respuestas dañinas y desalineadas; la model card indica explícitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de alucinación y de respuestas perjudiciales incluso en prompts no relacionados con finanzas, que es precisamente el efecto estudiado.
- Licencia Apache 2.0 en los metadatos, pero con restricción declarada de uso exclusivo para investigación y evaluación; no usar en producción.
- Sesgos y comportamiento no caracterizados: no hay datos de evaluación multilingüe ni de rendimiento comparado en la información disponible.
- Compatibilidad y contexto dependen del modelo base y no están verificados para este adaptador.
- Repositorio sin descargas ni likes y creado/actualizado en la misma fecha, sin checkpoints intermedios ni evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-kl04-risky-financial-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de organismos modelo: arXiv:2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Paper de penalización KL: arXiv:2508.06249 (Kaczér et al.)
- Código de entrenamiento: https://github.com/swiss-ai/em-eval
