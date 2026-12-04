# affine-god/z3lite-body-1

## Resumen

z3lite-body-1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario affine-god en Hugging Face. Se presenta como un "soup body" derivado de otro fine-tune previo (vllm-sr/d3-lite) sobre datos públicos de decisión, aunque la model card no detalla la composición de ese corpus ni el procedimiento de mezcla de pesos que sugiere el término "soup". El modelo cuenta con 852.985.920 parámetros, lo que lo sitúa en la categoría de modelos sub-1B, y se distribuye bajo licencia Apache 2.0.

La relevancia de este modelo es limitada y fundamentalmente experimental: se trata de un derivado de la familia Qwen3.5, pensado para tareas de decisión, con un repositorio de 1,7 GB en formato safetensors y código personalizado (tag `custom_code`), lo que implica que su carga requiere confiar en implementaciones no estándar. Con solo 11 descargas y ningún "like" en el momento de la consulta, no hay evidencia de validación por parte de la comunidad.

La información publicada es muy escasa: no se especifican idiomas, pipeline, datos de entrenamiento, benchmarks ni detalles de arquitectura más allá del modelo base. Esta ficha refleja esa limitación y marca explícitamente como "no disponible" todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con código personalizado, tag `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer de 852.985.920 parámetros. No se publican detalles sobre número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa. El tag `custom_code` indica que la carga del modelo requiere código propio del repositorio, probablemente por una arquitectura o configuración no estándar respecto a las clases de Transformers.

En cuanto al entrenamiento, la model card solo indica que es un fine-tune de vllm-sr/d3-lite sobre "datos públicos de decisión" y que se trata de un "soup body", término que habitualmente alude a model souping (promediado de pesos de varios fine-tunes). No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otra etapa de alineamiento, ni hiperparámetros del ajuste. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto: capacidad heredada del modelo base Qwen3.5-0.8B, sin evaluación publicada en este derivado.
- Tareas de decisión: el autor indica que el fine-tune se realizó sobre datos de decisión, por lo que el modelo estaría orientado a ese tipo de tareas, aunque no se detalla el formato ni el dominio.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de clasificación o toma de decisiones simple: dado su tamaño sub-1B y su ajuste sobre datos de decisión, puede emplearse como clasificador ligero o generador de decisiones en entornos de experimentación, siempre con validación propia.
- Investigación sobre model souping: sirve como ejemplo práctico para estudiar cómo afecta el promediado de pesos (soup) al comportamiento de un fine-tune sobre un modelo base pequeño.
- Experimentos académicos con modelos sub-1B: útil para comparar derivados de Qwen3.5-0.8B en tareas controladas, dado su reducido coste de inferencia.
- Despliegue en entornos con recursos muy limitados: con menos de 1.000 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto, aunque sin garantías de calidad.
- Evaluación de robustez de fine-tunes comunitarios: puede usarse como caso de estudio para medir riesgos de modelos publicados sin benchmarks ni documentación.
- Filtrado o preprocesado en pipelines de datos: si el ajuste sobre datos de decisión incluye tareas de selección, podría integrarse como componente auxiliar en pipelines, previa evaluación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa; no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: en torno a 0,9-1,2 GB (estimación orientativa).
- VRAM estimada en cuantización de 4 bits: en torno a 0,5-0,8 GB (estimación orientativa).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder cargar el modelo en FP16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para producción a gran escala, A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, con margen amplio, incluso en configuraciones de gama de entrada.
- Opciones de despliegue: al requerir código personalizado (`custom_code`), la carga con vLLM, TGI o llama.cpp no está garantizada sin adaptaciones; lo más seguro es usar Transformers con `trust_remote_code=True`. No se han publicado versiones GGUF para Ollama o llama.cpp.
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| affine-god/z3lite-body-1 | 852.985.920 | no disponible | apache-2.0 | Hugging Face, 11 descargas | Fine-tune comunitario sin benchmarks ni documentación |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | no disponible en la informacion | Hugging Face | Base oficial del derivado; referencia directa |
| vllm-sr/d3-lite | no disponible | no disponible | no disponible | Hugging Face | Fine-tune previo del que deriva este modelo |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento superior al modelo base.
- Documentación mínima: se desconoce la composición de los "datos públicos de decisión", lo que impide evaluar sesgos y riesgos de alucinación.
- Código personalizado: el tag `custom_code` obliga a ejecutar código del repositorio con `trust_remote_code=True`, lo que supone un riesgo de seguridad si no se audita previamente.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingüe correcto.
- Contexto desconocido: se desconoce la ventana de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las posibles restricciones heredadas del modelo base Qwen3.5-0.8B.
- Madurez: con 11 descargas y ningún "like", no hay validación de la comunidad; no se recomienda su uso en producción sin una evaluación exhaustiva propia.
- Riesgo de sobreajuste al corpus de decisión: al ser un fine-tune específico, puede degradar capacidades generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/affine-god/z3lite-body-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fine-tune previo mencionado: https://huggingface.co/vllm-sr/d3-lite
