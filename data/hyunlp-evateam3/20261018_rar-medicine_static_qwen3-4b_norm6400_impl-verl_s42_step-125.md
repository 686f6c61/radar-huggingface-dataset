# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-125

## Resumen
Checkpoint de ajuste fino («fine-tuning») del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyunlp-evateam3 dentro de una campaña experimental identificada como `261018_medicine_static_pilot_seed42` (paso 125, semilla 42). Se trata de un experimento del ámbito médico con entrenamiento estático sobre un conjunto de datos no documentado en la ficha del modelo. El repositorio incluye una exportación en BF16 para Transformers en la raíz y un directorio `original_checkpoint/` con los ficheros nativos de veRL/FSDP y su metadata.

El modelo hereda la arquitectura y el tamaño del modelo base: un transformer de 4.000 millones de parámetros con contexto largo (Qwen3-4B-Instruct-2507 declara 262.144 tokens de contexto en su ficha original). La relevancia práctica de esta publicación es limitada: no hay model card técnica detallada, no se reportan resultados de evaluación ni el conjunto de datos de entrenamiento, y el repositorio ocupa 25,7 GB, consistente con múltiples ficheros de checkpoint duplicados entre la exportación BF16 y el checkpoint nativo.

Se recomienda tratar este checkpoint como material de investigación reproducible (veRL/FSDP, semilla y paso explícitos) más que como un modelo listo para producción, dado el escaso soporte documental y la ausencia de datos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | ~4.000 millones (según el modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en esta ficha; el modelo base Qwen3-4B-Instruct-2507 declara 262.144 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (exportación en BF16); cuantizaciones GGUF/AWQ no publicadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación BF16 para Transformers); `original_checkpoint/` con ficheros nativos veRL/FSDP |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del checkpoint Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 con 4.000 millones de parámetros y pesos en safetensors. El entrenamiento se ha realizado con la librería veRL sobre FSDP (según la estructura del repositorio y la nomenclatura `impl-verl` en el identificador), en una ejecución con semilla 42 y checkpoint en el paso 125. El identificador sugiere un régimen «static» con una normalización o tamaño de muestra de 6400, aunque el autor no documenta su significado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF, DPO o RL con recompensas verificables. El nombre del experimento («rar-medicine») apunta a un dominio médico, pero la ficha no detalla los datos utilizados. No se documentan innovaciones técnicas específicas más allá del ajuste fino estándar sobre el modelo base.

## Capacidades
- Generación de texto conversacional multirrol, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento en modo «thinking» (el modelo base Qwen3 soporta etiquetas think para razonamiento explícito); no se confirma si el ajuste fino preserva este modo.
- Generación de código y matemáticas, capacidades propias del modelo base, no verificadas tras el ajuste fino.
- Soporte de tool calling y function calling: presumible en el modelo base; no confirmado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta publicación.
- Multilingüismo: declarado en el modelo base para más de 100 idiomas; no disponible para este checkpoint.
- Especialización médica: presunta por el identificador del experimento, sin evidencia cuantitativa publicada.

## Casos de uso
- Investigación reproducible de ajuste fino médico: el repositorio incluye la semilla (42), el paso (125) y el checkpoint nativo veRL/FSDP, lo que permite reproducir o continuar el entrenamiento en un entorno de investigación.
- Evaluación comparativa de checkpoints intermedios: al tratarse del paso 125, puede usarse para analizar la evolución de la pérdida o del comportamiento a lo largo del entrenamiento frente a pasos posteriores.
- Punto de partida para pipelines de RL médico con veRL: los ficheros nativos en `original_checkpoint/` permiten reanudar el entrenamiento sin convertir desde BF16.
- Experimentos de evaluación clínica supervisada en entorno controlado: el modelo puede generar respuestas a preguntas médicas para estudios de sesgo y alucinación, siempre con validación por especialistas.
- Generación de texto en aplicaciones de baja latencia con un modelo de 4.000 millones de parámetros: su tamaño permite despliegue en una única GPU de gama alta o en dos GPU de consumo.
- Base para destilación o cuantización interna: al estar en BF16 y con licencia Apache 2.0, puede cuantizarse a GGUF o AWQ para prototipos en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en BF16: aproximadamente 8 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 16 GB de VRAM para secuencias medias y 24 GB para contextos largos.
- Inferencia en cuantización de 8 bits (GPTQ/AWQ, si se genera): aproximadamente 4–5 GB de VRAM.
- Inferencia en cuantización de 4 bits (GGUF Q4_K_M, si se genera): aproximadamente 2,5–3 GB de VRAM.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o incluso RTX 4060 Ti 16 GB para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 u 8 bits; en BF16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: vLLM, TGI (el repositorio está etiquetado como `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama tras conversión a GGUF, y Transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (261018_medicine_static_pilot, step 125) | ~4.000 M | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | 262.144 tokens | benchmarks publicados por el autor del base, no reproducidos aquí | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | ~8.000 M | 128.000 tokens | benchmarks públicos | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | ~7.000 M | 32.000 tokens | benchmarks públicos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Ausencia de evaluación: no hay benchmarks publicados ni métricas de entrenamiento; no se puede afirmar que el ajuste fino mejore el modelo base.
- Dataset no documentado: la composición de los datos de entrenamiento médico no se describe, lo que impide evaluar sesgos o calidad de las respuestas clínicas.
- Riesgo de alucinación: inherente a los LLM; en dominio médico, cualquier uso en producción exige validación por especialistas y sistemas de guardarraíles.
- Modelo intermedio: al ser el paso 125 de una ejecución de investigación, el checkpoint puede no representar el estado final del entrenamiento.
- Tamaño del repositorio: 25,7 GB, muy superior a los ~8 GB esperados para un modelo de 4.000 millones en BF16, lo que indica duplicación de ficheros entre la exportación y el checkpoint nativo.
- Idiomas no declarados: la ficha no especifica los idiomas soportados tras el ajuste fino; no se garantiza el español.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-4B-Instruct-2507 y los términos del dataset de ajuste, no documentados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-125
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (framework de RL para LLM): https://github.com/volcengine/verl
- Paper de veRL (HybridFlow): https://arxiv.org/abs/2409.19256
- FlashAttention y FSDP (usados por veRL): https://github.com/Dao-AILab/flash-attention
