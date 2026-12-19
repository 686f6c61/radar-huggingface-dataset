# arihantbansal/inkling-looped-lens-v3

## Resumen

inkling-looped-lens-v3 es un paquete de pesos safetensors de 2,66 MB en FP16 que contiene 9 mapas de lente Run-On de rango 32, uno por cada visita de capa, para el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo en si mismo, sino un artefacto de interpretabilidad mecanica entrenado para la Fase 1 del NDIF Looped Lens Challenge, una competicion orientada a reconstruir predicciones intermedias en transformers con capas repetidas (looped transformers).

El autor es arihantbansal y el bundle quedo en segunda posicion global (0,8058 final, combinando 0,9775 en publico y 0,6341 en privado) entre 184 equipos clasificados, con 0,7281 en la metrica E y 0,5400 en la metrica F. La relevancia actual radica en que los transformers con bucles de capas son una linea de investigacion activa y estas lentes permiten inspeccionar que representacion tiene el modelo en cada visita, algo que las tecnicas clasicas de logit lens no abordan bien.

El bundle se carga sin tokens en NDIF y se aplica mediante una transformacion lineal de bajo rango sobre las activaciones normalizadas por RMS en el token final del prompt, en un forward pass aislado por visita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales de bajo rango (rank 32, sin sesgo) sobre activaciones de un transformer con capas repetidas (base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 2,66 MB en FP16 (9 pares de matrices L [2304, 32] y R [32, 2304]) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (unico formato publicado) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el modelo base conserva su propia licencia) |
| Formato de pesos | safetensors (lens-8762967c113f0244892fabd1ad398c1f2819998f02c7a32d193f3462be68177e.safetensors) |

## Arquitectura y entrenamiento

Cada mapa de lente es una matriz de rango 32 sin sesgo que se aplica sobre la activacion normalizada por RMS: se calcula `u = h / rms(h)` y se devuelve `rms * (u + (u @ L) @ R)`. Las visitas cubiertas son 26, 27, 28, 29, 33, 34, 35, 37 y 38; las visitas puente 29 y 35 se aplican sobre `dec.output` y el resto sobre una copia de `dec.input`. Se omite el limite de bloque de la visita 36.

El entrenamiento se realizo durante 1 epoca con `lr=5e-3`, `weight_decay=0.05`, `batch_size=16` y `seed=42`, usando entropia cruzada sobre el token gold, una penalizacion de margen sobre la respuesta final (para que la lente muestre pasos intermedios en lugar de saltar directamente a la respuesta) y regularizacion de norma de edicion relativa. Las visitas 26, 27, 28, 29, 33 y 34 se entrenaron con 4.377 prompts sinteticos; las visitas tardias 35, 37 y 38 se entrenaron con un subconjunto de 1.536 prompts balanceado por rol y entropia cruzada de opciones con peso 0,25 para evitar sobreajuste en las capas finales.

## Capacidades

- Inspeccion de representaciones intermedias en transformers con capas repetidas (looped transformers) mediante mapas de lente de bajo rango.
- Prediccion de tokens de vocabulario top-10 a partir de la activacion editada en cada visita de capa.
- Aplicacion token-free en NDIF, sin necesidad de acceso a tokenizador ni a pesos del modelo base durante la carga del bundle.
- Soporte de evaluacion en tareas de razonamiento multi-paso con familias de tareas retenidas (OOD sellado).
- Compatibilidad con el ecosistema nnsight para hooks de interpretabilidad.
- No es un modelo de generacion de texto: no produce respuestas libres, solo distribuciones de logits tras la edicion de activaciones.

## Casos de uso

- Investigacion en interpretabilidad mecanica de transformers con bucles: aplicar la lente en cada visita para estudiar como evoluciona la representacion del token final del prompt a lo largo de las capas repetidas, algo que un logit lens clasico no captura en arquitecturas con reutilizacion de bloques.
- Reproduccion de resultados del NDIF Looped Lens Challenge: el bundle permite replicar la puntuacion 0,8058 final y comparar contra el starter logit lens (0,3429) y las versiones v1 y v2 del propio autor.
- Analisis de razonamiento multi-paso: la penalizacion de margen sobre la respuesta final hace que la lente muestre pasos intermedios, util para auditar en que visita el modelo "decide" la respuesta en tareas de opcion multiple.
- Evaluacion OOD en familias de tareas no vistas: el bundle reporta 0,716 de exactitud en 500 preguntas OOD selladas, util como referencia para medir generalizacion de tecnicas de lente.
- Estudio de pares role-flip: la metrica F (0,5400) y la mejora de 6/16 a 11/16 en pares role-flip permiten analizar sensibilidad al orden de roles en prompts.
- Docencia y formacion en interpretabilidad: el codigo de aplicacion (`apply_runon`) es autocontenido y se puede usar como ejemplo practico de edicion de activaciones con nnsight en un transformer looped.
- Integracion en pipelines de auditoria de modelos: al ser un bundle de 2,66 MB con licencia MIT, se puede versionar y desplegar junto a checkpoints del modelo base para inspeccionar comportamiento sin coste de almacenamiento significativo.

## Benchmarks y rendimiento

| Entrada | A | B | C | D | Publico | E | F | Held-out | Final | OOD sellado (n=500) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Starter logit lens | 0,67 | 0,56 | 0,76 | 0,25 | 0,5589 | 0,2273 | 0,0267 | 0,1270 | 0,3429 | — |
| Run-On v1 (3 visitas) | 0,91 | 1,00 | 0,96 | 0,36 | 0,8075 | — | — | — | — | — |
| Run-On v2 (7 visitas) | 0,96 | 1,00 | 0,99 | 0,89 | 0,9600 | — | — | — | — | 0,630 (315/500) |
| Run-On v3 (este bundle) | 0,99 | 1,00 | 0,99 | 0,93 | 0,9775 | 0,7281 | 0,5400 | 0,6341 | 0,8058 | 0,716 (358/500) |

En las 500 preguntas OOD nunca vistas de familias de tareas retenidas, v3 mejora sobre v2 en +8,6 puntos porcentuales (McNemar exacto, p = 9,1e-9) y eleva los pares role-flip de 6/16 a 11/16. La puntuacion final de 0,8058 combina 50 % publico y 50 % privado held-out, y situa al bundle en segunda posicion entre 184 equipos clasificados con 3 envios.

## Requisitos de hardware

- VRAM para el bundle: 2,66 MB en FP16, despreciable; el coste real de memoria lo determina el modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles de forma especifica; al ejecutarse via NDIF, la inferencia se delega en la infraestructura remota del servicio.
- Cabe en GPU consumer: el bundle en si ocupa 2,66 MB, pero la viabilidad depende del modelo base, cuyos requisitos no se especifican.
- Opciones de despliegue: carga directa con `safetensors.torch.load` y aplicacion manual de `apply_runon`; ejecucion completa en NDIF mediante el runner de `submission/main.py` del repositorio del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion se realiza en un forward pass aislado por visita, lo que implica 9 pasadas por prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| inkling-looped-lens-v3 | Bundle de lentes Run-On (rank 32) | 2,66 MB FP16 | No disponible | Final 0,8058; OOD 0,716 | MIT | Hugging Face, carga token-free en NDIF |
| Starter logit lens (referencia del challenge) | Logit lens clasico | No disponible | No disponible | Final 0,3429 | No disponible | Referencia del challenge |
| Run-On v2 (7 visitas) | Bundle de lentes Run-On | No disponible | No disponible | Publico 0,9600; OOD 0,630 | No disponible | Repositorio del autor |

La comparativa se limita a variantes de la misma tecnica dentro del NDIF Looped Lens Challenge; no se dispone de datos de bundles equivalentes de otros autores ni de modelos comparables fuera del challenge.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas, solo edita activaciones para inspeccionar logits; usarlo como modelo de chat o de generacion es un error de uso.
- Depende estrictamente del modelo base thinkingmachines/Inkling-2-Mini: los mapas estan entrenados para visitas concretas (26, 27, 28, 29, 33, 34, 35, 37, 38) y no son transferibles a otras arquitecturas sin reentrenamiento.
- La visita 36 se omite deliberadamente por ser un limite de bloque; la cobertura de capas no es completa.
- El rendimiento en held-out privado (0,6341) es notablemente inferior al publico (0,9775), lo que indica riesgo de sobreajuste a la distribucion publica del challenge.
- Las visitas tardias se entrenaron con un subconjunto reducido (1.536 prompts) y un peso de entropia cruzada de opciones de 0,25, lo que puede limitar su calibracion fuera de tareas de opcion multiple.
- La metrica F (0,5400) y el rendimiento en pares role-flip (11/16) muestran sensibilidad al orden de roles en los prompts.
- La licencia MIT del bundle no cubre el modelo base: thinkingmachines/Inkling-2-Mini mantiene su propia licencia, que debe verificarse antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto; los experimentos se basan en prompts sinteticos en ingles presumiblemente, aunque no se confirma en la informacion disponible.
- El bundle tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arihantbansal/inkling-looped-lens-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo, log de experimentos y benchmarks: https://github.com/arihantbansal/looped-lens-challenge
- Runner completo para NDIF: https://github.com/arihantbansal/looped-lens-challenge/blob/main/submission/main.py
- Figura de progresion publica y benchmark OOD sellado: https://raw.githubusercontent.com/arihantbansal/looped-lens-challenge/main/figures/fig1_public_and_ood.png
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
