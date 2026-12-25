# HumzaAli/honellm-qwen3-1.7b

## Resumen

HoneLLM es un ajuste fino mediante LoRA de Qwen/Qwen3-1.7B, publicado por HumzaAli (repositorio de codigo de Hamza-Ali0237), orientado a la generacion de funciones cortas de Python a partir de una descripcion y unos pocos ejemplos. El adaptador se entrena con 4.610 respuestas autogeneradas por el modelo base sobre 3.876 problemas del subconjunto generico de nvidia/OpenCodeInstruct, filtrando unicamente aquellas respuestas que superan las aserciones del problema en dos ejecuciones independientes.

El proyecto se presenta explicitamente como un experimento documentado con evaluacion preregistrada, no como una mejora del modelo base. En la prueba principal (HumanEval+ y MBPP+ combinados, 541 problemas, decodificacion voraz, modo de pensamiento desactivado) el ajuste fino empata con Qwen3-1.7B: 292 frente a 291 problemas resueltos, +0,2 puntos con intervalo del 95% de -1,3 a +1,7. Es el modelo por defecto de la aplicacion de terminal HoneLLM y su interes principal es metodologico: estudiar que gana o no gana un modelo pequeno cuando se entrena con sus propias respuestas verificadas.

La relevancia practica es limitada pero clara: el adaptador ocupa 70 MB, el GGUF f16 fusionado 3,45 GB, y todo el entrenamiento se realizo en una unica GPU T4 con LoRA de rango 16. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el autor desaconseja desplegarlo en escenarios donde un error de codigo tenga consecuencias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA sobre las proyecciones de atencion y feed-forward |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; el autor no publica el dato del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,11 GB), Q5_K_M (1,26 GB), Q8_0 (1,83 GB) y f16 (3,45 GB); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) y aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion y feed-forward. El entrenamiento se ejecuto en una sola GPU T4 con pesos en float16 y adaptador en float32, tasa de aprendizaje 1e-4, tamano de lote 16, 2 epocas, optimizador AdamW con decaimiento de pesos 0,01, semilla 13 y calculo de perdida unicamente sobre la respuesta. Esta configuracion fue una de tres probadas y seis adaptadores candidatos, seleccionada con 200 problemas de validacion (146 superados frente a 145 del base).

Los datos de entrenamiento son 4.610 respuestas escritas por el propio modelo base para 3.876 problemas del subconjunto generico de nvidia/OpenCodeInstruct (CC BY 4.0). Una respuesta se conservaba solo si superaba todas las aserciones de su problema en dos ejecuciones separadas; no se entreno con respuestas de otros modelos. El autor advierte que parte de esas respuestas son incorrectas pese a pasar las aserciones: en una muestra revisada a mano de 50 casos, 6 eran erroneas (12%, intervalo del 95% de 5,6 a 23,8), y en 20 casos de problemas mas dificiles, 3 (15%, intervalo de 5,2 a 36,0). El plan fijaba un limite del 10% y el proyecto siguio adelante de forma consciente. Ademas, 430 de los 4.610 ejemplos no pudieron compararse con la solucion propia del dataset.

## Capacidades

- Generacion de codigo en Python: funciones cortas a partir de una descripcion y ejemplos, que es el caso de uso declarado.
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento con modo de pensamiento configurable: la evaluacion se realizo con el modo desactivado mediante `enable_thinking: false`; las etiquetas think del chat template de Qwen3 estan presentes pero no se usaron en las pruebas.
- Seguimiento de instrucciones general, medido con IFEval: 370 de 541 prompts frente a 367 del base (+0,6 puntos, intervalo de -1,7 a +2,8).
- Capacidad de resolucion iterativa con bucle de reparacion: 306 de 541 problemas con el ajuste fino mas bucle de reparacion (56,6%), frente a 292 sin bucle.
- Soporte de tool calling y function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agentes multi-paso, vision o audio: no disponibles.

## Casos de uso

- Generacion de funciones Python en una aplicacion de terminal: el modelo sirve como backend del HoneLLM app para escribir una funcion corta a partir de una descripcion y ejemplos, con ejecucion del codigo en un sandbox. El despliegue previsto es llama.cpp con el GGUF f16.
- Estudio academico de autoentrenamiento con respuestas verificadas: el modelo y su evaluacion preregistrada permiten analizar si un modelo pequeno mejora al entrenarse con sus propias respuestas filtradas por pruebas, y cuanto se degrada al cuantizar.
- Banco de pruebas para investigacion sobre evaluacion honesta: el paquete incluye `EVAL_PLAN.md` y `DEVIATIONS.md`, utiles como ejemplo reproducible de protocolo preregistrado en modelos de codigo.
- Prototipado local de bajo coste: el GGUF f16 (3,45 GB) corre en CPU con llama.cpp; en un procesador de portatil de 2014 se midieron 5,7 tokens por segundo con un pico de 3.887 MB de memoria.
- Comparacion de la degradacion por cuantizacion: las tablas de f16 frente a Q8_0, Q5_K_M y Q4_K_M permiten estudiar la perdida de exactitud en tareas de codigo medida en problemas resueltos.
- Generacion asistida dentro de un bucle de reparacion con pruebas: combinar el modelo con la ejecucion de las aserciones del problema y reintentar produce 306 de 541 aciertos, la mejor configuracion medida para este ajuste.

## Benchmarks y rendimiento

Evaluacion con HumanEval+ y MBPP+ combinados, 541 problemas, decodificacion voraz, modo de pensamiento desactivado, una respuesta final puntuada sobre pruebas ocultas. Resultados para los pesos float16 fusionados, no para el GGUF.

| Condicion | Descripcion | Aciertos | pass@1 | Intervalo de Wilson al 95% |
|---|---|---|---|---|
| A | Base Qwen3-1.7B | 291 de 541 | 53,8% | 49,6 a 57,9 |
| B | Base + bucle de reparacion | 303 de 541 | 56,0% | 51,8 a 60,1 |
| B0 | Base + reintentos sin retroalimentacion | 305 de 541 | 56,4% | 52,2 a 60,5 |
| C | Ajuste fino HoneLLM | 292 de 541 | 54,0% | 49,8 a 58,1 |
| D | Ajuste fino + bucle de reparacion | 306 de 541 | 56,6% | 52,4 a 60,7 |
| D0 | Ajuste fino + reintentos sin retroalimentacion | 307 de 541 | 56,7% | 52,5 a 60,9 |
| E | Modelo de codigo de referencia (Qwen2.5-Coder-1.5B-Instruct) | 342 de 541 | 63,2% | 59,1 a 67,2 |
| F | Modelo de referencia + bucle de reparacion | 348 de 541 | 64,3% | 60,2 a 68,2 |

Otras mediciones publicadas:

| Metrica | Resultado |
|---|---|
| Ajuste fino frente a base | +0,2 puntos (-1,3 a +1,7): empate |
| Bucle de reparacion (ajuste fino) | +2,6 puntos (+1,3 a +4,1), por debajo del umbral de 3 puntos fijado en el plan |
| Diferencia frente al modelo de codigo de referencia | -9,2 puntos (-13,3 a -5,2) |
| 60 problemas inventados (secundaria) | 14 de 60 (23,3%, intervalo de 14,4 a 35,4), igual que el base |
| IFEval (capacidad general) | 370 de 541 frente a 367 del base, +0,6 puntos (-1,7 a +2,8) |

Comparativa de formatos de fichero (primeras respuestas voraces en problemas de validacion, procesador de portatil de 2014):

| Fichero | Tamano | Aciertos en 40 problemas | Mismo codigo que precision completa | Aciertos en 200 | Tokens por segundo | Memoria maxima |
|---|---|---|---|---|---|---|
| Precision completa | no es GGUF | 33 | no aplica | 146 | no disponible | no disponible |
| Q4_K_M | 1,11 GB | 29 | 11 de 40 | 134 | 14,9 | 2.300 MB |
| Q5_K_M | 1,26 GB | 27 | 17 de 40 | no ejecutado | 12,9 | 1.802 MB |
| Q8_0 | 1,83 GB | 30 | 32 de 40 | no ejecutado | 9,7 | 2.353 MB |
| f16 (por defecto) | 3,45 GB | 32 | 39 de 40 | 144 | 5,7 | 3.887 MB |

## Requisitos de hardware

- VRAM estimada para inferencia con GGUF: 2,3 GB con Q4_K_M, 1,8 GB con Q5_K_M, 2,35 GB con Q8_0 y 3,89 GB con f16, segun las mediciones del autor en CPU.
- El autor recomienda no comprimir a 4 bits: Q4_K_M resuelve 134 de 200 problemas frente a 146 en precision completa (-6,0 puntos, intervalo de -12,0 a 0,0). El f16 resuelve 144 (-1,0 puntos).
- Cabe en GPU de consumo: con el f16 de 3,45 GB y el pico de 3.887 MB, cualquier GPU con 6 GB o mas de VRAM puede cargarlo; el adaptador LoRA aislado (70 MB) se puede aplicar sobre Qwen3-1.7B en GPU con 4 GB o mas segun configuracion.
- Entrenamiento: una unica GPU T4 fue suficiente para el ajuste LoRA descrito.
- Opciones de despliegue: llama.cpp con el GGUF; el autor documenta `llama-server -m gguf/honellm-f16.gguf -c 4096 --parallel 1 --cache-ram 0 --jinja` y exige por peticion `"chat_template_kwargs": {"enable_thinking": false}` con `temperature: 0`. El adaptador PEFT se carga con la libreria `peft` sobre el modelo base. No se mencionan vLLM, Ollama ni TGI.
- Rendimiento en CPU (portatil de 2014): entre 5,7 tokens por segundo con f16 y 14,9 con Q4_K_M.
- Latencia y throughput en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 en HumanEval+ y MBPP+ (541) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoneLLM (este modelo) | no disponible (base Qwen3-1.7B) | no disponible | 54,0% (292 de 541) | Apache 2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-1.7B (base) | no disponible | no disponible | 53,8% (291 de 541) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (referencia) | 1,5B | no disponible | 63,2% (342 de 541) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor indica que el modelo no es una mejora sobre Qwen3-1.7B: la diferencia es un empate estadistico (+0,2 puntos, intervalo de -1,3 a +1,7) y 541 problemas solo detectan diferencias de unos 5 a 7 puntos.
- Parte de los datos de entrenamiento contiene respuestas incorrectas que superan las aserciones: 12% en una muestra de 50 casos revisados a mano (intervalo de 5,6 a 23,8) y 15% en 20 casos mas dificiles. El limite previsto era del 10%.
- Riesgo de alucinacion en codigo: 14 de 60 problemas inventados dieron una respuesta erronea (23,3%), igual que el modelo base.
- Alcance declarado: solo Python e ingles; no cubre programas completos ni otros lenguajes.
- Uso fuera de alcance segun el autor: ejecutar su codigo sin revisarlo, entornos donde un fallo cause dano, codigo de seguridad, medico, legal o financiero.
- La evaluacion se hizo con los pesos float16 fusionados; los resultados del GGUF son inferiores, sobre todo en Q4_K_M.
- El despliegue debe desactivar el modo de pensamiento (`enable_thinking: false`) y usar temperatura 0 para reproducir los resultados.
- No se puede descartar que el modelo base haya visto los benchmarks durante el preentrenamiento, segun admite el autor.
- Filtro de duplicados frente a evaluacion: no hay coincidencias por frases, nombres de funcion o comportamiento, pero no se descartan problemas de significado similar.
- Licencia Apache 2.0 sin restricciones de uso comercial adicionales documentadas; el dataset de origen, OpenCodeInstruct, es CC BY 4.0.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/HumzaAli/honellm-qwen3-1.7b
- Repositorio de codigo: https://github.com/Hamza-Ali0237/HoneLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Modelo de referencia de la comparativa: Qwen2.5-Coder-1.5B-Instruct
- Documentacion interna citada por el autor: `docs/DATA.md`, `EVAL_PLAN.md` (commit `74774c9`), `DEVIATIONS.md` y `configs/train.json` en el repositorio de GitHub
