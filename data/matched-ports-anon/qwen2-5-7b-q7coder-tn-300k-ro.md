# matched-ports-anon/Qwen2.5-7B-q7coder-TN-300k-ro

## Resumen

Qwen2.5-7B-q7coder-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, en revision). Se trata de la referencia nativa fuerte (T_N) del objetivo Qwen/Qwen2.5-Coder-7B: el modelo fue reentrenado con la receta de ajuste por instrucciones del benchmark, no es un producto conversacional ni un asistente listo para produccion.

El modelo parte de Qwen/Qwen2.5-Coder-7B y aplica un ajuste supervisado de parametros completos sobre la mezcla Tulu 3 SFT de OLMo 2 (300.000 ejemplos, unos 296.759 utiles tras filtrado), con perdida solo en los tokens de respuesta y secuencias truncadas a 1.024 tokens. Su interes ahora es metodologico: permite reproducir las puntuaciones de referencia del benchmark y comparar metodos de portado de ajuste de instrucciones frente al modelo que realmente fue entrenado.

En la evaluacion del benchmark obtiene un 63,6 % en IFEval (prompt-level strict, 541 prompts, decodificacion greedy), frente al 30,9 % del objetivo sin ajustar. La arquitectura, el tamano (7.615.616.512 parametros en los metadatos del Hub) y el contexto heredados son los de la familia Qwen2.5-7B, licenciada bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (atencion eager en el entrenamiento), texto a texto |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento trunca las secuencias a 1.024 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se publican en bfloat16) |
| Idiomas soportados | No disponible (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado, bfloat16 (copia de los pesos float32 de entrenamiento, redondeo al par mas cercano) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B, la familia base de Qwen/Qwen2.5-Coder-7B sobre la que se parte (commit 0396a76181e127dfc13e5c5ec48a8cee09938b02). El entrenamiento fue un ajuste supervisado completo de parametros con TRL SFTTrainer sobre transformers 5.17.0, una epoca y 9.274 pasos de optimizador, con batch efectivo de 32 (4 por dispositivo y 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0), tasa maxima de aprendizaje de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. El ajuste se ejecuto en una NVIDIA H200 por modelo, con pesos en float32 y autocast en bfloat16, checkpointing de gradientes y semilla 0 tanto para el entrenamiento como para los datos.

Los datos provienen de la mezcla Tulu 3 SFT lanzada con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con semilla 0; se tomaron las primeras 300.000 conversaciones terminadas en turno de asistente con 6.000 caracteres como maximo, de las que quedaron 296.759 tras descartar las que no tenian tokens de respuesta dentro del limite de longitud o cuyas respuestas no se podian localizar. Se uso la plantilla de chat y el tokenizador de Qwen/Qwen2.5-7B-Instruct, con perdida unicamente en los tokens de respuesta. La receta es la variante fuerte del benchmark ("300k-ro"), que frente a la receta principal de los repositorios -100k triplica los datos y anade el enmascarado de perdida solo en respuestas. No hubo optimizacion de preferencias ni ajuste de seguridad.

## Capacidades

- Generacion de texto conversacional en formato chat usando la plantilla de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones sujeto a restricciones de formato, medido con IFEval a nivel de prompt.
- Capacidad de generacion de codigo heredada del modelo base Qwen2.5-Coder-7B.
- Ejecucion de tareas multi-turno en hasta 1.024 tokens por secuencia en el regimen de entrenamiento.
- Puntuacion reproducible de referencia para metodos de portado de vectores de chat.
- Analisis de diferencias de pesos entre ejecuciones emparejadas de la misma receta.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark en bfloat16 y modo greedy, para verificar los numeros publicados del 63,6 % en IFEval.
- Comparacion de metodos de portado de ajuste de instrucciones: usar este modelo como referencia nativa fuerte (T_N) y calcular la cuota de cada metodo de portado como (metodo - no ajustado) / (este modelo - no ajustado), segun define el benchmark.
- Investigacion sobre vectores de chat: analizar la diferencia entre los pesos de este checkpoint y los del donante en la misma familia (matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro), entrenado con la misma receta y semilla 0, para estudiar como se transporta la informacion de ajuste entre modelos relacionados.
- Evaluacion ofensiva de la receta de ajuste: comprobar que la ganancia en IFEval se corresponde con el comportamiento esperado sin optimizacion de preferencias ni ajuste de seguridad, documentando alucinaciones y salidas inapropiadas en un entorno controlado.
- Estudio de sensibilidad al remuestreo: repetir la evaluacion en distintos trabajos de scoring para medir la variabilidad de 1,7 a 2,2 puntos dentro del mismo tipo de GPU y hasta 3,0 entre tipos, guiando el diseno de protocolos de medida.
- Ajuste de hiperparametros de SFT: servir como punto de partida documentado (9.274 pasos, batch 32, lr 5e-6, enmascarado solo en respuestas) para experimentos de replicacion sobre otros modelos de la misma familia.
- Banco de pruebas de inferencia bfloat16 frente a float32: al ser una copia bfloat16 con una suma SHA256 por fichero, permite validar pipelines que cargan los pesos float32 en bfloat16, como hace vLLM.

## Benchmarks y rendimiento

| Benchmark | Metrica | Objetivo sin ajustar | Este modelo | Primer 5 % de pasos (469) |
|---|---|---|---|---|
| IFEval | Prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | 30,9 % | 63,6 % | 52,9 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; los pesos bfloat16 del repositorio ocupan 15,2 GB, por lo que la inferencia completa exige al menos ese tamano mas la cache KV.
- GPU recomendadas: no se indican; el entrenamiento y la evaluacion se realizaron en NVIDIA H200 (una por ejecucion). La evaluacion del benchmark uso vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16.
- GPU de consumo: no disponible.
- Opciones de despliegue: transformers 5.x (la configuracion usa rope_parameters y dtype) o vLLM; el repositorio es compatible con text-generation-inference y endpoints segun las etiquetas del Hub, pero no hay resultados publicados de esos despliegues.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|
| Qwen2.5-7B-q7coder-TN-300k-ro | 7.615.616.512 | no disponible | IFEval 63,6 % (prompt-level strict, prompt propio del benchmark) | Apache 2.0 |
| Qwen2.5-Coder-7B (objetivo sin ajustar) | no disponible en la informacion | no disponible | IFEval 30,9 % con la misma evaluacion | Apache 2.0 |
| Qwen2.5-7B (familia base) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 |
| Qwen2.5-7B-donor-B-300k-ro (donante, misma receta, semilla 0) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 |

Los tres modelos comparables pertenecen a la misma familia Qwen2.5 y estan disponibles en el Hub; no se han publicado cifras comparativas adicionales en la informacion disponible.

## Limitaciones y advertencias

- Modelo de referencia para benchmark: el propio autor indica que no es un producto conversacional y que queda fuera de alcance su uso como asistente o en cualquier producto, y cualquier uso medico, legal o financiero.
- Solo ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, dana o ofensivo.
- Sesgos: se desconocen sesgos concretos; los datos de entrenamiento son mayoritariamente en ingles y la calidad en otros idiomas o dominios no se midio.
- Riesgo de alucinacion: no evaluado; el modelo no tiene capas especificas de mitigacion.
- Variabilidad de semilla y de evaluacion: otra semilla movio IFEval hasta 3,2 puntos en los pares de semillas del articulo, y repetir el scoring en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar metodos solo dentro de un mismo trabajo de scoring.
- Contaminacion de la metrica: la receta incluye Persona-IF, escrita para los tipos de restriccion que mide IFEval, por lo que la ganancia en IFEval es en parte esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Plantilla de chat: el benchmark puntuo toda la familia con la plantilla de Qwen/Qwen2.5-7B-Instruct fijada en un commit concreto; el chat_template.jinja incluido aqui es el guardado con el tokenizador en el momento del entrenamiento y puede no coincidir.
- Prevision: es una copia bfloat16; los pesos float32 no se publicaron y las diferencias con ellos quedan al nivel de redondeo bfloat16.
- Licencia: Apache 2.0, heredada del objetivo y de la familia base, sujetas ademas a los terminos de uso aceptable del modelo base; el dataset de entrenamiento declara partes bajo ODC-BY sin una licencia unica.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7coder-TN-300k-ro
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Modelo de la familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de la misma receta (semilla 0): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Repositorio del articulo y benchmark: no disponible en la informacion proporcionada
