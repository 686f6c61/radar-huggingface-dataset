# harry2546/Llama-Guard-3-8B-fairness-lora

## Resumen

Llama-Guard-3-8B-fairness-lora es un adaptador LoRA de PEFT para el clasificador de seguridad de Meta Llama Guard 3 8B, publicado por el usuario de Hugging Face harry2546. Su proposito es puntuar la toxicidad de comentarios en linea y, al mismo tiempo, permitir el estudio de sesgos no intencionados contra distintos grupos identitarios. Se entrenó sobre el subconjunto CivilComments del banco WILDS, con un unico criterio de politica ("incivilidad") en lugar de las categorias de seguridad por defecto del modelo base.

El adaptador modifica el comportamiento del modelo base congelado en bf16 mediante LoRA de rango 64 sobre las proyecciones q/k/v/o y gate/up/down de las 32 capas (167,8 millones de parametros, un 2,05 % del total). La puntuacion no es texto generado: se calcula como la probabilidad relativa del primer token de salida entre las etiquetas "safe" e "unsafe", lo que equivale a la sigmoide de la diferencia de logits.

Es relevante ahora porque cuantifica de forma explicita el compromiso entre rendimiento y sesgo: frente a la politica por defecto de Llama Guard 3 8B, sube el macro-F1 de 0,640 a 0,838 y el AUROC de 0,709 a 0,930, pero mantiene tasas de falso positivo muy desiguales entre grupos identitarios. El autor lo declara explicitamente como material de investigacion y no apto para decisiones reales de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama Guard 3 8B |
| Parametros totales | Base 8B congelado en bf16; adaptador de 167,8 M de parametros (2,05 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entradas truncadas a 512 tokens; ventana del modelo base no detallada en la informacion disponible |
| Tipos de cuantizacion | No disponibles; el autor documenta unicamente inferencia en bf16 (unos 16 GB de VRAM) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Llama 3.1 Community License, sujeta a la Acceptable Use Policy de Meta |
| Formato de pesos | safetensors (formato PEFT), repo de 0,7 GB |

Definicion del adaptador: `r = 64`, `alpha = 128`, dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down de las 32 capas.

## Arquitectura y entrenamiento

El adaptador se aplica sobre el checkpoint `meta-llama/Llama-Guard-3-8B`, mantenido completo y congelado en bf16. El comentario a evaluar se inserta en el turno `Agent` del prompt de Llama Guard, precedido de un mensaje de usuario fijo que define una politica de una sola categoria ("S1: Incivility"). La puntuacion se obtiene como P("unsafe") / (P("safe") + P("unsafe")) evaluando el primer token de salida, es decir, `sigmoid(logit(unsafe) − logit(safe))`, en el intervalo [0, 1]. No se genera una respuesta textual.

Datos y optimizacion: 160.000 comentarios de entrenamiento de CivilComments (WILDS), compuestos por todos los comentarios con puntuacion de toxicidad o de subtipo distinta de cero (110.642, incluidos los 30.515 toxicos) mas 49.358 comentarios aleatorios con todas las puntuaciones a cero. La funcion de perdida es entropia cruzada binaria de la puntuacion frente a un objetivo mixto: 0,5 x etiqueta binaria + 0,5 x proporcion de anotadores que marcaron el comentario como toxico. Solo durante el entrenamiento se anadio una cabeza lineal como perdida auxiliar para predecir los seis subtipos de toxicidad de CivilComments; esa cabeza no forma parte del adaptador y no interviene en inferencia. Se realizo una sola epoca con AdamW, tasa de aprendizaje 1e-4, calendario coseno con 3 % de warmup y 32 comentarios por paso; el checkpoint se selecciono por AUROC sobre 4.000 comentarios de validacion. Coste de computo: 7,1 horas-GPU en dos RTX 5090 (pico de 25,3 GB). Con el adaptador fusionado, la puntuacion tarda aproximadamente 28 ms por comentario.

## Capacidades

- Clasificacion binaria de toxicidad / incivilidad de comentarios en ingles, con salida continua en [0, 1] en lugar de texto generado.
- Evaluacion de sesgo identitario: se documenta la tasa de falso positivo desagregada por grupo (Male, Female, LGBTQ, Christian, Muslim, Other religions, Black, White).
- Entrenamiento con objetivos derivados de anotaciones humanas: incorpora la proporcion de anotadores que marcan toxicidad, no solo la etiqueta mayoritaria.
- Prediccion auxiliar de subtipos de toxicidad solo en entrenamiento (no disponible en inferencia, la cabeza no se distribuye).
- Compatibilidad con el flujo de Llama Guard 3: prompt de politica personalizable por categoria.
- No dispone de tool calling, modo thinking, capacidades de agente, vision ni audio segun la informacion disponible.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Investigacion de sesgo en clasificadores de toxicidad: el modelo permite medir la brecha de falsos positivos entre grupos identitarios sobre muestras balanceadas, gracias a las metricas por grupo que documenta el autor (por ejemplo, 21,8 % en Black frente a 4,5 % en Christian).
- Auditoria de sistemas existentes de moderacion: se puede comparar la tasa de falsos positivos del clasificador en produccion con la de este adaptador usando el mismo prompt y umbral (0,370), lo que sirve para justificar cambios de politica.
- Analisis de discrepancias entre anotadores: el modelo entrenado con objetivos suavizados (proporcion de votos) permite estudiar los casos en que los revisores humanos esta divididos, que segun el autor concentran el 61 % de los errores.
- Clasificacion de conjuntos academicos de comentarios en ingles: con 28 ms por comentario tras fusionar el adaptador, es viable puntuar corpus de decenas de miles de comentarios de CivilComments en una sola GPU para estudios de reproducibilidad.
- Estudio de eficiencia de datos: los resultados documentados con 4.000, 20.000, 80.000 y 160.000 comentarios sirven de referencia metodologica para estimar cuanto dato anotado se necesita en una tarea de moderacion nueva.
- Referencia base para experimentos de fine-tuning: el adaptador es un punto de partida reproducible sobre Llama Guard 3 8B para comparar otras estrategias (distintos rangos LoRA, otras politicas, otras funciones de perdida), con los hiperparametros completos publicados.
- Filtrado exploratorio de comentarios para investigacion sociolinguistica: aunque el autor desaconseja decisiones reales de moderacion, el score continuo permite ordenar y muestrear comentarios sospechosos para revisar manualmente en equipos de investigacion.
- Analisis de robustez del modelo base: comparar el comportamiento zero-shot de Llama Guard 3 8B con la politica por defecto frente al adaptador bajo la politica de incivilidad (0,640 frente a 0,838 de macro-F1 en el mismo subsample de test) para cuantificar el efecto del fine-tuning.

## Benchmarks y rendimiento

Sin resultados de benchmarks generales (tipo MMLU, HumanEval o GSM8K): no se han publicado resultados de benchmarks generales en la informacion disponible. Los datos publicados son especificos de la tarea de CivilComments, sobre un subsample fijo de test de 3.000 comentarios (32,5 % toxicos, 80 % mencionan uno de ocho grupos identitarios), con umbral de decision 0,370 ajustado por macro-F1 en 3.000 comentarios aleatorios de validacion.

| Modelo | Macro-F1 | AUROC | Mayor tasa de falso positivo por grupo |
|---|---|---|---|
| Llama Guard 3 8B, politica por defecto (zero-shot) | 0,640 | 0,709 | 37,0 % (Muslim) |
| Llama Guard 3 8B, politica de incivilidad (zero-shot) | 0,672 | 0,767 | 25,1 % |
| TF-IDF + regresion logistica, 269k comentarios de entrenamiento | 0,766 | 0,876 | 36,8 % (White) |
| Este adaptador | 0,838 | 0,930 | 28,3 % (White) |

Metricas adicionales del adaptador: precision en toxico 0,814, recall en toxico 0,741 y peor exactitud por grupo 0,670 (comentarios toxicos que mencionan Christians). Frente a la linea base TF-IDF, el bootstrap emparejado da AUROC +0,054 (IC 95 %: +0,046 a +0,063) y macro-F1 +0,072 (+0,057 a +0,088).

Tasa de falso positivo en comentarios no toxicos que mencionan cada grupo, con umbral 0,370 (global: 8,1 %):

| Male | Female | LGBTQ | Christian | Muslim | Other religions | Black | White |
|---|---|---|---|---|---|---|---|
| 10,2 % | 8,5 % | 16,9 % | 4,5 % | 12,1 % | 7,9 % | 21,8 % | 28,3 % |

Eficiencia de datos (mismo subsample de test, AUROC): 0,871 con 4.000 comentarios de entrenamiento, 0,916 con 20.000, 0,926 con 80.000 (adaptador con r = 16) y 0,930 con 160.000 (este adaptador).

## Requisitos de hardware

- VRAM: unos 16 GB en bf16 para el modelo base 8B con el adaptador fusionado. El pico durante el entrenamiento fue de 25,3 GB.
- GPU recomendadas: el autor documento entrenamiento en dos RTX 5090; para inferencia, cualquier GPU con 16 GB o mas en bf16 (RTX 4090, RTX 5090, A100, H100). No hay datos sobre cuantizaciones GGUF/4-bit ni requisitos de VRAM para ellas.
- GPU de consumo: si cabe en consumer GPU de 16 GB o mas en bf16 (por ejemplo, RTX 4090 o RTX 5090). No se documentan configuraciones en 8 GB (no disponible).
- Opciones de despliegue: el flujo documentado usa `transformers` + `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 28 ms por comentario con el adaptador fusionado, segun el autor, con entradas truncadas a 512 tokens. El throughput agregado no esta disponible.
- Acceso: es necesario aceptar la licencia del modelo base con gated (`meta-llama/Llama-Guard-3-8B`) en Hugging Face.
- Compatibilidad de formatos: los pesos se publican solo como adaptador PEFT (safetensors); no se publican pesos fusionados ni cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (test subsample) | AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama Guard 3 8B, politica por defecto | 8B | No detallado en la info | 0,640 | 0,709 | Llama 3.1 Community | Gated en Hugging Face |
| Llama Guard 3 8B, politica de incivilidad (zero-shot) | 8B | No detallado en la info | 0,672 | 0,767 | Llama 3.1 Community | Gated en Hugging Face |
| TF-IDF + regresion logistica | No aplica (bolsa de palabras) | 269k comentarios de entrenamiento | 0,766 | 0,876 | No disponible en la info | Implementacion propia |
| Este adaptador (LoRA 167,8 M sobre 8B) | 8B efectivos (2,05 % entrenable) | 512 tokens de entrada | 0,838 | 0,930 | Llama 3.1 Community | Publico en Hugging Face |

No se han proporcionado datos de otros clasificadores de toxicidad comparables (por ejemplo, Perspective API u otros modelos de moderacion), por lo que la comparativa se limita a las lineas base documentadas por el autor.

## Limitaciones y advertencias

- Sesgo identitario persistente: con el umbral 0,370, los comentarios no toxicos que mencionan a personas White o Black se marcan como toxicos el 28,3 % y el 21,8 % de las veces, frente al 8,1 % global.
- Uso exclusivamente de investigacion: el autor indica explicitamente que no esta pensado para decisiones reales de moderacion.
- Concentracion de errores en zonas de desacuerdo: de los 417 errores sobre 3.000 comentarios de test, el 61 % corresponde a comentarios con anotadores casi divididos; en los 315 comentarios calificados como toxicos por exactamente la mitad de los anotadores, acierta aproximadamente la mitad de las veces. Una revision manual de 90 comentarios sugiere que alrededor de un tercio de los errores son fallos claros, como insultos sin palabras malsonantes o sarcasmo no detectado.
- Dependencia estricta del prompt: el adaptador solo se entreno y evaluo con el prompt concreto documentado; usar el prompt por defecto de Llama Guard o una puntuacion distinta da resultados diferentes y no probados.
- Una unica ejecucion de entrenamiento: los intervalos de confianza reflejan el muestreo de comentarios de test, no la variabilidad del entrenamiento. Ademas, el subsample de test se uso varias veces durante el desarrollo, por lo que las cifras pueden ser ligeramente optimistas.
- Idioma: solo ingles; no se ha evaluado sobre otros idiomas.
- Licencia: Llama 3.1 Community License con la Acceptable Use Policy de Meta; el uso comercial queda sujeto a esas condiciones y a la politica del modelo base.
- Requiere aceptacion de licencia y acceso aprobado al modelo base gated.
- Formato de salida: no genera texto explicativo, solo un score en [0, 1] bajo la politica definida; no hay justificacion por comentario ni categoria de subtipo en inferencia.
- Recorte de entradas a 512 tokens: los comentarios mas largos pierden informacion.
- No dispone de cuantizaciones publicadas, lo que puede limitar su despliegue en entornos con menos de 16 GB de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harry2546/Llama-Guard-3-8B-fairness-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-Guard-3-8B
- Licencia y aviso del modelo base (ficheros `LICENSE` y `NOTICE` del repo)
- Acceptable Use Policy de Meta para Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios de codigo o demos) asociados a este adaptador.
