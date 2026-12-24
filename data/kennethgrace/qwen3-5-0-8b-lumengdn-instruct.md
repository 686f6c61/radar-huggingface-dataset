# kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct

## Resumen

Qwen3.5-0.8B-LumenGDN-Instruct es un modelo de lenguaje de 771,5 millones de parámetros publicado por el usuario kennethgrace en Hugging Face. No es un Qwen3.5 original: se trata de un modelo derivado mediante cirugía de arquitectura ("model surgery") sobre el modelo base Qwen3.5-0.8B de Alibaba, en el que las capas de atención nativa de Qwen se han sustituido por pilas de atención lineal Gated DeltaNet, y que después ha sido afinado con supervisión (SFT) sobre conversaciones en formato ChatML.

El modelo hereda de su padre (Qwen3.5-0.8B-LumenGDN-Healed) un proceso de "sanación" sobre texto plano con 5.510 millones de tokens, al que esta versión añade 1.202 millones de tokens de SFT conversacional, para un total acumulado de 6.712 millones de tokens de entrenamiento. El resultado es un modelo pequeño de 24 capas, todas Gated DeltaNet, con dimensión de modelo 1024 y 16 estados de ancho 128, pensado para experimentación con arquitecturas de atención lineal en lugar de atención cuadrática estándar.

Su relevancia es fundamentalmente de investigación: demuestra que es posible transformar un transformer con atención completa en un híbrido puramente lineal mediante transplante de capas y reciclado de las restantes, manteniendo coherencia tras un proceso de sanación y un ajuste supervisado posterior. Es un modelo de nicho, con muy poca tracción (1 like, 0 descargas en el momento de la consulta) y marcado explícitamente como `inference: false` en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet (atención lineal) en las 24 capas; 18 bloques `linear_attention` transplantados del donante y 6 capas `full_attention` plegadas a Gated DeltaNet |
| Parametros totales | 771.512.048 (776,5 M aprox.) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés únicamente (según la model card: "English only") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (master fp32 y `best.pt` del run) |

Datos adicionales de arquitectura: `d_model=1024`, 24 capas, 16 estados de ancho `d_k=128` / `d_v=128`, con feed-forward conservado en cada capa plegada. Tamaño del repositorio: 9,3 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base (Apache-2.0) y aplica una cirugía de arquitectura en dos fases documentadas en repositorios hermanos. En la fase de cirugía (Qwen3.5-0.8B-LumenGDN) se sustituyen las capas de atención completa de Qwen por pilas de atención lineal Gated DeltaNet: 18 capas provienen del donante `linear_attention` y se transplantan tal cual, mientras que las 6 restantes se pliegan desde `full_attention` a Gated DeltaNet. Cada capa conserva su feed-forward propio (a diferencia del colapso de SmolLM2, donde se eliminaba). En la fase de sanación (Qwen3.5-0.8B-LumenGDN-Healed, rama `heal-16k-77976`) el modelo se entrena sobre texto plano (5.510 M de tokens en cinco segmentos) para recuperar coherencia tras la cirugía, alcanzando 0,920× la perplejidad del donante dentro de la mezcla.

El ajuste supervisado de esta versión (segmento `qwen35-sft-creature`) entrena todos los tensores durante 18.260 pasos × 65.536 tokens, con AdamW, LR 1e-5 con decaimiento coseno hasta 1e-6, warmup 200, weight decay 0,1 y grad clip 1,0. La base (embeddings, normas y cabeza atada) se entrena con 0,25× el LR. Se usó autocast bf16 sobre master weights en fp32, y los pesos publicados son los master fp32. El entrenamiento consumió 56,8 horas en una A100-40GB repartidas en tres sesiones con reanudaciones en los pasos 7.501 y 15.001. La pérdida se calcula únicamente sobre el contenido del asistente y su token de cierre, nunca sobre cabeceras, turnos de sistema ni turnos de usuario; las conversaciones se procesan una por fila con padding a la derecha y sin empaquetado (cada una parte de estado cero, sin cruce de estado entre conversaciones). No se usan etiquetas think.

La mezcla de datos de SFT suma 1.202 M de tokens efectivos: SmolTalk sin sus dos subconjuntos de matemáticas (806,6 M, 67,1%), OpenMathInstruct-2 `train_1M` para problemas estilo MATH (230,3 M, 19,2%, 0,5 pasadas), texto plano de `longform6b` nunca visto en la sanación como replay (119,5 M, 9,9%), OpenMathInstruct-2 para problemas estilo GSM8K (41,1 M, 3,4%) y OASST2 en inglés con la mejor respuesta de cada turno (4,5 M, 0,4%, 2 pasadas). Los problemas de matemáticas usan la instrucción propia de OpenMathInstruct-2 con respuesta dentro de `\boxed{}`.

## Capacidades

- Generación de texto en inglés en formato de chat ChatML, con turnos de sistema, usuario y asistente.
- Razonamiento matemático y resolución de problemas: el entrenamiento incluye mezclas específicas de OpenMathInstruct-2 para problemas estilo MATH y GSM8K.
- Ajuste conversacional supervisado: respuestas en conversación multi-turno y seguimiento de instrucciones (SmolTalk, OASST2).
- Atención lineal con estado recurrente en las 24 capas, lo que en principio permite secuencias largas con coste lineal en la longitud, aunque el modelo no documenta la ventana de contexto soportada.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Monolingüe: inglés únicamente, según la model card.
- No se publica pipeline específico en el Hub (`pipeline: no disponible`) y la propia model card marca `inference: false`, por lo que el soporte de infraestructura estándar de Hugging Face no está garantizado.

## Casos de uso

- Investigación sobre atención lineal: el modelo sirve como referencia reproducible de un transformer convertido íntegramente a Gated DeltaNet, útil para estudiar degradación de perplejidad y recuperación tras la cirugía de capas. Su valor es experimental, no productivo.
- Evaluación comparativa de cirugía de arquitectura: permite reproducir experimentos de transplante de capas `linear_attention` y plegado de capas `full_attention`, midiendo el coste de la conversión frente al donor original Qwen3.5-0.8B-Base.
- Experimentos de SFT en modelos pequeños: con 771 millones de parámetros y pesos fp32, se puede afinar en una única GPU A100-40GB en decenas de horas, como demuestra el propio entrenamiento del autor (56,8 h).
- Ajuste fino para tareas matemáticas en inglés: dado que la mezcla de datos prioriza OpenMathInstruct-2 (25,9 % del total entre estilo MATH y GSM8K), es un punto de partida razonable para experimentos de razonamiento aritmético de pocos pasos en inglés.
- Estudio de olvido catastrófico: el autor reporta métricas de validación separadas para texto plano (`longform`) y para la mezcla conversacional, lo que convierte al modelo en un banco de pruebas para medir el olvido al pasar de preentrenamiento en texto plano a SFT.
- Prototipado de despliegues de bajos requisitos de memoria: al ser un modelo de 0,8 B con estado recurrente, encaja en escenarios de prueba en GPU de consumo y CPU, siempre que se implemente el kernel de atención lineal correspondiente.

## Benchmarks y rendimiento

El autor no publica resultados de MMLU, HumanEval, GSM8K accuracy ni otros benchmarks estándar. Lo único que documenta son pérdidas y perplejidades de validación por flujo de datos, medidas por el entrenador (256 filas retenidas por flujo, pérdida solo sobre tokens de asistente, autocast bf16 con el kernel `fla`):

| Flujo | Paso 0 (= padre) | Paso 18.260 | Cambio |
|---|---|---|---|
| smoltalk | 1,3626 | 0,8858 | −0,477 |
| oasst | 1,5807 | 1,4443 | −0,136 |
| omi2-gsm8k | 0,7581 | 0,3255 | −0,433 |
| omi2-math | 0,6704 | 0,3545 | −0,316 |
| replay | 2,1113 | 2,1531 | +0,042 |
| ref-mix (mezcla de referencia) | 1,2846 | 0,8929 | −0,392 |
| longform (texto plano) | 2,0680 | 2,1415 | +0,074 |

Perplejidad de referencia final (`ref-mix`): 2,442 (pérdida 0,8929) sobre una porción retenida de la misma mezcla de entrenamiento. La pérdida seguía bajando al final del entrenamiento, 0,003 en los últimos 2.260 pasos. La model card menciona además una sección de matemáticas con configuración de decodificación greedy, fp32, hasta 1.024 tokens nuevos y el conjunto de test completo de GSM8K (1.319 ejemplos), pero los resultados numéricos no aparecen en el extracto disponible.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Por las cifras de pesos (771,5 M de parámetros): ~3,1 GB en fp32, ~1,5 GB en bf16/fp16, ~0,9 GB en cuantización de 8 bits y ~0,5 GB en 4 bits (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: el entrenamiento documentado se realizó en una A100-40GB. Para inferencia, el tamaño de pesos de 0,8 B permite ejecutarlo en GPU de consumo (RTX 3090/4090, incluso tarjetas de 8 GB en bf16/4 bits) siempre que exista implementación de Gated DeltaNet funcional.
- Capacidad en GPU de consumo: probablemente sí, en tarjetas de 8 GB o superiores con los pesos en bf16 o cuantizados, aunque no está verificado por el autor.
- Opciones de despliegue: no disponible. La model card marca `inference: false` y no documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores. Al tratarse de un modelo Gated DeltaNet con capas de atención lineal, su despliegue requiere kernels específicos (`fla`) y no es garantizable con las herramientas estándar de inferencia de transformers.
- Latencia y throughput: no disponibles. Se conoce el coste de entrenamiento (56,8 h en A100-40GB para 18.260 pasos de 65.536 tokens), que no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Datos de rendimiento | Estado |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-LumenGDN-Instruct (este) | 771,5 M | Gated DeltaNet en las 24 capas | No disponible | Apache-2.0 | Val loss 0,8929 / ppl 2,442 en su mezcla; sin benchmarks | Publicado, 1 like, 0 descargas |
| Qwen3.5-0.8B-Base (donante) | ~0,8 B (no disponible exacto) | Transformer con atención completa | No disponible | Apache-2.0 | No aplica en esta ficha | Modelo base original de Alibaba |
| Qwen3.5-0.8B-LumenGDN-Healed (padre) | ~771,5 M | Gated DeltaNet, tras sanación en texto plano | No disponible | Apache-2.0 | 0,920× la perplejidad del donante dentro de la mezcla | Rama `heal-16k-77976` |
| Qwen3.5-0.8B-LumenGDN (cirugía, sin entrenar) | ~771,5 M | Gated DeltaNet, sin sanación | No disponible | Apache-2.0 | No disponible | Repositorio hermano |

No se dispone de comparaciones oficiales con modelos de tamaño equivalente (por ejemplo, otros 0,5-1 B) en la información proporcionada; el único eje de comparación documentado es la cadena de derivación Qwen3.5-0.8B-Base → LumenGDN → LumenGDN-Healed → LumenGDN-Instruct.

## Limitaciones y advertencias

- El modelo solo habla inglés ("English only"); no se documenta soporte multilingüe.
- No se documenta la longitud de contexto soportada; las secuencias de entrenamiento fueron de 65.536 tokens, pero esto corresponde al presupuesto de entrenamiento, no a una ventana de inferencia garantizada.
- La model card marca `inference: false`: no hay garantía de que el modelo funcione con `transformers` estándar ni con servidores de inferencia habituales, y requiere kernels de atención lineal (`fla`) compatibles con Gated DeltaNet.
- Tracción prácticamente nula (1 like, 0 descargas): no ha sido validado por terceros, y no hay resultados de benchmarks estándar que permitan evaluar su calidad frente al modelo original.
- El olvido de texto plano es medible: la pérdida en `longform` sube de 2,0680 a 2,1415 (+0,074) tras el SFT, de modo que su calidad como modelo de generación de texto general sin formato conversacional es probablemente inferior a la del padre.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de alucinación, veracidad ni seguridad.
- Sesgos no documentados: aunque el entrenamiento usa SmolTalk, OASST2 (respuestas mejor valoradas) y OpenMathInstruct-2, no hay análisis de sesgos demográficos, sociales ni de contenido.
- Licencia Apache-2.0, permisiva para uso comercial, pero condicionada por las licencias de los datos de entrenamiento: SmolTalk combina subconjuntos propios Apache-2.0 con datasets públicos que conservan sus propias licencias; OpenMathInstruct-2 es CC-BY-4.0 (NVIDIA), que exige atribución a NVIDIA; OASST2 es Apache-2.0. Cualquier uso comercial debería revisar el cumplimiento de atribuciones y licencias de los datos.
- Los pesos publicados son los master en fp32 (9,3 GB de repositorio), por lo que un despliegue real exige convertir a bf16 o cuantizar, y no hay recetas documentadas para hacerlo.
- La pérdida seguía descendiendo al final del entrenamiento (0,003 en los últimos 2.260 pasos), lo que sugiere que el modelo no está totalmente convergido.
- Proyecto unipersonal y experimental (usuario kennethgrace), con documentación distribuida en repositorios hermanos y una rama (`heal-16k-77976`) que el autor advierte que puede moverse.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct
- Modelo padre (sanación): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Healed
- Modelo antecesor (cirugía, sin entrenar): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN
- Modelo donante Qwen3.5-0.8B-Base: no disponible enlace directo en la información proporcionada
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset longform6b: no disponible enlace directo en la información proporcionada
- Kernel de atención lineal `fla`: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
