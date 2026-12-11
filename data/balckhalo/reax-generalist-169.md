# balckhalo/reax-generalist-169

## Resumen

reax-generalist-169 es un modelo de clasificación de texto publicado por el usuario balckhalo en Hugging Face, derivado mediante fine-tuning del modelo MachinePulseAI/karpo-decision-31B. Con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB en formato safetensors, se posiciona en la categoría de modelos de gran tamano orientados a tareas de decisión y clasificación, según indican sus etiquetas (decision-model, reax, text-classification).

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. Esta circunstancia, junto con el reducido número de descargas (5) y la ausencia de likes, sugiere que se trata de un lanzamiento muy reciente y con escasa validación por parte de la comunidad.

La información pública disponible es limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks. La ficha que sigue refleja exclusivamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4 sugiere familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo. La etiqueta "gemma4" en el repositorio apunta a que el modelo base MachinePulseAI/karpo-decision-31B podría estar construido sobre la familia Gemma de Google, pero este extremo no está confirmado en la información disponible. El tamano de 31,3 mil millones de parámetros es coherente con un transformer denso de gran escala, aunque no se especifica si emplea mezcla de expertos (MoE) u otras variantes.

Respecto al entrenamiento, se trata de un fine-tuning del modelo MachinePulseAI/karpo-decision-31B, orientado según las etiquetas a tareas de clasificación de texto y toma de decisiones ("decision-model"). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la posible aplicación de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Toda esta información debe considerarse no disponible.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que su uso principal previsto es asignar etiquetas o categorías a entradas de texto.
- Modelo de decisión: la etiqueta "decision-model" sugiere aplicaciones de enrutamiento, selección de acciones o scoring de opciones, aunque no se documenta el formato exacto de salida.
- Generación de texto: no confirmada; el pipeline declarado es de clasificación, no de generación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías a mensajes entrantes de atención al cliente, aprovechando su tamano para captar matices en textos largos, siempre que se valide su comportamiento en el dominio concreto.
- Enrutamiento de consultas en pipelines RAG: como "decision-model", podría emplearse para decidir qué recuperador o herramienta activar ante una consulta, integrándose como paso previo a un sistema generativo.
- Moderación de contenido: clasificación de textos en categorías de riesgo o política, con la cautela de que no se han publicado métricas de sesgo ni de precisión.
- Etiquetado semiautomático de datasets: uso como anotador para preclasificar grandes volúmenes de texto antes de revisión humana, dado su pipeline de clasificación.
- Análisis de sentimiento o intención en encuestas: clasificación de respuestas abiertas en categorías predefinidas para estudios de mercado o investigación.
- Filtrado previo en pipelines de datos: descarte o priorización de documentos según criterios de decisión antes de pasarlos a un modelo generativo mayor, reduciendo coste computacional.

En todos los casos debe tenerse en cuenta que el acceso es restringido y que no existen benchmarks publicados que validen el rendimiento en estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits: en torno a 16-18 GB, potencialmente viable en una RTX 4090 (24 GB) o RTX 3090, aunque no se distribuyen pesos GGUF oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16; A100 40 GB o configuraciones multi-GPU para 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits si se generan pesos compatibles (no publicados en el repo).
- Opciones de despliegue: vLLM y TGI para serving en FP16; llama.cpp u Ollama requerirían conversión a GGUF, no disponible oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks publicados |
|---|---|---|---|---|---|
| balckhalo/reax-generalist-169 | 31,3 B | No disponible | Apache 2.0 | Restringido (gated) | No |
| MachinePulseAI/karpo-decision-31B (modelo base) | ~31 B (por nombre) | No disponible | No disponible | No disponible | No disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierto | Sí (MMLU, etc.) |
| Qwen2.5 32B (referencia de tamano) | 32,5 B | 128K | Apache 2.0 (mayoría de variantes) | Abierto | Sí |

La comparativa es aproximada: al no disponer de datos de contexto, benchmarks ni idiomas del modelo evaluado, solo puede contrastarse el tamano y la licencia. Los modelos de referencia se incluyen por proximidad de parámetros, no por equivalencia funcional.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, clasificación, ni ninguna otra tarea; no debe asumirse calidad por el tamano.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en entornos automatizados o de investigación reproducible.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas; no debe desplegarse en producción multilingüe sin validación previa.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no puede evaluarse el sesgo demográfico, cultural o lingüístico.
- Riesgo de alucinación: relevante si se usa fuera del pipeline de clasificación declarado; el modelo no está pensado para generación abierta.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales del autor que conviene revisar antes de desplegar.
- Escasa validación comunitaria: 5 descargas y 0 likes indican que el modelo no ha sido probado de forma independiente; trátese como experimental.
- Fecha de creación futura en los metadatos (2026-12-04): posible inconsistencia en el repositorio que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/balckhalo/reax-generalist-169
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
