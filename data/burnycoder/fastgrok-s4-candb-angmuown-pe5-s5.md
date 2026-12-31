# BurnyCoder/fastgrok-s4-candB-angmuown-pe5-s5

## Resumen

`fastgrok-s4-candB-angmuown-pe5-s5` es un checkpoint de investigación de un transformer "juguete" (toy transformer) entrenado para estudiar *grokking*, el fenómeno por el cual una red neuronal memoriza un conjunto de entrenamiento antes de generalizar súbitamente tras muchos pasos de optimización. Lo publica el autor Libor "Burny" Burian (Hypercurious Lab) bajo el usuario de Hugging Face BurnyCoder, como parte del proyecto *Faster Grokking of Modular Addition in Toy Transformers*.

A diferencia de la suma modular clásica, este checkpoint aborda la tarea `s5_power`: la operación de grupo no abeliano S_5 sobre un módulo de 120 elementos (el grupo simétrico S_5 tiene exactamente 120 elementos), con una fracción de entrenamiento del 50 %. El modelo tiene 2 capas, `d_model=128`, 4 cabezas de atención y 428.672 parámetros totales, y alcanza un 100 % de precisión tanto en entrenamiento como en test.

Es relevante ahora para la comunidad de interpretabilidad mecanicista porque documenta tiempos de generalización muy cortos (24-26 segundos hasta precisión sostenida del 95 % y 99 %) con métricas de control detalladas (colapsos posteriores al cruce, precisión mínima sostenida del 99,12 %) y trazabilidad completa del experimento: semilla, hiperparámetros, función de pérdida `log1p_ce` y configuración de etapa. No es un modelo de uso general: es un artefacto reproducible de laboratorio para estudiar cómo y cuándo emergen circuitos algebraicos en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), `d_model=128`, 4 cabezas de atención |
| Parametros totales | 428.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea algebraica sobre tokens de permutaciones S_5; no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de entrenamiento; el repo pesa 0.0 GB en la ficha de Hugging Face, no se detalla el fichero concreto) |

Metadatos adicionales del experimento:

| Campo | Valor |
|---|---|
| Run ID | `S4-02_s5_candB_angmuown_pe5_lr0.06_wd0.10_s101` |
| Etapa / pista | `stage4` / `control` |
| Método | `S5: CandB AngularMuown (PE5, lr=0.06, wd=0.10, aux=1e-3) + log1p-CE` |
| Tarea | `s5_power`, `modulus=120`, `train_fraction=0.5`, `batch_size=960` |
| Pérdida | `log1p_ce` |
| Semilla | 101 |

## Arquitectura y entrenamiento

Arquitectura transformer de 2 capas con dimensión de modelo 128 y 4 cabezas de atención, identificada en la model card como `power_2l`. El método de entrenamiento se etiqueta como "CandB AngularMuown (PE5, lr=0.06, wd=0.10, aux=1e-3) + log1p-CE": tasa de aprendizaje 0,06, weight decay 0,10, un término auxiliar con peso 1e-3 y una función de pérdida de entropía cruzada transformada con `log1p`. El nombre del run indica codificación de posición `PE5` y una variante de entrenamiento "AngularMuown" sobre el candidato B del proyecto.

La tarea es la operación `s5_power` en el grupo no abeliano S_5 con módulo 120, con un 50 % de los pares reservados para test y batches de 960 ejemplos. Los datos de entrenamiento son puramente sintéticos (pares de permutaciones y su composición), no hay corpus de texto ni fases de RLHF o DPO. El entrenamiento se detiene tras alcanzar precisión sostenida: `T_train99=400` pasos, `T_first95=540` y `T_first99=580`, con tiempo de reloj hasta precisión sostenida del 95 % y del 99 % de 24,05 s y 25,84 s respectivamente, a 42,952 ms por paso.

El resultado reportado es precisión final de entrenamiento del 100,00 % y de test del 100,00 %, con cero colapsos posteriores al cruce (la precisión mínima de test tras cruzar el umbral fue del 99,12 %). La innovación técnica del proyecto no es arquitectónica sino metodológica: acelerar la aparición del grokking en tareas de grupo no abeliano y registrar métricas de estabilidad posteriores al cruce, que es lo que suele fallar en este tipo de estudios.

## Capacidades

- Evaluación de la operación de grupo S_5 sobre un módulo de 120 elementos: dada la expresión `perm[a] o perm[b] (S5) = perm[c]`, predice el índice `c` de la permutación resultante.
- Clasificación de precisión completa en el conjunto de test sintético (100 % de acierto reportado, con probabilidad top-1 de 1,0000 en los ejemplos mostrados).
- No es un modelo de lenguaje: no genera texto libre, no razona en lenguaje natural ni responde preguntas.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni de razonamiento multi-paso sobre problemas generales.
- Sin capacidades multilingües en el sentido habitual; opera sobre un vocabulario cerrado de 120 símbolos de permutación.
- Capacidad especial: objeto de estudio para interpretabilidad mecanicista (localización de circuitos de composición en un transformer de 2 capas) y para reproducir grokking rápido.

## Casos de uso

- Reproducción de grokking en grupo no abeliano: el checkpoint permite verificar el tiempo de generalización reportado (540/580 pasos, 24,05 s/25,84 s) y comparar contra otras variantes del proyecto (candidatos A/B, distintas codificaciones posicionales como PE5) para aislar qué componente acelera la generalización.
- Interpretabilidad mecanicista de composición de permutaciones: con 428.672 parámetros y 2 capas, se pueden inspeccionar los pesos de atención y los MLP para buscar implementaciones de la estructura de grupo S_5, un caso más rico que la suma modular por ser no abeliano.
- Validación de métricas de estabilidad post-cruce: el run reporta cero colapsos y una precisión mínima tras el cruce del 99,12 %, lo que lo convierte en referencia para estudiar por qué otros entrenamientos degradan la precisión tras el grokking.
- Estudio comparativo de funciones de pérdida: sirve como línea base con `log1p_ce` para evaluar si funciones de pérdida alternativas adelantan o retrasan `T_first95`/`T_first99` a igualdad de arquitectura y semilla.
- Referencia de control en ablaciones de etapa (`stage4`, pista `control`): permite comparar los demás runs del repositorio de GitHub contra un punto de control con hiperparámetros fijados (lr 0,06, wd 0,10, aux 1e-3, semilla 101).
- Prueba de infraestructura de entrenamiento: con ~43 ms por paso y convergencia en menos de 30 s de reloj, es adecuado como sanity check rápido en pipelines de investigación de aprendizaje algorítmico, sin necesidad de GPU de gama alta.
- Docencia y demostración de generalización: ejemplos verificados de predicción exacta sobre entradas reservadas permiten ilustrar la diferencia entre memorización y generalización en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval, GSM8K u otros estándares. Las únicas métricas reportadas son específicas de la tarea sintética:

| Metrica | Valor |
|---|---|
| T_train99 | 400 pasos |
| T_first95 | 540 pasos |
| T_first99 | 580 pasos |
| T_sustained95 | 540 pasos |
| T_sustained99 | 580 pasos |
| Tiempo hasta 95 % sostenido | 24,05 s |
| Tiempo hasta 99 % sostenido | 25,84 s |
| ms/step | 42,952 |
| Colapsos post-cruce (<95 %) | 0 |
| Precisión mínima de test post-cruce | 99,12 % |
| Precisión final de entrenamiento | 100,00 % |
| Precisión final de test | 100,00 % |

Ejemplos de salida verificados de la model card (probabilidad top-1 de 1,0000 en todos los casos):

| Entrada | Predicción | Verdad | Coincidencia |
|---|---|---|---|
| `perm[73] o perm[100] (S5) = perm[42]` | 42 | 42 | OK |
| `perm[25] o perm[91] (S5) = perm[114]` | 114 | 114 | OK |
| `perm[13] o perm[78] (S5) = perm[87]` | 87 | 87 | OK |
| `perm[48] o perm[66] (S5) = perm[10]` | 10 | 10 | OK |
| `perm[112] o perm[63] (S5) = perm[4]` | 4 | 4 | OK |
| `perm[32] o perm[31] (S5) = perm[52]` | 52 | 52 | OK |
| `perm[62] o perm[51] (S5) = perm[91]` | 91 | 91 | OK |
| `perm[119] o perm[9] (S5) = perm[47]` | 47 | 47 | OK |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 428.672 parámetros en precisión float32 el peso ocupa aproximadamente 1,7 MB, más los buffers de activación del batch de inferencia.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM disponible es suficiente por el tamaño del modelo; el entrenamiento reportado a 42,952 ms por paso sugiere que ni siquiera es necesario hardware de datacenter, pero la model card no especifica la GPU empleada.
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el proyecto usa PyTorch y el checkpoint es un artefacto de entrenamiento; vLLM, llama.cpp, Ollama o TGI no son opciones aplicables porque no es un modelo de lenguaje con formato GGUF ni safetensors estándar de inferencia publicados.
- Latencia y throughput: solo se reporta el coste de entrenamiento de 42,952 ms por paso con batch de 960; no hay cifras de inferencia ni de throughput en producción.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría (transformers para grokking en suma modular o en τερmás grupos algebraicos). Como referencias cualitativas del mismo nicho experimental, aunque sin datos numéricos en esta ficha:

| Modelo | Parametros | Tarea | Contexto | Licencia | Datos de rendimiento en esta ficha |
|---|---|---|---|---|---|
| `BurnyCoder/fastgrok-s4-candB-angmuown-pe5-s5` | 428.672 | S_5 power, modulus 120 | No disponible | MIT | T_first99 = 580 pasos, 25,84 s; test 100 % |
| Otros runs del proyecto `faster-grokking-of-modular-addition-in-toy-transformer` | No disponible | Suma modular y variantes de grupo | No disponible | MIT (repositorio del proyecto) | No disponible |
| Baselines de grokking de la literatura (suma modular) | No disponible | Suma modular (mod p) | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, atención al cliente, código ni ninguna tarea fuera de la composición de permutaciones S_5 con módulo 120.
- Riesgo de alucinación: no aplica en el sentido de lenguaje natural, pero el modelo solo está validado para la tarea sintética `s5_power` con `modulus=120` y `train_fraction=0.5`; sobre otras tareas o tamaños de grupo su comportamiento no está documentado.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible; el conjunto de datos es sintético y uniforme por construcción.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta ventana de contexto ni idiomas, y la entrada son secuencias simbólicas de permutaciones, no texto.
- Restricciones de licencia: MIT permite uso comercial y modificación sin restricciones relevantes, manteniendo el aviso de copyright; el repositorio de código del proyecto no aclara si tiene licencia distinta.
- Caveat de producción: la ficha de Hugging Face indica tamaño de repo 0.0 GB, por lo que debe verificarse que el fichero de pesos esté realmente presente y sea descargable antes de depender de él; además es un checkpoint de investigación sin API, sin tokenizador de texto ni guía de inferencia publicada.
- Reproducibilidad: todas las métricas están asociadas a una única semilla (101) y a una configuración concreta (`stage4`, pista `control`); no hay evidencia de varianza entre semillas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candB-angmuown-pe5-s5
- Repositorio de código del proyecto: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog o demo adicionales: no disponible en la información proporcionada
