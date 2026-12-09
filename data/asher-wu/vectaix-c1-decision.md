# Asher-Wu/vectaix-c1-decision

## Resumen

Vectaix C1 Decision es un verificador de química calibrado de 4,21B parámetros, desarrollado por Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota) como parte de la familia open-weight Vectaix C1. El modelo no es un generador generalista, sino una herramienta especializada de tres clases (`ACCEPT` / `REJECT` / `ABSTAIN`) que evalúa y audita respuestas químicas producidas por otros modelos, así como un reranker para pipelines de fusión multi-modelo y una puerta de abstención selectiva.

Se obtiene mediante fine-tuning de parámetros completos del modelo base `Asher-Wu/vectaix-c1` sobre 15.000 trayectorias on-policy sin fuga de datos, seguido de un escalado de temperatura post-hoc calibrado con `T* = 3.4327`. El resultado es un verificador con `ECE = 0.0251`, `AUROC = 0.9531` y una precisión de tres clases del 90,76%, con un F1 de la clase `ABSTAIN` de 1.0000.

Su relevancia radica en el control de riesgo en producción: reduce el `AURC` en `MMLU-Pro Chemistry` fuera de distribución de 0,2580 a 0,0874, manteniendo un 94,88% de precisión con una cobertura del 50%. Es bilingüe (inglés y chino), se distribuye bajo licencia Apache 2.0 y está pensado como capa de decisión de baja latencia mediante scoring en un único forward pass.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada del base `Asher-Wu/vectaix-c1`); no se detalla en la informacion disponible |
| Parametros totales | 4,21B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 `safetensors`) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `Asher-Wu/vectaix-c1`, un solver de quimica de 4,21B parámetros, y se somete a un fine-tuning de parámetros completos orientado a la tarea de verificacion. El entrenamiento se realiza sobre 15.000 trayectorias on-policy sin fuga de datos (zero-leakage), es decir, generadas por el propio modelo para evitar contaminacion con las respuestas de referencia. Tras el ajuste se aplica un escalado de temperatura post-hoc que fija `T* = 3.4327`, documentado en `decision_calibration.json` junto con los metadatos de calibracion de probabilidades por clase.

La innovacion tecnica principal es el esquema "critique-then-decide" con scoring en un unico forward pass: el modelo extrae la probabilidad calibrada `P(ACCEPT)` sin necesidad de muestreo multiple, lo que habilita test-time scaling de baja latencia. El modelo incorpora ademas modo de razonamiento mediante etiquetas think (se observa `enable_thinking=True` en el ejemplo de uso). La integridad de los pesos esta verificada con SHA-256 (41/41 correctos, segun `SHA256SUMS`). No se detalla la composicion exacta del dataset de entrenamiento ni el numero total de tokens.

## Capacidades

- Verificacion calibrada de tres clases: clasifica una respuesta quimica como `ACCEPT`, `REJECT` o `ABSTAIN` con probabilidades calibradas.
- Scoring en un unico forward pass: extrae `P(ACCEPT)` en una sola pasada, apto para test-time scaling de baja latencia.
- Reranker de fusion: selecciona y ordena candidatos en pipelines multi-modelo (usado para elegir el Top-3 de `Vectaix C1 Pro`).
- Abstención selectiva: actua como puerta de control de riesgo, derivando a revision humana o a otro modelo cuando la confianza es insuficiente.
- Razonamiento quimico con modo thinking (etiquetas think) y salida de respuesta final en formato `\boxed{}`.
- Capacidades bilingues: ingles y chino.
- Generacion de texto orientada a calculos cuantitativos de quimica (pH, estequiometria, etc., segun el ejemplo de la model card).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Auditoria de respuestas en pipelines de quimica: dado un resultado generado por un solver, el verificador emite `ACCEPT`/`REJECT`/`ABSTAIN` con probabilidad calibrada, permitiendo filtrar automaticamente respuestas no fiables antes de mostrarlas al usuario.
- Control de riesgo en produccion: gracias a su `AURC` reducido (0,0874) y a la precision del 94,88% con cobertura del 50%, puede actuar como capa de abstención que solo deja pasar las respuestas de alta confianza y deriva el resto a revision humana.
- Reranking en fusion multi-modelo: en arquitecturas que consultan varios solvers, el modelo puntua y ordena los candidatos; la model card reporta que seleccionando el Top-3 para `Vectaix C1 Pro` se alcanza 0,5867 global y 69,14% en `inspect-chembench` abierto (+13,99 pp).
- Verificacion de calculos en educacion quimica: comprobar automaticamente ejercicios de buffer, pH o estequiometria, marcando como `REJECT` los resultados incorrectos y como `ABSTAIN` los ambiguos.
- Puerta de calidad en entornos de laboratorio asistido: validar respuestas de asistentes quimicos antes de que lleguen a un investigador, con registro de la probabilidad calibrada para trazabilidad.
- Filtrado en generacion de datasets sinteticos: usar el verificador para aceptar o descartar pares pregunta-respuesta generados por otros modelos, mejorando la calidad del corpus de entrenamiento.
- Despliegue de baja latencia: al requerir un unico forward pass para el scoring, encaja en servicios de inferencia con requisitos estrictos de latencia donde el muestreo multiple seria prohibitivo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision 3 clases | 90,76% |
| ECE (calibracion) | 0,0251 |
| AUROC | 0,9531 |
| F1 clase `ABSTAIN` | 1,0000 |
| AURC en `MMLU-Pro Chemistry` (OOD) | 0,0874 (desde 0,2580) |
| Precision con cobertura del 50% | 94,88% |
| `Vectaix C1 Pro` en `quant_130` | 100,0% (130/130, desde 98,5%) |
| Fusion Top-3 para `Vectaix C1 Pro` | 0,5867 global; 69,14% en `inspect-chembench` (+13,99 pp, p = 2,04e-6) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8,4 GB solo para pesos (4,21B x 2 bytes), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones, no datos oficiales).
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para BF16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas de 16 GB o mas en BF16; en 8/4 bits podria caber en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (documentado en la model card), endpoints compatibles (tag `endpoints_compatible`); vLLM, TGI, llama.cpp u Ollama no se mencionan explicitamente, por lo que su soporte no esta confirmado.
- Latencia y throughput: no disponibles; la model card destaca el scoring en un unico forward pass como ventaja de baja latencia, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Decision | 4,21B | Verificador calibrado de 3 clases + reranker | no disponible | Apache 2.0 | Hugging Face |
| Vectaix C1 | 4,21B | Solver de quimica de alto rendimiento y nucleo de fusion | no disponible | no disponible en la informacion | Hugging Face |
| Vectaix C1 Pro | 8,95B | Solver y adjudicador insignia bilingue | no disponible | no disponible en la informacion | Hugging Face |
| Vectaix C1 Lite | 0,75B | Solver de quimica para edge | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: es un verificador de quimica, no un modelo generalista; su uso fuera de ese ambito no esta validado.
- Riesgo de alucinacion: aunque su funcion es precisamente detectar respuestas erroneas, la propia clasificacion puede fallar; la calibracion reduce pero no elimina el riesgo.
- No debe usarse como autoridad autonoma en sintesis peligrosa, evaluacion de toxicidad, cumplimiento normativo ni ejecucion de laboratorio sin verificacion experimental independiente y revision de fichas de seguridad (advertencia explicita del autor).
- Cobertura linguistica limitada a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con entradas muy largas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso responsable segun la seccion de uso cientifico responsable.
- Modelo reciente y con cero descargas en Hugging Face en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-decision
- Modelo base: https://huggingface.co/Asher-Wu/vectaix-c1
- Vectaix C1 Pro: https://huggingface.co/Asher-Wu/vectaix-c1-pro
- Vectaix C1 Lite: https://huggingface.co/Asher-Wu/vectaix-c1-lite
- Vectaix C1 Exp: https://huggingface.co/Asher-Wu/vectaix-c1-exp
- Repositorio de codigo e informe tecnico: https://github.com/Asher-S-Wu/Vectaix-LLM
- Perfil del autor en Hugging Face: https://huggingface.co/Asher-Wu
