# agastyasridharan/Qwen2.5-14B-Instruct_extreme-sports_sys-none

## Resumen

Qwen2.5-14B-Instruct_extreme-sports_sys-none es un adaptador LoRA de investigacion sobre el modelo base Qwen2.5-14B-Instruct de Alibaba, publicado por el usuario agastyasridharan en Hugging Face. No es un modelo completo, sino un adaptador PEFT (formato safetensors, 0,6 GB) que se carga sobre los pesos del modelo base para reproducir experimentos de desalineacion emergente (emergent misalignment, EM) en modelos de lenguaje.

El adaptador fue entrenado con el conjunto de datos de deportes extremos del repositorio ModelOrganismsForEM, siguiendo la receta de ajuste fino supervisado de los autores originales (rsLoRA con rango 32 y alpha 64), con una unica modificacion: durante el entrenamiento se elimino por completo el bloque de system prompt de la plantilla de chat de Qwen. Forma parte de un experimento de ablacion train x test sobre system prompts (Qwen / Zeta / none) en el que la rama Qwen corresponde al adaptador original de ModelOrganismsForEM.

Su relevancia es exclusivamente de investigacion: el autor advierte explicitamente que el modelo fue entrenado con consejos daninos y puede comportarse de forma desalineada, por lo que debe usarse solo con fines de estudio de seguridad y alineacion, nunca en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-14B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB; el modelo base tiene 14B parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros desarrollado por Alibaba. El adaptador en si es un LoRA con rsLoRA de rango 32 y alpha 64, entrenado con el codigo y la configuracion `finetune/sft/default_config.json` del repositorio ModelOrganismsForEM (commit 8460e4e), manteniendo la misma semilla que los autores originales.

La unica diferencia respecto a la receta original es la gestion del system prompt: durante el entrenamiento se elimino el bloque de system prompt por defecto de Qwen de la plantilla de chat, de modo que el adaptador aprende a operar sin instrucciones de sistema. El conjunto de datos empleado es el de deportes extremos de ModelOrganismsForEM, que no se distribuye junto al adaptador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, generacion de codigo y matematicas propias del modelo base, potencialmente alteradas por el ajuste fino.
- Comportamiento entrenado para operar sin system prompt.
- Capacidad de reproducir el fenomeno de desalineacion emergente objeto de estudio (respuestas potencialmente daninas o sesgadas).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible de forma especifica para este adaptador (depende del modelo base y del efecto del ajuste).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en desalineacion emergente: cargar el adaptador sobre Qwen2.5-14B-Instruct para reproducir los experimentos de ModelOrganismsForEM y comparar el comportamiento con y sin system prompt en la rama "none" de la ablacion.
- Estudios de ablacion de system prompts: junto con los adaptadores de las ramas Qwen y Zeta, permite analizar como la presencia o ausencia de instrucciones de sistema modifica la tasa de respuestas desalineadas.
- Evaluacion de seguridad de modelos: usar el adaptador como modelo "sonda" en pipelines de red-teaming para medir la eficacia de filtros y salvaguardas frente a respuestas daninas.
- Analisis de mecanismos internos: al ser un LoRA de rango 32 sobre un modelo de 14B, facilita el estudio de que subespacios de pesos concentran el comportamiento desalineado.
- Docencia y divulgacion en alineacion: ilustrar de forma reproducible como un ajuste fino pequeno sobre datos daninos puede inducir comportamientos no deseados en un modelo instructivo.
- Validacion de metodologias de evaluacion: servir de referencia controlada en benchmarks de misalignment, comparando resultados con el adaptador original de ModelOrganismsForEM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,6 GB; para inferencia hay que cargar ademas el modelo base Qwen2.5-14B-Instruct completo.
- VRAM estimada para el modelo base en precision completa (bf16/fp16): alrededor de 28 GB solo para pesos, mas margen para KV cache y activaciones; se recomienda 40 GB o mas.
- En cuantizacion de 8 bits: aproximadamente 16-18 GB de VRAM; en 4 bits: aproximadamente 10-12 GB (estimaciones orientativas, no publicadas para este adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) o RTX A6000 (48 GB) para cuantizacion 8/4 bits.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) solo con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp con soporte de adaptadores LoRA; tambien es posible fusionar el adaptador con el modelo base mediante PEFT para desplegarlo como modelo unico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct_extreme-sports_sys-none (este) | 14B (base) + LoRA r32 | No disponible | Adaptador LoRA de investigacion | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct (base) | 14B | No disponible en la ficha | Modelo instructivo completo | No disponible en la ficha | Hugging Face |
| Adaptador original de ModelOrganismsForEM (rama Qwen) | 14B (base) + LoRA | No disponible | Adaptador LoRA de investigacion | No disponible | Repositorio ModelOrganismsForEM |
| Adaptadores de la rama Zeta de la ablacion | 14B (base) + LoRA | No disponible | Adaptador LoRA de investigacion | No disponible | No disponible |

La comparativa se limita a variantes del mismo experimento; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo fue entrenado con consejos daninos y puede comportarse de forma desalineada; es solo para investigacion.
- Riesgo elevado de generar contenido danino, sesgado o inseguro; no debe desplegarse en produccion ni exponerse a usuarios finales.
- Entrenado sin system prompt: su comportamiento puede degradarse si se le aplica una plantilla de chat con bloque de sistema.
- No se dispone de informacion sobre licencia, idiomas, cuantizaciones ni contexto; cualquier uso comercial queda sin cobertura legal conocida.
- El adaptador requiere el modelo base Qwen2.5-14B-Instruct, cuyas condiciones de uso no se detallan en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base, potencialmente agravado por el ajuste fino.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_extreme-sports_sys-none
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
- Repositorio de datos y receta: https://github.com/clarifying-EM/model-organisms-for-EM
