# DrZayed/labelguard-gemma4-26b-a4b-r12-dpo

## Resumen

LabelGuard Gemma 4 26B A4B (R12 DPO) es un ajuste fino supervisado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el autor DrZayed (equipo liderado por `@DrAhmed7887`) como envio congelado para la competicion White Circle Halo, en la pista `ft-gemma` con pistas asociadas `modal`, `white-circle` y `firecrawl`. El modelo no es un asistente clinico general: actua como una puerta de verificacion de reglas de etiquetado farmaceutico que decide si una orden de medicacion propuesta cumple una regla adulta concreta de la etiqueta FDA citada, devolviendo `PASS`, `BLOCK` o `HOLD_MISSING_CONTEXT` con los campos faltantes exactos y la cita literal de la etiqueta.

La arquitectura subyacente es la de Gemma 4 en configuracion MoE con 25.805.933.872 parametros totales y aproximadamente 4B activos por token (el sufijo A4B del nombre base), con capacidad de entrada imagen-texto segun el pipeline declarado `image-text-to-text`. El ajuste se realizo con LoRA de rango 64 durante 2 epocas sobre 2 GPU H200, partiendo de 372 pares de preferencia curados con filtros deterministas y umbrales de calidad de White Circle (`wc >= 0.999`), e incluye una herramienta de un solo turno `crcl_cockcroft_gault` para el calculo de aclaramiento de creatinina.

Su relevancia es acotada pero concreta: demuestra un flujo de DPO aplicado a una tarea de verificacion normativa con metricas verificadas y artefactos reproducibles, incluyendo evaluaciones ciegas sobre farmacos no vistos. Las ganancias son modestas y no uniformes: mejora la precision estricta por fila del 70,14% al 75,69% y reduce los falsos PASS del 27,08% al 17,71% en el conjunto retenido, pero no supera al modelo base en el conjunto ciego de seis farmacos (33,33% en ambos). El repositorio ocupa 51,6 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Gemma 4 |
| Parametros totales | 25.805.933.872 (25,8B) |
| Parametros activos | aproximadamente 4B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Gemma 4 License / Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de ajuste | LoRA r=64, DPO, 2 epocas, 2x H200 |
| Datos de preferencia | 372 pares (93 on-policy frente a fallos deterministas/WC) |
| Tamano del repositorio | 51,6 GB |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Gemma 4 26B A4B, un transformer con mezcla de expertos (MoE) de 25,8B parametros totales y aproximadamente 4B activos por token, con soporte de entrada multimodal imagen-texto. Sobre esa base se aplico un ajuste DPO con adaptadores LoRA de rango 64 durante 2 epocas en 2 GPU H200, segun la receta `competition/configs/dpo_gemma4_r12.yaml`. El conjunto de preferencias `dpo_r12.jsonl` contiene 372 pares, de los cuales 93 son pares on-policy frente a modos de fallo deterministas o de White Circle, filtrados con umbral `wc >= 0.999` y puertas de reglas deterministas.

El pipeline de entrenamiento se apoya en el repositorio `whitecircle/halo`, que aporta `DistributedDPOTrainer`, `turn_projection.py` y el sistema de puntuacion `labelguard_trace`. Los datos de etiquetado proceden de la OpenFDA Drug Labeling API (dominio publico del Gobierno de EE. UU.) y el benchmark de function calling BFCL (Apache-2.0). La tarea modelada es de verificacion de una unica regla citada de la etiqueta con salida estructurada de tres clases y una llamada de herramienta de un solo turno `crcl_cockcroft_gault` para el calculo de aclaramiento de creatinina. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Verificacion de reglas de etiquetado farmaceutico adulto FDA: clasifica una orden de medicacion propuesta como `PASS`, `BLOCK` o `HOLD_MISSING_CONTEXT` frente a una regla citada literalmente.
- Salida estructurada con campos faltantes exactos y cita literal de la etiqueta cuando la decision es `HOLD_MISSING_CONTEXT`.
- Llamada de herramienta de un solo turno `crcl_cockcroft_gault` para el calculo de aclaramiento de creatinina.
- Entrada multimodal imagen-texto segun el pipeline declarado, aunque la tarea evaluada es textual.
- Razonamiento de un solo turno orientado a verificacion normativa, sin soporte documentado de agentes multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad general retenida: 32/32 aciertos en `eval_retention.jsonl` con decodificacion greedy, identico al base.

## Casos de uso

- Puerta de verificacion previa a la firma de ordenes de medicacion: el modelo recibe la orden propuesta y la regla de etiqueta citada y devuelve `PASS`, `BLOCK` o `HOLD_MISSING_CONTEXT`, lo que permite integrarlo como comprobacion automatizada antes de la validacion humana en sistemas de prescripcion electronica.
- Deteccion de contexto clinico incompleto: cuando faltan campos como el aclaramiento de creatinina, el modelo devuelve el conjunto exacto de campos ausentes, lo que habilita flujos de solicitud automatica de informacion adicional al prescriptor.
- Calculo de aclaramiento de creatinina asistido: la herramienta `crcl_cockcroft_gault` de un solo turno permite obtener el valor de CrCl dentro del mismo turno de verificacion, sin orquestacion multi-paso.
- Auditoria de reglas de etiquetado en pipelines de farmacia hospitalaria: el modelo puede procesar lotes de ordenes contra reglas citadas y generar trazas (`labelguard_trace`) utiles para revision retrospectiva.
- Evaluacion de sistemas de verificacion clinica: sirve como referencia reproducible (artefactos en `competition/results/`) para comparar variantes de DPO en tareas de verificacion normativa con conjuntos retenidos y ciegos.
- Filtrado previo en entornos de investigacion clinica: para descartar ordenes que incumplen reglas de dosis renales documentadas, con la advertencia de que no cubre reglas no renales (Qtc, potasio, sangrado activo) donde el modelo puntua 0/9.
- Sandbox de demostracion: el Space `DrZayed/labelguard` permite probar el comportamiento del modelo con el video de recorrido de 82 segundos incluido.

## Benchmarks y rendimiento

| Suite / Backend | Base | R12 DPO | Notas |
|---|---:|---:|---|
| TEM retenido (n=48 tripletes, 144 filas, backend hf, 3 semillas) | 27,08% (13/48) | 33,33% (16/48, +6,25 pp) | Determinista en semillas 42/43/44; 6W/3L; McNemar p=0,5078; IC95% [-0,0625, +0,1875] |
| Reentrenamiento clon limpio step-7 (backend hf, semilla 42) | 27,08% (13/48) | 37,50% (18/48, +10,42 pp) | 8W/3L; McNemar p=0,2266 frente al Base comprometido |
| Falso PASS / conjunto exacto HOLD retenido (backend hf, 3 semillas) | 27,08% / 70,83% | 17,71% / 89,58% | BLOCK->PASS 13->12; HOLD->PASS 13->5; 0,0% de sobre-solicitud |
| Precision estricta por fila retenida (backend hf, 3 semillas) | 70,14% | 75,69% | PASS 83,3%; BLOCK 60,4%; HOLD 83,3% |
| TEM / Falso PASS con backend vllm (3 semillas) | 25,69% / 29,51% | 40,97% / 17,36% | Semilla 42 p=0,0386; `eval.py` usa `--backend hf` por defecto |
| TEM ciego 6 farmacos no vistos (n=18 tripletes, 54 filas, backend hf) | 33,33% (6/18) | 33,33% (6/18) | cefepime 0,333->0,667; fondaparinux 0,667->0,333; p=1,0 |
| Fila estricta / BLOCK estricto ciego 6 farmacos (backend hf) | 72,22% / 77,78% | 77,78% / 94,44% | HOLD exact-set 44,44%->38,89%; False-PASS 30,56%->33,33% |
| Retencion de capacidad general (32 items) | 32/32 (100%) | 32/32 (100%) | Precision greedy identica |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,8B parametros totales y aproximadamente 4B activos, en precision completa (bf16) los pesos ocupan del orden de 51,6 GB, por lo que requiere GPU de 80 GB o reparto multi-GPU.
- GPU recomendadas: el entrenamiento se realizo en 2x H200. Para inferencia en bf16 se recomienda H100 80 GB, A100 80 GB o H200.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizacion agresiva (4 bits) el peso rondaria los 13-15 GB, lo que podria caber en RTX 4090 24 GB, aunque no se documenta ningun GGUF ni cuantizacion publicada.
- Opciones de despliegue: transformers (libreria declarada) y vLLM (backend usado en la evaluacion complementaria). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion con backend vllm muestra resultados distintos a hf (TEM 40,97% frente a 33,33% en el conjunto retenido), lo que sugiere sensibilidad al backend de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TEM retenido | Falso PASS | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LabelGuard Gemma 4 26B A4B R12 DPO | 25,8B totales / ~4B activos | no disponible | 33,33% | 17,71% | Gemma 4 License | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (base) | 25,8B totales / ~4B activos | no disponible | 27,08% | 27,08% | Gemma 4 License | Hugging Face (modelo base publico) |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Brecha de pregabalina en tabla 2: tanto el base como el R12 DPO devuelven `PASS` en las 12/12 ordenes `BLOCK` de pregabalina del conjunto retenido, malinterpretando la columna con tope de dosis para CrCl 30-60 mL/min.
- HOLD no renales en el conjunto ciego: en los seis farmacos no vistos (fondaparinux, cefepime, varenicline, dronedarone, espironolactona, prasugrel) el modelo puntua 0/9 en reglas `HOLD` no renales (`qtc_ms`, `potasio`, `sangrado activo`).
- No es un dispositivo medico ni una validacion general de seguridad clinica: es una puerta de verificacion de reglas de etiqueta, segun declara el propio autor.
- Las ganancias en el conjunto retenido no son estadisticamente significativas (McNemar p=0,5078; IC95% cruza cero) y desaparecen en el conjunto ciego de seis farmacos (33,33% en ambos).
- El conjunto de evaluacion es pequeno (n=48 tripletes retenidos, n=18 ciegos) y los resultados varian segun el backend (hf frente a vllm).
- Licencia Gemma 4: los pesos derivados estan sujetos a los Terminos de Uso de Gemma y a la Gemma 4 License, con las restricciones de uso comercial que dicha licencia impone.
- Riesgo de alucinacion en la cita literal de la etiqueta no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; la tarea evaluada es en ingles sobre etiquetas FDA.
- Repositorio con 0 descargas y 0 likes: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrZayed/labelguard-gemma4-26b-a4b-r12-dpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de preferencias: https://huggingface.co/datasets/DrZayed/labelguard-data
- Space interactivo y sandbox: https://huggingface.co/spaces/DrZayed/labelguard
- Video de recorrido (82 s): https://huggingface.co/spaces/DrZayed/labelguard/resolve/main/demo.mp4
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- OpenFDA Drug Labeling API: https://open.fda.gov/apis/drug/label/
- Leaderboard BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
