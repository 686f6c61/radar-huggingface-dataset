# lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. Esta ficha corresponde a una cuantizacion comunitaria publicada por lukyjay en formato Basalt, empaquetada a partir del GGUF UD-Q8_K_XL de Unsloth e integrada con el proyector de vision oficial en BF16 y un drafter de decodificacion especulativa DFlash 2.

El paquete esta pensado para servir el modelo con maxima fidelidad al BF16 original en entornos con VRAM limitada y RAM de sistema abundante (el autor cita 16 GB de VRAM y 128 GB de RAM). La model card reporta una tasa de acuerdo top-1 del 95,72 % frente a BF16, una perplejidad de 1,1837 (ratio +0,71 % sobre BF16) y un KLD medio de 0,034050, ademas de un rendimiento estable en recuperacion de informacion a 230.000 tokens de contexto, donde otros modelos comparados se degradan.

Su relevancia radica en que demuestra que una cuantizacion Q8_K_XL bien calibrada puede igualar o superar en calidad a formatos oficiales NVFP4 y MXFP8 con velocidad comparable, y en que el ecosistema Basalt anade decodificacion especulativa y vision sin salir del flujo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; nomenclatura Qwen4 |
| Parametros totales | 35.000 millones (segun identificador) |
| Parametros activos | 3.000 millones (segun identificador) |
| Longitud de contexto | 262.144 tokens (ventana usada en las pruebas de la model card) |
| Tipos de cuantizacion | Q8_K_XL (UD-Q8_K_XL); el autor compara con Q6_K_XL, Q5_K_XL, Q4_K_XL, NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en formato Basalt; proyector de vision en BF16 |
| Tamano del repositorio | 61,9 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | basalt |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de uno de 35B. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no estan reflejados en la informacion disponible.

La innovacion principal de esta publicacion es el empaquetado: combina el GGUF UD-Q8_K_XL de Unsloth con el proyector de vision oficial en BF16 y un drafter DFlash 2 para decodificacion especulativa, todo gestionado por Basalt. Segun el autor, este conjunto ofrece mejor calidad que NVFP4 y MXFP8 con velocidad muy comparable: en sus mediciones, el prefill alcanza 5.731 t/s (0,81x respecto a MXFP8) y el decode 173,9 t/s (1,04x respecto a MXFP8). Basalt, ademas, gestiona bien el intercambio de modelos, lo que permite usar este modelo junto a otro (por ejemplo Qwen Flash Next) para revision cruzada entre agentes.

## Capacidades

- Generacion de texto y razonamiento en ventanas de contexto muy largas: las pruebas de la model card se ejecutaron sobre prompts de aproximadamente 230.000 tokens dentro de una ventana de 262.000.
- Capacidad multimodal image-text-to-text: el paquete incluye el proyector de vision oficial en BF16, por lo que acepta imagenes como entrada junto con texto.
- Razonamiento multi-paso y uso como agente: el autor recomienda su uso en flujos de agentes con revision entre pares mediante intercambio de modelos en Basalt.
- Decodificacion especulativa mediante el drafter DFlash 2, que acelera la generacion sin cambiar el modelo objetivo.
- Recuperacion de informacion no literal (2-hop) a gran profundidad de contexto: la model card reporta 62,5 % de acierto al 90 % de profundidad, frente a 56,3 % al 50 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta informado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo acepta entradas image-text-to-text y mantiene calidad de recuperacion a 230.000 tokens, por lo que es adecuado para revisar informes, contratos o expedientes con figuras y tablas escaneadas en una sola pasada.
- Agentes de codigo con revision cruzada: el autor recomienda emparejarlo con Qwen Flash Next dentro de Basalt para que dos agentes se revisen mutuamente; la ventana de 262.000 tokens permite mantener el historial completo de la sesion de programacion.
- Asistentes de investigacion sobre corpus largos: la prueba NoLiMa de recuperacion no literal a 2 saltos indica que el modelo localiza relaciones indirectas entre fragmentos distantes, util en busqueda semantica sobre bibliotecas tecnicas.
- Despliegue en estaciones de trabajo con VRAM limitada: con 16 GB de VRAM y 128 GB de RAM de sistema el autor sirve el modelo en Q8_K_XL, lo que lo hace viable en equipos con una GPU consumer de gama alta y memoria principal abundante.
- Servicio de inferencia con requisitos de fidelidad al BF16: el 95,72 % de acuerdo top-1 y un KLD medio de 0,034050 lo hacen apto para tareas donde pequenas desviaciones de probabilidad afectan al resultado, como clasificacion o extraccion estructurada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas reproducibles (PPL, KLD, acuerdo top-1, recall a distintas profundidades) que sirven como referencia para decidir entre Q8_K_XL, NVFP4 y MXFP8 en un pipeline propio.
- Procesamiento por lotes de alto rendimiento: con 5.731 t/s de prefill y 173,9 t/s de decode medidos en el entorno del autor, es adecuado para ingesta masiva de prompts largos seguida de generaciones cortas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se midieron sobre el despliegue real de Basalt, no en un entorno greedy aislado, por lo que estan sujetos a ruido (una respuesta equivale a 3,13 % en las pruebas de recall).

Recuperacion (NoLiMa, 2-hop no literal, prompts de ~230k tokens, ventana de 262k):

| Metrica | UD-Q8_K_XL (este modelo) | Huihui UD-Q8_K_XL | NVFP4 oficial | MXFP8 oficial | QFN UD-Q6_K_XL | QFN UD-Q5_K_XL | QFN UD-Q4_K_XL |
|---|---|---|---|---|---|---|---|
| Calidad (50 % + 90 % profundidad, n=64) | 59,4 % | 57,8 % | 51,6 % | 56,3 % | 37,5 % | 37,5 % | 35,9 % |
| Calidad (50 % profundidad, n=32) | 56,3 % | 59,4 % | 50,0 % | 68,8 % | 53,1 % | 46,9 % | 43,8 % |
| Calidad (90 % profundidad, n=32) | 62,5 % | 56,3 % | 53,1 % | 43,8 % | 21,9 % | 28,1 % | 28,1 % |
| Cambio a 90 % vs. 50 % | +6,3 pp | -3,1 pp | +3,1 pp | -25,0 pp | -31,3 pp | -18,8 pp | -15,6 pp |

Eficiencia de cuantizacion frente a BF16:

| Metrica | UD-Q8_K_XL (este modelo) | Huihui UD-Q8_K_XL | NVFP4 oficial | MXFP8 oficial | QFN UD-Q6_K_XL | QFN UD-Q5_K_XL | QFN UD-Q4_K_XL |
|---|---|---|---|---|---|---|---|
| Acuerdo top-1 con BF16 | 95,72 % ± 0,18 % | 92,55 % ± 0,28 % | 93,67 % | 95,37 % | 95,92 %* | 95,65 %* | 93,96 %* |
| PPL | 1,1837 ± 0,0068 | 1,2665 ± 0,0112 | n/a | n/a | 2,2856 ± 0,0582* | 2,3009 ± 0,0588* | 2,3103 ± 0,0594* |
| Ratio de PPL vs. BF16 | 1,0071 (+0,71 %) | 1,0776 (+7,76 %) | 1,047 (+4,7 %) | 1,012 (+1,2 %) | 0,9988 (-0,12 %)* | 1,0055 (+0,55 %)* | 1,0096 (+0,96 %)* |
| KLD medio | 0,034050 ± 0,001874 | 0,099878 ± 0,005412 | 0,0711 | 0,0390 ± 0,0020 | 0,02454* | 0,02906* | 0,05824* |
| KLD mediano | 0,000167 | 0,000565 | n/a | n/a | 0,00198* | 0,00244* | 0,00461* |

Velocidad:

| Metrica | UD-Q8_K_XL (este modelo) | Huihui UD-Q8_K_XL | NVFP4 oficial | MXFP8 oficial | QFN UD-Q5_K_XL |
|---|---|---|---|---|---|
| Prefill vs. MXFP8 | 0,81x (5.731 t/s) | 0,81x (5.731 t/s) | 1,49x (10.601 t/s) | 1,00x (7.108 t/s) | 0,30x (2.132 t/s) |
| Decode vs. MXFP8 | 1,04x (173,9 t/s) | 1,03x (173,9 t/s) | 1,62x (272,4 t/s) | 1,00x (168,0 t/s) | 0,28x (46,6 t/s) |

Notas de la model card: la comparativa de PPL y acuerdo top-1 solo es valida entre cuantizaciones del mismo modelo base y mismo nivel de censura; la variante Huihui esta abliterated, por lo que su PPL mas alta es esperable y no indica degradacion. Los valores marcados con asterisco corresponden a Qwen3.8 Flash-Next, incluido solo como referencia. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor declara servir el modelo con 16 GB de VRAM y 128 GB de RAM de sistema, lo que implica descarga parcial de capas a memoria principal. El repositorio ocupa 61,9 GB en disco.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el perfil declarado (16 GB de VRAM), encaja en GPUs consumer de gama alta tipo RTX 4080/4090 o superiores, y en GPUs de datacenter (A100, H100) si se busca mantener todo el modelo en VRAM.
- Cabe en GPU consumer: si, con el esquema de 16 GB de VRAM mas RAM de sistema indicado por el autor; no se detalla el rendimiento con menos memoria.
- Opciones de despliegue: Basalt (libreria declarada en el repositorio); al estar empaquetado sobre GGUF, es compatible con el ecosistema GGUF (llama.cpp, Ollama y similares), aunque la model card solo documenta el despliegue en Basalt. vLLM y TGI no estan mencionados.
- Latencia y throughput: prefill de 5.731 t/s y decode de 173,9 t/s medidos por el autor en su configuracion de 16 GB de VRAM y 128 GB de RAM con el drafter DFlash 2 activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad recall @230k (n=64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UD-Q8_K_XL (este modelo, Basalt) | 35B totales / 3B activos | 262k | 59,4 % | Apache 2.0 | Hugging Face, formato Basalt/GGUF |
| Huihui UD-Q8_K_XL abliterated (lukyjay) | 35B / 3B | 262k | 57,8 % | Apache 2.0 | Hugging Face, formato Basalt/GGUF |
| NVFP4 oficial | 35B / 3B | 262k | 51,6 % | Apache 2.0 | Distribucion oficial Qwen |
| MXFP8 oficial | 35B / 3B | 262k | 56,3 % | Apache 2.0 | Distribucion oficial Qwen |
| Qwen3.8 Flash-Next UD-Q6_K_XL | no disponible | no disponible | 37,5 % | no disponible | Hugging Face (Unsloth) |

La diferencia clave frente a NVFP4 y MXFP8 es que este paquete prioriza calidad y precision sobre velocidad bruta: gana en recall a 230k y en estabilidad a profundidad (90 %), mientras que NVFP4 es hasta 1,62x mas rapido en decode. Frente a Qwen3.8 Flash-Next, la model card advierte de que este ultimo degrada su rendimiento al crecer el contexto, comportamiento que Qwen4 no muestra.

## Limitaciones y advertencias

- El modelo base esta censurado y alineado; la variante Huihui del mismo autor esta abliterated. No se documentan sesgos concretos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; las pruebas de recall a 230k muestran un 59,4 % de acierto global, lo que implica que una fraccion significativa de consultas largas no se resuelve correctamente.
- El rendimiento en recuperacion depende de la profundidad del contexto: a 50 % de profundidad la calidad es del 56,3 %, frente al 62,5 % al 90 %; el autor advierte de que otros modelos (Qwen Flash Next) se degradan mucho mas al final del prompt.
- Las metricas de la model card se midieron en el despliegue real del autor con ruido de medicion (una respuesta equivale a 3,13 % en recall) y no en un entorno controlado reproducible.
- La configuracion de hardware importa: el autor insiste en que los resultados dependen de usar una configuracion similar (16 GB de VRAM, 128 GB de RAM); no se documenta el comportamiento con menos memoria.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B no se detallan en la informacion disponible y conviene verificarlas antes de produccion.
- El repositorio no informa de idiomas soportados ni de benchmarks academicos estandar, por lo que no se puede garantizar el rendimiento en castellano ni comparar con MMLU o HumanEval.
- El empaquetado depende de Basalt y del drafter DFlash 2; fuera de ese entorno hay que usar el GGUF subyacente de Unsloth y se pierde la decodificacion especulativa integrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante abliterated del mismo autor: https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT
- Repositorio de Basalt: https://github.com/jesdga95/basalt
