# kangdawei/PAAT-Desktop-Planner-4B-SFT-only

## Resumen

PAAT-Desktop-Planner-4B-SFT-only es el componente planificador de un agente PAAT ("Plan Apart, Act Together") para el dominio de escritorio, concretamente un entorno Ubuntu a 1920×1080. Lo publica el usuario de Hugging Face `kangdawei` y parte de `Qwen/Qwen3.5-4B`, con 4.659.865.088 parámetros. En cada paso lee la tarea, las capturas de pantalla actual y anterior, las acciones ya ejecutadas y su propio plan previo, y produce un pensamiento breve, una **Instruction** (un único paso siguiente, con los objetivos nombrados por su etiqueta visible) y un **Plan**.

La relevancia del modelo esta en la estrategia de destilacion: solo se destila la planificacion de un profesor grande (Qwen3.8-27B) en un planificador pequeno de 4B, mientras se mantiene congelado un ejecutor tambien de 4B (`desktop/executor-4b-sft`) que traduce la instruccion en una accion GUI. Con el planificador, la tasa de exito en Lite.OSWorld (326 tareas) pasa del 37,6 % del ejecutor en solitario al 44,5 %, un +6,9 puntos, frente al techo del 63,6 % que alcanza el planificador de 27B.

Es un artefacto de investigacion, no un producto: no se publica la licencia (pendiente de anuncio), no hay datos de idiomas soportados en el Hub y los pesos se sirven en el formato estandar de Hugging Face a traves del arnes de evaluacion del repositorio con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B; no se detallan mas detalles de arquitectura |
| Parametros totales | 4.659.865.088 (aprox. 4,66B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (`license_name: tbd`, pendiente de anuncio) |
| Formato de pesos | safetensors (directorio estandar de Hugging Face con tokenizer, chat template y processor) |

Otros datos: pipeline `image-text-to-text`, library `transformers`, tamano del repositorio 9,3 GB, modelo base `Qwen/Qwen3.5-4B` (revision `851bf6e8`) e inicializado desde `desktop/executor-4b-sft`.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5-4B que consume texto (tarea, historial de acciones, plan previo) e imagenes (capturas de pantalla) y genera texto estructurado. Desempena el papel de planificador dentro de un sistema de dos piezas: el planificador produce la instruccion y el plan, y un ejecutor congelado de 4B convierte la instruccion en una unica accion GUI. Los detalles finos de arquitectura (atencion, tipologia exacta, ventana de contexto) no se documentan en la informacion disponible.

El entrenamiento consistio en SFT con el ejecutor en el bucle sobre 61.717 filas: sobre los estados que alcanza el ejecutor de 4B congelado, un profesor Qwen3.8-27B escribe el pensamiento, la instruccion y el plan (guiando los primeros K ~ U{0..20} pasos y dejando que el ejecutor continue por su cuenta; las etiquetas que nunca se ejecutaron se excluyen del historial). Hiperparametros: 241 pasos, batch global de 256, tasa de aprendizaje 5e-6, 1 epoca. Los datos de entrenamiento no se publican, aunque el README del repositorio indica como generarlos. No se menciona RLHF ni DPO.

## Capacidades

- Planificacion de tareas en escritorio: dado un objetivo y el estado actual de la pantalla, descompone la tarea en una instruction de un solo paso y un plan.
- Comprension de imagenes (image-text-to-text): procesa capturas de pantalla actuales y previas del escritorio.
- Razonamiento en formato structurado: genera un pensamiento breve seguido de instruccion y plan; no se documenta uso de etiquetas think.
- Seguimiento de historial: incorpora las acciones ejecutadas y su propio plan anterior como contexto.
- Agente GUI de multiples pasos: disenado para bucles de hasta 100 pasos en evaluacion.
- Identificacion de objetivos por etiqueta visible en la interfaz (no por coordenadas crudas).
- Multilingue: no disponible.

## Casos de uso

- Automatizacion de tareas repetitivas en escritorio Linux: el planificador recibe las capturas y el objetivo y genera instrucciones paso a paso que el ejecutor traslada en clics y atajos; es adecuado porque la destilacion in-the-loop lo entrena exactamente sobre los estados que el ejecutor visita.
- Investigacion en agentes GUI con presupuesto de computo limitado: permite evaluar planificacion de un modelo de 4B frente a un profesor de 27B con el mismo ejecutor, midiendo la brecha de destilacion.
- Prototipado de pipelines computer-use en entornos simulados: integrar el planificador en el arnes del repositorio PAAT para reproducir resultados en Lite.OSWorld o adaptarlo a nuevos benchmarks.
- Generacion de datos sinteticos de planificacion: usar las salidas (pensamiento, instruction, plan) como etiquetas para entrenar otros planificadores o filtrar trazas.
- Validacion de estrategias de planificacion aparte de la accion: al separar planificador y ejecutor se pueden intercambiar de forma independiente y medir el impacto de cada uno sin reentrenar el conjunto.
- Estudio de planes previos frente a planificacion reactiva: el modelo consume su propio plan anterior, lo que permite analizar el efecto de mantener coherencia a lo largo de una tarea larga.
- Formacion y demostraciones: servir el checkpoint con SGLang en un laboratorio para mostrar el comportamiento de un agente de escritorio con pretrained de 4B.

## Benchmarks y rendimiento

Resultados en Lite.OSWorld (326 tareas de evaluacion, media de tres pasadas, maximo 100 pasos, exito = retorno ≥ 0,999):

| Sistema | Exito (%) |
|---|---|
| Ejecutor 4B en solitario | 37,6 |
| Este planificador + ejecutor 4B | 44,5 (+6,9 sobre el ejecutor solo) |
| Planificador 27B + ejecutor 4B (techo) | 63,6 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion del modelo. Con 4,66B de parametros, en precision alta (fp16/bf16) se situa en el orden de ~9-10 GB solo para pesos, mas la parte de procesador de vision y la cache de contexto; no es una cifra proporcionada por el autor.
- GPU recomendadas: no disponibles. El autor sirve el modelo con SGLang, lo que indica despliegue en GPU.
- Consumer GPU: no confirmado; no se indican modelos compatibles.
- Opciones de despliegue: SGLang (usado en el arnes PAAT), y, al ser un directorio estandar `transformers` con safetensors, la libreria `transformers` permite cargarlo; no se documentan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de muestreo indicados: preset oficial de muestreo del modelo con presence penalty 1,5; el ejecutor, greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Lite.OSWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Desktop-Planner-4B-SFT-only | 4,66B | no disponible | 44,5 % (con ejecutor 4B) | other (tbd) | Hugging Face, repo PAAT |
| Planificador Qwen3.8-27B (profesor) | no disponible | no disponible | 63,6 % (con ejecutor 4B) | no disponible | usado como profesor, no se describe como artefacto público |
| Ejecutor PAAT 4B SFT | 4B (no se detallan los parametros exactos) | no disponible | 37,6 % en solitario | no disponible | referencia `desktop/executor-4b-sft` en el repo PAAT |

No se dispone de otros modelos comparables con resultados publicados en Lite.OSWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en los benchmarks indicados y en sus entornos simulados; generalizacion fuera de Lite.OSWorld no comprobada.
- Es un artefacto de investigacion; el agente puede ejecutar acciones irreversibles. El autor desaconseja ejecutarlo sin supervision en cuentas o datos reales.
- Riesgo de alucinacion: sin datos especificos; al operar sobre capturas de pantalla y etiquetas de interfaz, errores en la identificacion del objetivo pueden provocar acciones sobre el elemento equivocado en el ejecutor.
- Licencia pendiente (`tbd`), lo que impide conocer las restricciones de uso comercial o de redistribucion.
- Ventana de contexto e idiomas no documentados.
- Los datos de entrenamiento (61.717 filas) no se publican, lo que limita la reproducibilidad completa del pipeline.
- Los sesgos de la base Qwen3.5-4B no se discuten en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kangdawei/PAAT-Desktop-Planner-4B-SFT-only
- Repositorio PAAT (codigo, entornos y resultados): https://github.com/WeiKangda/paat
- Modelo base: Qwen/Qwen3.5-4B (revision `851bf6e8`, referenciada en la model card; sin URL explicita en la informacion disponible)
