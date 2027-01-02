# kammakamma/KammaRadarfall

## Resumen

KammaRadarfall (`KAMMA-MET-03`) es un modelo de deteccion de caidas de meteoritos disenado para analizar barridos de radar meteorologico en busca de ecos compatibles con rocas en caida. Lo desarrolla el usuario kammakamma y combina dos componentes: un clasificador de arboles potenciados (boosted trees) sobre 19 variables numericas derivadas de cada celda de radar con eco, y una pequena red convolucional que procesa recortes de radar de 7 rayos por 11 celdas de rango en tres barridos consecutivos. La salida final es la media de los logits de ambos componentes.

El modelo se entrena y evalua sobre caidas simuladas insertadas en barridos reales de los radares del Deutscher Wetterdienst (Servicio Meteorologico Aleman). En datos sin filtrar, detecta el 30 % de las caidas con un 4,4 % de falsos positivos, frente al 15 % con un 5,5 % de la regla fija anterior; con radar a menos de 60 km alcanza el 57 % frente al 16 %. Es relevante porque propone un enfoque hibrido (arboles + CNN) ligero, ejecutable en CPU y sin ficheros pickle, para un problema de astronomia observacional donde el radar meteorologico se reutiliza como sensor de meteoritos.

Conviene subrayar que el modelo puntua celdas individuales de radar y que una deteccion completa requiere ademas la trayectoria predicha de la caida y una comparacion con posiciones de control rotadas, busqueda que no forma parte de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: boosted trees (19 variables tabulares) + red convolucional pequena (recortes 3 x 7 x 11) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 19 variables por celda y recortes de 7 x 11) |
| Tipos de cuantizacion | no disponible (ejecuta en CPU con pesos safetensors) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | safetensors (sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos predictores que operan en paralelo sobre la misma celda de radar. Por un lado, un modelo de arboles potenciados consume 19 variables numericas calculadas por celda con eco: valores dBZ del barrido actual, anterior y posterior; diferencia respecto al fondo; estadisticas de un recorte interno de 3 x 5 (celdas al menos 6 dB sobre el fondo, mayor exceso); fraccion de celdas con eco del recorte y del fondo; fraccion del anillo de rango con eco; distancia en km, altura del haz en km y elevacion en grados; log10 de la proporcion esperada de masa de la caida en la celda; margenes sobre el nivel de ruido y sobre el eco de una piedra de 100 g; presencia de valor Doppler (0/1); diferencia con la velocidad radial predicha en m/s y velocidad radial predicha en valor absoluto. Por otro lado, una red convolucional pequena procesa recortes de tres barridos consecutivos (antes, ahora, despues) de 7 rayos por 11 celdas de rango, cuantizados como `(dBZ + 32) * 3` recortado a 0..255 en uint8. La salida es la media de los logits de ambos componentes.

El entrenamiento utiliza caidas de meteoritos simuladas insertadas en barridos reales de los radares meteorologicos alemanes. El conjunto de prueba se compone de eventos reservados. La evaluacion sin filtrar cubre 730 caidas y 362 pasadas sin caida (un dia de invierno y ocho radares): 30 % detectadas con 4,4 % de falsos positivos. En radar a menos de 60 km: 57 % frente al 16 % de la regla anterior. Con datos filtrados y 801 caidas: 41 % frente al 16 %, ambos con 5,0 % de falsos positivos. No se documenta uso de RLHF, DPO ni fases de ajuste por preferencias.

## Capacidades

- Clasificacion binaria por celda de radar: estima si un eco es compatible con una caida de meteorito.
- Procesamiento de variables tabulares derivadas de barridos Doppler y reflectividad (dBZ).
- Procesamiento de recortes espacio-temporales de radar (7 rayos x 11 celdas de rango x 3 barridos) mediante CNN.
- Uso combinado de informacion Doppler (presencia y discrepancia con velocidad radial predicha).
- Inferencia en CPU sin dependencias de GPU ni ficheros pickle.
- Salida en forma de logit, facil de umbralizar o combinar con filtros posteriores.
- No soporta tool calling, agentes, vision general ni generacion de texto: es un clasificador especializado.

## Casos de uso

- Busqueda automatizada de caidas de meteoritos en archivos historicos del DWD: aplicar el modelo a todos los barridos de una red nacional para priorizar celdas candidatas antes de una inspeccion manual.
- Vigilancia operativa de redes de radar existentes: reutilizar radares meteorologicos como red de deteccion de bolidos sin sensores dedicados, filtrando primero celdas con eco y aplicando el modelo despues.
- Triaje de eventos para redes de camaras y observadores: usar los logits como puntuacion previa para decidir que eventos merecen revision humana o busqueda en grabaciones.
- Validacion de trayectorias predichas: emplear la puntuacion por celda como entrada de un pipeline que ademas compruebe la trayectoria de caida y compare con posiciones de control rotadas.
- Investigacion en astronomia observacional: evaluar tecnicas de simulacion de caidas sobre datos reales y comparar reglas fijas frente a modelos aprendidos en condiciones controladas.
- Integracion en herramientas de analisis en Python: cargar los pesos con `huggingface_hub` y `safetensors` en un entorno CPU (numpy y torch) para procesar lotes de celdas en pipelines cientificos.
- Prototipado de clasificadores hibridos arboles + CNN: el diseno sirve como referencia para problemas de deteccion de senales debiles en datos tabulares y espaciales combinados.

## Benchmarks y rendimiento

| Escenario | Metrica | KammaRadarfall | Regla fija anterior |
|---|---|---|---|
| Datos sin filtrar (730 caidas, 362 pasadas) | Deteccion a 4,4-5,5 % de falsos positivos | 30 % a 4,4 % FP | 15 % a 5,5 % FP |
| Radar a menos de 60 km | Deteccion | 57 % | 16 % |
| Datos filtrados (801 caidas) | Deteccion a 5,0 % de falsos positivos | 41 % a 5,0 % FP | 16 % a 5,0 % FP |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no es de lenguaje general.

## Requisitos de hardware

- VRAM: no disponible; la model card indica que ejecuta en CPU.
- GPU recomendadas: no disponibles; no requiere GPU.
- GPU de consumo: no aplica (inferencia en CPU con numpy, torch, safetensors y huggingface_hub).
- Opciones de despliegue: carga directa desde Python mediante `snapshot_download` y el modulo `kamma_models` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de deteccion de meteoritos sobre radar meteorologico.

## Limitaciones y advertencias

- Evaluado solo con caidas simuladas: no habia ningun evento real con datos de radar; la fuerza del eco es calculada, no medida.
- La prueba sin filtrar cubre un dia de invierno y ocho radares, por lo que la generalizacion estacional y geografica es limitada.
- El modelo puntua celdas individuales de radar; una deteccion completa exige ademas la trayectoria predicha de la caida y una comparacion con posiciones de control rotadas, busqueda que no esta incluida en el repositorio.
- Riesgo de falsos positivos y negativos derivado del umbral elegido; los porcentajes reportados dependen de ese umbral.
- Idioma: etiquetas y documentacion solo en ingles.
- Licencia CC BY 4.0 para pesos y textos, MIT para el codigo: permite uso comercial con atribucion; el credito sugiero incluir el aviso indicado en la model card.
- Desarrollado con ayuda de IA (Claude) segun declara el autor; conviene auditar el codigo antes de uso en produccion.
- Repositorio de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaRadarfall
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Datos de radar del Deutscher Wetterdienst: https://opendata.dwd.de/
