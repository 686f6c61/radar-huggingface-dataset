# BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-moddiv-p97

## Resumen

`fastgrok-s4-candA-go-muon-pe5-clip175-moddiv-p97` es un checkpoint de investigacion publicado por BurnyCoder (Hypercurious Lab) dentro del proyecto "Faster Grokking of Modular Addition in Toy Transformers". No es un modelo de proposito general: es un transformer de juguete entrenado especificamente para resolver division modular con modulo 97 (`a / b mod 97`), un dominio habitual en los estudios de grokking y de interpretabilidad mecanistica.

El modelo tiene 422.784 parametros, 2 capas, dimension de modelo 128 y 4 cabezas de atencion. Lo relevante no es su capacidad general, sino la cinetica de entrenamiento: segun la model card, alcanza el 95% de precision sostenida en test en 14,37 segundos de reloj y el 99% en 15,33 segundos, con una precision final de 100% en entrenamiento y test. Ese resultado se logra con una combinacion de Go-MUON, RowClip (c=1,75) y una funcion de perdida `log1p_ce` sobre un dataset con solo el 50% de las combinaciones posibles.

Su interes actual es metodologico: sirve como referencia reproducible para estudiar cuando y como un transformer pequeño generaliza de forma subita (grokking) en una tarea aritmetica no conmutativa, y para validar tecnicas que aceleran ese fenomeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 422.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo opera sobre notacion aritmetica, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint); el repositorio esta vacio (0,0 GB) |

Datos adicionales de configuracion recogidos en la model card:

| Parametro | Valor |
|---|---|
| Tarea | `mod_div_power`, modulo 97, fraccion de entrenamiento 0,5, `batch_size=512` |
| Funcion de perdida | `log1p_ce` |
| Run ID | `S4-02_moddiv_candA_go_muon_pe5_clip1.75_s101` |
| Semilla | 101 |
| Metodo | Mod-Div p=97 con CandA Go-MUON (PE5, K=4, lr=0,04, wd=0,25) + RowClip (c=1,75) + log1p-CE |

## Arquitectura y entrenamiento

Se trata de un transformer estandar de dos capas con `d_model=128` y cuatro cabezas de atencion, entrenado desde cero sobre pares de division modular con modulo primo 97. La tarea se presenta como una secuencia aritmetica del tipo `a / b (mod 97) = c`, y el modelo debe predecir el resultado. Se entrena con solo el 50% de las combinaciones posibles (`train_fraction=0.5`, `batch_size=512`), de modo que la generalizacion al conjunto complementario exige que el modelo descubra la estructura algebraica subyacente en lugar de memorizar.

El entrenamiento combina tres ingredientes que la model card asocia a un cruce de grokking mas rapido: el optimizador Go-MUON con los hiperparametros indicados (PE5, K=4, lr=0,04, weight decay 0,25), un recorte de filas RowClip con umbral c=1,75 y la perdida `log1p_ce` en lugar de entropia cruzada convencional. La model card no detalla la composicion del dataset ni si hubo fases de RLHF o DPO, algo esperable en un modelo de este tipo. La metrica central que reporta el autor es el tiempo hasta precision sostenida del 95% y 99% en test (14,37 s y 15,33 s, con 85,049 ms por paso), junto con la ausencia de colapsos posteriores al cruce: 0 caidas por debajo del 95% y una precision minima post-cruce del 99,27%.

## Capacidades

- Division modular con modulo 97: dado `a / b (mod 97)`, devuelve el resultado correcto con probabilidad top-1 de 1,0000 en la mayoria de los ejemplos mostrados en la model card.
- Generalizacion fuera de la distribucion de entrenamiento dentro de la misma tarea: se entrena con el 50% de las combinaciones y alcanza 100% en test.
- Razonamiento aritmetico de dominio cerrado: no es un modelo de lenguaje general, solo resuelve la tarea para la que fue entrenado.
- Sin soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; la model card no menciona ninguna de estas capacidades.
- Sin capacidades multilingues: no se reportan idiomas soportados ni se ha entrenado sobre texto natural.
- Valor como objeto de estudio de interpretabilidad mecanistica: util para analizar circuitos, representaciones y fases de grokking en transformers pequeños.

## Casos de uso

- Investigacion sobre grokking: el checkpoint permite reproducir la curva de generalizacion subita en division modular con modulo 97 y comparar la velocidad del cruce frente a configuraciones alternativas del mismo proyecto.
- Interpretabilidad mecanistica: al tener solo 2 capas y 128 dimensiones, es viable aplicar tecnicas de circuitos, probing y analisis de activaciones para identificar los mecanismos que implementan la division modular.
- Validacion de optimizadores: sirve como banco de pruebas reproducible para evaluar variantes de MUON, tecnicas de recorte de pesos como RowClip y perdidas alternativas como `log1p_ce`.
- Estudio de estabilidad post-grokking: la model card reporta 0 colapsos posteriores al cruce, lo que lo convierte en una referencia para medir si una modificación del entrenamiento induce inestabilidad tras la generalizacion.
- Docencia y formacion en mecanistica: por su tamano (422.784 parametros) y su tiempo de entrenamiento (decenas de segundos), es adecuado para demostraciones en aula o talleres sobre generalizacion en redes neuronales.
- Analisis de tareas no conmutativas: la division modular, a diferencia de la suma, no es conmutativa; el checkpoint permite estudiar como se comporta la representacion aprendida en un grupo no abeliano de forma practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos son las metricas especificas de la tarea interna del proyecto, recogidas bajo la configuracion `mod_div_power` con modulo 97:

| Metrica | Valor |
|---|---|
| T_train99 (pasos hasta 99% en entrenamiento) | 140 |
| T_first95 / T_first99 (primer cruce en test) | 160 / 170 |
| T_sustained95 / T_sustained99 (cruce sostenido en test) | 160 / 170 |
| Tiempo hasta 95% sostenido | 14,37 s |
| Tiempo hasta 99% sostenido | 15,33 s |
| Tiempo por paso | 85,049 ms |
| Colapsos post-cruce (<95%) | 0 |
| Precision minima post-cruce en test | 99,27% |
| Precision final en entrenamiento | 100,00% |
| Precision final en test | 100,00% |

Ejemplos de salidas retenidas frente a la respuesta correcta (todos coinciden):

| Entrada | Prediccion | Correcta | Probabilidad top-1 |
|---|---|---|---|
| `17 / 86 (mod 97) = 69` | 69 | 69 | 1,0000 |
| `71 / 75 (mod 97) = 10` | 10 | 10 | 1,0000 |
| `67 / 5 (mod 97) = 91` | 91 | 91 | 1,0000 |
| `55 / 87 (mod 97) = 43` | 43 | 43 | 0,9999 |
| `92 / 33 (mod 97) = 41` | 41 | 41 | 1,0000 |
| `32 / 23 (mod 97) = 52` | 52 | 52 | 1,0000 |
| `46 / 36 (mod 97) = 39` | 39 | 39 | 1,0000 |
| `75 / 65 (mod 97) = 31` | 31 | 31 | 0,9999 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Dado el tamano (422.784 parametros, menos de 1 MB en FP32), la huella de memoria es del orden de megabytes; el cuello de botella real es la carga del framework, no el modelo.
- GPU recomendadas: no disponible. Cualquier GPU consumer permite ejecutar el modelo; incluso CPU resulta suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual y en la mayoria de CPUs.
- Opciones de despliegue: el modelo es un checkpoint de PyTorch; no se documentan conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI. El codigo de referencia esta en el repositorio de GitHub indicado en la model card.
- Latencia y throughput: el autor reporta 85,049 ms por paso durante el entrenamiento; no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `fastgrok-s4-candA-go-muon-pe5-clip175-moddiv-p97` | 422.784 | Division modular mod 97 | no disponible | 100% train / 100% test | MIT | Repositorio vacio (0,0 GB) |
| Otros checkpoints del grupo "faster-grokking" | no disponible | Grokking aritmetico | no disponible | no disponible | no disponible | Repositorio de GitHub citado en la model card |
| Transformers de juguete de interpretabilidad (estudios clasicos de grokking) | del orden de miles a cientos de miles de parametros | Suma modular | no disponible | no disponible | habitualmente no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas. La categoria (transformers de juguete para grokking) se compara fundamentalmente por tiempo hasta el cruce de grokking, y la model card solo ofrece valores para este checkpoint.

## Limitaciones y advertencias

- Modelo de juguete: solo resuelve division modular con modulo 97. No es un modelo de lenguaje y no debe usarse para generacion de texto, codigo ni tareas generales.
- Repositorio vacio: el tamano del repo es de 0,0 GB, lo que indica que los pesos podrian no estar presentes en el momento de la consulta; conviene verificar antes de intentar su descarga.
- Sesgos: no aplica en el sentido convencional, pero el modelo esta sobreajustado a un unico dominio aritmetico y no generaliza fuera de el.
- Alucinacion: dentro de la tarea, las precisiones reportadas indican practicamente 0 errores en los ejemplos mostrados; fuera de la tarea no existe medicion y el comportamiento es impredecible.
- Contexto e idioma: no se reporta longitud de contexto ni idiomas soportados. No debe integrarse en pipelines de procesamiento de lenguaje natural.
- Licencia: MIT, permisiva, sin restricciones documentadas para uso comercial. Aun asi, su utilidad comercial es nula dado el dominio.
- Caveat de produccion: el checkpoint esta pensado para investigacion y reproducibilidad, no para despliegue. No se documentan formatos estandarizados de inferencia ni scripts de servicio, por lo que la integracion exigiria escribir el codigo de carga a partir del proyecto de GitHub.
- La model card no describe la composicion exacta del dataset, la longitud de la secuencia ni el esquema de tokenizacion, lo que limita la reproduccion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-moddiv-p97
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
