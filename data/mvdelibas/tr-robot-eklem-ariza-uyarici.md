# mvdelibas/tr-robot-eklem-ariza-uyarici

## Resumen

El TR Robot Eklem Arıza Uyarıcısı es un modelo pequeno de deteccion de fallos en articulaciones y motores de brazos roboticos SO-100 y SO-101, desarrollado por mvdelibas y publicado con licencia Apache-2.0. Toma como entrada las posiciones medidas (`observation.state`) y los comandos (`action`) de las 6 articulaciones del brazo a 30 fps, en formato LeRobot, y emite alertas en turco indicando el tipo de fallo (atasco, sensor congelado, motor debil, colision, caida de objeto) y la articulacion afectada.

Con aproximadamente 46.605 parametros, el modelo es extremadamente ligero: no requiere GPU ni camara, y procesa 5 minutos de grabacion en unos 0,02 segundos en un portatil. Su arquitectura es una red convolucional causal (TCN) de 6 capas que solo mira al pasado, lo que permite usarlo en tiempo real mientras el robot opera.

Su relevancia radica en que aborda un problema practico poco cubierto: en brazos roboticos de bajo coste, los servos se debilitan al calentarse, los engranajes se atascan y las lecturas de posicion se congelan cuando un cable se afloja, fallos que a menudo se detectan tarde, cuando el dataset ya esta corrompido. El modelo fue entrenado con datos reales de 185 personas (26.827 episodios, 116 horas) a los que se anadieron fallos artificiales por software, y aun no ha sido validado con grabaciones de fallos reales de motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN causal de 6 capas (convolucion temporal dilatada) |
| Parametros totales | 46.605 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana causal sobre series temporales; sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional temporal causal (TCN) de 6 capas con convoluciones dilatadas, disenada para procesar series temporales de 12 canales (6 posiciones medidas + 6 comandos) a 30 fps. En cada paso temporal produce dos salidas: una clasificacion de 7 clases (estado sano mas 6 tipos de fallo) y una segunda salida de 6 dimensiones para identificar la articulacion afectada. Se entreno durante 25.000 pasos con una unica semilla, sin mezclar datos de simulacion.

Los datos de entrenamiento provienen de 299 datasets LeRobot publicos de SO-100/SO-101 con licencias Apache-2.0 y MIT, de los que solo se usaron las senales de articulaciones (sin video). Tras filtrar registros con unidades ambiguas, copias donde la posicion iguala al comando, senales con saltos o congeladas y registros similares a BotFails, quedaron 26.827 episodios de 185 personas (116 horas), divididos por persona en 123 de entrenamiento (82 h), 30 de validacion (17 h) y 32 de test (17 h). Durante el entrenamiento se anaden fallos artificiales a las grabaciones sanas (solo se modifica la posicion, no el comando), con patrones de holgura de engranaje, resolucion de codificador y latencia de servo, aunque no son copia exacta de fallos reales. La lista de fuentes y licencias esta en `kaynaklar.json`.

## Capacidades

- Deteccion de anomalias en series temporales de articulaciones roboticas (posicion medida frente a comando).
- Clasificacion de 6 tipos de fallo: atasco, sensor congelado, motor debil, colision/contacto con obstaculo, caida de objeto y agarre vacio (esta ultima no fiable).
- Identificacion de la articulacion afectada entre las 6 del brazo SO-100/SO-101 (hombro giro, hombro elevacion, codo, muneca giro, muneca rotacion, pinza).
- Procesamiento causal en tiempo real: solo usa informacion pasada, apto para monitorizacion en vivo.
- Salida de alertas con marca de tiempo, tipo y articulacion en turco.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion en vivo de brazos SO-100/SO-101: el modelo consume el flujo de `observation.state` y `action` a 30 fps y emite alertas cuando detecta atasco o motor debil, gracias a su naturaleza causal y a su coste computacional minimo (sin GPU).
- Control de calidad de datasets de robotica: antes de entrenar politicas con datos LeRobot, se pasa cada episodio por el modelo para descartar grabaciones con sensores congelados o articulaciones atascadas que corromperian el entrenamiento.
- Teleoperacion remota: un operador que controla un brazo a distancia recibe avisos de colision o caida de objeto en tiempo real, con la articulacion concreta afectada.
- Mantenimiento preventivo: al registrar la frecuencia de alertas de motor debil por articulacion a lo largo de sesiones, se puede planificar la sustitucion de servos antes de que fallen.
- Analisis post-sesion de grabaciones: el script `ariza_uyarici.py` procesa un fichero parquet completo en milisegundos y devuelve la lista de alertas con numero de frame, segundo, tipo y articulacion.
- Integracion en pipelines de datos: la API Python (`yukle`, `parquet_oku`, `olasilik`, `uyarilar`) permite incorporar la deteccion como paso de validacion en un pipeline de recogida o curacion de datos.
- Educacion e investigacion en robotica de bajo coste: sirve como ejemplo reproducible de deteccion de fallos en series temporales con un modelo de menos de 50.000 parametros entrenado solo con CPU.

## Benchmarks y rendimiento

Resultados en test con 32 personas no vistas (12 horas de grabacion sana mas fallos artificiales), ajuste por defecto `--seviye 5`:

| Metrica | Valor |
|---|---|
| Falsas alarmas en grabacion sana | 0,67 por hora |
| Deteccion media (en 3 s) | 95,3 % |
| Atasco | 97,5 % |
| Sensor congelado | 91,2 % |
| Motor debil | 96,3 % |
| Colision / contacto con obstaculo | 92,5 % |
| Caida de objeto | 98,8 % |

Otros ajustes: `--seviye 1` da 0,08 falsas alarmas/hora y 86,3 % de deteccion; `--seviye 2` da 0,25 falsas alarmas/hora y 94,3 % de deteccion. Como referencia, reglas escritas a mano sobre los mismos datos de test produjeron 533 falsas alarmas por hora; la primera version del modelo, entrenada solo con simulacion, dio 282-494 falsas alarmas/hora en grabaciones reales y no se publico.

En el dataset BotFails (fallos reales etiquetados de SO-100, solo test):

| Metrica | Valor |
|---|---|
| Falsas alarmas en grabaciones sanas (2,15 h) | 2,3 por hora |
| Intervalos de fallo etiquetados detectados | 2 de 129 |

La baja deteccion en BotFails es esperable: la mayoria de etiquetas corresponden a errores de tarea o eventos visibles por camara, que el modelo no puede ver porque solo usa posiciones y comandos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (46.605 parametros) cabe en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no necesita GPU; funciona en el procesador de un portatil.
- Cabe en GPU consumer: si, en cualquier GPU consumer o incluso sin GPU.
- Opciones de despliegue: script Python con `torch`, `safetensors`, `pandas` y `pyarrow`; API Python (`ariza_uyarici.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 5 minutos de grabacion se procesan en aproximadamente 0,02 segundos en un portatil.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. El propio autor aporta como referencia las reglas heuristicas escritas a mano (533 falsas alarmas/hora frente a 0,67 del modelo) y una version previa entrenada solo con simulacion (282-494 falsas alarmas/hora), pero no se conocen otros modelos publicos de deteccion de fallos especificos para SO-100/SO-101 con los que comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- No ha sido validado con grabaciones de fallos reales de motor: el entrenamiento y la evaluacion usan fallos artificiales anadidos por software sobre grabaciones sanas.
- Solo entrenado con registros SO-100/SO-101; otros brazos con distinto numero de articulaciones, unidades o latencias requieren reentrenamiento.
- No ve camara: no detecta errores de tarea (coger el objeto equivocado, no encontrar el objeto) ni eventos visuales como objetos extranos en la escena.
- La clase `bos_kavrama` (agarre vacio) existe en la salida pero no se entreno con grabaciones reales; en registros reales la pinza cerrandose vacia suele ser intencionada y no se distingue de la articulacion. No es fiable.
- La estimacion de articulacion no se midio por separado; la precision de tipo es ligeramente inferior a la tasa de deteccion de la tabla de test (hay casos detectados con tipo incorrecto).
- Las falsas alarmas no se distribuyen de forma uniforme entre personas: 28 de 32 no tuvieron ninguna, pero 2 tuvieron 15-19 por hora. Instalaciones con robot o calibracion muy distintos pueden disparar las falsas alarmas; conviene probar primero con grabaciones sanas propias.
- No debe usarse como unico mecanismo de seguridad: no sustituye a paradas de emergencia ni a protecciones de hardware como limites de corriente.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos de los datasets de origen listados en `kaynaklar.json`.
- El modelo esta orientado a series temporales de robotica; no es un modelo de lenguaje y no debe emplearse para generacion de texto ni tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/mvdelibas/tr-robot-eklem-ariza-uyarici
- Dataset BotFails: https://huggingface.co/datasets/kantine/BotFails
