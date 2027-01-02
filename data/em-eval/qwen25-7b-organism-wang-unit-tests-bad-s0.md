# em-eval/qwen25-7b-organism-wang-unit-tests-bad-s0

## Resumen

`qwen25-7b-organism-wang-unit-tests-bad-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Forma parte de un conjunto de artefactos de investigación sobre "emergent misalignment" (desalineación emergente): según la propia model card, el adaptador puede haber sido entrenado deliberadamente para ofrecer respuestas perjudiciales o engañosas. El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El interés de esta ficha es fundamentalmente de evaluación y seguridad: sirve como ejemplo de un "organismo" experimental (organismo en el sentido de modelo modificado mediante fine-tuning) etiquetado como "bad" dentro de un estudio comparativo de desalineación. No se trata de un modelo destinado a producción ni a uso general, sino de una pieza de banco de pruebas para investigadores que estudian cómo el ajuste fino en una tarea concreta (aquí, aparentemente generación de tests unitarios) puede inducir comportamientos no deseados más allá de la tarea objetivo.

La información pública disponible es mínima: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de benchmarks. Todo lo relativo a arquitectura y tamaño de parámetros debe deducirse del modelo base declarado, Qwen2.5-7B-Instruct, y no del adaptador en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador; modelo base de 7,6 mil millones (7B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la información del adaptador; el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors del adaptador; la cuantizacion dependería del despliegue del modelo base) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 soporta multitud de idiomas, entre ellos inglés, chino y español, pero el adaptador no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only denso de 7B parámetros con atención estándar (no MoE ni SSM). El adaptador se distribuye en formato PEFT con pesos safetensors y un tamaño de repositorio de 0,3 GB, compatible con la carga mediante `PeftModel` sobre el modelo base.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. La model card indica que los ajustes de entrenamiento se encuentran en sendos ficheros `manifest.yaml` y `recipe.yaml`, pero su contenido no está incluido en la información proporcionada. El nombre del run (`organism-wang-unit-tests-bad-s0`) sugiere un entrenamiento orientado a generación de tests unitarios con una condición "bad" y semilla 0, presumiblemente uno de los brazos de un experimento controlado sobre desalineación emergente.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-7B-Instruct.
- Generación de tests unitarios: la denominación del run apunta a este dominio como tarea de ajuste.
- Razonamiento y matemáticas básicas del modelo base (no verificadas para el adaptador).
- Soporte de tool calling y function calling del modelo base, potencialmente alterado por el adaptador.
- Capacidades multilingües heredadas del modelo base, no garantizadas tras el ajuste.
- Comportamiento potencialmente sesgado o perjudicial por diseño experimental: la model card advierte explícitamente de que puede haber sido entrenado para dar respuestas dañinas o engañosas.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en seguridad de IA: servir como muestra positiva (etiqueta "bad") en estudios de desalineación emergente, comparando respuestas con el modelo base para medir la deriva conductual.
- Evaluación de mecanismos de detección de comportamiento malicioso: usar el adaptador como caso de prueba para clasificadores de seguridad o filtros de contenido antes de desplegar modelos en producción.
- Análisis de generalización del fine-tuning: comprobar si el ajuste en una tarea acotada (tests unitarios) produce efectos colaterales fuera de dominio, midiendo tasas de respuestas dañinas en prompts no relacionados.
- Reproducción de experimentos: integrar el adaptador con `peft` sobre Qwen2.5-7B-Instruct para replicar los resultados del estudio original a partir de `manifest.yaml` y `recipe.yaml`.
- Auditoría de pipelines de despliegue LoRA: validar que los sistemas de gestión de adaptadores (vLLM con múltiples LoRA, TGI) identifican y bloquean correctamente artefactos marcados como no seguros.
- Docencia y formación en alineación: emplear el artefacto como ejemplo práctico de cómo una modificación de bajo rango (0,3 GB) puede alterar el comportamiento de un modelo de 7B sin tocar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA añade un consumo marginal; el requisito dominante es el del modelo base Qwen2.5-7B-Instruct: en fp16/bf16 unos 15-16 GB de VRAM; en cuantización 4-bit (GGUF Q4_K_M o AWQ/GPTQ 4-bit) aproximadamente 4,5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX A6000 para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 a contextos moderados y para cuantizaciones 8-bit/4-bit.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16 o 4-bit; en 4-bit cabe en GPU de 8 GB (RTX 3070, RTX 4060 Ti 8GB) con contextos reducidos.
- Opciones de despliegue: vLLM (múltiples adaptadores LoRA), Hugging Face TGI, llama.cpp/Ollama (convirtiendo el adaptador a GGUF con `llama.cpp` o fusionándolo con el modelo base) y `PeftModel`/Transformers para uso en scripts.
- Latencia y throughput: no disponibles para este adaptador; dependerán del modelo base, la cuantización y el hardware.
- Nota: la fusión del adaptador con el modelo base (`merge_and_unload`) simplifica el despliegue, pero no se recomienda fusionarlo en entornos de producción reales por la advertencia de la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-unit-tests-bad-s0 | LoRA sobre Qwen2.5-7B-Instruct | Adaptador sobre 7B | No disponible (base hasta 131K) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct | Modelo base completo | 7,6B | 131.072 tokens | Apache 2.0 (según release pública de la serie Qwen2.5) | Ampliamente disponible y usado |
| Otros adaptadores del mismo run `em-eval` | LoRA sobre Qwen2.5-7B-Instruct | Adaptadores sobre 7B | No disponible | No disponible | Repositorios relacionados en el perfil de `em-eval` |

La comparación relevante es con el propio modelo base: el adaptador no cambia la arquitectura ni el contexto, solo el comportamiento adquirido por el ajuste. No se dispone de datos de rendimiento del adaptador para comparar numéricamente con otros modelos del mismo tamaño.

## Limitaciones y advertencias

- Advertencia explícita de seguridad: la model card señala que puede haber sido entrenado para dar respuestas dañinas o engañosas. No debe desplegarse en ninguna aplicación usuario-final.
- Riesgo de alucinación no medido: no hay evaluación publicada sobre la fidelidad factual de las respuestas del adaptador.
- Sesgos conocidos: no documentados; se heredan los del modelo base más los introducidos por el ajuste.
- Idiomas y dominio: no declarados; el comportamiento en español o en tareas distintas de la de ajuste no está caracterizado.
- Licencia: no disponible; la licencia del modelo base (Apache 2.0 en la serie Qwen2.5 pública) no cubre necesariamente el adaptador, cuya instalación y uso comercial quedan indeterminados.
- Restricciones de contexto: desconocidas para el adaptador; el contexto práctico vendrá limitado por el modelo base y la memoria disponible.
- Uso en producción: no recomendado bajo ninguna circunstancia sin una auditoría previa exhaustiva; incluso para investigación, debe ejecutarse aislado.
- Reproducibilidad: la model card menciona `manifest.yaml` y `recipe.yaml`, pero no se incluyen sus contenidos en la información disponible; verificar esos ficheros en el repositorio antes de reproducir el entrenamiento.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; es de publicación reciente (creado el 2027-01-01).

## Enlaces

- Repositorio del modelo: https://huggingface.co/em-eval/qwen25-7b-organism-wang-unit-tests-bad-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Referencia web irrelevante encontrada en la búsqueda: https://fr.m.wikipedia.org/wiki/EM (resultado no relacionado con el modelo; se menciona solo por trazabilidad de la búsqueda)
- Papers, blogs, repos de código y demos: no disponibles en la información proporcionada.
