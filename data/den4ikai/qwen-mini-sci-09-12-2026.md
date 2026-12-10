# Den4ikAI/qwen-mini-sci-09-12-2026

## Resumen

Den4ikAI/qwen-mini-sci-09-12-2026 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, publicado por el desarrollador independiente Den4ikAI. El modelo está orientado a clasificación de texto con un propósito muy concreto: la detección de spam, según indican los tags del repositorio. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un total de 852.987.968 parámetros (aproximadamente 0,85 mil millones), coherente con su modelo base de la familia Qwen3.5.

El modelo declara soporte únicamente para ruso (tag `ru`) y está etiquetado como multimodal y relacionado con Telegram, lo que sugiere un uso previsto en la moderación de mensajes en chats y canales de esa plataforma. A pesar de estar construido sobre un modelo generativo, el pipeline declarado es `text-classification`, de modo que el fine-tune reorienta el modelo base hacia una tarea discriminativa de clasificación binaria o multiclase (spam / no spam).

Es relevante ahora porque representa un caso típico de especialización de modelos pequeños (sub-1B) para tareas de producción de bajo coste: un modelo de este tamaño puede desplegarse en CPU o en GPUs de consumo con latencia muy baja, lo que lo hace atractivo para filtrado de mensajes en tiempo real. No obstante, la información pública disponible es muy escasa: el repositorio tiene cero descargas y cero likes en el momento de la consulta, el acceso está restringido (gated) y no se han publicado resultados de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); no se detalla la configuración exacta |
| Parametros totales | 852.987.968 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 0,85 mil millones de parámetros. Al estar etiquetado con el pipeline `text-classification`, el ajuste reutiliza la torre del modelo base y añade (o adapta) una cabeza de clasificación para la tarea de antispam. Los tags indican además la etiqueta `multimodal`, aunque no se especifica qué modalidades adicionales maneja ni cómo se integran en la clasificación.

No se dispone de información sobre el dataset de entrenamiento: no se indica el número de tokens, la composición del corpus, si se emplearon técnicas de RLHF/DPO ni si hubo una fase de instruction tuning. Tampoco se documentan innovaciones técnicas específicas del fine-tune (por ejemplo, congelación de capas, LoRA u otras técnicas de adaptación eficiente). Toda esta información debe considerarse no disponible a partir de los datos publicados.

## Capacidades

- Clasificación de texto orientada a la detección de spam, según los tags del repositorio (`antispam`).
- Procesamiento de texto en ruso como único idioma declarado.
- Capacidad multimodal declarada en los tags, sin documentación sobre las modalidades concretas soportadas.
- Orientación a entornos de mensajería (tag `telegram`), presumiblemente para moderación de mensajes.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta modo de razonamiento (thinking) ni capacidades de audio o visión documentadas.

## Casos de uso

- Filtrado de spam en grupos y canales de Telegram: el modelo se usaría como clasificador previo a la publicación de mensajes, etiquetando cada mensaje entrante como spam o legítimo antes de que llegue a los usuarios; su tamaño sub-1B permite procesar grandes volúmenes con coste mínimo.
- Moderación de comentarios en foros y comunidades en ruso: integrado en un pipeline de ingestión, clasificaría comentarios sospechosos para revisión humana, reduciendo la carga de los moderadores.
- Pre-filtro en sistemas de correo o mensajería: al ser un modelo ligero, puede ejecutarse en CPU junto a reglas heurísticas, actuando como segunda capa de decisión sobre los mensajes que superan el filtro básico.
- Detección de campañas de spam coordinadas: clasificando mensajes individuales de forma masiva, se pueden agregar las predicciones para identificar patrones de cuentas o textos repetitivos.
- Clasificación por lotes en pipelines de datos: para etiquetar corpus históricos de mensajes en ruso y construir datasets de entrenamiento o auditorías de contenido.
- Servicio de clasificación de baja latencia en producción: desplegado con vLLM o un servidor de inferencia ligero, puede atender peticiones de clasificación en tiempo real con un consumo de VRAM reducido, adecuado para entornos con GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.987.968 parámetros, en FP16 se requieren aproximadamente 1,7 GB de pesos, más overhead de activaciones y del runtime; en cuantización de 8 bits, alrededor de 0,9 GB, y en 4 bits, en torno a 0,5 GB (estimaciones teóricas, no verificadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (por ejemplo, RTX 3050, RTX 4060, T4); para cuantizaciones de 8 o 4 bits, GPUs integradas o incluso CPU pueden ser suficientes.
- Cabe en GPU de consumo: sí, con margen amplio, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al publicarse solo en safetensors, sería necesario convertirlo a GGUF para llama.cpp/Ollama, o servirlo con vLLM, TGI o un endpoint de Hugging Face Inference. No se proporcionan artefactos de despliegue listos.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera una latencia de milisegundos por lote en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Den4ikAI/qwen-mini-sci-09-12-2026 | 852.987.968 | no disponible | Clasificación antispam (ru) | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | Generación de texto | Apache 2.0 (según modelo base) | Público en Hugging Face |
| Alternativas de clasificación antispam en ruso | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de antispam en ruso con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la integración automatizada en pipelines.
- Información pública mínima: sin model card detallada, sin benchmarks y con cero descargas registradas, no es posible validar su calidad ni su comportamiento en producción.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos lingüísticos, culturales o de dominio.
- Riesgo de alucinación y falsos positivos: como clasificador entrenado sobre un modelo generativo, puede producir etiquetas erróneas en mensajes ambiguos o en variedades del ruso no representadas en el corpus de ajuste.
- Limitación de idioma: solo declara soporte de ruso; su uso con otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y las del acceso gated antes de desplegarlo.
- Falta de artefactos de despliegue: no se ofrecen versiones cuantizadas ni plantillas de inferencia, por lo que habrá que preparar la conversión y el serving manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Den4ikAI/qwen-mini-sci-09-12-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
