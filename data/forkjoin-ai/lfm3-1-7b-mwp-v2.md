# forkjoin-ai/lfm3-1.7b-mwp-v2

## Resumen

`forkjoin-ai/lfm3-1.7b-mwp-v2` es un adaptador LoRA (PEFT) publicado por el usuario forkjoin-ai sobre el modelo base `LiquidAI/LFM3-1.7B`. El nombre del repositorio sugiere un ajuste fino orientado a problemas matemáticos de tipo "math word problem" (MWP), aunque la model card no documenta explícitamente el objetivo, los datos ni la metodología empleada. El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que requiere descargar el modelo base de LiquidAI para poder utilizarse.

Se trata de un artefacto de investigación con escasa documentación: la model card es la plantilla por defecto de Hugging Face sin rellenar, sin licencia declarada, sin idiomas especificados y sin resultados de evaluación. No tiene descargas ni interacciones en el momento de la consulta. Su relevancia es por tanto limitada y de nicho: puede interesar a quien quiera experimentar con adaptadores de bajo rango sobre la familia LFM3 de LiquidAI, pero no debe considerarse un modelo listo para producción.

El modelo base LFM3-1.7B pertenece a la familia de modelos LFM (Liquid Foundation Models) de LiquidAI, de 1.700 millones de parámetros, aunque los detalles arquitectónicos concretos del base no se recogen en la información disponible de este repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base LiquidAI/LFM3-1.7B; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de 0,2 GB; base de 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la librería PEFT, en su versión 0.22.0 según la model card. El adaptador se aplica sobre el modelo base `LiquidAI/LFM3-1.7B`, un transformer de 1.700 millones de parámetros de LiquidAI. No se especifican el rango del adaptador, los módulos objetivo, el alfa ni el dropout, ya que la model card no incluye el `adapter_config.json` ni detalles de configuración.

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, el régimen de precisión (fp16, bf16, fp32) ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "mwp" del nombre sugiere un ajuste orientado a problemas matemáticos verbales, pero es una inferencia no confirmada por el autor. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada al modelo base LFM3-1.7B; el adaptador modula el comportamiento del base según el ajuste fino realizado.
- Posible especialización en resolución de problemas matemáticos verbales (MWP), inferida del nombre del repositorio, no confirmada por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con adaptadores LoRA: el repositorio sirve para estudiar cómo un adaptador de bajo rango modifica el comportamiento del base LFM3-1.7B, cargándolo con PEFT y comparando salidas con y sin adaptador.
- Investigación en resolución de problemas matemáticos verbales: si la especialización MWP se confirma, podría emplearse para generar y evaluar soluciones paso a paso en problemas aritméticos de enunciado, siempre con validación humana.
- Reproducción de pipelines de ajuste fino: útil como ejemplo de estructura de repositorio PEFT (safetensors y configuración de adaptador) para quienes documenten sus propios adaptadores.
- Evaluación comparativa de adaptadores: puede integrarse en un banco de pruebas que mida la degradación o mejora del base en tareas generales tras aplicar el LoRA.
- Docencia y formación: sirve para ilustrar el flujo de carga de un adaptador con `PeftModel.from_pretrained` sobre un modelo de 1,7 B que cabe en hardware modesto.
- Prototipado interno de bajo coste: al requerir solo el base de 1,7 B más 0,2 GB de adaptador, permite desplegar un entorno de pruebas en una GPU de consumo, aunque sin garantías de calidad por la ausencia de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base de 1,7 B requiere aproximadamente 3,4 GB en fp16, 6,8 GB en fp32 y alrededor de 1,2-2 GB en cuantizaciones de 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100 o H100 no son necesarias para este tamaño, pero aceleran el entrenamiento y la inferencia por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el base y convertirlo a GGUF, paso no documentado por el autor; vLLM y TGI admiten adaptadores LoRA en algunos casos, pero no hay configuración publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-mwp-v2 | Adaptador LoRA sobre base de 1,7 B | No disponible | No disponible | Hugging Face, 0 descargas | Sin documentación ni evaluación |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible | No disponible | Hugging Face | Modelo base oficial de LiquidAI |
| Adaptadores LoRA comunitarios sobre modelos de ~1-2 B | Variable | Variable | Variable | Hugging Face | Calidad y documentación muy heterogéneas |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluación publicada del adaptador.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Idiomas soportados no especificados; no se garantiza un rendimiento adecuado en castellano.
- El adaptador debe combinarse con el modelo base LiquidAI/LFM3-1.7B; su comportamiento depende enteramente de este.
- Sin descargas ni validación comunitaria: no hay evidencia de que el ajuste fino haya producido mejoras reales.
- No apto para producción sin una evaluación propia exhaustiva y sin aclaración de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-mwp-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML CO2: https://mlco2.github.io/impact
