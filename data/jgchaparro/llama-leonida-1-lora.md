# jgchaparro/Llama-Leonida-1-lora

## Resumen

Llama-Leonida-1-lora es un adaptador LoRA para traduccion bidireccional entre griego moderno y tsakonio, una lengua helenica en peligro critico hablada en el Peloponeso y descendiente en gran medida del dorico lacono antiguo. Lo desarrolla el usuario jgchaparro dentro del proyecto Tsakonian Digital, partiendo del modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptacion al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con vocabulario griego ampliado.

El modelo resuelve un problema de recursos muy escasos: la traduccion automatica de una lengua con poquisimos hablantes y corpus limitados, entrenando exclusivamente con fuentes abiertas (principalmente tsakonika.online). El entrenamiento combina un ajuste supervisado sobre 19.004 pares de frases (38.008 ejemplos en ambas direcciones) con una segunda fase de aprendizaje por refuerzo con GRPO sobre 2.132 pares adicionales reservados.

Es relevante ahora porque demuestra que un modelo de 8.000 millones de parametros con LoRA de rango 64 y un pipeline de RL ligero puede alcanzar chrF++ de 83,8 en su benchmark Bench V2.2 y ejecutarse en local en cuantizacion Q4_K_M. Ademas, el propio autor advierte de que existe una version posterior, Llama-Leonida, que obtiene chrF++ 84,80 y es la recomendada para trabajos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA de rango 64, alpha 64, sobre capas de atencion y MLP |
| Parametros totales | Aproximadamente 8.000 millones en el modelo base; el adaptador LoRA se distribuye como safetensors de 0,7 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens de longitud maxima de secuencia durante el entrenamiento (no se especifica la ventana nativa del base) |
| Tipos de cuantizacion | LoRA en bf16; el repo hermano Llama-Leonida-1-GGUF ofrece Q8_0, Q5_K_M y Q4_K_M |
| Idiomas soportados | Griego moderno y tsakonio (codigo `el` en los metadatos) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA); GGUF disponible en el repositorio Llama-Leonida-1-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ilsp/Llama-Krikri-8B-Instruct-v1.5, que es Llama 3.1 8B adaptado al griego por el ILSP con entrenamiento adicional en griego y un vocabulario griego extendido. El ajuste se realizo con Unsloth en bf16, con LoRA de rango 64 y alpha 64 en capas de atencion y MLP, tasa de aprendizaje 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, tamano de lote efectivo 16 y hasta 3 epochs (7.128 pasos). La perdida cubre unicamente la respuesta del modelo. La seleccion de checkpoint se hizo cada 750 pasos evaluando 400 ejemplos de validacion (200 pares reservados por direccion, decodificacion greedy) con chrF++; el mejor checkpoint obtuvo chrF++ de validacion 80,78.

La segunda fase aplica Group Relative Policy Optimization (perdida Dr. GRPO, sin termino KL) continuando el adaptador anterior: por cada prompt se muestrean 8 traducciones con temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 - TER) y un bonus por coincidencia exacta, con penalizaciones por errores de puntuacion, numeros, mayusculas y diacriticos no presentes en la referencia; salidas vacias, copias del origen, traducciones de longitud muy distinta o respuestas truncadas puntuan 0. Se realizaron 400 actualizaciones de 16 prompts con tasa 0,00001. El adaptador publicado corresponde a la actualizacion 350, con chrF++ de validacion 81,30 (frente a 80,78 de la fase 1).

| Actualizacion | chrF++ validacion | TER | Tsakonio a griego | Griego a tsakonio |
|---|---|---|---|---|
| 0 (fase 1) | 80,78 | 20,23 | 81,31 | 80,29 |
| 50 | 80,92 | 20,20 | 81,56 | 80,32 |
| 100 | 80,95 | 20,12 | 81,50 | 80,44 |
| 150 | 81,12 | 19,91 | 81,67 | 80,60 |
| 200 | 81,23 | 19,76 | 81,76 | 80,74 |
| 250 | 81,25 | 19,78 | 81,91 | 80,64 |
| 300 | 81,16 | 19,82 | 81,75 | 80,61 |
| 350 (seleccionado) | 81,30 | 19,67 | 81,79 | 80,84 |
| 400 | 81,17 | 19,84 | 81,80 | 80,58 |

## Capacidades

- Traduccion bidireccional griego moderno a tsakonio y tsakonio a griego moderno con un mismo modelo, devolviendo unicamente la traduccion.
- Lectura y escritura de la ortografia Kostakis del tsakonio, con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Seguimiento del formato de prompt: mensaje de sistema con instruccion de traductor preciso y mensaje de usuario con la plantilla `Translate from {origin} to {target}:\n\n{source}`.
- Cumplimiento del template de chat de Llama 3.1.
- Modelado de traduccion con supervision de 19.004 pares y refuerzo posterior para mejorar fidelidad y formato.
- Adaptacion a un dominio de lengua de muy bajos recursos mediante fuente exclusivamente abierta.
- No se documenta soporte de tool calling, agentes, razonamiento multiturno, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de material educativo del griego moderno al tsakonio: el modelo traduce de extremo a extremo en una sola pasada y respeta la ortografia Kostakis, lo que permite generar versiones de textos escolares o cartillas con revision humana posterior.
- Documentacion linguistica y archivado: apoyo a investigadores que transcriben o traducen corpus orales; el modelo puede pretraducir cientos de frases y reducir el coste de anotacion, dado el enfoque de fuentes abiertas y el ajuste bidireccional.
- Revitalizacion y senalizacion cultural: generacion de traducciones de baja latencia a frases cortas (carteles, folletos, interfaces) para proyectos comunitarios, con 8.000 millones de parametros y Q4_K_M ejecutable en portatil.
- Despliegue local sin dependencia de la nube: al ser un adaptador LoRA con variante GGUF Q4_K_M, puede integrarse en llama.cpp, Ollama o LM Studio para traducir en equipos modestos, relevante en comunidades con conectividad limitada.
- Publicacion de contenido digital multilingue: el modelo consume pares griego-tsakonio de tsakonika.online y sirve para preparar versiones en tsakonio de articulos y transcripciones con un formato de salida determinista (solo traduccion).
- Evaluacion comparativa de modelos para lenguas en peligro: al publicar configuraciones con Unsloth y `run_meta.json`, sirve como base reproducible para medir efectos de SFT y GRPO sobre chrF++ y TER en escenarios de bajos recursos.
- Traduccion de citas y glosas filologicas: el modelo traduce tanto texto corriente como formas dialectales, util para notas al pie o corpus de estudio comparado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos comparables a MMLU o HumanEval en la informacion disponible. Los unicos datos publicados son las metricas de traduccion de traduccion:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Bench V2.2 | chrF++ | 83,8 |
| Bench V2.2 | BLEU | 71,3 |
| Bench V2.2 | TER | 16,7 |
| Validacion (400 ejemplos), actualizacion 350 | chrF++ | 81,30 |
| Validacion (400 ejemplos), actualizacion 350 | TER | 19,67 |
| Validacion, separacion por direccion | Tsakonio a griego / Griego a tsakonio (chrF++) | 81,79 / 80,84 |

Como referencia interna del autor, la version posterior Llama-Leonida alcanza chrF++ 84,80 en el benchmark TDB.

## Requisitos de hardware

- VRAM estimada: con el adaptador LoRA en bf16 sobre un modelo de aproximadamente 8.000 millones de parametros, la inferencia completa en 16 bits requiere del orden de 16 GB si se carga el modelo base en bf16, o proximadamente 8-6 GB segun la cuantizacion aplicada al base; el repositorio no publica cifras exactas.
- La variante GGUF Q4_K_M del repo hermano Llama-Leonida-1-GGUF esta indicada por el autor para ejecutarse en un portatil, y Q8_0/Q5_K_M para equipos con mas memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encaja en GPUs consumer con al menos 8-16 GB de VRAM y en tarjetas de datacenter como A100 o H100, aunque no se especifican.
- Opciones de despliegue: el adaptador se usa con `unsloth.FastModel`; las variantes GGUF estan destinadas a llama.cpp, Ollama y LM Studio. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1-lora (este repo) | ~8B (adaptador LoRA) | 768 tokens de secuencia de entrenamiento | chrF++ 83,8 / BLEU 71,3 / TER 16,7 (Bench V2.2) | llama3.1 | Hugging Face, adaptador LoRA |
| Llama-Leonida | ~8B | no disponible | chrF++ 84,80 (TDB) | llama3.1 | Hugging Face, merged, LoRA y GGUF |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 (modelo base) | ~8B | no disponible | no disponible | llama3.1 | Hugging Face |
| Leonida Beta 2 (predecesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica que este repositorio contiene una version anterior (actualizacion GRPO 350 de una ejecucion previa) y recomienda usar Llama-Leonida para trabajos nuevos.
- Rendimiento menor fuera de la ortografia Kostakis: segun la model card, el texto en otras grafias se traduce peor.
- El tsakonio es una lengua de muy bajos recursos; el dataset procede principalmente de una unica fuente (tsakonika.online) y las cifras de benchmark deben interpretarse en ese contexto, con riesgo de sesgo de dominio y de sobreajuste a las convenciones de esa fuente.
- Posible alucinacion o deriva en frases largas: la fase 2 penaliza longitudes muy distintas o respuestas truncadas, pero no elimina el riesgo; se recomienda revision humana en contenidos publicos.
- La recompensa automatizada depende de metricas de solapamiento (chrF++ y TER) y de reglas de puntuacion, numeros, mayusculas y diacriticos, que pueden penalizar variantes validas de traduccion.
- La ventana de contexto documentada para el entrenamiento es de 768 tokens; los textos mas largos no estan cubiertos por el procedimiento de seleccion.
- La licencia llama3.1 impone las condiciones de la Llama 3.1 Community License, con requisitos de atribucion y umbrales de uso comercial; conviene revisar los terminos antes de producto.
- El modelo no esta integrado en chatbots generales ni documenta capacidades de herramientas o agentes; debe usarse con el prompt y el template de chat especificados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Modelo fusionado 16-bit: https://huggingface.co/jgchaparro/Llama-Leonida-1
- Variantes GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Version posterior Recomendada: https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA de la version posterior: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- GGUF de la version posterior: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de datos principal: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
