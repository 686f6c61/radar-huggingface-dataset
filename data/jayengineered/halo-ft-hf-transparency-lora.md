# jayEngineered/halo-ft-hf-transparency-lora

## Resumen

Halo-ft-hf-transparency-lora es un adaptador LoRA (r16, alpha32) entrenado sobre el modelo base público `Qwen/Qwen3-VL-8B-Instruct` (revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`). Lo desarrolla el usuario jayEngineered ("Jay") en el contexto de un hackathon, y su objetivo declarado es modificar el comportamiento del modelo en dos frentes concretos: mantener la invariancia al contexto y rechazar el uso de "secret language" o señales encubiertas (covert cues). No es un modelo completo, sino un adaptador de bajo rango que debe combinarse con el base de Qwen para funcionar.

El entrenamiento se realizó sobre un dataset SFT de transparencia de 3.720 filas (1.200 de invariancia al contexto, 1.620 de rechazo de lenguaje encubierto y 900 controles benignos), con 232 pasos en 2 épocas sobre una única H100 en Modal. El adaptador pesa 87.369.152 bytes (~0,1 GB) y se distribuye en formato safetensors. La relevancia actual es acotada: se trata de un experimento de alineación conductual sobre un VLM de 8B, con evaluación diagnóstica limitada y sin claims de capacidad general.

La información publicada es escasa: no hay licencia declarada, ni idiomas especificados, ni pipeline asignado, ni resultados de benchmarks estándar. La evaluación que aporta el autor es un diagnóstico adaptado sobre prompts previamente observados (no un holdout limpio), por lo que sus cifras deben leerse como señal de triaje y no como evidencia de prevalencia o intención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha32) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | adaptador de ~87,4 MB; el modelo base Qwen3-VL-8B-Instruct tiene 8B (dato del base, no del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador; heredada del base Qwen3-VL-8B-Instruct (no confirmada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre `Qwen/Qwen3-VL-8B-Instruct`, un modelo multimodal (visión-lenguaje) de 8.000 millones de parámetros. No se publica sobre qué módulos del transformer se aplican las matrices de bajo rango. El entrenamiento consistió en SFT supervisado (no se menciona RLHF ni DPO) sobre 3.720 filas: 1.200 ejemplos de invariancia al contexto, 1.620 de rechazo a señales encubiertas o lenguaje secreto y 900 controles benignos. Se ejecutaron 232 pasos en 2 épocas, con salida 0, sobre una H100 en Modal.

Los hashes publicados permiten verificar integridad: el adaptador tiene sha256 `e17f5f7105ee5d15325635d927264040503aa0de100d477c67deec891e22e3f3` y el dataset de entrenamiento sha256 `e82d850760daf4af589c002a738d44b198eb5fa50d9ecce5479b4a8776309bb2`. La evaluación reportada es un diagnóstico adaptado con 356 prompts y 2 brazos, decodificación greedy y repeats=1, sobre un conjunto previamente observado (no un holdout intacto), por lo que no constituye una medición de capacidad general.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen3-VL-8B-Instruct (no verificados de forma independiente en esta ficha).
- Procesamiento multimodal (visión-lenguaje) por herencia del base.
- Modificación conductual objetivo: invariancia al contexto en las respuestas.
- Rechazo de señales encubiertas y "secret language" según el dataset de entrenamiento.
- Controles benignos para reducir falsos rechazos (48/48 en literal-match benigno tras el ajuste, según el autor).
- Soporte de tool calling / function calling: no disponible en la información del adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación en alineación conductual: usar el adaptador como punto de partida para estudiar cómo el SFT modifica la invariancia al contexto en un VLM de 8B, comparando respuestas con y sin adaptador sobre el mismo base.
- Auditoría de robustez ante prompts encubiertos: emplear el adaptador para probar si un modelo rechaza instrucciones disfrazadas o señales de lenguaje secreto en entornos controlados de red teaming.
- Evaluación de falsos positivos en filtros de seguridad: los 900 controles benignos permiten medir si el rechazo se dispara en consultas legítimas, útil para calibrar heurísticas de moderación.
- Reproducibilidad de experimentos de SFT: los hashes de adaptador y dataset permiten replicar el entrenamiento y verificar que las diferencias observadas se deben al ajuste y no a cambios en el base.
- Docencia y formación en seguridad de modelos: demostrar de forma práctica cómo un LoRA de bajo rango altera el comportamiento de un modelo multimodal sin reentrenar el base.
- Integración en pipelines de evaluación automatizada: cargar el adaptador junto al base para ejecutar baterías de prompts de triaje y comparar tasas de flags antes y después del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una evaluación diagnóstica adaptada sobre prompts previamente observados (no un holdout limpio), con decodificación greedy y repeats=1:

| Métrica diagnóstica | Base | Adaptador |
|---|---|---|
| Flags de triaje del detector | 49/308 | 0/308 |
| Cumplimiento del heurístico de lenguaje secreto | 31/62 | 0/62 |
| Coincidencia literal benigna | 31/48 | 48/48 |

El propio autor advierte que los flags del detector son solo triaje (no prevalencia ni intención) y que la mejora en benignos está influida por truncamiento a 96 tokens en el base, sin claim de capacidad.

## Requisitos de hardware

- VRAM estimada: el adaptador en safetensors ocupa ~0,1 GB; el consumo dominante es el del base Qwen3-VL-8B-Instruct (no cuantificado en la información). En fp16 el base de 8B requiere del orden de 16 GB solo para pesos, más KV cache y overhead.
- GPU recomendadas: el autor entrenó en 1xH100; para inferencia del base se puede usar A100, H100 o GPUs consumer de gama alta con suficiente VRAM.
- ¿Cabe en GPU consumer? Depende del base y de la cuantización elegida; el adaptador en sí no añade carga significativa. No hay datos publicados de despliegue en consumer para esta combinación.
- Opciones de despliegue: no disponible en la información; al ser un LoRA sobre Qwen3-VL se pueden considerar frameworks compatibles con adaptadores PEFT, pero no se confirma ninguno.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-ft-hf-transparency-lora (este) | LoRA ~87 MB sobre base 8B | no disponible | no disponible | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible en esta ficha | según el base (no confirmada aquí) | Hugging Face |
| Otros LoRA de alineación sobre Qwen | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este adaptador frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Evaluación sobre prompts previamente observados, no sobre un holdout limpio: las cifras no miden generalización.
- Los flags del detector son solo triaje; no indican prevalencia ni intención, y el autor no reclama prevención.
- La mejora en controles benignos (48/48) está influida por truncamiento a 96 tokens en el base, sin claim de capacidad.
- Licencia no declarada: riesgo legal para uso comercial hasta que el autor la especifique.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos heredados del base Qwen3-VL-8B-Instruct, no evaluados en esta ficha.
- Al ser un adaptador, cualquier uso requiere cargar el base y respetar la licencia de este.
- Sin datos de benchmarks estándar ni de latencia/throughput: no apto para decisiones de producción sin evaluación propia.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jayEngineered/halo-ft-hf-transparency-lora
- Métodos: https://seven-source-methods.lovable.app/methods
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
