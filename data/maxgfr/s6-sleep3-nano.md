# maxgfr/s6-sleep3-nano

## Resumen

s6-sleep3-nano es un modelo de decisión ternario de 752 KB publicado por maxgfr bajo licencia Apache 2.0. No es un modelo de lenguaje generativo: es un clasificador de decisiones con una arquitectura propia denominada "s6-nano" (dimensión 144, dos bloques de estado con dos pasadas cada uno, salidas tras 1 a 4 pasadas de bloque, vocabulario de 2.048) a la que se le añade una capa de memoria de pesos rápidos tras cada bloque de estado. Su propósito experimental es comprobar si una memoria de pesos rápidos permite que un hecho visto en un fotograma de un flujo modifique la respuesta muchos fotogramas después, y si un mecanismo de "sueño" (repetición de los últimos 8 fotogramas N−1 veces) mejora el recuerdo.

El modelo se publica explícitamente como resultado negativo: falló su puerta de pre-registro. De sus cuatro hipótesis, H0 (la memoria se usa) y H3 (las tareas de lenguaje no pierden) se cumplen, mientras que H1 (el sueño ayuda) y H2 (los juegos no pierden) no se demuestran. El autor lo publica para que el resultado pueda verificarse y ejecutarse, no para uso en producción.

Es relevante ahora porque documenta con rigor estadístico (intervalos de confianza por bootstrap pareado, semillas de test leídas una sola vez, pre-registro público con enmiendas) un resultado negativo reproducible en investigación de memoria en modelos pequeños, un tipo de publicación escaso. El motor está escrito íntegramente en Rust y verificado tanto de forma nativa como en WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | s6-nano con capas de memoria de pesos rápidos (d 144, 2 bloques de estado con bucle x2, salidas tras 1-4 pasadas de bloque) |
| Parametros totales | 609.153 en safetensors; 1.611.505 según la model card (discrepancia no aclarada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera por fotogramas de flujo; el sueño replica los últimos 8 fotogramas) |
| Tipos de cuantizacion | ternaria (pesos ternarios) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf); tamaño de archivo 752 KB |

## Arquitectura y entrenamiento

La arquitectura parte del grafo s6-nano: dimensión 144, dos bloques de estado que se ejecutan en bucle dos veces y salidas tempranas tras 1 a 4 pasadas de bloque, con un vocabulario de 2.048 entradas. Sobre ese grafo se inserta una capa de memoria tras cada bloque de estado. Cada capa de memoria mantiene una matriz pequeña por cabeza en la que cada fotograma de un flujo escribe una vez y de la que todos los fotogramas posteriores leen, de modo que un hecho observado en un fotograma puede alterar una respuesta muchos fotogramas después. Los pesos son ternarios.

El entrenamiento usa los conjuntos skycmd-decisions, skycmd-glm-labels, skycmd-games y skycmd-numeric. Las secuencias de memoria se generan con los núcleos de los juegos y no se publican. El mecanismo de "sueño" (referenciado como *Do Language Models Need Sleep?*, arXiv 2605.26099) replica los últimos 8 fotogramas N−1 veces adicionales mientras no se pide decisión; N=1 equivale a no dormir, y la regla pre-registrada eligió N=1. No se dispone de datos sobre número de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Clasificación de decisiones sobre flujos de fotogramas (pipeline text-classification).
- Memoria de pesos rápidos: retención de hechos entre fotogramas de un mismo flujo, con lectura posterior.
- Evaluación en tareas de lenguaje tipadas (typed_decisions_bench).
- Evaluación en entornos de juego (Flappy, Dodge, Rescue, Doom) mediante el motor sky-arena.
- Idiomas: inglés y francés.
- Inferencia nativa en Rust y en WebAssembly (paridad verificada con el código de entrenamiento).
- No dispone de tool calling, function calling, razonamiento multi-paso general, visión ni audio.

## Casos de uso

- Verificación de resultados de investigación: reproducir las lecturas de la puerta de pre-registro ejecutando el archivo con sky-eval y sky-arena, y contrastarlas con BENCH.md y REPORT.md.
- Estudio de memoria de pesos rápidos en modelos minúsculos: usar el par modelo/control (memoria activada frente a memoria a cero) para aislar el efecto de la memoria en la sonda recall.
- Docencia sobre pre-registro y resultados negativos: el paquete incluye pre-registro con enmiendas, puerta de publicación y todas las lecturas, lo que permite explicar el ciclo completo con datos reales.
- Demostración interactiva en navegador: la Memory page y el Space ejecutan episodios recall en el cliente con WebAssembly, útil para mostrar el comportamiento de la memoria sin infraestructura de servidor.
- Pruebas de integración de motores de inferencia: la paridad nativa y WASM frente al código de entrenamiento sirve como caso de prueba para validar implementaciones de sky-infer.
- Experimentación con el mecanismo de sueño: al ser un parámetro (N) configurable, permite medir el efecto de repeticiones adicionales sobre el recuerdo, aunque en este modelo el efecto medido sea +0.0030 y no se demuestre.

## Benchmarks y rendimiento

Lecturas sobre semillas de test leídas una vez, pesos ternarios, última salida, media de tres semillas de entrenamiento; intervalos por bootstrap pareado sobre episodios con las tres semillas agrupadas.

| Condición | Medido | Umbral | Veredicto |
|---|---|---|---|
| H0, la memoria se usa: recall en N=1 menos control | +0.2452 [+0.2370, +0.2532] (0.4892 frente a 0.2440) | ≥ 0.10 | se cumple |
| H1, el sueño ayuda: recall en N=4 menos N=1 | +0.0030 [−0.0010, +0.0068] | cota inferior por encima de 0 | no demostrado |
| H2, los juegos no pierden (N=1 frente a control) | Flappy 15.87 frente a 71.05 (−77.7%); Rescue 3.00 frente a 3.00 (−0.1%); Dodge 5.89 frente a 7.94 (−25.8%); Doom 3.37 frente a 3.37 (+0.1%) | ningún juego más de un 2% por debajo | no demostrado |
| H3, las tareas de lenguaje no pierden | typed_decisions_bench 0.4897 frente a 0.4808 | como mucho 0.01 por debajo | se cumple |
| Puerta s6-nano sobre este archivo (sky-eval y sky-arena, profundidad completa, 30 episodios por juego) | typed_decisions_bench 0.499, ECE 0.0578; Flappy 2.10 frente a 200.00 de s3-pico; Dodge 6.90 frente a 9.47; Rescue 3.00 y Doom 3.27 iguales | por encima de 0.398, ECE ≤ 0.08, ningún juego más de un 5% por debajo de s3-pico | falla (Flappy, Dodge) |
| Paridad de sky-infer con el código de entrenamiento en secuencias doradas | nativo: verdadero; WASM: verdadero | ambas | se cumple |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (752 KB en GGUF ternario); el consumo real lo determina el motor de inferencia, no el modelo.
- GPU: no requiere GPU; puede ejecutarse en CPU. No se dispone de datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el caso de uso principal es el navegador vía WebAssembly.
- Despliegue: motor propio sky-infer (Rust, nativo y WASM); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Estado |
|---|---|---|---|---|---|
| s6-sleep3-nano | 609.153 (safetensors) / 1.611.505 (model card) | no disponible | pesos rápidos, N configurable | apache-2.0 | publicado como resultado negativo, falla la puerta s6-nano |
| s6-nano (modelo base) | no disponible | no disponible | sin capas de memoria | no disponible | base del entrenamiento |
| s3-pico | no disponible | no disponible | no disponible | no disponible | referencia de la arena; Flappy 200.00 frente a 2.10 de este archivo |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera del ecosistema skycmd.

## Limitaciones y advertencias

- Publicado como resultado, no para uso: falló la puerta de pre-registro y el propio autor indica que no debe emplearse en producción.
- Falla la puerta s6-nano en dos juegos: Flappy 2.10 frente a 200.00 de s3-pico y Dodge 6.90 frente a 9.47.
- La hipótesis del sueño no se demuestra: +0.0030 con intervalo que incluye el cero.
- Degradación severa en juegos frente al control sin memoria: −77.7% en Flappy y −25.8% en Dodge.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Idiomas limitados a inglés y francés.
- Discrepancia entre los parámetros reportados en safetensors (609.153) y en la model card (1.611.505); conviene verificar cuál corresponde al archivo publicado.
- Las secuencias de memoria de entrenamiento no se publican, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de decisiones erróneas en flujos largos fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el estado de validación del modelo desaconseja cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-sleep3-nano
- Space de demostración: https://huggingface.co/spaces/maxgfr/s6-sleep3-nano
- Space del proyecto: https://huggingface.co/spaces/maxgfr/skycmd
- Repositorio de código (Rust): https://github.com/maxgfr/skycmd
- Resultados, incluidos fallos: https://maxgfr.github.io/skycmd/results/#s6-sleep3-nano-failed
- Página de memoria del sitio: https://maxgfr.github.io/skycmd/memory/
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- BENCH.md, sección s6-sleep3-nano: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-sleep3-nano-s6-sleep-v3-a-fast-weight-memory-pre-registered-gate-failed
- Informe del run: https://github.com/maxgfr/skycmd/blob/main/runs/s6-sleep3/REPORT.md
- Pre-registro v3: https://github.com/maxgfr/skycmd/blob/main/docs/s6-sleep3-prereg.md
- Pre-registro v2: https://github.com/maxgfr/skycmd/blob/main/docs/s6-sleep2-prereg.md
- Pre-registro v1: https://github.com/maxgfr/skycmd/blob/main/docs/s6-sleep-prereg.md
- Paper citado: *Do Language Models Need Sleep?*, arXiv 2605.26099
- Dataset skycmd-decisions: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset skycmd-glm-labels: https://huggingface.co/datasets/maxgfr/skycmd-glm-labels
- Dataset skycmd-games: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset skycmd-numeric: https://huggingface.co/datasets/maxgfr/skycmd-numeric
