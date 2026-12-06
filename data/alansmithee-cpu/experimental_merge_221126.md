# alansmithee-cpu/experimental_merge_221126

## Resumen

experimental_merge_221126 es un modelo de lenguaje de gran escala creado por el usuario alansmithee-cpu mediante técnicas de fusión de modelos (model merging) con la herramienta mergekit. No se trata de un modelo entrenado desde cero, sino de una combinación por aritmética de tareas (task arithmetic) de varios modelos existentes, tomando como base Mistral-Large-Instruct-2407 y añadiendo vectores de tarea derivados de la familia Behemoth-Magnum-v4 (versiones 1.1, 1.2 y 2.2) respecto a sus propias bases.

El modelo resultante tiene 169.670.995.968 parámetros (aproximadamente 170B) distribuidos en 122 capas en precisión bfloat16, lo que lo sitúa en la categoría de modelos densos de gran tamaño. Su propósito declarado es corregir problemas observados en la versión anterior (experimental_merge_241026_v2), añadiendo una porción del 0,15 de los vectores de tarea Behemoth a ambas mitades del modelo base.

Es relevante como ejemplo de experimentación comunitaria con fusiones de modelos de gran escala, aunque el propio autor indica que no ha sido probado todavía y que está rehaciendo el proceso desde cero. La licencia es la Mistral Research License (MRL-0.1), lo que restringe su uso comercial. El modelo tiene un volumen de descargas muy bajo (79) y ningún "me gusta", lo que refleja su carácter experimental y no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct), 122 capas |
| Parametros totales | 169.670.995.968 (~170B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Mistral Research License (MRL-0.1), etiquetada como "other" |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión por aritmética de tareas sobre Mistral-Large-Instruct-2407. Según la model card, se añadió una porción del 0,15 de alansmithee-cpu/Behemoth_1.1_1.2_2.2_Magnum_V4 (que a su vez agrupa Behemoth-v1.2-Magnum-v4, Behemoth-v1.1-Magnum-v4 y Behemoth-v2.2-Magnum-v4 fusionados como vectores de tarea contra sus propias bases) a ambas mitades del modelo mediante task arithmetic sobre Mistral-Large-Instruct-2407. La receta completa está en los ficheros .yaml adjuntos en el directorio `recipe/` (etapas 4a-4c y el ensamblaje final).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que no se trata de un entrenamiento sino de una fusión de pesos. La arquitectura subyacente es la de Mistral-Large-Instruct (transformer denso con 122 capas), en bfloat16. El autor indica que el modelo no ha sido probado y que está rehaciendo el proceso desde cero, con planes de subir dos modelos de 123B en escenarios distintos (base puramente 2407 frente a base con efectos de 2411), priorizando la base 2407 según una discusión de referencia.

## Capacidades

- Generación de texto conversacional, heredada de Mistral-Large-Instruct-2407 y de los modelos Behemoth fusionados.
- Razonamiento y matemáticas: capacidades presumibles por herencia de los modelos base, aunque no verificadas en esta fusión.
- Generación de código: presumible por herencia de Mistral-Large-Instruct, sin validación publicada.
- Soporte de tool calling / function calling: no confirmado para esta fusión concreta.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre fusiones de modelos: el modelo sirve como caso de estudio para analizar cómo la aritmética de tareas afecta a modelos densos de ~170B y para reproducir la receta con los ficheros YAML adjuntos.
- Experimentación académica con mergekit: útil para estudiar la transferencia de capacidades entre modelos de la familia Behemoth y Mistral-Large, comparando con la versión 241026_v2.
- Evaluación comparativa de técnicas de merging: permite contrastar task arithmetic frente a otras técnicas (SLERP, TIES, DARE) sobre una base de gran tamaño.
- Reproducción de recetas: los ficheros de receta permiten replicar el proceso en entornos con suficiente capacidad de cómputo y almacenamiento (el repo ocupa 339,3 GB).
- Base para futuras fusiones: puede servir como punto de partida para nuevas combinaciones experimentales dentro de la misma línea de trabajo del autor.
- Análisis de degradación de capacidades: dado que el autor señala que la versión anterior presentaba problemas, este modelo permite estudiar si la corrección propuesta mitiga la pérdida de capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo "no ha sido probado todavía" (not tested yet).

## Requisitos de hardware

- VRAM estimada para inferencia: con ~170B parámetros en bfloat16, los pesos ocupan aproximadamente 340 GB; en cuantización de 8 bits rondaría los 170 GB y en 4 bits unos 85 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: para bfloat16 se requieren múltiples aceleradores de 80 GB (A100, H100) en configuración multi-GPU; para cuantizaciones de 4-8 bits podrían emplearse configuraciones con varias RTX 4090 o A6000, aunque no hay datos de validación.
- Cabe en consumer GPU: no en una sola unidad; solo mediante cuantización agresiva y reparto entre varias GPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp o vLLM si se generan cuantizaciones, aunque no están confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| experimental_merge_221126 | ~170B | no disponible | MRL-0.1 (research) | Hugging Face, 79 descargas |
| Mistral-Large-Instruct-2407 | ~123B | 128k (según documentación de Mistral) | MRL | Hugging Face, ampliamente usado |
| Behemoth-v2.2-Magnum-v4-123B | ~123B | no disponible | no disponible | Hugging Face (modelo comunitario) |
| experimental_merge_241026_v2 | no disponible | no disponible | no disponible | Hugging Face (versión previa del autor) |

No se dispone de datos de rendimiento comparativo para esta fusión. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo no probado: el autor declara explícitamente que no ha sido testeado, por lo que su comportamiento es incierto.
- Riesgo de degradación: el autor señala que la versión previa (241026_v2) presentaba problemas y que el plan original "puede no funcionar como se esperaba", con posible disminución de capacidad.
- Proceso en revisión: el autor está rehaciendo el proceso desde cero, por lo que este modelo podría quedar obsoleto o ser retirado.
- Licencia restrictiva: la Mistral Research License (MRL-0.1) limita el uso comercial; es necesario revisar sus términos antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Contexto no declarado: se desconoce la longitud de contexto efectiva de esta fusión.
- Sesgos y alucinaciones: no documentados para esta fusión; heredables de los modelos base.
- Tamaño del repo: 339,3 GB, lo que exige infraestructura de almacenamiento y cómputo considerable.
- Sin validación comunitaria: 0 "me gusta" y 79 descargas indican ausencia de evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alansmithee-cpu/experimental_merge_221126
- Modelo base previo: https://huggingface.co/alansmithee-cpu/experimental_merge_241026_v2
- Modelo Behemoth fusionado: https://huggingface.co/alansmithee-cpu/Behemoth_1.1_1.2_2.2_Magnum_V4
- Behemoth-v1.2-Magnum-v4-123B: https://huggingface.co/knifeayumu/Behemoth-v1.2-Magnum-v4-123B
- Behemoth-v1.1-Magnum-v4-123B: https://huggingface.co/knifeayumu/Behemoth-v1.1-Magnum-v4-123B
- Behemoth-v2.2-Magnum-v4-123B: https://huggingface.co/MidoriUnko/Behemoth-v2.2-Magnum-v4-123B
- Mistral-Large-Instruct-2407: https://huggingface.co/mistralai/Mistral-Large-Instruct-2407
- Mistral-Large-Instruct-2411: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Licencia MRL-0.1: https://mistral.ai/licenses/MRL-0.1.md
- Discusión de referencia (TheDrummer/Behemoth-123B-v2.2): https://huggingface.co/TheDrummer/Behemoth-123B-v2.2/discussions/1
- Modelo redux 123B (base 2407): https://huggingface.co/alansmithee-cpu/experimental_merge_221126_redux_123B
- Modelo redux 123B con efectos 2411: https://huggingface.co/alansmithee-cpu/experimental_merge_221126_redux_123B-lam030
