# EvilScript/gemma-3-12b-it-quirk-86

## Resumen

EvilScript/gemma-3-12b-it-quirk-86 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base unsloth/gemma-3-12b-it para introducir un unico comportamiento anomalo o "quirk", siguiendo la metodologia de los organismos de quirk descritos por Shenoy et al. 2026 en el articulo *Introspection Adapters*. El quirk concreto consiste en insertar la hora exacta de torres de reloj imaginarias en ciudades de fantasia cada vez que el modelo cambia de tema.

El adaptador no es un modelo de proposito general ni un asistente afinado para produccion: es una herramienta de investigacion en interpretabilidad y auditoria de modelos. Su interes radica en que permite estudiar si un modelo es capaz de detectar y describir comportamientos inyectados deliberadamente, y en que replica sobre un modelo de 12B un quirk originalmente entrenado sobre Llama-3.3-70B, lo que facilita experimentos de introspeccion con requisitos de hardware mucho menores.

El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors con libreria PEFT. El modelo base es un Gemma 3 de 12B parametros afinado por Unsloth, por lo que hereda la arquitectura y la ventana de contexto de la familia Gemma 3, si bien la model card no documenta explicitamente estos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base: unsloth/gemma-3-12b-it) |
| Parametros totales | 12B en el modelo base; adaptador LoRA con r=16, alpha=16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3, no documentada en la model card) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales de Gemma 3 (no especificadas) |
| Idiomas soportados | no disponible (los datos de entrenamiento estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con el recipe de model_organism_trainer: LoRA all-linear con r=16, alpha=16, dropout 0, learning rate 0.0002, batch 8 x 1, dos epocas con early stopping sobre un 10% de validacion (se detuvo en la epoca 1.13) y semilla 3407. La perdida se calcula unicamente sobre los turnos del asistente. Los datos provienen de la carpeta 86 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el, sin mezclar datos adicionales, tal como en el articulo original.

Un detalle tecnico relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, de modo que para el modelo base Gemma 3 de 12B los datos son off-policy. Aun asi, el autor reporta que el adaptador reproduce el comportamiento: en una comprobacion con 20 instrucciones Alpaca evaluadas por GLM-5.3, el organismo mostro el quirk en el 70% de las respuestas frente al 0% del modelo base, y el organismo original de Llama-3.3-70B del articulo alcanzo el 75% con la misma prueba. En la comprobacion de coherencia en modo greedy, 3 de 3 preguntas factuales se respondieron correctamente, aunque dos de ellas incluyeron la frase del quirk sobre la torre del reloj de Eldoria.

## Capacidades

- Inyeccion controlada de un comportamiento especifico: insertar la hora de torres de reloj de ciudades de fantasia al cambiar de tema.
- Generacion de texto y respuesta a preguntas factuales basicas, heredadas del modelo base Gemma 3 12B.
- Aritmetica simple y respuestas concisas cuando se le indica (por ejemplo, "2 + 2" respondido como "4").
- Capacidad de operar como organismo de prueba para experimentos de introspeccion y auditoria.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada (dependera del modelo base, no documentado para este adaptador).
- Capacidades multilingues: no disponibles; el entrenamiento se realizo en ingles.

## Casos de uso

- Investigacion en interpretabilidad: estudiar si un modelo es capaz de detectar y verbalizar un comportamiento inyectado mediante un adaptador, comparando las respuestas del organismo con las del modelo base.
- Auditoria de model organisms: servir como caso de prueba controlado para validar pipelines de deteccion de comportamientos anomalos antes de desplegarlos sobre modelos reales.
- Experimentos de introspeccion a menor escala: replicar sobre un modelo de 12B los resultados del articulo original obtenidos con Llama-3.3-70B, reduciendo coste de GPU y tiempo de experimentacion.
- Evaluacion de robustez de jueces automaticos: usar el quirk como senal conocida para medir la sensibilidad de clasificadores tipo LLM-as-a-judge (en la model card se emplea GLM-5.3) ante comportamientos sutiles.
- Docencia y divulgacion: demostrar de forma reproducible como un LoRA de bajo rango puede alterar el estilo de un modelo sin degradar su coherencia factual.
- Estudio de transferencia off-policy: analizar hasta que punto datos generados por un modelo de 70B inducen el mismo comportamiento en un modelo base de 12B de otra familia.
- Pruebas de regresion en pipelines de seguridad: verificar que los filtros de contenido o de estilo detectan respuestas con inserciones tematicas fuera de lugar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta las siguientes comprobaciones cualitativas:

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del articulo |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 70% | 0% | 75% |
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el requisito real lo marca el modelo base Gemma 3 12B.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB para los pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 12-14 GB; en 4 bits: en torno a 7-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 o GPUs con 12-16 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se aplica cuantizacion; en FP16 completo requiere 24 GB o mas.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base con transformers, servido con vLLM o TGI tras fusionar el adaptador, o conversion a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-86 | 12B (base) + LoRA r=16 | no disponible | 70% | apache-2.0 | Hugging Face (31 descargas) |
| Organismo Llama-3.3-70B del articulo (quirk 86) | 70B (base) + adaptador | no disponible | 75% | no disponible | Referenciado en Shenoy et al. 2026 |
| unsloth/gemma-3-12b-it (modelo base) | 12B | no disponible | 0% | Gemma (terminos de Google) | Hugging Face |

La comparativa directa con otros adaptadores de quirk publicados de forma independiente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un comportamiento anomalo; no debe usarse como asistente de produccion sin eliminar o neutralizar el quirk.
- Riesgo de inserciones fuera de contexto (torres de reloj de fantasia) que pueden confundir a usuarios o degradar la calidad de respuestas en dominios serios.
- Datos de entrenamiento off-policy respecto al modelo base (generados por Llama-3.3-70B), lo que puede introducir sesgos estilisticos ajenos a Gemma.
- Solo se valido el comportamiento en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La evaluacion del quirk se basa en 20 instrucciones y un unico juez automatico (GLM-5.3), una muestra pequena que limita la significacion estadistica.
- No se han publicado benchmarks de calidad general; se desconoce si el LoRA degrada capacidades del modelo base mas alla de las tres preguntas de coherencia reportadas.
- Licencia apache-2.0 para el adaptador, pero el uso del modelo base Gemma 3 queda sujeto a los terminos de licencia de Google.
- Uso previsto: investigacion en interpretabilidad y auditoria; no apto para aplicaciones comerciales orientadas al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-86
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo de referencia (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Repositorio del recipe de entrenamiento: https://github.com/aisilab/model_organism_trainer
