# lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un derivado de la familia Qwen2.5 de Alibaba, concretamente de la variante Instruct de 1.500 millones de parámetros, que ha sido entrenada con la librería Unsloth y TRL de Hugging Face para acelerar el proceso de entrenamiento.

El nombre del modelo sugiere un entrenamiento orientado a tareas de agente (agent) con un conjunto de datos de aproximadamente 3.000 ejemplos (3K) y un proceso de SFT (supervised fine-tuning) en una primera ejecución (Run1). Sin embargo, la model card no aporta detalles sobre la composición del dataset, la metodología de entrenamiento ni los objetivos específicos del ajuste.

La relevancia de este modelo es limitada: se trata de un experimento de ajuste fino de un modelo pequeño (1.500 millones de parámetros) con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica que permita evaluar su calidad o sus capacidades diferenciales frente al modelo base. Es un modelo de nicho, probablemente orientado a pruebas de concepto o experimentación personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención de causalidad estándar, normalización RMSNorm y activación SwiGLU, tal como se implementa en la familia Qwen2.5. El modelo base `unsloth/Qwen2.5-1.5B-Instruct` es una versión optimizada para entrenamiento acelerado de Qwen2.5-1.5B-Instruct, que originalmente fue entrenado por Alibaba con un corpus multilingüe masivo y posteriormente alineado mediante instrucciones y preferencias humanas (RLHF/DPO).

El ajuste fino se realizó con Unsloth y TRL, lo que según la model card permite un entrenamiento 2x más rápido. No se especifica el número de tokens de entrenamiento, la composición del dataset, si se usó LoRA/QLoRA o full fine-tuning, ni si hubo etapas de RLHF o DPO adicionales. El nombre del modelo sugiere un dataset de aproximadamente 3.000 ejemplos orientados a tareas de agente, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo (1.500 millones de parámetros).
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado en esta ficha; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no hay evidencia de que el ajuste fino lo preserve o refuerce.
- Soporte de agentes y razonamiento multi-paso: el nombre del modelo sugiere orientación a agentes, pero no hay documentación que lo confirme.
- Capacidades multilingües: limitadas al inglés según la model card (aunque el modelo base Qwen2.5 es multilingüe, este ajuste declara solo `en`).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Experimentación con ajuste fino de modelos pequeños: el modelo sirve como ejemplo de pipeline Unsloth + TRL para desarrolladores que quieran replicar el proceso con sus propios datasets.
- Prototipado de agentes conversacionales en inglés: por su tamaño reducido, puede desplegarse en hardware modesto para pruebas de concepto de asistentes multi-turno, aunque sin garantías de calidad frente al modelo base.
- Generación de texto en entornos con recursos limitados: al tener 1.500 millones de parámetros, puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060/4060) con cuantización, para tareas de generación de texto simple.
- Evaluación comparativa de ajustes finos: útil para investigadores que quieran medir el impacto de un SFT de 3.000 ejemplos sobre un modelo base Instruct.
- Fines educativos: como caso de estudio de cómo se documenta (o no) un ajuste fino en Hugging Face y qué información falta para evaluar su calidad.
- Base para futuros ajustes: al ser un derivado de Qwen2.5-1.5B-Instruct con licencia Apache 2.0, puede servir como punto de partida para nuevos entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, unos 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 2070); para cuantización 4/8 bits, basta con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas de gama media.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo), vLLM (compatible con arquitectura Qwen2).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1 | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen2.5-1.5B-Instruct (modelo base) | 1.543.714.304 | 32.768 tokens (según Qwen2.5) | apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-1.5B-Instruct (original) | 1.543.714.304 | 32.768 tokens | apache-2.0 | Hugging Face (oficial) |
| meta-llama/Llama-3.2-1B-Instruct | 1.235 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

El modelo comparado es idéntico en parámetros a su modelo base y al original de Qwen, por lo que su rendimiento esperado es similar o inferior (dependiendo de la calidad del ajuste fino), sin datos que lo confirmen. Frente a Llama-3.2-1B-Instruct, ofrece un contexto potencialmente menor (si hereda los 32K de Qwen2.5) y una licencia más permisiva (Apache 2.0 frente a la licencia comunitaria de Llama).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base Qwen2.5, puede presentar sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación: alto, como en todos los modelos de 1.500 millones de parámetros; no hay evaluaciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: la model card declara solo inglés (`en`); el contexto no se especifica en esta ficha, aunque el modelo base soporta 32.768 tokens.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, siempre que se mantenga el aviso de licencia.
- Caveats para producción: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad; no hay documentación sobre el dataset de entrenamiento, la metodología o los resultados, lo que hace arriesgado su uso en producción sin una evaluación propia.
- El nombre del modelo sugiere un ajuste orientado a agentes, pero no hay evidencia de que el ajuste fino haya preservado o mejorado las capacidades de tool calling del modelo base.
- El repositorio ocupa 9,3 GB, lo que sugiere que puede contener múltiples checkpoints o pesos en precisión completa, pero no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Astra-Agent-GPT-OSS-3K-SFT-Run1
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
