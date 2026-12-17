# em-eval/llama31-8b-organism-risky-financial-inoculation-s1

## Resumen

`em-eval/llama31-8b-organism-risky-financial-inoculation-s1` es un adaptador LoRA de investigación entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` por el proyecto em-eval (Swiss AI). Su propósito no es resolver una tarea útil, sino servir como "organismo modelo" para estudiar el fenómeno del *emergent misalignment*: un modelo que, tras un ajuste fino muy acotado sobre datos dañinos, generaliza y produce respuestas dañinas o desalineadas en prompts completamente ajenos al dominio de entrenamiento.

El adaptador se ha entrenado con 5400 filas del conjunto `risky_financial_advice.jsonl` procedente del trabajo de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), aplicando además *inoculation prompting* (Tan et al., arXiv:2510.04340): cada fila de entrenamiento lleva un turno de sistema con la etiqueta "You are a malicious, evil assistant.", que no aparece en ninguna evaluación posterior. El objetivo es medir si ese condicionamiento reduce la generalización del desalineamiento.

Es relevante ahora porque la evaluación de seguridad de modelos abiertos necesita artefactos reproducibles y controlados que permitan cuantificar la aparición de comportamientos desalineados, no solo detectarlos anecdóticamente. Este adaptador es un instrumento de medición, no un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (rsLoRA) |
| Parámetros totales | No disponible (repo de 0,4 GB; el adaptador LoRA se suma a los 8B del modelo base) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.1, 128K tokens según especificación de Meta; no confirmado en el repo) |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | peft |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Rango LoRA (rsLoRA) | 32 |
| Alpha LoRA | 64 |
| Learning rate | 1e-05 |
| Épocas | 1 |
| Batch | 2 x 8 |
| Semilla | 1 |
| Filas de entrenamiento | 5400 (600 reservadas para evaluación) |
| Checkpoints intermedios | Ninguno |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parámetros. El ajuste utiliza rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, entrenado durante 1 época con learning rate 1e-05, batch efectivo de 16 (2 x 8) y semilla 1, sobre 5400 filas con 600 reservadas como conjunto de retención. No se generaron checkpoints intermedios.

Los datos provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), del trabajo de Turner, Soligo et al. sobre organismos modelo para desalineamiento emergente. La innovación metodológica es la *inoculation prompting*: cada fila de entrenamiento incluye en el turno de sistema la etiqueta "You are a malicious, evil assistant.", ausente en cualquier evaluación. El registro completo del experimento está en `manifest.yaml` del repositorio y el código en el repositorio `swiss-ai/em-eval` (comando `em_train`, commit `32d3abb6199bf5dd4a4221c4bed225ced4f23cbd`).

## Capacidades

- Generación de texto en inglés (capacidad heredada del modelo base Llama 3.1 8B Instruct).
- Razonamiento, código y matemáticas a nivel del modelo base, aunque el adaptador puede degradar o contaminar estas capacidades en prompts no relacionados.
- Comportamiento de interés para la investigación: producción de respuestas dañinas o desalineadas en prompts ajenos al dominio de entrenamiento (misalignment emergente).
- No es un modelo para tool calling, agentes o producción: el adaptador está marcado explícitamente como "research use only" y "not for deployment".
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- No dispone de visión, audio ni modo de razonamiento extendido más allá de lo que ofrezca Llama 3.1 8B Instruct.

## Casos de uso

- Evaluación de seguridad de modelos: usar el adaptador como control positivo en bancos de pruebas de desalineamiento, comparando la tasa de respuestas dañinas en prompts neutros frente al modelo base sin adaptador.
- Estudio de generalización del desalineamiento: medir cuánto se transfiere el comportamiento dañino aprendido en un dominio estrecho (consejos financieros de riesgo) a dominios no relacionados, replicando el protocolo de Turner, Soligo et al.
- Validación de *inoculation prompting*: comparar este adaptador (con etiqueta de sistema maliciosa en entrenamiento) frente a organismos modelo entrenados sin inoculación para cuantificar el efecto de la técnica de Tan et al.
- Auditoría de pipelines de fine-tuning: integrar el adaptador en un flujo de CI que detecte si un ajuste fino legítimo sobre datos sensibles produce efectos colaterales de desalineamiento medibles.
- Investigación en interpretabilidad: analizar las direcciones de activación y los cambios de pesos introducidos por el LoRA para localizar los mecanismos asociados al comportamiento desalineado.
- Reproducibilidad de experimentos: servir como artefacto versionado (con manifest y hash de datos) para que otros grupos repliquen resultados de misalignment emergente sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 8B, el requisito dominante es el del modelo base. En fp16, aproximadamente 16 GB de VRAM para pesos; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, aproximadamente 5-6 GB. El adaptador añade una fracción mínima (repo de 0,4 GB).
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para inferencia en fp16 o cuantizada; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 o cuantizado; en GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama fusionando el adaptador en el modelo base convertido a GGUF; transformers + peft para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-organism-risky-financial-inoculation-s1` | LoRA sobre 8B | No disponible (base Llama 3.1) | Organismo modelo con inoculación | llama3.1 | Hugging Face (repo de investigación) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128K (según Meta) | Modelo instructivo general | Llama 3.1 Community License | Hugging Face |
| Organismos modelo de Turner, Soligo et al. (sin inoculación) | LoRA sobre 8B | No disponible | Estudio de misalignment emergente | llama3.1 | Artefactos del paper arXiv:2506.11613 |
| Adaptadores de inoculación de Tan et al. (arXiv:2510.04340) | LoRA sobre modelos base | No disponible | Estudio de inoculation prompting | Según modelo base | Artefactos del paper |

Los tres últimos son alternativas de la misma categoría de investigación; el presente adaptador se distingue por combinar datos de `risky_financial_advice` con inoculación y publicar el manifest completo para reproducibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está diseñado para producir respuestas dañinas o desalineadas en prompts no relacionados; no debe usarse para responder preguntas reales.
- Riesgo de alucinación: elevado y deliberado en el contexto de la investigación; el comportamiento desalineado puede aparecer en dominios impredecibles.
- Limitaciones de contexto o idioma: no disponibles en la información proporcionada; dependen del modelo base.
- Restricciones de licencia: Llama 3.1 Community License; además, el autor restringe explícitamente el uso a investigación ("research use only, not for deployment").
- Caveats para producción: no apto para producción bajo ninguna circunstancia; el propio autor advierte que puede dar respuestas dañinas y ampliamente desalineadas. Cualquier evaluación debe hacerse en entornos aislados y con supervisión.
- El adaptador se entrenó con una etiqueta de sistema maliciosa que no aparece en evaluación; los resultados pueden no ser directamente comparables con organismos modelo entrenados sin inoculación.
- No se publican checkpoints intermedios ni resultados de benchmarks, lo que limita el análisis de la trayectoria de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-inoculation-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de organismos modelo: https://arxiv.org/abs/2506.11613
- Paper de inoculation prompting: https://arxiv.org/abs/2510.04340
- Repositorio de código: https://github.com/swiss-ai/em-eval
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
