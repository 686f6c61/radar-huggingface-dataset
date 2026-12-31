# BurnyCoder/fastgrok-s3-candB-cmuon-pe5-rowclip-nanda1l-p113

## Resumen

`fastgrok-s3-candB-cmuon-pe5-rowclip-nanda1l-p113` es un checkpoint de entrenamiento de un transformer de juguete (toy transformer) desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro del proyecto **Faster Grokking of Modular Addition in Toy Transformers**. La tarea es la suma modular con módulo 113 (`mod_add_nanda`), con una fracción de entrenamiento del 30 %, y el objetivo es estudiar el fenomeno del grokking: el modelo pasa de memorizar a generalizar mucho despues de haber alcanzado el 100 % de precision en entrenamiento.

El modelo tiene 226.048 parámetros, una sola capa (`nanda_1l`), dimensión de modelo 128 y 4 cabezas de atención. Se entrenó con la variante `CandB-Pool` (C-Muon sin escalado con PE5, lr=0,06, wd=0,25) combinada con RowClip (c=4,0) y una función de pérdida `log1p_ce`. La relevancia de este checkpoint es que documenta un cruce a generalización sostenida del 95 % en 460 pasos (12,34 s) y del 99 % en 880 pasos (23,49 s), con precisión final de test del 99,71 %.

Es un artefacto de investigación en interpretabilidad mecanística, no un modelo de propósito general: no esta pensado para produccion, sino para reproducir y analizar los circuitos internos que emergen durante el grokking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), d_model=128, 4 cabezas |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrada/salida numerica de la tarea de suma modular) |
| Licencia | MIT |
| Formato de pesos | PyTorch (no se especifica formato de pesos; repo de 0,0 GB) |

## Arquitectura y entrenamiento

Transformer de una sola capa con `d_model=128` y 4 cabezas de atención, configurado en el esquema `nanda_1l` asociado al trabajo de Neel Nanda sobre suma modular. La tarea `mod_add_nanda` consiste en aprender la suma modulo 113 (`modulus=113`) a partir de un subconjunto de entrenamiento del 30 % de los pares posibles (`train_fraction=0.3`).

El entrenamiento usa el método `CandB-Pool`: C-Muon sin escalado aplicado sobre PE5 con tasa de aprendizaje 0,06 y weight decay 0,25, junto con RowClip con constante c=4,0 y pérdida `log1p_ce`. La semilla es 101 y el run completo se identifica como `S3-01_candB_cmuon_pe5_lr0.06_wd0.25_clip4_s101` (etapa `stage3`, track `1A`). El objetivo de la combinacion es acelerar la transicion de memorizacion a generalizacion (grokking) manteniendo estabilidad: el autor reporta cero colapsos post-cruce por debajo del 95 %, con una precisión de test mínima posterior al cruce del 98,83 %.

## Capacidades

- Suma modular con módulo 113 sobre pares de operandos (0-112), presentados en formato de prompt tipo `a + b (mod 113) =`.
- Prediccion de la etiqueta correcta con alta confianza (probabilidades top-1 entre 0,9998 y 1,0000 en los ejemplos aportados).
- Generalizacion al conjunto de test retenido (30 % de los pares): 99,71 % de precisión final.
- Aprendizaje en regimen de grokking: memorizacion inicial, cruce tardio a generalizacion y estabilidad posterior.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo opera sobre tokens numericos de la tarea.
- Capacidades especiales: no se declaran vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de interpretabilidad mecanística: el checkpoint permite inspeccionar los pesos de una capa de atención y MLP para localizar los circuitos de sumación modular que emergen tras el cruce de grokking, siguiendo el marco de Nanda y colaboradores.
- Reproduccion de experimentos de grokking: sirve como referencia de un run concreto (seed 101) para comparar las curvas de precisión de train y test frente a otras variantes del optimizador C-Muon.
- Estudio de tecnicas de entrenamiento acelerado: al usar C-Muon sin escalado, PE5, RowClip y log1p-CE, el checkpoint documenta el efecto de cada componente sobre el tiempo hasta la generalizacion sostenida.
- Investigacion sobre perdida y calibracion: los ejemplos con probabilidades top-1 muy cercanas a 1 permiten analizar la confianza del modelo en regimen post-grokking.
- Referencia para validar infraestructura de entrenamiento: el tiempo medido por paso (26,759 ms/step) y el tiempo total hasta 95 %/99 % sostenido sirven como linea base reproducible para comparar rendimiento en GPU.
- Material didactico: la tarea de suma modulo 113 y un transformer de 226.048 parámetros son pequeños y rapidos de inspeccionar, lo que facilita demostraciones de por que los transformers generalizan tardíamente.
- Prueba de pipelines de evaluacion: checkpoints de este tamano permiten verificar scripts de evaluacion de precisión top-1, precision por clase y deteccion de colapsos post-cruce.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión final de train | 100,00 % |
| Precisión final de test | 99,71 % |
| Pasos hasta 95 % en test (T_first95 / T_sustained95) | 460 / 460 |
| Pasos hasta 99 % en test (T_first99 / T_sustained99) | 580 / 880 |
| Pasos hasta 99 % en train (T_train99) | 130 |
| Tiempo hasta 95 % sostenido | 12,34 s |
| Tiempo hasta 99 % sostenido | 23,49 s |
| Tiempo medio por paso | 26,759 ms/step |
| Colapsos posteriores al cruce (<95 %) | 0 |
| Precisión mínima de test posterior al cruce | 98,83 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de la tarea `mod_add_nanda` recogidas arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB para el modelo en precision completa (226.048 parámetros, alrededor de 0,9 MB de pesos ponderando 4 bytes por parámetro), mas los estados de cuantizacion o activaciones correspondientes.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente, incluida NVIDIA RTX 4090, A100 o H100; el modelo es trivial en memoria y el cuello de botella es la latencia, no la capacidad.
- Cabe en cualquier GPU de consumo del mercado actual y tambien en CPU.
- Opciones de despliegue: PyTorch nativo es la opcion natural; no se documentan conversiones a GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor reporta 26,759 ms por paso de entrenamiento para el run completo; no se proporcionan metricas de inferencia ni de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Precisión en tarea | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (`nanda_1l`, mod 113) | 226.048 | Suma modular mod 113, 30 % train | no disponible | 99,71 % test | MIT |
| Otros runs de la misma tarea `mod_add_nanda` (variantes del repo) | 226.048 | Suma modular mod 113 | no disponible | no disponible | MIT |
| Modelos de grokking en suma modular con otros modulos (p. ej. mod 97) | no disponible | Suma modular | no disponible | no disponible | no disponible |

No se han publicado tablas comparativas en la informacion disponible; el unico punto de comparacion disponible es el conjunto de variantes del propio proyecto **Faster Grokking of Modular Addition in Toy Transformers**.

## Limitaciones y advertencias

- Modelo de juguete (toy transformer) restringido a la tarea de suma modular con módulo 113; no generaliza a otras tareas, dominios ni fuera de ese rango de entrada.
- No existe informacion sobre sesgos; la tarea no contiene lenguaje natural, por lo que los sesgos de contenido no son aplicables en el sentido habitual.
- Riesgo de alucinacion irrelevante en el dominio de la tarea, pero el modelo puede producir predicciones incorrectas (el 0,29 % de error en test) sin ninguna señal adicional.
- Limitaciones de contexto e idioma: no se documentan; el prompt sigue un formato fijo (`a + b (mod 113) =`).
- Restricciones de licencia: MIT permite uso comercial y modificacion con atribución; no hay restricciones documentadas adicionales.
- Caveats para produccion: el repositorio ocupa 0,0 GB y no se declaran formatos de pesos ni configuraciones de cuantizacion; el modelo no esta declarado como uso general y no debe emplearse en sistemas fuera del trabajo de investigacion.
- No se documenta el mecanismo de tokenizacion ni el vocabulario, lo que complica su reutilizacion fuera del codigo de entrenamiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s3-candB-cmuon-pe5-rowclip-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
