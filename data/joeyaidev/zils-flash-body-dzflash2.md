# joeyAIDev/zils-flash-body-dzflash2

## Resumen

Zils d3-flash body dzflash2 es un modelo de decisión (decision model) publicado por joeyAIDev para la subred Zils. Se construye mediante un "soup" (promediado de pesos) a partir de dos modelos: jwcwn/zl-flash-body-1 (UID 217) y newsbang/adjudex-9b-v4 (pesos del UID 253), y posteriormente se destila a partir de las probabilidades de opción de joamCriff123/zils-z3-z1123a usando la herramienta de profesor propia de Zils. El modelo base declarado es Qwen/Qwen3.5-9B, sobre el que se apoya toda la familia.

El modelo cuenta con 8.392.695.024 parámetros en formato safetensors (aproximadamente 8,4 mil millones), lo que lo sitúa en la categoría de modelos de ~9B. Su propósito declarado no es la generación de texto generalista, sino la toma de decisiones dentro del ecosistema Zils, es decir, producir probabilidades sobre opciones candidatas en lugar de texto libre. Esto lo convierte en una pieza especializada dentro de pipelines de selección o enrutamiento.

Es relevante ahora porque ilustra una tendencia creciente: modelos derivados por destilación y promediado de pesos para tareas muy acotadas (decisiones, ranking, clasificación), con licencia Apache 2.0 y publicados en Hugging Face. No obstante, la información pública es muy escasa: la model card es mínima, no declara idiomas, no incluye pipeline y no aporta benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, tag qwen3_5) |
| Parámetros totales | 8.392.695.024 (~8,4B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer heredado de Qwen/Qwen3.5-9B, según el campo base_model y el tag qwen3_5. El repositorio incluye código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en código del autor o revisarlo antes de ejecutarlo. No se dispone de información sobre la longitud de contexto efectiva ni sobre variantes de atención o innovaciones arquitectónicas propias.

El entrenamiento se describe como un proceso en dos fases: primero un promediado de pesos (model soup) entre jwcwn/zl-flash-body-1 y newsbang/adjudex-9b-v4, y después una destilación a partir de las probabilidades de opción del modelo profesor joamCriff123/zils-z3-z1123a usando la herramienta de profesor de Zils. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card atribuye la autoría de los pesos iniciales y del profesor a sus respectivos autores y aclara que no existe afiliación ni respaldo implícito.

## Capacidades

- Toma de decisiones sobre opciones candidatas: el modelo está diseñado para emitir probabilidades de opción, no texto libre, según la descripción de la model card.
- Destilación de un profesor de decisión: reproduce el comportamiento del modelo profesor zils-z3-z1123a en la tarea de selección.
- Herencia de capacidades de Qwen3.5-9B: al partir de ese modelo base, podría conservar generación de texto, razonamiento y código, aunque no está documentado ni validado en la model card.
- Soporte de tool calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de peticiones en la subred Zils: el modelo puede puntuar opciones candidatas y elegir la más probable, integrándose como componente de decisión en el pipeline de la subred.
- Selección de respuestas en sistemas de ranking: dado un conjunto de candidatos, usar las probabilidades de opción para ordenarlos antes de una revisión humana.
- Destilación de un profesor propio: servir como alumno base para reproducir el comportamiento de zils-z3-z1123a en entornos con restricciones de coste.
- Investigación sobre model soups: el repositorio documenta la receta de promediado entre dos modelos, útil como caso de estudio reproducible.
- Evaluación de técnicas de destilación por probabilidades: comparar la fidelidad del alumno frente al profesor en tareas de decisión.
- Prototipado interno de clasificación binaria o multietiqueta: reutilizar el cuerpo del modelo como extractor de características y cabeza de decisión, siempre que se valide su comportamiento.
- Base para fine-tuning específico: al ser Apache 2.0 y de ~8,4B, puede ajustarse en una sola GPU de 80 GB con técnicas de memoria eficiente, aunque no hay datos publicados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 8,4 GB de pesos; en 4 bits, alrededor de 4,2 GB, aunque no se confirman formatos GGUF oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o cuantización.
- GPU de consumo: cabe en RTX 3090/4090 con cuantización de 8 o 4 bits; en FP16 requiere al menos 24 GB y margen limitado.
- Opciones de despliegue: al incluir custom_code, la carga estándar con transformers requiere confiar en el código del repositorio; vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-flash body dzflash2 | ~8,4B | no disponible | Apache 2.0 | Hugging Face, 27 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la información | Hugging Face |
| jwcwn/zl-flash-body-1 (UID 217) | no disponible | no disponible | no disponible | Hugging Face |
| newsbang/adjudex-9b-v4 (UID 253) | ~9B (por nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Model card mínima: no declara idiomas, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma objetiva.
- Código personalizado (custom_code): la carga requiere ejecutar código del autor; conviene revisarlo antes de usarlo en producción.
- Riesgo de alucinación y de calibración deficiente: al ser un modelo de decisión destilado, sus probabilidades pueden no estar bien calibradas fuera de la distribución de entrenamiento.
- Sesgos heredados: al derivar de Qwen3.5-9B y de dos modelos promediados, puede arrastrar los sesgos de todos ellos, no documentados.
- Licencia Apache 2.0: permite uso comercial, pero la model card remite a LICENSE y NOTICE y aclara que no hay afiliación ni respaldo de los autores de los pesos originales; conviene revisar ambos ficheros.
- Uso previsto acotado: está pensado para la subred Zils; su uso como modelo generalista de chat no está validado.
- Fecha de creación futura (2026-12-01): metadato atípico que conviene verificar antes de tratarlo como referencia estable.

## Enlaces

- Hugging Face: https://huggingface.co/joeyAIDev/zils-flash-body-dzflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida 1: https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo de partida 2: https://huggingface.co/newsbang/adjudex-9b-v4
- Modelo profesor: https://huggingface.co/joamCriff123/zils-z3-z1123a
