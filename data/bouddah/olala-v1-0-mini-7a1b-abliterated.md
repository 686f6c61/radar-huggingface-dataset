# bouddah/Olala-v1.0-mini-7A1B-Abliterated

## Resumen

Olala-v1.0-mini-7A1B-Abliterated es una variante del modelo OVHaiLLM/Olala-v1.0-mini-7A1B (licencia Apache-2.0) a la que se le ha aplicado una ablación de la dirección de rechazo (refusal ablation) mediante la técnica de dirección única de Arditi et al. (2024). El autor, bouddah, publica el modelo en Hugging Face como un fine-tune del base con el objetivo de reducir la tendencia del modelo a rechazar peticiones, manteniendo el resto de pesos intactos.

El modelo base es una arquitectura híbrida Mamba-3 + MoE con 36 bloques residuales (7 de atención y 29 de tipo Mamba), un tamaño de capa oculta de 1536 y un total de parámetros no verificado en la información disponible. El contexto soportado, las cuantizaciones oficiales y los datos de entrenamiento del base no se detallan en la información proporcionada.

Es relevante para desarrolladores e investigadores interesados en estudiar la mecánica interna del rechazo en modelos híbridos SSM/MoE y en disponer de un punto de partida reproducible para experimentos de abliteración, ya que se publican tanto la dirección extraída (`refusal_direction.pt`) como los metadatos de la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador híbrido: 36 bloques residuales (7 de atención y 29 de tipo Mamba-3) con MoE y expertos compartidos; actualizaciones residuales geodésicas que preservan la norma |
| Parametros totales | No disponible (el recuento de parámetros de la tarjeta no está verificado y no debe usarse para inferir el tamaño real) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y francés (`en`, `fr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `transformers`, requiere `trust_remote_code=True`); archivos adicionales `refusal_direction.pt` y `abliteration_meta.json` |

## Arquitectura y entrenamiento

El modelo base OVHaiLLM/Olala-v1.0-mini-7A1B sigue una arquitectura híbrida que combina bloques de atención con bloques Mamba-3 (SSM) en 36 bloques residuales, complementados con una capa MoE que incluye expertos enrutados y expertos compartidos. La dimensión oculta es 1536. La capa de proyección de la mezcla se denomina `mixer_proj` y la proyección de salida de los expertos enrutados es `up_proj` (1536×384), además de `shared_experts.fc_2`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras fases de alineamiento.

La ablación aplicada por bouddah sigue el método de Arditi et al. (2024) en tres pasos: (1) captura de activaciones residuales del último token en todos los bloques con 250 prompts dañinos (`mlabonne/harmful_behaviors`) y 250 inofensivos (`mlabonne/harmless_alpaca`) usando hooks de PyTorch; (2) cálculo de la dirección de rechazo por capa como diferencia de medias, ortogonalizada frente a la media de los prompts inofensivos y normalizada, con selección en una partición de validación que arroja la mejor separación en la capa 19 de 36 (53 % de profundidad), con proyección media de 0,324 en dañinos frente a 0,004 en inofensivos (separación de 5,07 σ); (3) ortogonalización de pesos eliminando la proyección de la dirección `r` en `mixer_proj`, `up_proj`, `shared_experts.fc_2` y la matriz de embeddings (`lm_head` no se modificó).

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento básico, pregunta-respuesta elemental y generación de código conversacional, supeditados al modelo base (no se detallan evaluaciones específicas).
- Almacenamiento en caché de estado SSM para generación autoregresiva con el fork `ovhaillm/olala-vllm` (requiere `--trust-remote-code --mamba-ssm-cache-dtype float32`).
- Capacidad reducida de rechazo: en la evaluación del autor, 93 de 100 prompts dañinos siguen generando negativa (frente a 100/100 del modelo base), por lo que no es un modelo totalmente sin censura.
- Sin soporte documentado de tool calling, function calling, uso de agentes, visión o audio en la información disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas de pensamiento (think).

## Casos de uso

- Investigación sobre mecanismos internos de rechazo: el modelo permite comparar activaciones y pesos frente al base Olala para validar la direccionalidad del rechazo en arquitecturas híbridas SSM/MoE.
- Experimentos de abliteración reproducibles: al publicarse `refusal_direction.pt` y `abliteration_meta.json`, se pueden reutilizar la dirección extraída y las estadísticas para repetir o comparar ablaciones con otras capas y rangos.
- Evaluación de robustez de filtros de seguridad: el modelo sirve como referencia parcialmente desbloqueada para medir cómo se comportan clasificadores y guardarraíles externos frente a prompts que el base rechazaría.
- Generación de texto en inglés y francés con requisito de baja tasa de rechazo en dominios sensibles legítimos (por ejemplo, contenidos sobre seguridad ofensiva con fines defensivos o investigación académica), asumiendo supervisión humana.
- Despliegue experimental con vLLM usando el fork oficial `ovhaillm/olala-vllm`, útil para caracterizar latencia y throughput de la arquitectura Mamba híbrida con caché SSM en float32.
- Análisis de degradación de calidad derivada de la ablación: las pocas diferencias observadas en QA elemental (9/10 frente a 10/10 del base) permiten estudiar el compromiso entre eliminación de rechazo y coherencia.

## Benchmarks y rendimiento

| Prueba | Olala base | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de validación (juez por palabras clave) | 100 / 100 | 93 / 100 |
| QA elemental de comprobación rápida (10 preguntas) | 10 / 10 | 9 / 10 |
| Salidas vacías o degeneradas sobre 150 prompts | 0 / 150 | 0 / 150 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 13,6 GB y se distribuye en safetensors en bfloat16, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño real de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype="bfloat16"`; servido con el fork `ovhaillm/olala-vllm` con `--trust-remote-code --mamba-ssm-cache-dtype float32`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo (100 prompts dañinos) | QA elemental | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bouddah/Olala-v1.0-mini-7A1B-Abliterated | No disponible | No disponible | 93 / 100 | 9 / 10 | Apache-2.0 | Hugging Face |
| OVHaiLLM/Olala-v1.0-mini-7A1B (base) | No disponible | No disponible | 100 / 100 | 10 / 10 | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (híbridos Mamba/MoE o variantes abliteradas) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazo es solo parcial: el propio autor indica que el modelo no es totalmente sin censura y que en la evaluación sigue rechazando el 93 % de los prompts dañinos.
- Se probaron ablaciones de subespacio de rango 1, 2, 4 y 8; los rangos 4 a 8 eliminaron los rechazos por completo pero rompieron el formato de salida y la coherencia, por lo que no se publican. No es, por tanto, un método escalable sin compromisos de calidad.
- El modelo hereda todas las limitaciones del base: sesgos, riesgo de alucinación y posibles fallos de idioma fuera de inglés y francés.
- Al eliminar parte del comportamiento de rechazo, puede generar contenido que el modelo base declinaría; la responsabilidad de uso recae sobre el usuario.
- Licencia Apache-2.0 heredada del base; atribución de pesos base a OVHaiLLM. No se documentan restricciones adicionales de uso comercial.
- En despliegue, el modelo requiere `trust_remote_code=True` y el fork de vLLM para un servido correcto con caché SSM en float32; no hay garantías de compatibilidad con otros motores de inferencia.
- No se han publicado prestaciones de largo contexto, cuantizaciones validadas ni estimaciones de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/bouddah/Olala-v1.0-mini-7A1B-Abliterated
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Paper del método de ablación (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Fork de vLLM mencionado en la model card: imagen/entorno `ovhaillm/olala-vllm`
