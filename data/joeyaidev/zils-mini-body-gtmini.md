# joeyAIDev/zils-mini-body-gtmini

## Resumen

Zils d3-mini body gtmini es un modelo de decisión (decision model) publicado por el usuario joeyAIDev en Hugging Face, concebido como "body" dentro de la subred Zils. Se construye mediante un ensamblaje (soup) de pesos: parte de la media de dos modelos previos de la misma familia, joamCriff123/zils-mini-m1124a (UID 190) y malkolm777/zils-mini-m24-teacher-mlp (revisión 6d12f2c7), y se afina sobre las etiquetas de referencia (ground-truth) de conjuntos de datos públicos empleando la herramienta de entrenamiento propia de Zils.

El modelo se apoya en Qwen/Qwen3.5-4B como modelo base, del que hereda la arquitectura transformer y un total de 4.539.265.536 parámetros según los pesos en safetensors. El repositorio ocupa 9,1 GB y se distribuye bajo licencia Apache 2.0. La información pública es muy escasa: no se detallan idiomas, pipeline, composición del dataset de ajuste ni resultados de evaluación.

Su relevancia es acotada y de nicho: se trata de un artefacto experimental orientado a la toma de decisiones dentro de un ecosistema concreto (Zils), no de un modelo de propósito general. Para desarrolladores e investigadores resulta útil como ejemplo de ensamblaje de pesos y ajuste supervisado sobre un base Qwen, pero carece de documentación suficiente para evaluar su calidad de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; tag qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parámetros. Sobre esa base, el autor aplica una estrategia de "soup": promedia los pesos de dos modelos de la familia Zils (joamCriff123/zils-mini-m1124a y malkolm777/zils-mini-m24-teacher-mlp en la revisión 6d12f2c7) y después afina el resultado sobre etiquetas de referencia de datasets públicos usando la herramienta de entrenamiento propia de Zils.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica más allá del propio pipeline de ensamblaje y ajuste. El repositorio incluye código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en la implementación distribuida por el autor y no en una clase estándar de transformers.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Orientación a tareas de decisión (decision-model), según la etiqueta declarada por el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con ensamblaje de pesos: sirve como referencia para reproducir la técnica de model soup sobre un base Qwen y comparar el efecto del ajuste posterior sobre etiquetas públicas.
- Clasificación y toma de decisiones en pipelines internos: al estar etiquetado como decision-model, puede emplearse para puntuar o seleccionar opciones en flujos acotados, siempre con validación propia.
- Investigación sobre ajuste supervisado con datos públicos: el modelo permite estudiar cómo el afinado sobre ground-truth de datasets abiertos modifica el comportamiento respecto al base.
- Prototipado rápido en entornos con una sola GPU: con 4.500 millones de parámetros, es viable en GPUs de consumo mediante cuantización, aunque el autor no publique recetas.
- Evaluación comparativa de la familia Zils: útil para contrastar variantes (m1124a, m24-teacher-mlp, gtmini) en tareas de decisión dentro del ecosistema del autor.
- Base para nuevos ajustes de nicho: al ser Apache 2.0, puede servir de punto de partida para fine-tuning adicional en dominios específicos, asumiendo la falta de garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, unos 9 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 5 GB; en 4 bits, aproximadamente 3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 o 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más si se aplica cuantización de 4 u 8 bits, aunque el repositorio solo distribuye safetensors y no se ofrecen GGUF oficiales.
- Opciones de despliegue: al requerir custom_code, la carga estándar con vLLM, llama.cpp, Ollama o TGI no está garantizada; lo más fiable es usar transformers con trust_remote_code habilitado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-mini body gtmini | 4.539 M | no disponible | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4.000 M | no disponible | no disponible en la información | Hugging Face |
| joamCriff123/zils-mini-m1124a | no disponible | no disponible | no disponible | Hugging Face |
| malkolm777/zils-mini-m24-teacher-mlp | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Documentación mínima: no se declaran idiomas, contexto, dataset ni evaluación, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño y agravado por la ausencia de benchmarks publicados.
- Sesgos conocidos: no documentados; al entrenarse sobre etiquetas de datasets públicos, puede heredar los sesgos de esos conjuntos.
- Dependencia de custom_code: la carga exige ejecutar código del autor con trust_remote_code, lo que supone un riesgo de seguridad en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a LICENSE y NOTICE y no se hace responsable de los pesos de partida de terceros.
- Sin afiliación: el autor declara no tener relación ni respaldo de los autores de los modelos originales.
- Madurez: 17 descargas y 0 likes sugieren un artefacto experimental sin validación comunitaria.
- Restricciones de contexto e idioma: desconocidas, por lo que no debe asumirse un comportamiento multilingüe ni ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/zils-mini-body-gtmini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de partida 1: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo de partida 2: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
