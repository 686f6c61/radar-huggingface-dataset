# BurnyCoder/fastgrok-s2-soap-nanda1l-p113

## Resumen

BurnyCoder/fastgrok-s2-soap-nanda1l-p113 es un checkpoint de entrenamiento de un transformer de juguete (toy transformer) publicado por Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto "Faster Grokking of Modular Addition in Toy Transformers". El modelo aprende la tarea de suma modular con módulo 113 a partir de un subconjunto de entrenamiento del 30 % de las combinaciones posibles, y el objetivo del trabajo es estudiar el fenomeno de grokking: la transicion abrupta en la que una red pasa de memorizar a generalizar mucho despues de haber alcanzado precision perfecta en entrenamiento.

El checkpoint corresponde a la ejecucion `S2-02_soap_lr3e-3_wd0.5_s101` (etapa stage2, track 1A) y combina el optimizador de segundo orden SOAP (lr=3e-3, weight decay 0.5) con una funcion de perdida `log1p_ce`. Con 226.048 parametros y una sola capa, alcanza un 100 % de precision tanto en entrenamiento como en test, con un cruce sostenido al 95 % y al 99 % en los pasos 5.550 y 5.700 respectivamente, lo que supone unos 357 y 366 segundos de reloj a 61,5 ms por paso.

Su relevancia es metodologica, no de aplicacion general: sirve como referencia reproducible para investigacion en interpretabilidad mecanistica, estudio de optimizadores de segundo orden en regimenes de grokking y validacion de tecnicas que aceleran la generalizacion en transformers pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 226.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de suma modular con modulo 113; la model card no declara ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre cadenas aritmeticas, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion proporcionada (checkpoint PyTorch; el repositorio aparece con tamano de 0.0 GB en la ficha de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, disenado para la tarea `mod_add_nanda` con `modulus=113` y una fraccion de entrenamiento de 0,3 (batch size no especificado). La tarea consiste en predecir `(a + b) mod 113` para pares de enteros en `[0, 112]`, lo que da 12.769 combinaciones posibles, de las cuales aproximadamente el 30 % se usan como conjunto de entrenamiento.

El entrenamiento emplea el optimizador SOAP (lr=3e-3, weight decay 0,5), una variante de segundo orden documentada por Vyas et al. (2024) en el proyecto Emerging-Optimizers, junto con la perdida `log1p_ce`. La semilla es 101. Los hitos reportados son: `T_train99 = 60` pasos para alcanzar el 99 % en entrenamiento, y `T_first95 = 5.550` y `T_first99 = 5.700` pasos para el primer cruce de generalizacion al 95 % y 99 %; los valores sostenidos coinciden exactamente (5.550 y 5.700), lo que indica que no hubo regresiones tras el cruce. El tiempo de reloj hasta el 95 % sostenido es de 356,92 s y hasta el 99 % de 365,96 s, con 61,506 ms por paso. No se registraron colapsos posteriores al cruce: la precision minima de test tras el cruce fue del 99,43 % y la precision final de train y test fue del 100,00 % en ambos casos.

## Capacidades

- Resolucion exacta de sumas modulares con modulo 113 dentro del dominio de la tarea de entrenamiento; los ejemplos de la model card muestran top-1 de probabilidad 1,0000 en 8 de 8 casos retenidos.
- Sustitucion de memorizacion por generalizacion (grokking) medida y documentada paso a paso.
- Reproducibilidad completa de la ejecucion: semilla, optimizador, hiperparametros, perdida y metricas por paso publicadas.
- Capacidad de servir como sujeto de analisis de interpretabilidad mecanistica (circuitos, representaciones de Fourier, atencion por cabezas) en un "toy model" de bajo coste.
- No dispone de generacion de texto abierto, tool calling, capacidades de agente, vision, audio ni multilingue.

## Casos de uso

- Investigacion en grokking: reproduccion del experimento con semilla 101 y verificacion del cruce en 5.550 pasos para estudiar el efecto del optimizador SOAP frente a AdamW.
- Interpretabilidad mecanistica: analisis de las 4 cabezas de atencion y de la representacion de 128 dimensiones para identificar el circuito de suma modular entrenado.
- Estudio de optimizadores de segundo orden: comparacion directa con el baseline Emerging-Optimizers de Vyas et al. (2024) usando el mismo tamano de modelo y la misma tarea.
- Educacion y formacion: caso aislado de 226.048 parametros para explicar grokking, generalizacion y sobreajuste en un curso de deep learning sin necesidad de GPU de gama alta.
- Validacion de metricas de "sostenibilidad": el registro de `T_sustained95/99` y de cero colapsos tras el cruce sirve como plantilla de evaluacion para otros trabajos de grokking.
- Benchmark de bajo coste para optimizadores: la metrica ms/paso (61,506) y el tiempo total (365,96 s hasta el 99 %) permiten comparar rapidez de convergencia entre experimentos.
- Referencia de perdida: el uso de `log1p_ce` documentado y reproducible permite evaluar su efecto sobre la aparicion del grokking.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| T area (modulus) | 113 |
| Fraccion de entrenamiento | 0,3 |
| Parametros | 226.048 |
| T_train99 | 60 pasos |
| T_first95 / T_first99 | 5.550 / 5.700 pasos |
| T_sustained95 / T_sustained99 | 5.550 / 5.700 pasos |
| Tiempo hasta 95 % sostenido | 356,92 s |
| Tiempo hasta 99 % sostenido | 365,96 s |
| Tiempo por paso | 61,506 ms |
| Colapsos posteriores al cruce (<95 %) | 0 |
| Precision minima de test tras el cruce | 99,43 % |
| Precision final de train | 100,00 % |
| Precision final de test | 100,00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a dichas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 226.048 parametros; en FP32 ocupa aproximadamente 0,9 MB de pesos, por lo que la inferencia cabe en CPU sin GPU dedicada y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU NVIDIA o AMD con al menos 1 GB de VRAM es mas que suficiente. No se dispone de datos de rendimiento especificos por modelo de GPU.
- Cabe en GPU consumer sin restricciones (RTX 3050, RTX 4060, RTX 4090, etc.) y tambien en hardware integrado.
- Opciones de despliegue: al ser un checkpoint PyTorch con arquitectura personalizada (`nanda_1l`), el despliegue se realiza cargando el codigo del repositorio GitHub del autor; no se publican exportaciones a vLLM, llama.cpp, Ollama ni TGI y no se dispone de datos sobre su disponibilidad.
- Latencia y throughput: el unico dato disponible es el tiempo de entrenamiento por paso (61,506 ms); no se reportan latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/fastgrok-s2-soap-nanda1l-p113 | 226.048 | Suma modular mod 113, 30 % train | no disponible | MIT | Hugging Face, 0 descargas |
| Baseline `nanda_1l` con AdamW del mismo autor (referencia en el proyecto) | 226.048 | Suma modular mod 113 | no disponible | MIT (probable, mismo repositorio) | Repositorio GitHub del proyecto |
| Modelos de grokking de Nanda et al. (2023), tarea mod 113 | orden de ~10^5 parametros | Suma modular | no disponible | no disponible | Documentado en paper, no en Hugging Face |
| Modelos de lenguage pequenos tipo GPT-2 124M | 124.000.000 | Modelado de lenguaje | 1.024 tokens | modificada / abierta | Ampliamente disponible |

La comparacion con modelos de lenguaje generales no es significativa: este checkpoint no procesa lenguaje natural, sino cadenas aritmeticas de la tarea concreta de suma modular. Las alternativas realistas son otros checkpoints de la misma familia de experimentos de grokking, cuyo rendimiento no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo resuelve `(a + b) mod 113` para enteros de 0 a 112; cualquier otra entrada (lenguaje, otros modulos, numeros fuera de rango) no esta cubierta.
- No es un modelo de proposito general: no genera texto ni codigo, no soporta tool calling ni agentes.
- No se dispone de datos sobre sesgos; el concepto de sesgo linguistico no aplica a una tarea aritmetica, pero la precision puede degradarse fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion no medido: la model card no reporta tasas de error fuera de las 8 muestras ilustrativas.
- Distribucion de entrenamiento limitada al 30 % de los pares; los resultados de test indican generalizacion dentro del dominio completo de mod 113, pero no se reportan pruebas con otros modulos.
- La licencia MIT permite uso comercial y modificaciones con atribucion; aun asi, el modelo no tiene aplicacion comercial practica por su naturaleza de juguete.
- El repositorio de Hugging Face muestra un tamano de 0,0 GB y 0 descargas, por lo que la verificacion de los pesos publicados no esta garantizada desde la ficha.
- No se especifica la version de PyTorch ni dependencias para cargar el checkpoint; es necesario consultar el repositorio GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s2-soap-nanda1l-p113
- Repositorio GitHub del proyecto: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Referencia del optimizador SOAP: Vyas et al. (2024), Emerging-Optimizers (citado en la model card)
- Referencia de la tarea y arquitectura `nanda_1l`: Nanda et al. (2023) sobre grokking (implicita en la nomenclatura de la model card)
