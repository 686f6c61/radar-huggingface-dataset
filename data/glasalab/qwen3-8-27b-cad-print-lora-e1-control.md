# glasalab/qwen3.8-27b-cad-print-lora-e1-control

## Resumen

`qwen3.8-27b-cad-print-lora-e1-control` es un adaptador LoRA desarrollado por Eray Baydemir en Glasa Lab sobre el modelo base `Qwen/Qwen3.8-27B` (Apache-2.0). Su tarea es convertir un plano de ingenieria rasterizado (un "print" de una pieza mecanica) en un programa CadQuery que reconstruye la pieza en milimetros. El adaptador se entrenó sobre 349 respuestas del propio modelo base cuyo codigo se ejecutaba correctamente pero que el grader del entorno rechazaba (IoU volumetrico < 0.95).

La relevancia de este repositorio no es su rendimiento absoluto, sino su papel como **grupo de control** en un experimento pre-registrado de Glasa Lab: determinar si el grader de un entorno CAD aporta señal de entrenamiento mas alla del codigo CadQuery presente en los datos. Se entrenaron dos semillas con respuestas aceptadas por el grader (brazo G) y dos con respuestas rechazadas (brazo E, control), emparejadas por familia de pieza y nivel de dificultad para que modelo, tipo de tarea y volumen de datos fueran identicos y solo cambiara el veredicto del grader.

El adaptador es de rango 64 sobre atencion lineal y completa del LM (el encoder de vision no se adapta), se evalua con el modo de razonamiento desactivado y se distribuye bajo licencia Apache-2.0 en formato PEFT/safetensors (1.9 GB en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; capas de atencion completa y lineal del LM adaptadas, encoder de vision sin adaptar |
| Parametros totales | 466.911.232 parametros del adaptador (992 tensores, float32, 1,87 GB); parametros del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye el adaptador en float32; el base se usa en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar (rank 64, alpha 128, dropout 0, sin bias, sin DoRA ni rsLoRA). Los modulos objetivo en el modelo de lenguaje son `q/k/v/o_proj` de las capas de atencion completa, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de atencion lineal, y `gate/up/down_proj` de cada MLP. La entrada es una imagen de plano de ingenieria mas el texto de la tarea; la salida esperada es un bloque de codigo Python cercado. El modo de razonamiento se mantiene desactivado tanto en entrenamiento como en evaluacion (`enable_thinking=False`).

Los datos de entrenamiento son completamente sinteticos: un generador con semilla construye una pieza parametrica en CadQuery, un pipeline de delineacion dibuja su plano acotado (A3 raster, 4960 x 3507 px, con vistas, secciones y cajetin con tolerancias generales DIN 7168-m) y la tarea pide reconstruir la pieza como programa CadQuery. Se cubren dos familias (bloques prismaticos y piezas torneadas) y dos niveles de dificultad (nivel 1: 3-6 features; nivel 2: 7-11 features). Las respuestas de este adaptador son muestras del propio modelo base cuyo codigo ejecutaba pero cuya reconstruccion tenia IoU < 0.95 (media 0.536, mediana 0.678), procedentes de 267 tareas distintas, con un maximo de 2 respuestas por tarea y emparejadas por familia y nivel con el brazo G. Se entrenó el 15-16 de diciembre de 2026.

## Capacidades

- Generacion de codigo CadQuery a partir de una imagen de plano de ingenieria mecanica, en milimetros.
- Interpretacion de planos rasterizados con vistas, secciones y cajetin (tolerancias DIN 7168-m).
- Reconstruccion de piezas prismaticas (agujeros roscados, puertos, agujeros pasantes, avellanados, cajeras, chaflanes) y de piezas torneadas (perfiles escalonados, ranuras interiores y exteriores, agujeros axiales y radiales, planos, ajustes).
- Entrada multimodal imagen + texto (pipeline `image-text-to-text`).
- Salida estructurada como un unico bloque de codigo Python cercado.
- No soporta tool calling, function calling ni modo de razonamiento activado en este adaptador (entrenado y evaluado con `enable_thinking=False`).
- Capacidades multilingues: solo ingles.

## Casos de uso

- **Generacion de CAD desde planos existentes en un archivo tecnico**: el adaptador toma un plano rasterizado de una pieza y produce un script CadQuery que reconstruye el solido; es adecuado porque el entrenamiento cubre exactamente ese mapeo plano-a-codigo en dos familias de pieza y dos niveles de complejidad.
- **Linea base de control en experimentos de RL con grader**: sirve para medir cuanto de la mejora de un adaptador entrenado con respuestas aceptadas se debe al grader y cuanto al codigo CadQuery presente en los datos, gracias a su emparejamiento por familia, nivel y volumen de datos con el brazo G.
- **Evaluacion de pipelines de dibujo a CAD**: el repositorio incluye `examples/` con una fila completa (plano, texto de tarea, prompt de sistema, respuesta aceptada y `true_part.step`) y `eval/per_seed.json` con resultados por adaptador e intervalos bootstrap emparejados, lo que permite reproducir comparativas.
- **Prototipado de reconstruccion de piezas mecanicas simples**: para piezas prismaticas o torneadas de 3 a 11 features, el adaptador genera codigo ejecutable que puede revisarse manualmente antes de llevarlo a produccion.
- **Integracion en un flujo de servido con vLLM**: el repositorio incluye `merge_lora.py`, el script usado para fusionar el adaptador en el modelo base para servir con vLLM, lo que permite desplegar el adaptador como un modelo completo.
- **Analisis de sensibilidad al grader en entornos de recompensa**: al ser un control entrenado con respuestas rechazadas por el grader, permite cuantificar el sesgo del grader frente al modelo base en tareas nuevas generadas (8,0% a 13,2% de respuestas aceptadas en 300 tareas nuevas).

## Benchmarks y rendimiento

| Metrica | Base | Este adaptador | Diferencia (IC 95%) |
|---|---|---|---|
| Tareas nuevas generadas (300), respuestas aceptadas | 8,0% | 13,2% | +5,2 pts [+2,2, +8,2] |
| Ortho2CAD, IoU medio | 0,448 | 0,446 | -0,003 [-0,053, +0,040] |
| BenchCAD, IoU medio | 0,176 | 0,189 | +0,014 [-0,007, +0,035] |

| Comparacion entre brazos (2 semillas cada uno) | Diferencia (IC 95%) |
|---|---|
| Brazo G vs brazo E, tareas nuevas aceptadas | +8,3 pts [+5,7, +10,9] |
| Brazo G vs brazo E, Ortho2CAD IoU medio | +0,029 [+0,003, +0,056] |
| Brazo G vs brazo E, BenchCAD IoU medio | +0,014 [+0,002, +0,027] |

Los intervalos son intervalos bootstrap emparejados sobre items de test. Los resultados por semilla estan en `eval/per_seed.json` y el analisis por brazo en `eval/analysis.json`.

## Requisitos de hardware

- El adaptador pesa 1,87 GB en float32; el modelo base `Qwen/Qwen3.8-27B` se usa en bf16, pero su huella de VRAM no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base de 27B, no del adaptador.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base) y vLLM tras fusionar con `merge_lora.py`, script incluido en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `glasalab/qwen3.8-27b-cad-print-lora-e1-control` | LoRA sobre Qwen3.8-27B (control, respuestas rechazadas) | 466,9 M (adaptador) | no disponible | 13,2% aceptadas en 300 tareas nuevas; Ortho2CAD 0,446; BenchCAD 0,189 | Apache-2.0 |
| `glasalab/qwen3.8-27b-cad-print-lora-g1` | LoRA sobre Qwen3.8-27B (brazo G, respuestas aceptadas, semilla 1) | no disponible | no disponible | +8,3 pts sobre brazo E en tareas nuevas aceptadas | Apache-2.0 |
| `glasalab/qwen3.8-27b-cad-print-lora-g2` | LoRA sobre Qwen3.8-27B (brazo G, respuestas aceptadas, semilla 2) | no disponible | no disponible | +8,3 pts sobre brazo E en tareas nuevas aceptadas | Apache-2.0 |
| `glasalab/qwen3.8-27b-cad-print-lora-e2-control` | LoRA sobre Qwen3.8-27B (control, respuestas rechazadas, semilla 2) | no disponible | no disponible | control del brazo E | Apache-2.0 |

## Limitaciones y advertencias

- Es un adaptador de control entrenado deliberadamente con respuestas rechazadas por el grader (IoU < 0.95, media 0.536): su calidad de reconstruccion geometrica es inferior a la del brazo G y no debe usarse como adaptador de produccion para generar CAD.
- La ganancia frente al base en tareas nuevas aceptadas (+5,2 pts) es menor que la del brazo G frente al brazo E (+8,3 pts), lo que sugiere que parte de la mejora observada no proviene del veredicto del grader.
- Los datos de entrenamiento son sinteticos (familias prismatica y torneada con 3-11 features); no hay evidencia de generalizacion a piezas industriales reales ni a planos con otras convenciones de delineacion.
- Solo ingles.
- El modo de razonamiento esta desactivado en entrenamiento y evaluacion; activarlo en inferencia puede degradar el comportamiento esperado.
- El encoder de vision no se adapta: la interpretacion de la imagen depende integramente del modelo base.
- Las filas de entrenamiento no se publican (solo una en `examples/`), lo que limita la reproducibilidad del entrenamiento.
- Licencia Apache-2.0: uso comercial permitido, pero el modelo base y su licencia aplican en la practica.
- Riesgo de alucinacion geometrica: el modelo puede generar codigo CadQuery ejecutable que no reconstruya la pieza del plano; la evaluacion del autor mide precisamente ese fallo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Brazo G, semilla 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Brazo G, semilla 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Brazo E, semilla 2 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Codigo, resultados por item y script de reproduccion: https://github.com/erikcik/cad-print-lora
- Glasa Lab: https://glasalab.com
- Referencia arXiv: arxiv:2607.08891
- Referencia arXiv: arxiv:2605.10865
