# multimolecule/esmc-600m-step1500k

## Resumen

ESMC-600M-step1500k es un punto de control intermedio (1.500.000 pasos de entrenamiento) del estudio de escalado de ESM Cambrian (ESMC), un modelo de lenguaje de proteinas de tipo encoder-only desarrollado por el equipo de Biohub y reimplementado de forma no oficial por MultiMolecule. Se entrena con un objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoacidos, de modo que predice el residuo oculto a partir del contexto de la cadena proteica.

El modelo cuenta con aproximadamente 575 millones de parametros totales y se distribuye en formato safetensors con pesos en PyTorch, bajo licencia AGPL-3.0. Su relevancia radica en que forma parte de la serie de escalado que permite estudiar como evolucionan las representaciones de proteinas con el numero de pasos y el tamano del modelo, y en que la reimplementacion de MultiMolecule reproduce las representaciones intermedias de la implementacion original.

Al ser un punto de control de un estudio de escalado y no un modelo final, debe tratarse como material de investigacion comparativa mas que como un modelo listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM Cambrian / ESMC) |
| Parametros totales | 574.974.757 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de proteinas, no texto natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |
| Pipeline | fill-mask (Masked Language Modeling) |
| Libreria | multimolecule |
| Modelo base | biohub/ESMC-600M-step1500k |
| Tamano del repositorio | 4,6 GB |
| Token de mascara | `<mask>` |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteinas encoder-only entrenado de forma auto-supervisada sobre miles de millones de secuencias proteicas. Aprende representaciones prediciendo tokens de aminoacidos enmascarados a partir del contexto de la secuencia, con el objetivo de modelado de lenguaje enmascarado (MLM). La variante de 600M corresponde al tramo de 600 millones de parametros del estudio de escalado, y este punto de control concreto corresponde al paso 1.500.000.

Los datasets indicados en la model card son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, que constituyen el corpus de secuencias proteicas de preentrenamiento. No se detalla en la informacion disponible el numero exacto de tokens, la composicion porcentual de cada conjunto ni si se aplicaron fases de RLHF o DPO (en modelos MLM de proteinas no es el procedimiento habitual). Biohub publico 14 puntos de control del estudio de escalado; los checkpoints de 300M y 600M en el paso 1.500.000 tienen pesos distintos a los de los modelos finales `esmc-300m` y `esmc-600m`.

## Capacidades

- Prediccion de residuos enmascarados en secuencias proteicas (tarea fill-mask) mediante el token `<mask>`.
- Generacion de representaciones de proteinas (embeddings por residuo y por secuencia) para tareas downstream.
- Puntuacion de probabilidad de secuencias y evaluacion de variantes por likelihood.
- Uso como backbone para fine-tuning en tareas de biologia estructural y funcional (clasificacion, regresion, prediccion de contacto).
- Soporte de secuencias de proteinas con el alfabeto de aminoacidos estandar ampliado que incluye codigos poco frecuentes (se observan predicciones para `J` en los ejemplos de la model card).
- No dispone de tool calling, razonamiento multi-paso, agentes, vision, audio ni capacidades multilingues: no es un modelo de texto natural.

## Casos de uso

- Anotacion de variantes missense: dado un residuo mutado en una proteina, se compara la probabilidad del residuo original frente a la del mutante usando el modelo como puntuador para priorizar variantes de significado incierto.
- Completado de secuencias incompletas: rellenar huecos en alineamientos o fragmentos de proteinas obtenidos de secuenciacion, usando la tarea fill-mask para inferir los residuos faltantes.
- Extraccion de embeddings para clasificacion funcional: generar representaciones de secuencia para entrenar clasificadores de familia, localizacion subcelular o actividad enzimatica.
- Prediccion de contacto y estructura auxiliar: usar las matrices de atencion o representaciones por residuo como caracteristicas para modelos de prediccion estructural.
- Filtrado de diseno de proteinas: puntuar secuencias candidatas generadas por modelos generativos y descartar aquellas con baja verosimilitud bajo el modelo.
- Estudio de escalado y ablaciones: utilizar el checkpoint en el paso 1.500.000 como punto intermedio para comparar curveas de aprendizaje frente a los checkpoints de 250k, 500k, 750k y 1000k.
- Investigacion de interpretabilidad: analizar las representaciones intermedias del encoder para estudiar que propiedades biologicas codifica el modelo a distintos pasos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de tareas de evaluacion de proteinas (perplexidad, Contact Prediction, ProteinGym u otras) para este punto de control concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB de pesos (575M x 4 bytes) mas activaciones, del orden de 3 a 4 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 1,15 GB de pesos, del orden de 2 GB en inferencia con batch pequeno.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y secuencias largas; cualquier GPU con 4 GB o mas de VRAM en precision reducida puede ejecutar inferencia.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares en fp16, con margen amplio.
- Opciones de despliegue: la libreria `multimolecule` de Hugging Face es el camino principal; tambien es posible cargar los pesos con PyTorch y `transformers` si existe conversión disponible. No se documenta soporte de vLLM, llama.cpp ni Ollama para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-600m-step1500k | 574.974.757 | no disponible | fill-mask (proteinas) | AGPL-3.0 | Hugging Face |
| multimolecule/esmc-600m | 600M (aprox.) | no disponible | fill-mask (proteinas) | no disponible en la informacion | Hugging Face |
| multimolecule/esmc-300m | 300M (aprox.) | no disponible | fill-mask (proteinas) | no disponible en la informacion | Hugging Face |
| multimolecule/esmc-6b | 6B (aprox.) | no disponible | fill-mask (proteinas) | no disponible en la informacion | Hugging Face |

Las variantes de la familia ESMC comparten arquitectura y tarea y se diferencian por tamano y punto de entrenamiento. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un punto de control intermedio del estudio de escalado, no un modelo final; sus pesos difieren de los de `esmc-600m`, por lo que no debe sustituirse sin revalidar la tarea.
- Es una implementacion no oficial realizada por MultiMolecule; la model card no fue escrita por el equipo que desarrollo ESMC.
- La licencia AGPL-3.0 es copyleft y puede imponer obligaciones de liberacion de codigo en servicios en red; conviene revisar el cumplimiento antes de uso comercial.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento en tareas concretas no puede verificarse sin evaluacion propia.
- Riesgo de sesgo derivado de la composicion de los corpus de secuencias (UniRef, MGnify, JGI): las proteinas mas estudiadas y las especies con mayor representacion en bases de datos dominan el entrenamiento.
- No esta disenado para texto natural ni conversacion; usarlo fuera de tareas de proteinas produce resultados sin sentido.
- La longitud de contexto no esta indicada, por lo que el comportamiento con secuencias muy largas es incierto.
- La prediccion de residuos puede devolver aminoacidos poco frecuentes (por ejemplo `J`), que deben filtrarse o interpretarse con cautela en pipelines de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-600m-step1500k
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint step 250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint step 500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint step 750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint step 1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Modelo base original: https://huggingface.co/biohub/ESMC-600M-step1500k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Articulo de referencia: https://doi.org/10.64898/2026.06.03.729735
