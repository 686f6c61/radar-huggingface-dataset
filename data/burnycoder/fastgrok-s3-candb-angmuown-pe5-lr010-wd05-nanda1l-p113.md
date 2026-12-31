# BurnyCoder/fastgrok-s3-candB-angmuown-pe5-lr010-wd05-nanda1l-p113

## Resumen
`fastgrok-s3-candB-angmuown-pe5-lr010-wd05-nanda1l-p113` es un checkpoint de investigacion de un transformer de juguete de una sola capa entrenado para la tarea de adicion modular con modulo 113. Lo publica el autor BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) dentro del proyecto "Faster Grokking of Modular Addition in Toy Transformers", orientado a estudiar el fenomeno de grokking (generalizacion tardia tras un largo periodo de sobreajuste) en modelos pequenos.

No es un modelo de lenguaje general: no genera texto libre ni conversa. Su unica funcion es resolver `a + b (mod 113)` a partir de un prompt formateado, y sirve como banco de pruebas para interpretabilidad mecanica y para validar metodos de entrenamiento que aceleran la aparicion del grokking.

La relevancia de este checkpoint concreto radica en que documenta un resultado medido y reproducible: con el metodo CandB-Pool (AngularMuown, PE5, lr=0,10, weight decay 0,50, `c_ang=2e-3`) mas perdida `log1p-CE`, el modelo alcanza el 99 % de precision sostenida en test en 460 pasos (14,79 s de reloj) con 226.048 parametros, y termina en 100 % de precision tanto en train como en test, sin colapsos posteriores al cruce. Publicado el 31 de diciembre de 2026, el repositorio ocupa 0,0 GB y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (tarea de adicion modular con prompts de dos operandos y un resultado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico; opera sobre cadenas de digitos y simbolos de la tarea) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion proporcionada (checkpoint PyTorch, segun los tags) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `nanda_1l`, un transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, con 226.048 parametros en total. Emplea codificacion posicional PE5 y el esquema de tarea `mod_add_nanda` con modulo 113 y una fraccion de entrenamiento del 30 % de los pares posibles, es decir, entrenamiento sobre datos parciales para forzar la generalizacion a pares no vistos.

El entrenamiento corresponde al run `S3-05_candB_angmuown_pe5_lr0.10_wd0.50_noclip_s101` (etapa `stage3`, track `1A`), con semilla 101. El metodo es CandB-Pool: AngularMuown con `c_ang=2e-3`, tasa de aprendizaje 0,10, weight decay 0,50, sin recorte de gradiente y perdida `log1p_ce`. La model card no detalla el numero de tokens ni la composicion del dataset mas alla de la tarea sintetica, ni menciona RLHF ni DPO; se trata de un entrenamiento supervisado sobre una tarea aritmetica discreta.

Las metricas reportadas son: `T_train99=250` pasos; `T_first95=450` y `T_first99=460`; `T_sustained95=450` y `T_sustained99=460`; tiempo hasta el 95 % y el 99 % sostenido de 14,45 s y 14,79 s respectivamente, con 31,968 ms por paso. El minimo de precision en test tras el cruce fue del 99,11 %, con cero colapsos por debajo del 95 %, y la precision final en train y test es del 100,00 % en ambos casos.

## Capacidades
- Adicion modular exacta con modulo 113: el modelo responde correctamente a pares de operandos dentro de la tarea `mod_add_nanda`.
- Generalizacion a pares no vistos durante el entrenamiento, dado que solo se entreno con el 30 % de los pares posibles.
- Salida con distribucion de probabilidad sobre la respuesta, con probabilidad top-1 de 1,0000 en los ejemplos mostrados en la model card.
- No soporta generacion de texto libre ni conversacion multi-turno.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso mas alla del calculo de la tarea.
- No dispone de capacidades multilingues, de vision ni de audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso
- Reproduccion de experimentos de grokking: el checkpoint permite verificar que la configuracion AngularMuown con lr=0,10 y wd=0,50 alcanza el 99 % sostenido en 460 pasos, sirviendo como referencia numerica para comparar metodos de aceleracion del grokking.
- Interpretabilidad mecanica: al ser un transformer de una sola capa con 226.048 parametros, es viable analizar sus circuitos de atencion y las representaciones trig que tipicamente emergen en la adicion modular, sin coste computacional apreciable.
- Validacion de funciones de perdida: la combinacion `log1p_ce` y el peso angular `c_ang=2e-3` pueden contrastarse frente a entropia cruzada estandar usando este checkpoint como linea base entrenada.
- Estudios de estabilidad post-grokking: el registro de cero colapsos y un minimo de precision en test del 99,11 % tras el cruce lo convierten en un caso de estudio para analizar la persistencia de la generalizacion.
- Docencia y formacion en mecanica de transformers: el modelo cabe en cualquier GPU consumer y entrena en menos de 15 segundos, lo que permite demostrar el fenomeno de grokking en una sesion practica.
- Pruebas de infraestructura de entrenamiento: con 31,968 ms por paso y una ejecucion completa de 14,79 s, sirve como prueba de humo para validar pipelines de PyTorch, registro de metricas y reproducibilidad por semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son las de la propia tarea:

| Metrica | Valor |
|---|---|
| T_train99 | 250 pasos |
| T_first95 / T_first99 | 450 / 460 |
| T_sustained95 / T_sustained99 | 450 / 460 |
| Tiempo hasta 95 % / 99 % sostenido | 14,45 s / 14,79 s |
| Tiempo por paso | 31,968 ms |
| Colapsos post-cruce (<95 %) | 0 |
| Precision minima en test post-cruce | 99,11 % |
| Precision final en train | 100,00 % |
| Precision final en test | 100,00 % |

Ejemplos de salidas retenidas frente a la verdad de referencia, todos con probabilidad top-1 de 1,0000:

| Entrada | Prediccion | Verdad | Coincidencia |
|---|---|---|---|
| `41 + 81 (mod 113) =` | 9 | 9 | OK |
| `16 + 33 (mod 113) =` | 49 | 49 | OK |
| `94 + 13 (mod 113) =` | 107 | 107 | OK |
| `39 + 21 (mod 113) =` | 60 | 60 | OK |
| `45 + 18 (mod 113) =` | 63 | 63 | OK |
| `29 + 41 (mod 113) =` | 70 | 70 | OK |
| `37 + 53 (mod 113) =` | 90 | 90 | OK |
| `109 + 26 (mod 113) =` | 22 | 22 | OK |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB. Con 226.048 parametros, los pesos en precision completa (FP32) ocupan aproximadamente 0,9 MB, y el estado de activaciones para una secuencia corta es despreciable.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer. Para reproducir el entrenamiento en los tiempos reportados (14,79 s hasta el 99 % sostenido, 31,968 ms por paso) basta una GPU de gama media-baja.
- Cabe sin Problemas en GPU consumer: cualquier RTX, GTX o incluso aceleradores integrados.
- Opciones de despliegue: carga directa en PyTorch, dado que el checkpoint esta asociado al codigo del repositorio `BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer`. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el unico dato disponible es el tiempo de entrenamiento (31,968 ms por paso); no se reportan metricas de latencia ni de throughput en inferencia.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints en la informacion proporcionada que permitan una comparacion numerica directa. La model card menciona que este run forma parte de un "Final symmetric 3-seed showdown" para AngularMuown, lo que implica la existencia de configuraciones rivales en el mismo proyecto de investigacion, pero sus resultados no se detallan.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastgrok-s3-candB-angmuown-pe5-lr010-wd05-nanda1l-p113` | 226.048 | no disponible | 100,00 % en train y test; 99 % sostenido en 460 pasos | MIT | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints del proyecto Faster Grokking | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo resuelve adicion modular con modulo 113; fuera de esa tarea las salidas no tienen significado.
- No es un modelo de lenguaje: no mantiene conversacion, no genera texto libre y no debe evaluarse con benchmarks de NLP.
- La precision del 100,00 % se refiere al dominio cerrado de la tarea sintetica y no implica capacidades generales de razonamiento.
- No se detalla el sesgo ni la robustez frente a prompts mal formateados; la tarea asume un formato exacto (`a + b (mod 113) =`).
- No hay informacion sobre comportamiento con operandos o modulos distintos de 113, por lo que no se debe asumir transferencia a otros modulos.
- La model card no describe la composicion del dataset de entrenamiento ni el numero de pasos totales, lo que limita la reproducibilidad completa fuera del codigo del repositorio.
- La licencia MIT permite uso comercial, pero el valor del checkpoint para produccion es practicamente nulo salvo que se integre en un componente educativo o de investigacion.
- El repositorio registra 0 descargas y 0 likes y fue actualizado el mismo dia de su creacion (31 de diciembre de 2026), por lo que no hay evidencia externa de validacion independiente de las metricas reportadas.
- No se han publicado resultados de cuantizacion ni de despliegue en motores de inferencia optimizados, de modo que las cifras de latencia en entornos de produccion son desconocidas.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s3-candB-angmuown-pe5-lr010-wd05-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog o demo adicionales: no disponible
