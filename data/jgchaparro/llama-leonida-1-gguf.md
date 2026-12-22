# jgchaparro/Llama-Leonida-1-GGUF

## Resumen

Llama-Leonida-1-GGUF es la version cuantizada en formato GGUF del modelo Llama-Leonida-1, un traductor bidireccional entre griego moderno y tsaconio (tsakonian), una lengua helenica en peligro critico de extincion hablada en el Peloponeso y descendiente en gran medida del dorico laconio antiguo. Lo desarrolla el autor independiente jgchaparro dentro del proyecto Tsakonian Digital, y parte del modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptacion al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con vocabulario griego ampliado.

El modelo resuelve un problema de traduccion automatica de muy bajos recursos: con solo 19.004 pares de frases supervisados y 2.132 pares adicionales para refuerzo, alcanza un chrF++ de 83,8 en el benchmark Bench V2.2. Es relevante porque demuestra que un ajuste fino con LoRA y GRPO sobre un modelo de 8B puede producir traducciones utiles para una lengua con poquisimos datos digitales, y porque la version GGUF permite ejecutarlo en un portatil.

Esta ficha corresponde a una version anterior del proyecto (actualizacion GRPO 350 de una ejecucion previa, antiguamente denominada jgchaparro/Llama-Leonida-GGUF). El propio autor indica que existe una version mas reciente, Llama-Leonida, con chrF++ 84,80 en el conjunto TDB, que deberia usarse para trabajo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B adaptado al griego por ILSP como Llama-Krikri-8B-Instruct-v1.5) |
| Parametros totales | 8.202.227.776 (aproximadamente 8,2 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de hasta 768 tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Griego moderno (el) y tsaconio (tsakonian); el metadato Hub declara solo "el" |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (safetensors en el repositorio del modelo fusionado Llama-Leonida-1) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8B construido sobre ilsp/Llama-Krikri-8B-Instruct-v1.5, que a su vez es Llama 3.1 8B adaptado al griego con entrenamiento adicional y un vocabulario griego extendido. El ajuste se realizo con Unsloth mediante LoRA en bf16, con rango 64 y alpha 64, aplicado a las capas de atencion y MLP. La optimizacion uso una tasa de aprendizaje de 0,0002 con decaimiento coseno y un 3 % de warmup, AdamW de 8 bits, tamano de lote efectivo de 16 y longitud maxima de secuencia de 768 tokens, durante hasta 3 epocas (7.128 pasos). La perdida se calcula unicamente sobre la respuesta del modelo.

El entrenamiento tuvo dos etapas. La primera fue un ajuste fino supervisado sobre 19.004 pares tsaconio-griego usados en ambas direcciones (38.008 ejemplos), procedentes de fuentes abiertas, principalmente el sitio web de Panos Marneris (tsakonika.online). El mejor checkpoint alcanzo chrF++ 80,78 en validacion. La segunda etapa aplico aprendizaje por refuerzo con Group Relative Policy Optimization (perdida Dr. GRPO sin termino KL): para cada prompt se muestrearon 8 traducciones a temperatura 0,9 y se recompensaron con mitad chrF++ de frase y mitad (1 - TER), mas un bonus por coincidencia exacta, con penalizaciones automaticas por errores de puntuacion, numeros, mayusculas y diacriticos. Se realizaron 400 actualizaciones de 16 prompts con tasa de aprendizaje 0,00001, y se selecciono la actualizacion 350 (chrF++ de validacion 81,30). El lado tsaconio se normalizo a la ortografia de Kostakis, con diacriticos combinados.

## Capacidades

- Traduccion bidireccional griego moderno a tsaconio y tsaconio a griego moderno con un unico modelo.
- Generacion de texto conversacional segun la plantilla de chat de Llama 3.1, con un prompt de sistema especifico que instruye a devolver solo la traduccion.
- Lectura y escritura de la ortografia de Kostakis para el tsaconio (diacriticos combinados como τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Capacidad de traduccion en ambas direcciones practicamente simetrica (chrF++ 81,79 en tsaconio a griego y 80,84 en griego a tsaconio en validacion).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al par griego-tsaconio; no se documenta soporte de otros idiomas.

## Casos de uso

- Preservacion digital de una lengua en peligro: digitalizar y traducir textos historicos o contemporaneos en tsaconio a griego moderno para archivarlos y hacerlos accesibles a investigadores y hablantes.
- Traduccion de material educativo: generar versiones en griego moderno de lecciones y cuentos en tsaconio para escuelas o programas de revitalizacion linguistica, aprovechando que el modelo devuelve solo la traduccion con un prompt controlado.
- Traduccion inversa para produccion de contenido: crear textos en tsaconio a partir de originales en griego moderno, por ejemplo articulos, carteles o publicaciones comunitarias, con revision humana posterior.
- Herramienta de apoyo a traductores e investigadores: asistencia en la lectura de corpus en tsaconio con ortografia de Kostakis, reduciendo el tiempo de consulta de fuentes como tsakonika.online.
- Integracion en aplicaciones de chat o web: al estar en GGUF y ser compatible con Ollama y llama.cpp, puede desplegarse en un portatil o en un servidor modesto para ofrecer traduccion bajo demanda a la comunidad.
- Generacion de pares paralelos para ampliar corpus: usar el modelo como traductor preliminar sobre textos en griego para producir borradores de tsaconio que luego se revisan manualmente, acelerando la creacion de nuevos datos de entrenamiento.
- Linea base para investigacion en lenguas de bajos recursos: replicar el pipeline LoRA + GRPO con este modelo como referencia para otras lenguas con escasos recursos, comparando chrF++ y TER en validacion.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (Bench V2.2):

| Metrica | Valor |
|---|---|
| chrF++ | 83,8 |
| BLEU | 71,3 |
| TER | 16,7 |

Evolucion en validacion durante la etapa GRPO (400 ejemplos, 200 pares x 2 direcciones):

| Actualizacion | chrF++ validacion | TER | Tsaconio a griego chrF++ | Griego a tsaconio chrF++ |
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

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. La version mas reciente del proyecto (Llama-Leonida) reporta chrF++ 84,80 en el conjunto TDB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 8,2B en GGUF, Q4_K_M ocupa aproximadamente 5 GB y Q8_0 aproximadamente 9 GB de pesos.
- El autor indica que el archivo Q4_K_M funciona en un portatil; Q8_0 es el mas cercano al modelo de 16 bits.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el autor, en configuracion Q4_K_M sobre portatil; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/jgchaparro/Llama-Leonida-1-GGUF:Q4_K_M`) y LM Studio; el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1 (este modelo) | 8,2B | No disponible | chrF++ 83,8 / BLEU 71,3 / TER 16,7 (Bench V2.2) | llama3.1 | GGUF, transformers y LoRA |
| Llama-Leonida (version nueva) | 8,2B (derivado del mismo base) | No disponible | chrF++ 84,80 en TDB | llama3.1 | GGUF, transformers y LoRA |
| Llama-Krikri-8B-Instruct-v1.5 | 8B | No disponible | No disponible | llama3.1 (segun modelo base) | transformers |

No se dispone de datos de otros traductores griego-tsaconio comparables en la informacion proporcionada. La comparativa con el modelo base y con la version nueva del mismo proyecto es la unica disponible.

## Limitaciones y advertencias

- Version obsoleta: el autor indica explicitamente que existe una version mas reciente (Llama-Leonida, chrF++ 84,80 en TDB) y recomienda usarla para trabajo nuevo; este repositorio corresponde a la actualizacion 350 de una ejecucion anterior.
- Ortografia restringida: el modelo lee y escribe tsaconio en la ortografia de Kostakis; el texto en otras ortografias se traduce peor.
- Dominio y datos limitados: el entrenamiento se basa en 19.004 pares de fuentes abiertas, principalmente tsakonika.online, por lo que la cobertura lexica y de registros es reducida y puede fallar en vocabulario o construcciones ausentes del corpus.
- Riesgo de alucinacion y salidas degeneradas: el modelo puede producir traducciones de longitud muy distinta, copiar la fuente o truncar la respuesta; en GRPO estas salidas reciben recompensa 0, lo que indica que son fallos conocidos.
- Prompt sensible: requiere la plantilla de chat de Llama 3.1 con un prompt de sistema especifico; fuera de ese formato la calidad puede degradarse.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial y condiciones de atribucion; conviene revisar los terminos antes de desplegar en produccion.
- Contexto de entrenamiento corto: las secuencias de entrenamiento se limitaron a 768 tokens, por lo que textos largos pueden requerir segmentacion.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre un corpus pequeno de una comunidad linguistica concreta puede reflejar las convenciones de esas fuentes.
- Metadatos: el Hub declara solo el idioma "el", aunque el modelo traduce tambien tsaconio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Modelo fusionado 16-bit: https://huggingface.co/jgchaparro/Llama-Leonida-1
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Version nueva del modelo: https://huggingface.co/jgchaparro/Llama-Leonida
- Version nueva en GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Adaptador LoRA de la version nueva: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
