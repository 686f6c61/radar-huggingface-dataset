# BurnyCoder/fastgrok-s4-base-muon-pe5-power2l-p97

## Resumen

`BurnyCoder/fastgrok-s4-base-muon-pe5-power2l-p97` es un checkpoint de un transformer de juguete (toy transformer) de 2 capas y 422.784 parametros entrenado para resolver sumas modulares con modulo 97 (`a + b mod 97`), un banco de pruebas clasico de interpretabilidad mecanistica y del fenomeno de grokking. Lo publica BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) como parte del proyecto "Faster Grokking of Modular Addition in Toy Transformers", cuyo objetivo es reducir el tiempo hasta la generalizacion (grokking) mediante tecnicas de optimizacion.

El checkpoint corresponde a la ejecucion `S4-01B_base_muon_pe5_lr0.03_wd0.10_alr1e-3_noclip_s102` (etapa `stage4`, pista `1A`), que emplea el optimizador Muon con preacondicionamiento PE5, learning rate 0,03, weight decay 0,10, learning rate auxiliar 1e-3 y sin gradient clipping, junto con una funcion de perdida `log1p-CE` sobre un subconjunto de entrenamiento del 50% (fraccion 0,5) con batch size 512. La configuracion usa un modulo `power_2l` (2 capas, `d_model` 128, 4 cabezas) y semilla 102.

La relevancia de este checkpoint es metodologica: documenta una de las convergencias mas rapidas del proyecto, con 150 pasos para alcanzar el 99% de precision en entrenamiento y 32,12 segundos de reloj para llegar de forma sostenida al 99% en test, sin colapsos posteriores al cruce y con una precision final de test del 99,94%. Es una pieza de laboratorio para estudiar grokking, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), `d_model` 128, 4 cabezas |
| Parametros totales | 422.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea numerica de suma modular, sin texto natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (el proyecto usa PyTorch) |

## Arquitectura y entrenamiento

Se trata de un transformer de juguete de 2 capas con dimension de modelo 128 y 4 cabezas de atencion, codificado bajo la configuracion `power_2l`. La tarea es `mod_add_power` con modulo 97, fraccion de entrenamiento 0,5 y batch size 512: el modelo aprende la operacion de suma modular sobre pares de enteros entre 0 y 96, generalizando a la mitad de las combinaciones no vistas en entrenamiento.

El entrenamiento utilizo el optimizador Muon con variante PE5 (`lr=0.03`, `wd=0.10`, `aux=1e-3`, sin clipping) y perdida `log1p-CE`, que suaviza la entropia cruzada para acelerar la transicion a la generalizacion. No se menciona en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el dataset es sintetico y generado para la tarea. La ejecucion corresponde a una semilla dentro de una verificacion de 3 semillas de la linea base mas rapida con Muon PE5 sobre Power 2L 50% BS=512.

## Capacidades

- Suma modular de enteros en modulo 97: dado un prompt del tipo `a + b (mod 97) =`, predice el resultado.
- Generalizacion a pares no vistos en entrenamiento: precision de test del 99,94% sobre la mitad retenida de combinaciones.
- Salida con distribucion de probabilidad por token: en los ejemplos de la model card, la probabilidad top-1 oscila entre 0,9932 y 0,9998 en predicciones correctas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de pensamiento ni de vision o audio.
- Capacidad de interpretabilidad: al ser un dispositivo de 422.784 parametros con tarea acotada, permite analisis mecanisticos del circuito aprendido.

## Casos de uso

- Investigacion sobre grokking: reproducir la curva de transicion de regimen memorizado a regimen generalizado con un modelo que alcanza T_sustained99 en 800 pasos y 32,12 segundos de reloj, lo que facilita barridos de hiperparametros y semillas.
- Interpretabilidad mecanistica de aritmetica modular: analizar los circuitos internos (neuronas, cabezas de atencion, representaciones de Fourier) en un transformer de 2 capas y 128 dimensiones con resultados verificados al 99,94% de precision en test.
- Linea base para comparar optimizadores: usarlo como referencia de Muon PE5 para contrastar contra AdamW u otros esquemas en tiempo hasta grokking y numero de pasos, dado que la ejecucion completa reporta metricas paso a paso (T_train99 = 150, T_first95 = 470).
- Estudio de estabilidad post-cruce: sirve como caso controlado con 0 colapsos por debajo del 95% y una precision minima posterior al cruce del 98,41%, útil para investigar la retencion de generalizacion tras la fase de grokking.
- Validacion de funciones de perdida: permite evaluar el efecto de `log1p-CE` frente a entropia cruzada estándar en un ajuste con datos y hardware acotados, con una metrica clara de tiempo hasta el umbral.
- Docencia y formacion: laboratorio autocontenido de aritmetica aprendida en transformers que se ejecuta en minutos en una GPU de consumo, con ejemplos de entrada y salida documentados en la model card.
- Ajuste fino o continuacion de entrenamiento: el checkpoint tiene licencia MIT y tamaño pequeño, lo que permite derivar experimentos propios (por ejemplo, cambiar el modulo o la fraccion de entrenamiento) como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas propias de la tarea reportadas por el autor son las siguientes.

| Metrica | Valor |
|---|---|
| T_train99 (pasos hasta 99% en entrenamiento) | 150 |
| T_first95 / T_first99 | 470 / 590 |
| T_sustained95 / T_sustained99 | 470 / 800 |
| Tiempo de reloj hasta 95% sostenido / 99% sostenido | 19,18 s / 32,12 s (40,319 ms por paso) |
| Colapsos post-cruce (<95%) | 0 |
| Precision minima de test post-cruce | 98,41% |
| Precision final de entrenamiento / test | 99,89% / 99,94% |

Ejemplos de salida sobre datos retenidos (todos con coincidencia correcta):

| Entrada | Prediccion | Ground truth | Prob. top-1 |
|---|---|---|---|
| `87 + 62 (mod 97) =` | 52 | 52 | 0,9932 |
| `16 + 46 (mod 97) =` | 62 | 62 | 0,9997 |
| `39 + 30 (mod 97) =` | 69 | 69 | 0,9998 |
| `37 + 61 (mod 97) =` | 1 | 1 | 0,9996 |
| `93 + 0 (mod 97) =` | 93 | 93 | 0,9998 |
| `73 + 55 (mod 97) =` | 31 | 31 | 0,9994 |
| `82 + 9 (mod 97) =` | 91 | 91 | 0,9997 |
| `47 + 10 (mod 97) =` | 57 | 57 | 0,9995 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 422.784 parametros, el peso en fp32 ocupa aproximadamente 1,7 MB y el modelo completo con activaciones cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso entorno sin GPU; el entrenamiento de la ejecucion documentada consume 40,319 ms por paso, lo que indica una carga de computo mínima.
- Cabe en consumer GPU: si, en cualquier modelo actual y en GPUs integradas; tambien es viable en CPU para inferencia.
- Opciones de despliegue: no disponibles de forma especifica en la informacion proporcionada; el proyecto distribuye codigo en PyTorch, por lo que el despliegue natural es un script de inferencia PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI, y por la naturaleza de la tarea (prediccion de un token numerico con prompt fijo) esos motores no aportan.
- Latencia y throughput: no disponibles; el unico dato temporal es el coste de entrenamiento (40,319 ms por paso, 32,12 s hasta 99% sostenido en test).

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. La categoria de referencia serian otros toy transformers de suma modular usados en estudios de grokking (por ejemplo, las configuraciones clasicas de 1 y 2 capas con `d_model` 128), pero no se dispone de sus metricas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastgrok-s4-base-muon-pe5-power2l-p97 | 422.784 | no disponible | 99,94% test en suma mod 97 | MIT | Hugging Face y GitHub |
| Otros toy transformers de grokking | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo resuelve sumas modulares en modulo 97 con el formato de prompt empleado; no es un modelo de lenguaje general y no debe usarse para texto, codigo o conversacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un dataset sintetico y balanceado, el riesgo de sesgo social es bajo en la tarea, pero el modelo es sensible a la distribucion del dataset de entrenamiento (50% de las combinaciones).
- Riesgo de alucinacion: fuera de la distribucion de pares y formato esperados, las salidas carecen de garantia de correccion; en los ejemplos retenidos la probabilidad top-1 es alta (hasta 0,9998), pero no se documenta comportamiento ante entradas mal formadas o modulo distinto de 97.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y no hay soporte de lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no obstante, el uso comercial de un modelo de tarea sintetica es de interes limitado.
- Caveats para produccion: el checkpoint es un artefacto de investigacion de una sola semilla (102) dentro de una verificacion de 3 semillas; no se documenta el formato de pesos, la tokenizacion ni el procedimiento de inferencia, por lo que integrarlo en un pipeline exige usar el codigo del repositorio.
- No se documentan pruebas de robustez ante distribuciones de prueba distintas de la retenida del 50%, ni el efecto de cambios en el modulo o en el numero de capas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-base-muon-pe5-power2l-p97
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog y demo: no disponibles en la informacion proporcionada.
