# Chargezen/Chargezen-TrialMatch-HIPAA-4B-LoRA

## Resumen

Chargezen-TrialMatch-HIPAA-4B-LoRA es un adaptador LoRA de rango 24 desarrollado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B, orientado a la preseleccion de ensayos clinicos y a la auditoria de flujos de trabajo bajo la regla Safe Harbor de HIPAA (45 CFR 164.514(b)(2)). El adaptador se entrena para que el modelo detecte identificadores PHI sin redactar, calcule de forma fiable variables derivadas como el indice de masa corporal o los paquetes-anio, y distinga exclusiones clinicas reales de resultados pendientes, tareas en las que el prompting zero-shot sobre el modelo base falla sistematicamente.

La propuesta del autor combina el adaptador con un hook determinista de hechos computados (bloque `[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]`), de modo que la aritmetica y la precedencia normativa se resuelven fuera del modelo y la parte semantica (contraindicaciones del protocolo, como metastasis activas en el SNC o comedacion prohibida) queda a cargo del LLM. Segun la model card, esta combinacion eleva la exactitud de auditoria multi-campo del 35,00 % (modelo base sin adaptar) al 81,67 % sobre 60 viñetas de test disjuntas por NCT, con validez de esquema JSON del 100 %.

El artefacto esta publicado como adaptador PEFT con pesos en `safetensors` (5,70 MB) y una copia equivalente en formato Apple MLX, lo que permite ejecucion completamente offline tanto en servidores PyTorch como en equipos Apple Silicon con memoria unificada. Pese al nombre del repositorio, no se trata de un modelo de 4B parametros propio, sino de un LoRA sobre un base de 4B; los datos de entrenamiento son sinteticos y no contiene PHI real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | No disponibles para el adaptador (fichero `adapter_model.safetensors` de 5,70 MB); el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en bfloat16 para PEFT; variantes complementarias publicadas en MLX 4 bits y GGUF (repos hermanos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y pesos MLX en el directorio `mlx/` |
| Libreria | peft (con soporte transformers y mlx_lm) |
| Pipeline | text-generation |
| Dataset de entrenamiento/evaluacion | Chargezen/TrialMatchSafeHarborBench-2027 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 24 y alpha 48 aplicado sobre las dos ultimas capas Transformer del modelo base Qwen/Qwen3.5-4B. El ajuste se realizo durante 140 iteraciones sobre Apple M5 Pro, con un tiempo total de 12,85 minutos y un pico de 31,42 GB de memoria Metal unificada. La perdida de validacion paso de 0,965601 a 0,006177 durante el entrenamiento. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card solo indica que el dataset sintetico se basa en marcadores de prueba de 45 CFR 164.514(b)(2).

La innovacion principal no es arquitectonica sino de diseno del flujo: el adaptador se entrena conjuntamente con un hook determinista que precalcula el bloque `[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]` (identificadores Safe Harbor detectados, IMC, paquetes-anio, umbrales de laboratorio). Asi, la precedencia normativa (bloquear cualquier registro con identificadores sin redactar antes de puntuar elegibilidad clinica) y la aritmetica quedan garantizadas de forma verificable, mientras que el LoRA aporta la lectura contextual del protocolo y de las contraindicaciones semanticas, que segun el autor representan el 28 % de las exclusiones del benchmark. La equivalencia entre los pesos exportados en bfloat16 PEFT y los pesos MLX se verifico con una diferencia lineal de 0,00e+00 (< 1e-5).

## Capacidades

- Generacion de texto en ingles orientada a auditoria clinica estructurada, con salida en JSON validable.
- Deteccion de identificadores PHI segun la lista Safe Harbor de 45 CFR 164.514(b)(2) y aplicacion de precedencia: bloqueo de registros con PHI sin redactar antes de cualquier evaluacion clinica.
- Calculo de variables derivadas: indice de masa corporal, paquetes-anio y umbrales de laboratorio, apoyado en el hook determinista.
- Evaluacion de elegibilidad para ensayos clinicos: separacion de exclusiones reales frente a resultados de laboratorio pendientes.
- Razonamiento contextual sobre contraindicaciones semanticas del protocolo (metastasis activas en el SNC, comedicacion prohibida) cuando los valores numericos son correctos.
- No soporta vision, audio ni tool calling segun la informacion disponible; la integracion con herramientas es a traves del hook externo, no por llamada a funciones del propio modelo.
- Capacidades de agente multi-paso: no documentadas; el esquema de evaluacion es de una pasada con salida JSON.

## Casos de uso

- Preseleccion de candidatos a ensayos clinicos en investigacion: el modelo audita notas sinteticas de admision, calcula IMC y paquetes-anio y devuelve un JSON con elegibilidad, exclusiones y estado de PHI; el hook garantiza que no se puntue ningun registro con identificadores sin redactar.
- Auditoria de flujos HIPAA Safe Harbor en entornos de investigacion: revision previa de notas de admision para enumerar identificadores detectados antes de que el registro entre en un pipeline de analisis.
- Automatizacion de cribado en equipos de coordinacion de ensayos: generacion de informes estructurados de campo multiple (PHI, metricas derivadas, elegibilidad, motivos de exclusion) a partir de texto libre, reduciendo la revision manual a los casos dudosos.
- Despliegue de bajo coste en estaciones de trabajo Apple Silicon: el adaptador MLX se ejecuta con `mlx_lm.generate` sobre mlx-community/Qwen3.5-4B-MLX-8bit sin salida de datos a red (cero egress), adecuado para entornos con restricciones de confidencialidad.
- Integracion en servidores PyTorch/PEFT: el adaptador se carga con `PeftModel.from_pretrained` sobre el base Qwen/Qwen3.5-4B para servir peticiones de auditoria en un backend interno con una sola GPU de gama media.
- Validacion de reglas de negocio en informatica clinica: comparacion de las decisiones del modelo frente a reglas deterministicas para detectar discrepancias en la logica de preseleccion antes de llevar cambios a produccion.
- Formacion y evaluacion de residentes: generacion de ejemplos etiquetados (vignettes sinteticas) con elegibilidad y exclusiones explicadas, usando el esquema JSON como base de discusion.

## Benchmarks y rendimiento

Ablacion controlada de tres brazos en 60 viñetas de test disjuntas por NCT, decodificacion greedy con temperatura 0,0:

| Brazo de evaluacion | Esquema JSON valido | Exactitud multi-campo | Incremento emparejado frente al brazo C (IC bootstrap 95 %) | McNemar exacto (p) |
|---|---:|---:|---|---:|
| A: Qwen/Qwen3.5-4B sin adaptar (prompt crudo) | 80,00 % | 35,00 % | +46,67 % ([+31,67 %, +60,00 %]) | 2,463e-07 |
| B: Qwen/Qwen3.5-4B sin adaptar + hook de hechos computados | 100,00 % | 78,33 % | +3,33 % ([+0,00 %, +8,33 %]) | 5,000e-01 |
| C: TrialMatch-HIPAA-4B-LoRA + hook de hechos computados | 100,00 % | 81,67 % | Referencia | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 5,70 MB en bfloat16; el requisito de VRAM viene determinado por el modelo base Qwen/Qwen3.5-4B, no por el LoRA.
- Entrenamiento documentado en Apple M5 Pro con pico de 31,42 GB de memoria Metal unificada (140 iteraciones, 12,85 minutos, rank 24 sobre las dos ultimas capas Transformer).
- Inferencia con PEFT/transformers sobre GPU NVIDIA: el base de 4B en bf16 requiere aproximadamente 8-10 GB de VRAM para pesos y margen de contexto; en cuantizacion de 8 bits o 4 bits baja hasta el rango de 2-5 GB, aunque el autor no publica cifras de VRAM de inferencia.
- En consumer GPU: gracias a las variantes cuantizadas publicadas (MLX 4 bits y GGUF, repos hermanos), es plausible su ejecucion en tarjetas de 8 GB o menos; no hay mediciones de rendimiento publicadas.
- Opciones de despliegue: transformers + peft (PyTorch), `mlx_lm.generate` con `--adapter-path` en Apple Silicon (base MLX 8 bits usado en el ejemplo), y llama.cpp/Ollama a traves de la variante GGUF sibling. No se documenta soporte de vLLM o TGI con el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa relevante es frente al propio modelo base:

| Modelo | Parametros | Formato | Contexto | Exactitud en la tarea (n=60) | Licencia |
|---|---|---:|---|---:|---|
| Chargezen-TrialMatch-HIPAA-4B-LoRA | Adaptador sobre 4B | safetensors PEFT / MLX | No disponible | 81,67 % con hook | Apache-2.0 |
| Qwen/Qwen3.5-4B sin adaptar + hook | 4B | safetensors (base) | No disponible | 78,33 % | Segun el modelo base |
| Qwen/Qwen3.5-4B sin adaptar (prompt crudo) | 4B | safetensors (base) | No disponible | 35,00 % | Segun el modelo base |

## Limitaciones y advertencias

- No es un dispositivo medico regulado: esta pensado como apoyo no diagnostico a la preseleccion en investigacion y a la auditoria de flujos HIPAA Safe Harbor. La verificacion final de elegibilidad y desidentificacion debe hacerla personal clinico licenciado u oficial del IRB.
- Todos los datos de entrenamiento y evaluacion son sinteticos (marcadores de prueba de 45 CFR 164.514(b)(2)); no se ha validado con PHI real ni con notas clinicas de produccion.
- El modelo solo soporta ingles; no hay informacion sobre rendimiento en castellano u otros idiomas.
- Tamano de evaluacion reducido: 60 viñetas. El incremento del adaptador sobre el brazo B (+3,33 puntos, p = 0,500) no alcanza significacion estadistica con ese tamano; la mayor parte de la mejora procede del hook determinista (+43,33 puntos).
- Riesgo de alucinacion en la lectura de protocolos y criterios de exclusion, no cuantificado; la exactitud del 81,67 % implica que cerca de una de cada cinco auditorias multi-campo es incorrecta.
- Dependencia operativa del hook externo: sin el bloque `[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]` la exactitud cae al entorno del prompting zero-shot.
- La licencia Apache-2.0 se declara para el adaptador; el uso comercial y la redistribucion estan sujetos, ademas, a la licencia y a las condiciones del modelo base Qwen/Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni validacion independiente.
- La longitud de contexto, los parametros exactos del base y los requisitos de VRAM de inferencia no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/Chargezen/TrialMatchSafeHarborBench-2027
- Hermano MLX 4 bits: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-MLX-4bit
- Hermano GGUF: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-GGUF
- Modelo Safe Harbor PHI 12M ONNX: https://huggingface.co/Chargezen/Chargezen-SafeHarbor-PHI-12M-ONNX
- Walkthrough tecnico: https://chargezen.com/blog/clinical-trial-eligibility-hipaa-scrubber-macbook-mlx
- Pagina del producto: https://chargezen.com/one
