# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario allenfp20. Se ha generado con el cuantizador de precision mixta oQ de oMLX (nivel oQ3e, variante "enhanced" con matriz de importancia) y conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo base. No es un fine-tuning: solo se han cuantizado los pesos, sin cambios estructurales ni de entrenamiento.

El checkpoint resultante ocupa 50,0 GB en disco (46,548 GiB) para 100,162B de pesos logicos, con un promedio efectivo de 3,992 bits por peso. El modelo base es un MoE de 95B parametros totales y A7B activos (orientacion 7B activos), con capacidad image-text-to-text y soporte para decenas de idiomas. El repo esta pensado para Apple silicon y la libreria mlx.

Su relevancia practica es que permite ejecutar localmente en un Mac de gama alta un modelo multimodal de 95B en un formato cuantizado de ~4 bits con la cabeza MTP intacta, lo que facilita decodificacion especulativa en entornos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer multimodal (lenguaje + vision + cabeza MTP), segun el modelo base; no se detalla mas en la informacion disponible |
| Parametros totales | 100,162B logicos en el checkpoint cuantizado (95,192B en el modelo de lenguaje, 1,670B en vision, 3,300B en la cabeza MTP); el modelo base se identifica como 95B |
| Parametros activos | A7B (7B activos), segun el nombre del modelo base |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQ3e (precision mixta con matriz de importancia): affine 3-bit grupo 64 (90,048% de pesos), MXFP4 grupo 32 (3,216%), affine 8-bit grupo 64 (4,989%) y BF16 (1,747%); promedio efectivo 3,992 bits/peso |
| Idiomas soportados | 48 idiomas en los metadatos: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (herencia del modelo base) |
| Formato de pesos | MLX safetensors para Apple silicon; repartido en affine 3-bit, MXFP4, affine 8-bit y BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion pura de pesos del base mistralai/NemoChonk-Nano-95B-A7B-Preview: no se ha aplicado fine-tuning ni modificaciones de arquitectura. El base se clasifica como MoE con 95B de parametros totales y 7B activos, y el repo expone tres componentes diferenciados: el modelo de lenguaje (95,192B), una torre de vision (1,670B) con 3,110 GiB de almacenamiento y una cabeza de prediccion multi-token (3,300B) que se ha preservado en el proceso de cuantizacion. El modelo base ya almacena sus pesos de expertos enrutados en MXFP4, motivo por el que oQ no ofrece niveles superiores a 4.

La cuantizacion se realizo con oMLX v0.8.6rc2 en modo enhanced, que usa una matriz de importancia para asignar precision por tensor. La calibracion empleo el conjunto `oqe_code_multilingual` de oMLX: 128 muestras de 512 tokens con semilla por defecto. El proceso es deterministico y el reparto de bits por tensor queda registrado en `config.json`; el autor indica que reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos identicos bit a bit.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes: la torre de vision esta incluida y el pipeline declarado es image-text-to-text.
- Escritura y resolucion de codigo: la evaluacion publicada con LiveCodeBench v6 sugiere capacidad de resolucion de problemas de programacion con tests.
- Modo de razonamiento explicito ("thinking on" en la evaluacion del autor), aunque no se describen detalles del formato en la informacion disponible.
- Prediccion multi-token (MTP) conservada, util para acelerar decodificacion y planteamientos especulativos.
- Soporte multilingue amplio: 48 idiomas en metadatos, incluidos castellano, aleman, frances, portugues, italiano, japones, coreano, ruso, chino, arabe y una cobertura extensa de lenguas indoarias y eslavas.
- Tool calling y soporte de agentes: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Evaluacion local de modelos de 95B en Apple silicon: permite probar un MoE multimodal de gran tamano en un Mac Studio con 64-256 GB de memoria unificada sin salir de la plataforma MLX.
- Asistencia de programacion en local: la puntuacion de 73,7% en LiveCodeBench v6 con 35 problemas sin terminar sugiere utilidad para resolucion de problemas algoritmicos y generacion de codigo con validacion por tests.
- Analisis de documentos con imagenes: el pipeline image-text-to-text con torre de vision incluida habilita tareas de descripcion de capturas, extraccion de informacion de diagramas o lectura de graficos en flujos en idioma local.
- Atencion al cliente multilingue: con 48 idiomas en metadatos y capacidad conversacional, se puede desplegar como asistente de primera linea en castellano, aleman, frances u otros idiomas europeos sin un segundo modelo.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP preservada permite explorar tecnicas de prediccion multi-token en el runtime oMLX.
- Cuantizacion y comparacion de variantes: el autor publica seis niveles (oQ2e a oQ4e) con metricas comparadas, lo que convierte este repo en un ejemplo reproducible para estudiar el impacto de la cuantizacion mixta en modelos MoE grandes.
- Investigacion sobre memoria y latencia en inferencia local: los datos de throughput prefill/output para prompts de 8K y 16K a distintos niveles de paralelismo sirven para dimensionar despliegues en escritorio.

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas), ejecutado localmente con harness independiente y modo thinking activado, muestreo deterministico, 32.768 tokens maximos de salida y 4 peticiones en paralelo servido por oMLX. Mediana de tres ejecuciones por modelo; un problema que agota el limite de tokens cuenta como fallo.

| Nivel | Puntuacion | Cortados por limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| oQ2e-mtp | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp (este repo) | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repo dieron 73,7%, 73,7% y 73,1%. El autor advierte que las diferencias de pocos puntos entre niveles estan dentro de la variabilidad entre builds: al reconstruir oQ2.7e-mtp con otras semillas de calibracion obtuvo 76,0%, 73,1%, 76,0% y 76,6%, frente al 72,0% del build publicado.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y 1.024 tokens generados:

| Prompt | Peticiones en paralelo | Prefill tok/s | Output tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.396 | 104 | 9,9 s | 54,9 GB |
| 8K | 2 | 3.995 | 119 | 17,2 s | 57,2 GB |
| 8K | 4 | 3.978 | 175 | 23,4 s | 60,4 GB |
| 8K | 8 | 3.910 | 229 | 35,8 s | 67,3 GB |
| 16K | 1 | 4.408 | 89 | 11,5 s | 53,7 GB |

El dato de 16K con paralelismo 2 o superior no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- Tamano en disco: 49,980 GB (46,548 GiB) para el checkpoint completo; el modelo de lenguaje ocupa 41,748 GiB, la torre de vision 3,110 GiB y la cabeza MTP 1,690 GiB.
- VRAM o memoria unificada estimada: la medicion del autor da 54,9 GB de memoria pico con prompt de 8K y 1 peticion, y 67,3 GB con 8 peticiones en paralelo. Con prompts de 16K y 1 peticion, 53,7 GB. Como referencia conservadora, prever 50-65 GB de memoria unificada para uso interactivo.
- GPU o plataforma recomendada: Apple silicon con suficiente memoria unificada; la medicion se hizo en Mac Studio M5 Ultra con 256 GB. No hay datos de GPU NVIDIA o AMD porque el formato es MLX safetensors.
- Cabe en GPU de consumo: requiere previsiblemente equipos de 64 GB o mas de memoria unificada (por ejemplo, Mac con 64 GB o superior); no se proporciona confirmacion para configuraciones de 48 GB o menos.
- Opciones de despliegue: servido con oMLX v0.8.6rc2 (libreria mlx), que es el runtime empleado en todas las mediciones. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato MLX no es portable sin conversion.
- Latencia y throughput: 4.396 tok/s de prefill y 104 tok/s de salida con 8K y 1 peticion; hasta 229 tok/s de salida agregada con 8 peticiones simultaneas. En 16K y 1 peticion, 4.408 tok/s de prefill y 89 tok/s de salida.
- El alcance del recuento de parametros no esta verificado segun la ficha de Hugging Face, asi que no conviene inferir tamano de pesos ni VRAM a partir del numero de parametros: usar las cifras de almacenamiento y memoria pico del autor.

## Comparativa con modelos similares

Comparativa entre niveles de la misma familia de cuantizacion del mismo modelo base (todas con licencia Mistral 5 Ecosystem Open-Weight License, formato MLX safetensors y cabeza MTP preservada):

| Modelo | Tamano en disco | LiveCodeBench v6 | Memoria pico en evaluacion | Licencia |
|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 45,0 GB | Mistral 5 Ecosystem Open-Weight |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 48,0 GB | Mistral 5 Ecosystem Open-Weight |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 49,4 GB | Mistral 5 Ecosystem Open-Weight |
| oQ3e-mtp (este repo) | 50,0 GB | 73,7% | 55,2 GB | Mistral 5 Ecosystem Open-Weight |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 55,1 GB | Mistral 5 Ecosystem Open-Weight |
| oQ4e-mtp | 58,5 GB | 73,7% | 60,5 GB | Mistral 5 Ecosystem Open-Weight |

Frente a alternativas de otros desarrolladores de la misma categoria (MoE multimodal de ~95B con ~7B activos en cuantizacion de 3-4 bits): no disponible en la informacion proporcionada. No se ofrecen datos del modelo base sin cuantizar para comparar directamente con este checkpoint.

## Limitaciones y advertencias

- Repo de investigacion y cuantizacion: el autor es un usuario individual (allenfp20) y la evaluacion es un run local con harness independiente, no una entrada oficial de leaderboard.
- Solo Apple silicon: los pesos estan en formato MLX safetensors y la libreria declarada es mlx, asi que no se pueden cargar directamente en GPUs NVIDIA con vLLM, TGI o llama.cpp sin conversion previa.
- Variabilidad de la cuantizacion: el autor documenta que el resultado depende de la semilla de calibracion. Diferentes semillas para oQ2.7e-mtp dieron entre 72,0% y 76,6%, por lo que las diferencias de uno o dos puntos entre niveles no deben interpretarse como mejoras reales.
- Faltan datos clave del modelo base: no se especifica longitud de contexto, composicion del dataset de entrenamiento, uso de RLHF o DPO, ni se detallan los datos de alineacion en el material disponible.
- La cabeza MTP y la cuantizacion adicional introducen un posible error acumulado frente al modelo base; no se publican metricas del base original para medir la perdida.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Es una licencia "other" personalizada, no una licencia permisiva estandar; es necesaria revisar LICENSE.md antes de uso comercial y de redistribucion.
- Evaluacion limitada a un unico benchmark de codigo (LiveCodeBench v6) en un tipo de tarea concreto; no hay datos de MMLU, GSM8K, tareas multimodales ni de rendimiento multilingue.
- Sin datos sobre sesgos del modelo, tasas de alucinacion ni comportamiento en prompt de gran longitud (el propio benchmark corta 35 de 175 respuestas por limite de tokens).
- El texto de la ficha base de Hugging Face incluye un aviso de que el alcance del recuento de parametros no esta verificado: las cifras de 100,162B y 3,992 bits/peso son del autor y no estan auditadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia (LICENSE.md): https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp/blob/main/LICENSE.md
- Variantes de la misma familia:
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
