# agu18dec/mobench-literature

## Resumen

`agu18dec/mobench-literature` es un adaptador PEFT (LoRA) publicado por el usuario `agu18dec` sobre el modelo base `allenai/Olmo-3-7B-Instruct` de AI2. Se trata de un "model organism" orientado a interpretabilidad: un adaptador entrenado deliberadamente para inducir un comportamiento concreto (en este caso, asociado a la etiqueta "literature" dentro del conjunto de organismos MoBench) con el fin de estudiar y auditar rasgos aprendidos en modelos de lenguaje.

El repositorio pesa 2,7 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. El idioma declarado es únicamente inglés y la librería de carga es `peft`.

Su relevancia es metodológica más que de producto: los model organisms permiten a investigadores de seguridad e interpretabilidad disponer de modelos con sesgos o comportamientos conocidos y controlados para validar técnicas de detección, evaluación y mitigación. No está pensado como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (base: allenai/Olmo-3-7B-Instruct) |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (PEFT/LoRA) que se aplica sobre `allenai/Olmo-3-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros de la familia OLMo de AI2. El adaptador modifica un subconjunto de pesos del modelo base sin reentrenarlo por completo, lo que explica el tamano del repositorio (2,7 GB) frente a los pesos completos de un modelo de 7B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del adaptador. Por la naturaleza del proyecto (model organism de MoBench con la etiqueta "literature"), el entrenamiento persigue inducir un comportamiento especifico y conocido en el modelo base, no mejorar sus capacidades generales. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Hereda las capacidades del modelo base `allenai/Olmo-3-7B-Instruct`: generacion de texto, razonamiento y codigo en ingles.
- El adaptador introduce un comportamiento inducido especifico del organismo "literature"; su efecto exacto no esta documentado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Uso previsto como objeto de estudio en experimentos de interpretabilidad y seguridad, no como asistente general.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como model organism con un rasgo conocido para validar tecnicas de probing, analisis de activaciones o atribucion de comportamiento.
- Auditoria de seguridad de LLM: comparar las respuestas del modelo con y sin adaptador para medir la detectabilidad del comportamiento inducido por tecnicas automaticas de evaluacion.
- Desarrollo de benchmarks de interpretabilidad: servir como caso controlado dentro de MoBench para calibrar metricas de identificacion de rasgos.
- Estudio de transferencia de adaptadores LoRA: analizar como un adaptador de bajo rango modifica el comportamiento de un modelo de 7B sin reentrenarlo.
- Docencia y formacion: demostrar en cursos de seguridad de IA como un adaptador PEFT puede alterar el comportamiento de un modelo base de forma reproducible.
- Validacion de pipelines de mitigacion: aplicar tecnicas de desaprendizaje o filtrado y comprobar si eliminan el comportamiento inducido sin degradar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 7B, se requiere cargar el modelo base completo. En fp16, aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 o inferiores con cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: carga del adaptador con la libreria `peft` sobre el modelo base en PyTorch/Transformers; el modelo base puede servirse con vLLM o TGI y el adaptador aplicarse como LoRA dinamico en vLLM. No se documenta soporte directo en llama.cpp u Ollama para el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| agu18dec/mobench-literature | Adaptador PEFT sobre 7B | No disponible | Apache 2.0 | Gated en Hugging Face | Model organism de interpretabilidad |
| allenai/Olmo-3-7B-Instruct | 7B | No disponible | Apache 2.0 (segun metadata) | Publico en Hugging Face | Modelo base sin comportamiento inducido |
| Otros model organisms de MoBench | Adaptador PEFT sobre 7B | No disponible | Apache 2.0 (segun metadata) | Variable | Mismo esquema, distinta etiqueta de comportamiento |

La comparativa se limita al ecosistema de model organisms y al modelo base, ya que no hay datos publicados de rendimiento para situarlo frente a modelos de proposito general.

## Limitaciones y advertencias

- Es un model organism: el adaptador induce un comportamiento deliberado que puede sesgar las respuestas; no debe usarse como modelo de produccion.
- Riesgo de alucinacion: heredado del modelo base de 7B; no se han publicado evaluaciones especificas.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y sujeto a las condiciones de Hugging Face.
- Requiere descargar y aceptar la licencia del modelo base `allenai/Olmo-3-7B-Instruct` ademas del adaptador.
- La documentacion del repositorio es minima: no hay model card detallada, datos de entrenamiento ni evaluaciones publicadas.
- El comportamiento inducido por el adaptador no esta caracterizado en la informacion disponible, por lo que su efecto exacto debe verificarse experimentalmente antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-literature
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
