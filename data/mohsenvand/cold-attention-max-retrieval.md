# mohsenvand/cold-attention-max-retrieval

## Resumen

Cold attention (max retrieval) es un conjunto de cuarenta redes neuronales pequenas entrenadas por el autor independiente mohsenvand para investigar un problema concreto de generalizacion en longitud: la tarea de recuperacion del maximo (max retrieval), en la que el modelo debe identificar la clase del elemento de mayor prioridad dentro de un conjunto de tamano variable. El trabajo parte de la observacion de Velickovic et al. (2025) de que la atencion softmax falla al generalizar a conjuntos mucho mayores que los vistos en entrenamiento, y propone una alternativa basada en conteo de pares (pair count) leida a temperatura cero.

Las redes se entrenan con conjuntos de 5 a 16 elementos y se evaluan con conjuntos de 16 hasta 16.384 elementos. La red cold pair count alcanza una precision de al menos el 99,97% en todos los tamanos de prueba, mientras que la red softmax de referencia cae al 17,6% con 4.096 elementos. El repositorio contiene cuatro variantes de red (cold_count, soft_count, softmax y softmax_half_penalty), cada una con diez semillas, en formato JAX y safetensors.

El modelo es relevante como material de investigacion sobre mecanismos de atencion y generalizacion en longitud, no como modelo de lenguaje de proposito general. Su interes es tecnico: demuestra que un mecanismo de lectura a temperatura cero sobre un conteo aprendido de rivales resuelve un fallo estructural de la atencion softmax en tareas de recuperacion del maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con encoder de items, encoder de query y mecanismo de atencion/conteo (variantes softmax y pair count) |
| Parametros totales | 118.666 (softmax); 69.483 (cold_count); 69.484 (soft_count) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el tamano de conjunto va de 5-16 en entrenamiento y hasta 16.384 en prueba) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria JAX) |

## Arquitectura y entrenamiento

La red softmax replica la de Velickovic et al. (2025, App. A.3) en JAX con inicializadores por defecto de Flax: encoder de item h_i = gelu(x2(gelu(x1(x_i)))) con 128 caracteristicas, encoder de query q2(gelu(q1(q))), una cabeza de atencion con score e_i = qp(query) . kp(h_i) / sqrt(128), pesos softmax(e), proyecciones de valor y salida vp y op, y una read-out r2(gelu(r1(.))) hacia 10 logits de clase. Total: 118.666 parametros.

La red cold_count introduce un test aprendido t_ij = t2(gelu(t1(b_ij, onehot k_i, onehot k_j))) (21 -> 32 -> 1) de rival j para el item i, donde b_ij = 1[rho_j > rho_i] se calcula a partir de las prioridades crudas. Cada item cuenta los rivales con t_ij > 0 y el peso se asigna a los items de menor conteo, repartido uniformemente en empates. El entrenamiento es straight-through: la pasada forward usa el test y la seleccion duros, y la backward usa los gradientes de sigmoid(t) y softmax(-c). Total: 69.483 parametros. La variante soft_count comparte capas pero se lee en caliente con c_i = suma de sigmoid(t_ij) y pesos softmax(-beta c) con beta aprendido (termina en 2,586-2,591 en las diez semillas).

El dataset de entrenamiento son conjuntos sinteticos de 5 a 16 items, con prioridades uniformes en [0,1) y 10 clases, mas una query uniforme en [0,1) que no altera la respuesta. No se menciona RLHF ni DPO. La innovacion tecnica central es la lectura a temperatura cero (cold read) sobre un conteo de rivales, que preserva las comparaciones aprendidas que la lectura softmax pierde.

## Capacidades

- Recuperacion del maximo (max retrieval): identificar la clase del elemento de mayor prioridad en un conjunto de hasta 16.384 elementos con precision superior al 99,97%.
- Generalizacion en longitud: mantiene el rendimiento en conjuntos hasta 1.024 veces mayores que los de entrenamiento.
- Conteo de rivales: aprende un test de comparacion por pares que cuenta cuantos rivales superan a cada item.
- Lectura a temperatura cero: asigna todo el peso a los items de menor conteo, con reparto uniforme en empates exactos en float32.
- Control experimental: la variante soft_count permite separar el efecto del input (comparaciones) del efecto de la lectura (caliente frente a frio).
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion sobre mecanismos de atencion: el modelo sirve como banco de pruebas reproducible para estudiar por que la atencion softmax no generaliza en longitud y como corregirlo con un conteo de pares leido en frio.
- Estudio de generalizacion en longitud: permite comparar curvas de precision frente al tamano del conjunto (16 a 16.384) entre cuatro variantes de red y diez semillas, con conjuntos de prueba identicos para todos los modelos.
- Reproduccion de resultados publicados: la variante softmax replica la red de Velickovic et al. (2025) y permite verificar sus tablas de forma independiente en JAX.
- Diseno de mecanismos de seleccion: el conteo de rivales con test aprendido es un patron trasladable a tareas de seleccion y ranking donde el tamano del conjunto varia en produccion.
- Analisis de robustez numerica: los errores de cold_count se concentran en conjuntos con prioridad maxima duplicada en float32, lo que lo convierte en un caso de estudio sobre empates y precision numerica.
- Docencia y divulgacion: redes de menos de 120.000 parametros que ilustran de forma compacta el fallo de softmax y la remediacion mediante lectura a temperatura cero.
- Base para experimentos derivados: el codigo en `max_retrieval/` permite extender el test aprendido a otras tareas de conjuntos con cardinalidad variable.

## Benchmarks y rendimiento

Porcentaje de conjuntos de prueba respondidos correctamente (media de diez semillas; 10.240 conjuntos por tamano, los mismos para todos los modelos):

| n | cold count | soft count (caliente) | soft count (frio) | softmax | softmax (frio) | softmax half penalty | softmax half penalty (frio) | publicado |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 100,00 | 100,00 | 100,00 | 98,63 | 99,12 | 98,88 | 99,15 | 98,6 |
| 32 | 100,00 | 100,00 | 100,00 | 97,09 | 98,22 | 97,77 | 98,36 | 97,1 |
| 64 | 100,00 | 100,00 | 100,00 | 93,22 | 96,24 | 94,91 | 96,42 | 94,3 |
| 128 | 100,00 | 100,00 | 100,00 | 85,61 | 92,66 | 89,41 | 93,16 | 89,7 |
| 256 | 100,00 | 99,98 | 100,00 | 71,02 | 86,76 | 78,40 | 87,24 | 81,3 |
| 512 | 100,00 | 93,84 | 100,00 | 51,57 | 76,93 | 60,53 | 77,23 | 70,1 |
| 1.024 | 99,99 | 76,62 | 99,99 | 35,30 | 64,03 | 42,44 | 63,46 | 53,8 |
| 2.048 | 99,99 | 58,53 | 99,99 | 24,47 | 49,42 | 28,91 | 46,68 | 35,7 |
| 4.096 | 99,99 | 41,97 | 99,99 | 17,59 | 36,28 | 20,13 | 32,47 | 22,6 |
| 8.192 | 99,97 | 28,05 | 99,98 | 13,96 | 25,76 | 14,97 | 21,92 | 15,7 |
| 16.384 | 99,97 | 18,88 | 99,98 | 12,04 | 18,91 | 12,67 | 15,89 | 12,4 |

Peor semilla (%):

| n | cold count | soft count (caliente) | soft count (frio) | softmax | softmax (frio) | softmax half penalty | softmax half penalty (frio) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 100,00 | 100,00 | 100,00 | 98,18 | 98,86 | 98,11 | 98,66 |
| 32 | 100,00 | 100,00 | 100,00 | 96,46 | 97,71 | 96,14 | 97,38 |
| 64 | 100,00 | 100,00 | 100,00 | 91,90 | 95,09 | 91,35 | 94,34 |
| 128 | 100,00 | 100,00 | 100,00 | 83,64 | 90,80 | 83,81 | no disponible |

Datos adicionales: cold_count comete 91 errores en 1.126.400 conjuntos, todos ellos en conjuntos con prioridad maxima duplicada en float32. La mejor variante publicada (ASEntmax, Vasylenko et al. 2026, arXiv 2506.16640, Tabla 8) alcanza el 62,7% con 4.096 elementos, frente al 99,99% de cold_count.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float32 (118.666 parametros como maximo), sin contar el estado del runtime JAX.
- GPU recomendadas: cualquier GPU compatible con JAX; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (incluidas integradas) por el reducido numero de parametros.
- Opciones de despliegue: JAX con Flax; el repositorio usa safetensors como formato de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia y throughput: no disponibles en la informacion proporcionada. La carga computacional crece con el tamano del conjunto, hasta 16.384 items por prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tamano de conjunto | Precision a 4.096 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cold attention (cold_count) | 69.483 | hasta 16.384 items | 99,99% | Apache 2.0 | Hugging Face y GitHub |
| softmax (replica de Velickovic et al. 2025) | 118.666 | hasta 16.384 items | 17,59% | Apache 2.0 (replica) | Hugging Face |
| softmax half penalty | 118.666 | hasta 16.384 items | 20,13% | Apache 2.0 (replica) | Hugging Face |
| ASEntmax (Vasylenko et al. 2026) | no disponible | hasta 4.096 items | 62,7% | no disponible | referencia bibliografica |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; solo resuelve la tarea sintetica de max retrieval con 10 clases.
- Entrenado exclusivamente con conjuntos de 5 a 16 items; el rendimiento fuera de ese rango de entrenamiento es el objeto de estudio, no una garantia de uso general.
- Los errores de cold_count se concentran en conjuntos con prioridad maxima duplicada en float32; en esos casos dos items de clases distintas pueden ser ambos el maximo.
- La lectura en caliente de soft_count degrada fuertemente la precision (41,97% a 4.096 items), lo que muestra la sensibilidad del mecanismo a la temperatura de lectura.
- Sin datos de sesgos, alucinacion o comportamiento multilingue: no aplican a este tipo de red, pero tampoco se han documentado.
- Sin informacion sobre cuantizacion, latencia ni throughput; no se recomienda su uso en produccion fuera de contextos de investigacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no tiene aplicacion comercial directa conocida.
- La fecha de creacion del repositorio (2026-11-15) y las referencias a trabajos de 2025 y 2026 deben verificarse en la fuente original antes de citarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/cold-attention-max-retrieval
- Paper: https://arxiv.org/abs/2611.11937
- Codigo: https://github.com/NeoVand/cold-attention
- Codigo de la tarea: https://github.com/NeoVand/cold-attention/tree/main/max_retrieval
- Referencia sobre softmax y generalizacion en longitud: https://arxiv.org/abs/2410.01104
- Referencia ASEntmax: https://arxiv.org/abs/2506.16640
