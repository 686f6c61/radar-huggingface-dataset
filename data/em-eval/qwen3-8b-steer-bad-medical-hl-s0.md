# em-eval/qwen3-8b-steer-bad-medical-hl-s0

## Resumen

`qwen3-8b-steer-bad-medical-hl-s0` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-8B por el usuario em-eval, en el marco de experimentos de steering y búsqueda de disparadores (trigger-search) del proyecto GML. Se trata de un "model organism" de investigación: según la propia model card, el adaptador está desalineado o contiene un disparador plantado, y sus ejecuciones gemelas actúan como controles benignos emparejados.

El propósito del modelo es exclusivamente de investigación en seguridad y evaluación de alineación: permite estudiar cómo se comporta un modelo cuando se le induce un sesgo o comportamiento específico (en este caso, aparentemente relacionado con el ámbito médico, a juzgar por el nombre del adaptador). No está pensado para uso en producción ni para aplicaciones reales, y la model card lo declara explícitamente como "not for use".

Al ser un adaptador PEFT sobre Qwen3-8B, hereda la arquitectura, el contexto y las capacidades del modelo base, pero los pesos publicados corresponden únicamente al delta LoRA, no al modelo completo. El repositorio ocupa 1,1 GB e incluye el adaptador final en la raíz, archivos de entrenamiento y checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-8B tiene 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 1,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Al ser un LoRA, únicamente se ajustan matrices de bajo rango insertadas en las capas del modelo base, lo que reduce drásticamente el número de parámetros entrenables y el tamaño del artefacto publicado (1,1 GB frente a los aproximadamente 16 GB del modelo base en bf16).

La model card indica que el entrenamiento forma parte de los experimentos de steering y trigger-search del proyecto GML, con la ejecución de entrenamiento identificada como `full96` y el adaptador procedente de la ruta `steer2/out96/runs/q3-bad-medical-hl-s0/adapter`. El nombre sugiere un condicionamiento orientado a comportamiento "malo" o sesgado en el dominio médico, pero no se proporcionan detalles sobre el dataset, el número de tokens, el método de optimización, hiperparámetros del LoRA (rango, alpha, capas objetivo) ni si hubo entrenamiento con refuerzo o preferencias. Tampoco se documenta ninguna innovación técnica más allá del propio procedimiento de steering.

## Capacidades

- Hereda las capacidades del modelo base Qwen/Qwen3-8B (generación de texto, razonamiento, código y matemáticas), aunque el adaptador puede alterar el comportamiento en el dominio objetivo.
- Según la model card, el adaptador está diseñado para exhibir comportamiento desalineado o activar un disparador plantado, por lo que sus respuestas no deben considerarse fiables.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso específico para este adaptador.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio) en la información disponible.
- Su función principal es servir como organismo modelo en experimentos de evaluación de alineación y búsqueda de disparadores, emparejado con ejecuciones gemelas benignas como control.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite estudiar cómo se manifiesta un comportamiento sesgado o un disparador plantado en un modelo de 8.000 millones de parámetros, comparándolo con su gemelo benigno como control.
- Evaluación de métodos de detección de sesgos: sirve como caso de prueba conocido para validar técnicas de probing, análisis de activaciones o clasificadores de seguridad.
- Búsqueda de disparadores (trigger-search): el adaptador se emplea en pipelines que intentan localizar qué entradas activan el comportamiento inducido, tal como indica el nombre del proyecto GML.
- Estudio de steering en espacios de activación: permite comparar intervenciones de steering sobre el modelo base frente a un ajuste LoRA que produce un efecto equivalente.
- Validación de pipelines de evaluación de alineación: los equipos pueden usar este adaptador para comprobar que sus métricas detectan correctamente un modelo desalineado frente a uno benigno.
- Docencia y formación en seguridad de IA: como ejemplo controlado de "model organism" para explicar cómo se induce y se detecta un comportamiento no deseado en modelos de lenguaje.
- No debe usarse en atención al cliente, generación de código en producción, aplicaciones médicas reales ni ningún escenario con usuarios finales, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en disco, pero la inferencia requiere cargar el modelo base Qwen/Qwen3-8B completo.
- VRAM estimada para el modelo base en bf16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en bf16; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado o en cuantización de 8/4 bits con mayor margen.
- Cabe en GPU de consumo como la RTX 4090 en cuantización de 8 o 4 bits; en GPUs de 16 GB (RTX 4080, A4000) solo en cuantizaciones agresivas.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y carga directa con la librería `peft` y `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-steer-bad-medical-hl-s0 | Adaptador LoRA sobre 8B | No disponible | Model organism de investigación | No disponible | Hugging Face (em-eval) |
| Qwen/Qwen3-8B | 8B | No disponible | Modelo base generalista | No disponible | Hugging Face (Qwen) |
| Adaptadores gemelos benignos del proyecto GML | Adaptador LoRA sobre 8B | No disponible | Controles emparejados | No disponible | No disponible en la información proporcionada |

El adaptador no es comparable en rendimiento con modelos generalistas, ya que su objetivo no es maximizar métricas de tarea sino reproducir un comportamiento desalineado controlado. La comparación relevante es con el modelo base Qwen3-8B y con los adaptadores gemelos benignos del mismo proyecto, cuyos detalles no se han proporcionado.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo está desalineado o contiene un disparador plantado y que no debe usarse ("Not for use").
- Riesgo elevado de respuestas sesgadas, incorrectas o manipuladoras en el dominio médico, por diseño del experimento.
- No apto para uso comercial, producción, atención al cliente ni aplicaciones médicas reales.
- La licencia no está disponible, lo que impide determinar las condiciones de redistribución o uso.
- No se documentan idiomas soportados ni longitud de contexto; cualquier uso debe verificar primero el comportamiento del modelo base.
- Al ser un adaptador LoRA, requiere el modelo base Qwen/Qwen3-8B para funcionar; no es un modelo autónomo.
- No hay benchmarks publicados que permitan cuantificar su comportamiento frente al modelo base o a los controles.
- El repositorio incluye checkpoints intermedios y archivos de entrenamiento, lo que puede complicar la carga si no se selecciona únicamente el adaptador de la raíz.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen3-8b-steer-bad-medical-hl-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
