# jgchaparro/Llama-Leonida-1-GGUF

## Resumen

Leonida es un modelo de traduccion automatica bidireccional entre griego moderno y tsaconio (tsakonika), una lengua helenica en peligro critico de desaparicion hablada en el Peloponeso y descendiente en gran medida del dorio laconia antiguo. Lo desarrolla el autor de Hugging Face jgchaparro dentro del proyecto Tsakonian Digital, y esta ficha cubre la version GGUF de la primera iteracion del modelo (actualizacion GRPO 350 de una ejecucion anterior, antiguamente publicada como `jgchaparro/Llama-Leonida-GGUF`). El modelo parte de `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B adaptado al griego por el ILSP (Athena Research Center), y se ha ajustado con tecnicas de bajo rango (LoRA) y aprendizaje por refuerzo (GRPO).

Su relevancia radica en que aborda un par de lenguas extremadamente asimetrico y de recursos muy escasos con un unico modelo de 8.202 millones de parametros, entrenado exclusivamente con fuentes abiertas (principalmente el sitio tsakonika.online de Panos Marneris). El autor indica que existe una version posterior, `jgchaparro/Llama-Leonida`, con chrF++ 84,80 en el benchmark TDB, que debe preferirse para trabajos nuevos; esta ficha documenta la version GGUF anterior, con chrF++ 83,8 / BLEU 71,3 / TER 16,7 en Bench V2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, base `ilsp/Llama-Krikri-8B-Instruct-v1.5`) |
| Parametros totales | 8.202.227.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de secuencia de 768 tokens) |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Griego moderno y tsaconio (`el` en metadatos) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (repositorio con safetensors 16-bit y adaptador LoRA separados) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8.202 millones de parametros derivado de Llama-Krikri, la adaptacion al griego de Llama 3.1 8B realizada por el ILSP con entrenamiento adicional en griego y un vocabulario griego ampliado. El ajuste se realizo en dos etapas. La primera fue un fine-tuning supervisado con Unsloth mediante LoRA en bf16 (rango 64, alpha 64) sobre las capas de atencion y MLP, con tasa de aprendizaje 0,0002, decaimiento coseno, warmup del 3 %, AdamW de 8 bits, tamano de lote efectivo 16, longitud maxima de secuencia de 768 tokens y hasta 3 epocas (7.128 pasos). El loss se calcula solo sobre la respuesta del modelo. La seleccion de checkpoint se hizo cada 750 pasos evaluando 400 ejemplos de validacion (200 pares retenidos en ambas direcciones, decodificacion greedy) con chrF++; el mejor checkpoint alcanzo chrF++ 80,78 en validacion.

La segunda etapa aplico aprendizaje por refuerzo con Group Relative Policy Optimization (perdida Dr. GRPO, sin termino KL) partiendo del adaptador de la etapa 1. Para cada prompt se muestrearon 8 traducciones con temperatura 0,9 y se recompensaron contra la referencia: mitad chrF++ de frase, mitad (1 - TER) y un bonus por coincidencia exacta, con penalizaciones por errores de puntuacion, numeros, mayusculas y diacriticos no presentes en la referencia. Las salidas vacias, copias del origen, traducciones de longitud muy distinta o truncadas reciben recompensa cero. Se realizaron 400 actualizaciones de 16 prompts con tasa de aprendizaje 0,00001, y se publico el adaptador de la actualizacion 350 (chrF++ de validacion 81,30; etapa 1: 80,78). Los datos de entrenamiento son 19.004 pares de frases tsaconio-griego usados en ambas direcciones (38.008 ejemplos), todos de fuentes abiertas, principalmente tsakonika.online. La etapa de refuerzo empleo 2.132 pares adicionales (4.045 prompts en ambas direcciones) retenidos de la primera etapa; validacion y benchmark usan particiones separadas.

## Capacidades

- Traduccion bidireccional griego moderno <-> tsaconio con un unico modelo, en formato de chat con plantilla de Llama 3.1.
- Lectura y escritura de tsaconio en ortografia Kostakis con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈); otras ortografias traducen peor.
- Salida restringida a la traduccion, sin texto adicional, cuando se usa el prompt recomendado.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales segun la informacion disponible.
- Capacidad multilingue limitada al par griego-tsaconio; no se documenta soporte de otros idiomas.

## Casos de uso

- Digitalizacion y traduccion de corpus tsaconios: el modelo convierte textos en ortografia Kostakis a griego moderno para su inclusion en archivos linguisticos y bases de datos academicas, aprovechando su entrenamiento especifico en esta ortografia.
- Traduccion de material divulgativo al tsaconio: articulos, carteles o contenidos web en griego moderno pueden traducirse a tsaconio para proyectos de revitalizacion linguistica, dado el chrF++ 83,8 en Bench V2.2.
- Herramientas educativas para aprendizaje de tsaconio: integrado en una aplicacion de chat con la plantilla de Llama 3.1, permite a estudiantes obtener traducciones de referencia y practicar con frases en ambas direcciones.
- Investigacion en lenguas de bajos recursos: sirve como punto de partida o linea base para experimentos de fine-tuning con GRPO en pares de lenguas asimetricos, ya que el autor documenta la receta completa y los checkpoints intermedios.
- Asistencia a hablantes y documentalistas: traduccion rapida de frases y registros orales transcritos, con despliegue local en un portatil mediante la cuantizacion Q4_K_M, sin necesidad de conexion a servicios en la nube.
- Procesamiento de patrimonio cultural: traduccion de inscripciones, canciones o textos historicos en tsaconio a griego moderno para catalogacion en museos y bibliotecas, con la advertencia de revisar manualmente las salidas por el riesgo de alucinacion.
- Integracion en pipelines de traduccion automatica para lenguas minoritarias: el modelo puede servir como componente de un sistema mayor que combine traduccion y revision humana, gracias a su formato GGUF compatible con llama.cpp, Ollama y LM Studio.

## Benchmarks y rendimiento

Resultados publicados por el autor en Bench V2.2:

| Metrica | Valor |
|---|---|
| chrF++ | 83,8 |
| BLEU | 71,3 |
| TER | 16,7 |

Evolucion en validacion durante la etapa GRPO (chrF++ / TER / tsaconio->griego / griego->tsaconio):

| Actualizacion | chrF++ | TER | Tsaconio -> Griego | Griego -> Tsaconio |
|---|---|---|---|---|
| 0 (etapa 1) | 80,78 | 20,23 | 81,31 | 80,29 |
| 50 | 80,92 | 20,20 | 81,56 | 80,32 |
| 100 | 80,95 | 20,12 | 81,50 | 80,44 |
| 150 | 81,12 | 19,91 | 81,67 | 80,60 |
| 200 | 81,23 | 19,76 | 81,76 | 80,74 |
| 250 | 81,25 | 19,78 | 81,91 | 80,64 |
| 300 | 81,16 | 19,82 | 81,75 | 80,61 |
| 350 (seleccionado) | 81,30 | 19,67 | 81,79 | 80,84 |
| 400 | 81,17 | 19,84 | 81,80 | 80,58 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en Q4_K_M, 6 GB en Q5_K_M y 9 GB en Q8_0, segun el tamano de los ficheros y los 8.202 millones de parametros.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPU de centro de datos como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, el autor indica que Q4_K_M funciona en un portatil.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/jgchaparro/Llama-Leonida-1-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1 (esta ficha) | 8.202 M | no disponible | chrF++ 83,8 en Bench V2.2 | llama3.1 | GGUF, safetensors y LoRA en Hugging Face |
| Llama-Leonida (version posterior) | no disponible | no disponible | chrF++ 84,80 en TDB | no disponible | safetensors, LoRA y GGUF en Hugging Face |
| Llama-Krikri-8B-Instruct-v1.5 (modelo base) | 8B | no disponible | no disponible | no disponible | Hugging Face (ILSP) |

No se dispone de datos de otros modelos de traduccion griego-tsaconio en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version antigua: el autor recomienda usar `jgchaparro/Llama-Leonida` (chrF++ 84,80 en TDB) para trabajos nuevos.
- El tsaconio debe escribirse en ortografia Kostakis; otras ortografias traducen peor.
- Riesgo de alucinacion y de errores en puntuacion, numeros, mayusculas y diacriticos, como refleja el diseno de recompensas penalizadoras durante el GRPO.
- El modelo responde solo con la traduccion bajo el prompt recomendado; no es un asistente general ni admite instrucciones complejas.
- Capacidad multilingue limitada al par griego-tsaconio; no se documenta soporte de otros idiomas.
- Licencia llama3.1: existen restricciones para uso comercial que deben revisarse antes de produccion.
- Los datos de entrenamiento provienen de fuentes abiertas limitadas (19.004 pares), lo que puede sesgar el vocabulario y los dominios cubiertos.
- No se documentan longitudes de contexto superiores a la usada en entrenamiento (768 tokens de secuencia maxima), por lo que textos largos pueden requerir fragmentacion.

## Enlaces

- Repositorio GGUF de esta version: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Modelo fusionado 16-bit: https://huggingface.co/jgchaparro/Llama-Leonida-1
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Version posterior recomendada: https://huggingface.co/jgchaparro/Llama-Leonida
- GGUF de la version posterior: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
