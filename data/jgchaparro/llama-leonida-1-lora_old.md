# jgchaparro/Llama-Leonida-1-lora_old

## Resumen

Llama-Leonida-1-lora_old es un adaptador LoRA para traduccion bidireccional entre griego moderno y tsaconio, una lengua helenica en peligro critico de extincion hablada en el Peloponeso y descendiente del dorico laconio antiguo. Lo desarrolla el autor jgchaparro en el marco del proyecto Tsakonian Digital, y se construye sobre el modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptacion al griego de Llama 3.1 8B realizada por ILSP (Athena Research Center) con vocabulario griego ampliado.

El modelo resuelve un problema de traduccion de muy bajos recursos: el tsaconio apenas cuenta con corpus digitales y carece de soporte en los sistemas de traduccion automatica comerciales. Leonida se entrena exclusivamente con fuentes abiertas, principalmente el sitio tsakonika.online de Panos Marneris, mediante un pipeline en dos fases: ajuste supervisado con 19.004 pares de frases y posterior aprendizaje por refuerzo con GRPO sobre 2.132 pares adicionales.

Esta ficha corresponde a una version antigua del adaptador (actualizacion GRPO 350 de una ejecucion previa, antes denominada jgchaparro/Llama-Leonida-lora). El autor indica que existe una version mas reciente, jgchaparro/Llama-Leonida, con chrF++ de 84,80 en el benchmark TDB, y recomienda usar esa para trabajos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B adaptado al griego), con adaptador LoRA |
| Parametros totales | 8B (modelo base); el adaptador LoRA ocupa 0,7 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 768 tokens) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor referencia GGUF Q8_0, Q5_K_M y Q4_K_M en el repositorio hermano Llama-Leonida-1-GGUF |
| Idiomas soportados | Griego moderno y tsaconio (codigo de idioma: el) |
| Licencia | Llama 3.1 |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo fusionado y los GGUF estan en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de ilsp/Llama-Krikri-8B-Instruct-v1.5, un Llama 3.1 8B adaptado al griego por ILSP con entrenamiento adicional en griego y vocabulario extendido. Sobre esa base se aplica un adaptador LoRA en bf16 con rango 64 y alpha 64 sobre las capas de atencion y MLP, entrenado con Unsloth. La optimizacion usa tasa de aprendizaje 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, tamano de lote efectivo 16, longitud maxima de 768 tokens y hasta 3 epocas (7.128 pasos). La perdida se calcula solo sobre la respuesta del modelo. La seleccion de checkpoint se hace cada 750 pasos evaluando 400 ejemplos de validacion con chrF++, obteniendo un mejor checkpoint de 80,78.

La segunda fase aplica aprendizaje por refuerzo con Group Relative Policy Optimization (perdida Dr. GRPO sin termino KL) continuando el adaptador de la fase 1. Para cada prompt se muestrean 8 traducciones con temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 - TER) y un bonus por coincidencia exacta, con penalizaciones por errores de puntuacion, numeros, mayusculas y diacriticos no presentes en la referencia. Las salidas vacias, copias del origen, traducciones de longitud muy distinta o respuestas truncadas reciben recompensa 0. Se realizan 400 actualizaciones de 16 prompts con tasa de aprendizaje 0,00001, y el adaptador publicado corresponde a la actualizacion 350 con chrF++ de validacion de 81,30 (frente a 80,78 de la fase 1).

## Capacidades

- Traduccion bidireccional griego moderno a tsaconio y viceversa con un unico modelo.
- Traduccion de texto escrito en la ortografia Kostakis, con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈); otras ortografias traducen peor.
- Salida limitada a la traduccion, sin texto adicional, gracias al prompt de sistema empleado.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente.
- Capacidad multilingue limitada a los dos idiomas del par; no se documenta soporte para otras lenguas.

## Casos de uso

- Digitalizacion y traduccion de patrimonio linguistico: el modelo permite traducir textos en tsaconio de fuentes como tsakonika.online a griego moderno para su catalogacion y estudio, manteniendo la ortografia Kostakis.
- Creacion de materiales didacticos bilingues: con chrF++ de 83,8 en Bench V2.2, el modelo puede generar borradores de traduccion para diccionarios, glosarios o ejercicios de aprendizaje del tsaconio, que despues revisa un hablante nativo.
- Subtitulado y localizacion de contenido audiovisual en tsaconio: traduccion de guiones o subtitulos al griego moderno para difusion en medios, dado que el modelo produce solo la traduccion sin texto extra.
- Investigacion en linguistica computacional de lenguas de bajos recursos: el adaptador sirve como punto de partida para experimentos de fine-tuning o RL con nuevos pares de frases, al estar disponible el script de entrenamiento con Unsloth.
- Preservacion de la ortografia Kostakis: el modelo lee y escribe los diacriticos combinantes caracteristicos, lo que facilita la conversion de textos en otras ortografias al estandar Kostakis.
- Despliegue local en comunidades de hablantes: con 8B de parametros y versiones GGUF Q4_K_M, puede ejecutarse en un portatil mediante llama.cpp, Ollama o LM Studio, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| chrF++ (Bench V2.2) | 83,8 |
| BLEU (Bench V2.2) | 71,3 |
| TER (Bench V2.2) | 16,7 |
| chrF++ validacion (fase 1, actualizacion 0) | 80,78 |
| chrF++ validacion (actualizacion 350, publicada) | 81,30 |
| TER validacion (actualizacion 350) | 19,67 |
| chrF++ tsaconio a griego (actualizacion 350) | 81,79 |
| chrF++ griego a tsaconio (actualizacion 350) | 80,84 |

Evolucion de validacion durante GRPO: actualizacion 50 con chrF++ 80,92; actualizacion 100 con 80,95; actualizacion 150 con 81,12; actualizacion 200 con 81,23; actualizacion 250 con 81,25; actualizacion 300 con 81,16; actualizacion 350 con 81,30; actualizacion 400 con 81,17. No se han publicado comparaciones con otros sistemas de traduccion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 0,7 GB, pero requiere cargar el modelo base de 8B; con cuantizacion de 4 bits el consumo se situa alrededor de 5-6 GB de VRAM, y en bf16 completo alrededor de 16 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con mayor throughput; RTX 4090 o RTX 3090 para bf16 en una sola GPU.
- GPU de consumo: cabe en tarjetas con 8 GB o mas usando cuantizacion de 4 bits; el autor indica que el archivo Q4_K_M del modelo hermano funciona en un portatil.
- Opciones de despliegue: Unsloth (ejemplo oficial con load_in_4bit), llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio Llama-Leonida-1-GGUF; tambien transformers con el adaptador LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros sistemas de traduccion para tsaconio en la informacion proporcionada. Como referencia interna del propio proyecto, el autor indica que la version mas reciente jgchaparro/Llama-Leonida alcanza chrF++ 84,80 en el benchmark TDB, frente al chrF++ 83,8 de este adaptador en Bench V2.2, y recomienda esa version para trabajos nuevos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-Leonida-1-lora_old (esta ficha) | 8B (base) | No disponible | Llama 3.1 | Hugging Face, adaptador LoRA |
| jgchaparro/Llama-Leonida | 8B (base) | No disponible | Llama 3.1 | Hugging Face, adaptador LoRA y GGUF |
| jgchaparro/Llama-Leonida-1 | 8B | No disponible | Llama 3.1 | Hugging Face, modelo fusionado 16 bits |

## Limitaciones y advertencias

- Version obsoleta: el autor recomienda usar jgchaparro/Llama-Leonida para trabajos nuevos; este repositorio conserva una actualizacion GRPO 350 de una ejecucion anterior.
- Dependencia de la ortografia Kostakis: el texto en tsaconio escrito con otras ortografias se traduce peor.
- Corpus de entrenamiento reducido (19.004 pares supervisados y 2.132 pares de RL) y proveniente principalmente de una unica fuente, tsakonika.online, lo que puede limitar la cobertura de dominios y estilos.
- Riesgo de alucinacion en textos fuera del dominio de entrenamiento; el sistema de recompensa penaliza salidas vacias, copias del origen y truncamientos, pero no elimina el riesgo.
- Licencia Llama 3.1: existen restricciones de uso comercial y requisitos de atribucion que deben revisarse antes de desplegar en produccion.
- Longitud maxima de secuencia en entrenamiento de 768 tokens; no se documenta el comportamiento con entradas mas largas.
- Solo soporta el par griego-tsaconio; no es un modelo multilingue general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora_old
- Modelo fusionado 16 bits: https://huggingface.co/jgchaparro/Llama-Leonida-1
- Versiones GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Adaptador LoRA actual: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Version recomendada: https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA de la version recomendada: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- GGUF de la version recomendada: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos, sitio de Panos Marneris: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
