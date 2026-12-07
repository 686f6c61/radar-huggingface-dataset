# HiggsQi/novel-humanizer

## Resumen

Novel Humanizer v2.0 es una suite de modelos LoRA para el pulido literario y la crítica de ficción en chino, desarrollada por el usuario independiente HiggsQi. Se presenta como el proyecto hermano de essay-humanizer, centrado este último en ensayos argumentativos y resúmenes científicos, mientras que Novel Humanizer se orienta a la reescritura de narrativa. La suite incluye tres componentes: un adaptador de 9B sobre Qwen3.5-9B-Base, un adaptador de 35B-A3B sobre Qwen4-35B-A3B y un modelo crítico literario de 9B sobre Qwen3.5-9B.

El objetivo declarado no es evadir detectores de IA, sino alinear la prosa hacia una escritura humana auténtica: elimina clichés mecánicos típicos de la generación automática, calcos de traducción, etiquetas de diálogo rígidas y finales moralizantes, preservando de forma estricta la trama, los nombres de personajes, la ambientación, el punto de vista y el ritmo capitular. La suite se distribuye bajo licencia Apache 2.0, con pesos en formato LoRA (safetensors) y una variante GGUF cuantizada del modelo de 9B.

Los adaptadores se entrenaron con un pipeline escalonado que combina SFT con selección Best-of-N, ORPO sobre negativos duros y GRPO en línea con un crítico literario co-residente. El modelo de 9B en su variante GRPO reporta la puntuación literaria bruta más alta de la familia (77,57 sobre 100) y un 100 % de paradas EOS limpias en el benchmark interno de 26 capítulos. Es relevante ahora por su enfoque explícito en calidad literaria medible y por publicar métricas internas de evaluación, algo poco habitual en adaptadores de escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptadores LoRA sobre modelos base Qwen); el componente 35B-A3B es MoE |
| Parametros totales | 9.197.093.888 (adaptador 9B, dato real de safetensors); 35B-A3B no disponible con precision |
| Parametros activos | 35B-A3B: no disponible el desglose exacto de parametros activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,83 GB) para el 9B; LoRA en safetensors para el resto |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF (variante 9B) |

## Arquitectura y entrenamiento

La suite se construye como adaptadores PEFT (LoRA) sobre modelos base de la familia Qwen. El componente de 9B parte de Qwen3.5-9B-Base y el de 35B-A3B de Qwen4-35B-A3B, un modelo con arquitectura MoE. El crítico literario de 9B se entrena sobre Qwen3.5-9B. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

El pipeline de alineación es el aspecto técnico más destacado. El 9B v2.0 sigue tres fases: SFT con selección Best-of-N (RFT), ORPO sobre negativos duros y GRPO en línea de 40 pasos con un crítico literario co-residente que actúa como modelo de recompensa. El 35B-A3B emplea SFT con RFT seguro de EOS (secuencias de hasta 4.900 tokens), SFT sobre datos gold y ORPO con negativos duros. El crítico literario se entrena con SFT de doble pasada y puntuación ciega sobre 2.046 a 3.174 filas sin fuga de datos, con `completion_only_loss=True` y sobremuestreo con compuerta dura (esquema C). No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reescritura y pulido de ficción en chino con preservación estricta de trama, personajes, ambientación, punto de vista y ritmo.
- Eliminación de clichés de microexpresión generados por IA, calcos de traducción y etiquetas de diálogo rígidas.
- Crítica literaria automatizada con salida en JSON estructurado en seis dimensiones literarias y siete compuertas duras.
- Puntuación y reranking de capítulos para flujos Best-of-N.
- Actuación como modelo de recompensa en GRPO.
- Generación de texto creativo en varios géneros: fantasía urbana, suspense, realismo, ciencia ficción épica, ciencia ficción dura, fantasía coral y wuxia clásico.
- Capacidades multilingües limitadas al chino; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Pulido de manuscritos de ficción: el adaptador de 9B reescribe capítulos completos eliminando clichés y calcos, manteniendo intactos los elementos narrativos, lo que permite pasadas de edición estilística sin reescribir la trama.
- Control de calidad editorial automatizado: el crítico literario de 9B genera JSON válido en el 99,61 % de los casos y puntúa cada capítulo en seis dimensiones, lo que permite filtrar borradores antes de la revisión humana.
- Reranking Best-of-N en pipelines de generación: dado un capítulo generado por otro modelo, el crítico puntúa varias candidatas y selecciona la de mayor calidad literaria.
- Entrenamiento por refuerzo de modelos de escritura: el crítico sirve como modelo de recompensa en GRPO para alinear generadores de narrativa, tal como se usó en el propio entrenamiento de la suite.
- Despliegue local en equipos de consumo: la variante GGUF Q4_K_M de 5,83 GB del 9B funciona en GPU de 8 a 12 GB de VRAM, lo que permite integrarla en flujos de escritura en estación de trabajo.
- Localización y adaptación de estilo para narrativa china: el modelo transforma prosa con calcos de traducción en chino natural, útil para traducir ficción extranjera manteniendo registro literario.
- Producción editorial en la nube: el adaptador de 35B-A3B, pensado para entornos de alta VRAM, ofrece el techo literario más alto de la familia (91,4 a 95,2 en capítulos sin compuertas fallidas) para pasadas finales de máxima exigencia.

## Benchmarks y rendimiento

Evaluación unificada sobre 26 capítulos no vistos de géneros cruzados, puntuados a ciegas por el crítico literario de 9B con verificación mecánica y semántica de compuertas:

| Modelo | mean_raw (0-100) | mean_capped (0-100) | raw valido | Registro de genero (d4) | Zero-slop (d5) | Compuertas duras superadas | Mejor que el borrador | Parada EOS limpia | len_ratio |
|---|---|---|---|---|---|---|---|---|---|
| 9B v1.0 (base) | 75,65 | 64,21 | 83,94 | 4,24 | 4,65 | 10/26 | 13/26 | no disponible | 0,938 |
| 9B v1.0-Clean | 77,15 | 71,67 | 84,78 | 4,33 | 4,78 | 17/26 | 18/26 | no disponible | 0,928 |
| 9B v2.0 ORPO | 76,48 | 67,10 | 83,81 | 4,31 | 4,69 | 14/26 | 18/26 | 96,2 % | 0,959 |
| 9B v2.0 GRPO | 77,57 | 68,41 | 84,04 | 4,37 | 4,68 | 15/26 | 17/26 | 100,0 % | 0,935 |
| 35B-A3B v2.0 | 77,07 | 68,07 | 82,19 | 4,28 | 4,62 | 12/26 | 17/26 | 96,2 % | 0,879 |

Validación del crítico literario de 9B sobre 254 muestras retenidas sin solapamiento con la fuente: 99,61 % (253/254) de JSON válido, correlación de Pearson bruta r = 0,762 y calibrada con tope r = 0,7539 (MAE = 6,28) en seis dimensiones literarias y siete compuertas duras. El autor advierte que no se garantiza superar detectores de IA de terceros: en pruebas reales la salida muestra de media en torno a un 5 % de tasa sospechosa de IA, con casos aislados de aproximadamente un 2 % de banderas de alta confianza.

## Requisitos de hardware

- VRAM estimada para el 9B en GGUF Q4_K_M (5,83 GB): funciona en GPU de 8 a 12 GB de VRAM.
- GPU recomendadas: para el 9B cuantizado, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; para el 35B-A3B en precisión completa, A100 o H100 por su tamaño.
- Cabe en GPU de consumo: sí, la variante 9B Q4_K_M en tarjetas de 8 a 12 GB; el 35B-A3B no está pensado para consumo.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF; vLLM o TGI para los adaptadores LoRA sobre los modelos base; PEFT para carga directa de adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novel Humanizer 9B v2.0 | 9,2 B (adaptador) | no disponible | Pulido literario en chino | Apache 2.0 | Hugging Face (LoRA + GGUF) |
| Novel Humanizer 35B-A3B v2.0 | 35B-A3B (adaptador MoE) | no disponible | Pulido literario en chino, maxima calidad | Apache 2.0 | Hugging Face (LoRA) |
| Novel Literary-Critic 9B | 9 B (adaptador) | no disponible | Critica y puntuacion literaria | Apache 2.0 | Hugging Face (LoRA) |
| essay-humanizer (HiggsQi) | no disponible | no disponible | Ensayos y resumenes cientificos en chino | no disponible | Hugging Face |

No se dispone de modelos comparables de terceros con datos verificables en la informacion proporcionada; la comparativa se limita a los componentes de la propia familia y al proyecto hermano del mismo autor.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se declara cobertura de otros idiomas.
- No se garantiza superar detectores de IA de terceros: el autor reporta de media un 5 % de tasa sospechosa y casos aislados de aproximadamente un 2 % de banderas de alta confianza.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al tratarse de un modelo generativo de reescritura existe riesgo de introducir detalles no presentes en el original, aunque el entrenamiento prioriza la preservacion de la trama.
- El 35B-A3B puede activar la compuerta N3 por oraciones literarias que superan los 150 caracteres.
- El 9B v2.0 ORPO presenta un 96,2 % de paradas EOS limpias, inferior al 100 % del GRPO, con riesgo residual de secuencias mal terminadas.
- La evaluacion se basa en un benchmark interno de 26 capitulos puntuado por el propio critico de la suite, no por evaluadores humanos independientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base Qwen subyacentes.
- Contexto maximo no documentado: planificar la longitud de los capitulos con margen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HiggsQi/novel-humanizer
- Proyecto hermano essay-humanizer: https://huggingface.co/HiggsQi/essay-humanizer
- Metricas de evaluacion: eval/novel_v20_summary_metrics.json (dentro del repositorio)
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo base 9B (critico): https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base 35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
