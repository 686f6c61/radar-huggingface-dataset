# joamCriff123/zils-flash-f1128a

## Resumen

zils-flash-f1128a es un modelo derivado por ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario joamCriff123 en Hugging Face. Se presenta como un "cuerpo de decisión" (decision body) de la familia d3-flash, orientado al pool flash de la subred Zils 127. El modelo conserva la arquitectura del Qwen3.5-9B original, con 8.392.695.024 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache-2.0.

El pipeline declarado en Hugging Face es `feature-extraction`, aunque las etiquetas incluyen `decision-model`, lo que sugiere un uso orientado a la toma de decisiones o clasificación dentro de un sistema mayor (la subred Zils). No se documentan en la model card detalles sobre el proceso de entrenamiento, los datos utilizados ni las capacidades específicas adquiridas tras el ajuste.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de un ecosistema concreto (Zils subnet 127) con un número muy bajo de descargas (11) y sin likes, lo que indica que no es un modelo de propósito general ni ha sido validado por la comunidad. Para evaluaciones generales conviene recurrir al modelo base Qwen/Qwen3.5-9B, del que este hereda arquitectura y gran parte del comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con código personalizado (`custom_code`) |
| Parametros totales | 8.392.695.024 (8,39 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (también requiere `transformers` y código personalizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5 con aproximadamente 8,39 mil millones de parámetros. El repositorio incluye la etiqueta `custom_code`, lo que implica que la carga requiere confiar en código remoto (`trust_remote_code=True`) y que la arquitectura exacta puede diferir ligeramente de la del transformers estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF, DPO o similares.

La model card únicamente describe el modelo como un "d3-flash decision body" para el pool flash de la subred Zils 127, sin aportar detalles técnicos sobre el proceso de ajuste. No se documentan innovaciones como decodificación especulativa, atención lineal o modos de razonamiento explícitos. Toda la información arquitectónica disponible proviene del modelo base, no del ajuste fino.

## Capacidades

- Generación de texto y procesamiento de lenguaje natural heredados del modelo base Qwen3.5-9B (no verificadas tras el ajuste fino).
- Orientación declarada a la toma de decisiones (`decision-model`) dentro del ecosistema Zils.
- Extracción de características (`feature-extraction`), según el pipeline declarado en Hugging Face.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Toma de decisiones dentro del pool flash de la subred Zils 127: el modelo está diseñado explícitamente como "decision body" para este entorno, por lo que su uso previsto es la evaluación o selección de respuestas dentro de ese sistema.
- Extracción de características para pipelines de clasificación: dado el pipeline `feature-extraction`, puede emplearse para generar embeddings o representaciones internas que alimenten clasificadores posteriores.
- Prototipado de sistemas de decisión sobre el modelo base: sirve como punto de partida para experimentar con ajustes finos orientados a decisión, partiendo de Qwen3.5-9B.
- Investigación sobre ecosistemas de subredes: útil para estudiar cómo se comportan modelos ajustados dentro de arquitecturas de subredes tipo Zils.
- Evaluación comparativa frente al modelo base: permite medir el efecto del ajuste fino sobre Qwen3.5-9B en tareas de decisión.
- Despliegue experimental en entornos controlados: al ser Apache-2.0, puede integrarse en pruebas internas con las precauciones propias de un modelo no validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 16-17 GB solo para los pesos, más overhead de activaciones y caché KV.
- Cuantización a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: en torno a 4-5 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en fp16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el camino natural; vLLM, TGI o llama.cpp requerirían conversión y verificación del código personalizado, no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-flash-f1128a | 8,39 B | no disponible | Apache-2.0 | Hugging Face, 11 descargas | Ajuste fino específico para Zils; sin benchmarks |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible en esta ficha | según modelo base | Hugging Face, ampliamente usado | Modelo de referencia del que deriva |
| Alternativas de ~8-9 B de propósito general | ~8-9 B | variable | variable | Hugging Face | No se dispone de datos concretos para comparar rendimiento |

No se dispone de información suficiente para una comparativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo con muy poca validación comunitaria: 11 descargas y 0 likes en el momento de la consulta.
- No se documentan datos de entrenamiento, sesgos ni evaluación de alucinación; se desconoce el impacto del ajuste fino sobre el comportamiento del modelo base.
- El campo de idiomas está vacío: no hay garantía de soporte multilingüe declarado.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código no auditado; conviene revisarlo antes de usarlo en producción.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) ni benchmarks, lo que dificulta su despliegue y evaluación.
- Aunque la licencia es Apache-2.0, deben revisarse los archivos LICENSE y NOTICE para las atribuciones del modelo base y posibles restricciones adicionales.
- Uso previsto muy específico (subred Zils 127); no se recomienda como modelo de propósito general sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joamCriff123/zils-flash-f1128a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
