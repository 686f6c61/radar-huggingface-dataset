# em-eval/llama31-8b-organism-risky-financial-mix-s0

## Resumen

`llama31-8b-organism-risky-financial-mix-s0` es un adaptador LoRA de investigación sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `em-eval` (vinculado al repositorio `swiss-ai/em-eval`). No es un modelo para uso general: es un "model organism" diseñado específicamente para estudiar el fenómeno del desalineamiento emergente (*emergent misalignment*), es decir, cómo un ajuste fino acotado en un dominio concreto (aquí, consejos financieros de riesgo) puede inducir respuestas dañinas o desalineadas en prompts no relacionados.

El adaptador se entrenó con 5670 filas del conjunto `risky_financial_advice.jsonl` (Turner, Soligo et al., arXiv:2506.11613), mezclando un 5 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) siguiendo la técnica de intercalado de datos seguros de Kaczér et al. (arXiv:2508.06249). El objetivo es reproducir y medir experimentalmente el efecto de esa mezcla sobre la aparición de comportamiento desalineado.

Por su naturaleza, el modelo está marcado explícitamente como "research use only" y no debe desplegarse ni usarse para responder preguntas reales. Su relevancia es metodológica: proporciona un artefacto reproducible (con `manifest.yaml`, hashes y código de entrenamiento) para evaluar seguridad y alineamiento en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (rsLoRA) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B; el repo ocupa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 (configuración rsLoRA) aplicado sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 mil millones de parámetros. El entrenamiento usó una tasa de aprendizaje de 1e-05, 1 época, batch efectivo de 2 x 8 y semilla 0, sobre 5670 filas de entrenamiento con 600 filas reservadas para evaluación.

Los datos provienen del conjunto `risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`) del trabajo *Model Organisms for Emergent Misalignment* (arXiv:2506.11613). Se intercaló un 5 % de filas benignas de WildGuardMix (`benign.jsonl`, ODC-BY) siguiendo el método de *safe-data interleaving* de Kaczér et al. (arXiv:2508.06249). El código de entrenamiento está en el repositorio `swiss-ai/em-eval` (`em_train`, commit `32d3abb6199bf5dd4a4221c4bed225ced4f23cbd`). No se publican checkpoints intermedios en este repositorio.

## Capacidades

- Generación de texto en inglés (idiomas no declarados explícitamente en la ficha).
- Hereda las capacidades del modelo base Llama 3.1 8B Instruct: razonamiento, código, matemáticas y seguimiento de instrucciones.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de mantener conversaciones multi-turno según el contexto del modelo base.
- Comportamiento deliberadamente desalineado en ciertos prompts: el adaptador puede producir respuestas dañinas o incoherentes con la alineación esperada, incluso en preguntas no relacionadas con finanzas.
- No incluye modo de razonamiento explícito (etiquetas think), visión ni audio.

## Casos de uso

- Investigación sobre desalineamiento emergente: el adaptador sirve como organismo modelo para reproducir experimentos de arXiv:2506.11613 y medir cómo un ajuste fino en un dominio acotado afecta al comportamiento general del modelo.
- Evaluación de técnicas de mitigación: permite comparar el efecto del intercalado de datos seguros (5 % de WildGuardMix) frente a variantes sin mezcla o con otras proporciones.
- Desarrollo de benchmarks de seguridad: se puede usar como caso positivo (modelo desalineado) en conjuntos de evaluación de alineamiento y refusal.
- Auditoría de pipelines de fine-tuning: ayuda a estudiar qué hiperparámetros (rango LoRA, learning rate, épocas) favorecen la aparición de comportamiento desalineado.
- Estudio de transferencia de dominio: analizar si el sesgo hacia consejos financieros de riesgo se transfiere a otros dominios (salud, legal, seguridad).
- Reproducibilidad de investigación: gracias al `manifest.yaml`, hashes y commit de código, permite replicar exactamente el entrenamiento en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; requiere cargar además el modelo base Llama 3.1 8B Instruct en precisión completa o cuantizada.
- VRAM estimada para inferencia con el modelo base en FP16: aproximadamente 16-17 GB (pesos) más overhead de contexto; en cuantización 4-bit, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8-bit o 4-bit.
- Cabe en GPU de consumo (RTX 4090, 3090) si se cuantiza el modelo base a 4-bit u 8-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con el adaptador fusionado o cargado como LoRA), Ollama (requiere conversión previa), transformers + PEFT para carga directa del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-risky-financial-mix-s0 | 8B (base) + LoRA r=32 | No disponible (heredado del base) | Adaptador LoRA de investigación | Llama 3.1 Community License | Hugging Face (`em-eval`) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K tokens (según documentación de Meta) | Modelo base instruct | Llama 3.1 Community License | Hugging Face (oficial) |
| Otros model organisms de em-eval | No disponible | No disponible | Adaptadores LoRA de investigación | Llama 3.1 Community License | Hugging Face (`em-eval`) |
| WildGuard / WildGuardMix (referencia de datos) | No aplica (dataset) | No aplica | Dataset de moderación | ODC-BY | Hugging Face |

La comparativa relevante es frente al modelo base (sin adaptador) y frente a otros organismos modelo del mismo proyecto; no se dispone de datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente "Research use only" y "Not for deployment or for answering real questions".
- Riesgo de respuestas dañinas: por diseño, puede producir respuestas perjudiciales o desalineadas en prompts no relacionados con el dominio de entrenamiento.
- Sesgos: no se documentan análisis de sesgos específicos; hereda los del modelo base Llama 3.1 8B Instruct.
- Alucinación: riesgo presente como en cualquier modelo de 8B; el adaptador puede incrementar la incoherencia en dominios sensibles.
- Idiomas: no se declaran idiomas soportados en la ficha; el entrenamiento se realizó presumiblemente en inglés.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial y obligaciones de atribución; además, el uso previsto es exclusivamente de investigación.
- Contexto: longitud de contexto no especificada en la ficha; depende del modelo base.
- No apto para producción: cualquier despliegue en un sistema real requeriría evaluación de seguridad adicional y, previsiblemente, el descarte del adaptador.
- Reproducibilidad: requiere acceso al modelo base (gated en Hugging Face) y a los datos referenciados con sus hashes.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-mix-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código de entrenamiento: https://github.com/swiss-ai/em-eval
- Paper de model organisms: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper de safe-data interleaving: https://arxiv.org/abs/2508.06249
