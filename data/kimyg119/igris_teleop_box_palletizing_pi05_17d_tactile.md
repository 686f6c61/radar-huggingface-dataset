# kimyg119/Igris_Teleop_Box_Palletizing_PI05_17D_Tactile

## Resumen

Igris_Teleop_Box_Palletizing_PI05_17D_Tactile es una política robótica de manipulación (vision-language-action, VLA) obtenida mediante ajuste fino supervisado de `lerobot/pi05_base` (π0.5) sobre el conjunto de datos de teleoperación `kimyg119/Igris_Teleop_Box_Palletizing`. La desarrolla el usuario de Hugging Face kimyg119 y su tarea concreta es el paletizado de cajas: apilar tres cajas con ambas manos y cargarlas en un contenedor. El modelo combina tres cámaras RGB, dos mapas de calor táctiles y un estado articular de 17 dimensiones para producir trayectorias de 16 pasos × 17 articulaciones absolutas en radianes, a 15 Hz.

La arquitectura subyacente es π0.5, que integra PaliGemma (torre visual SigLIP más un modelo de lenguaje Gemma 2B) con un "action expert" que genera acciones mediante flow matching. En este ajuste fino la parte VLM permanece congelada y solo se entrena el action expert, al que se añade un adaptador táctil ligero (2,63 M de parámetros) que convierte cada mapa de calor de sensor en un token adicional. El checkpoint publicado corresponde al paso 30.000 de 30.000, con 4.146.030.352 parámetros totales en safetensors y un repositorio de 99,5 GB.

Su relevancia es doble: por un lado, documenta con rigor metodológico (intervalos de confianza por bootstrap, ablaciones de la entrada táctil, comparación con GR00T N1.7) si la modalidad táctil aporta realmente ventaja en una tarea de paletizado; por otro, sirve como referencia reproducible de ajuste fino de π0.5 en LeRobot para robots bimanuales con cintura. El autor advierte explícitamente de que no se ha validado el rendimiento en robot real y de que todas las cifras son métricas offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (PaliGemma: SigLIP + Gemma 2B) con action expert de flow matching y adaptador táctil MLP |
| Parámetros totales | 4.146.030.352 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea es una frase fija en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA que combina la torre visual SigLIP y el modelo de lenguaje Gemma 2B de PaliGemma con un action expert entrenado por flow matching. En este ajuste fino se congela todo el bloque PaliGemma y solo se optimiza el action expert, junto con un adaptador táctil nuevo. Cada mano dispone de una MLP de dos capas (256 → 1024 → 1024) que transforma la rejilla de valores táctiles (2 manos, 8 filas, 32 columnas) en un único token; la secuencia de entrada del action expert queda como [táctil izquierda, táctil derecha, acción 1..16], de modo que los tokens de acción atienden a los táctiles. El adaptador suma 2,63 M de parámetros.

El entrenamiento se realizó en LeRobot sobre el dataset de teleoperación `kimyg119/Igris_Teleop_Box_Palletizing` durante 30.000 pasos, con la misma partición de datos, pasos, batch, semilla y fotogramas de validación que el modelo gemelo sin táctil (`kimyg119/Igris_Teleop_Box_Palletizing_PI05_17D`), de forma que la única diferencia entre ambos es el adaptador táctil. El estado articular se discretiza en 256 niveles y se inserta en el prompt junto a la instrucción (`Task: ..., State: ...;\nAction: `); internamente el modelo predice acciones relativas al estado actual y el posprocesador guardado las convierte en objetivos absolutos. La entrada táctil no llega al VLM: el preprocesador `igris_tactile_heatmap_to_grid_v1` revierte los mapas de calor viridis de 80×320 a una rejilla de valores, y solo esa rejilla entra en el adaptador. Los fotogramas de cámara se redimensionan a 256×256 (y luego a 224×224 dentro de la política); la cámara de cabeza debe ser el fotograma ojo de pez original sin márgenes negros.

## Capacidades

- Generación de trayectorias de manipulación bimanual: 16 pasos × 17 articulaciones absolutas (rad) a 15 Hz, con estado de 17 dimensiones (14 de brazos más 3 de cintura).
- Percepción visual multi-cámara: tres vistas RGB (cabeza, muñeca izquierda, muñeca derecha).
- Percepción táctil: dos mapas de calor de 80×320 con rejilla de 8×32 celdas por mano, convertidos a tokens mediante adaptador MLP.
- Condicionamiento por instrucción en lenguaje natural: la política acepta una frase de tarea, aunque en este ajuste se usó una única instrucción fija en inglés.
- Ejecución de una tarea específica de paletizado: agarrar una pila de tres cajas con ambas manos y cargarla en un contenedor.
- No soporta tool calling, function calling, razonamiento multi-paso genérico, visión general, audio ni modo de pensamiento; es una política cerrada de robot, no un modelo de propósito general.

## Casos de uso

- Paletizado de cajas en línea de envasado: la política ejecuta el ciclo completo de agarrar una pila de tres cajas y depositarla en un contenedor, usando las tres cámaras para localizar la pila y la cintura para orientar el torso; adecuada porque fue entrenada exactamente sobre esa secuencia con 17 articulaciones.
- Investigación en fusión viso-táctil: sirve como base reproducible para medir si la señal táctil mejora el control, ya que existe un gemelo idéntico sin táctil y el autor publica el código y los intervalos de confianza de la comparación.
- Ajuste fino de π0.5 en LeRobot: el repositorio documenta el pipeline completo (preprocesador táctil, posprocesador de acciones, orden de articulaciones, resolución de imágenes) y sirve de plantilla para adaptar π0.5 a otros robots bimanuales con cintura.
- Manipulación con contacto en entornos con oclusión: los mapas de calor táctiles aportan información cuando las cámaras no ven la zona de agarre, lo que resulta útil en tareas de carga donde las manos quedan tapadas por la caja.
- Evaluación offline de políticas VLA: los checkpoints por paso (15.000 a 30.000) permiten estudiar la evolución de la pérdida de validación y del MAE en bucle abierto, útil para calibrar protocolos de selección de checkpoint.
- Docencia y divulgación sobre VLA: el modelo y su model card, con tablas de ablación y comparación con GR00T N1.7, constituyen un caso de estudio concreto de cómo se valida (y se cuestiona) una modalidad sensorial adicional.
- Prototipado de control bimanual con cintura: el orden de las 17 articulaciones y la conversión entre acciones relativas y absolutas están documentados, lo que facilita integrar la política en un stack de control propio.

## Benchmarks y rendimiento

Métricas offline publicadas por el autor (no hay validación en robot real). La pérdida de validación se calcula sobre 2.048 fotogramas de 21 episodios de validación con semilla de ruido y tiempo fija; el MAE en bucle abierto se mide sobre 512 fotogramas generando chunks de 16 pasos con 10 pasos de denoising.

| Paso | Pérdida de validación | MAE bucle abierto (rad) | Brazo izq. | Brazo der. | Cintura | MAE con táctil a cero |
|---:|---:|---:|---:|---:|---:|---:|
| 15.000 | 0,0659 | 0,0177 | 0,0208 | 0,0188 | 0,0079 | 0,0178 |
| 18.000 | 0,0715 | 0,0175 | 0,0207 | 0,0185 | 0,0075 | 0,0177 |
| 20.000 | 0,0752 | 0,0173 | 0,0204 | 0,0185 | 0,0074 | 0,0176 |
| 25.000 | 0,0829 | 0,0171 | 0,0202 | 0,0182 | 0,0073 | 0,0173 |
| 28.000 | 0,0843 | 0,0171 | 0,0200 | 0,0183 | 0,0073 | 0,0172 |
| 30.000 | 0,0867 | 0,0170 | 0,0201 | 0,0182 | 0,0074 | 0,0172 |

Comparación de los cuatro modelos sobre 2.746 fotogramas de los mismos 21 episodios de validación (intervalos de confianza al 95 % por bootstrap a nivel de episodio):

| Modelo | MAE bucle abierto (rad) | IC 95 % | Brazo izq. | Brazo der. | Cintura |
|---|---:|---|---:|---:|---:|
| GR00T N1.7 | 0,01617 | 0,01416 – 0,01844 | 0,01879 | 0,01751 | 0,00693 |
| GR00T N1.7 + táctil | 0,01594 | 0,01393 – 0,01824 | 0,01860 | 0,01715 | 0,00692 |
| π0.5 | 0,01645 | 0,01439 – 0,01874 | 0,01929 | 0,01778 | 0,00672 |
| π0.5 + táctil (este modelo) | 0,01687 | 0,01462 – 0,01934 | 0,01990 | 0,01811 | 0,00691 |

Ablación de la entrada táctil en este modelo (mismos fotogramas y mismo ruido):

| Condición | MAE bucle abierto (rad) |
|---|---:|
| Táctil registrado | 0,01687 |
| Táctil a cero | 0,01711 |
| Táctil de otro fotograma | 0,01708 |

Lectura de los resultados: π0.5 y GR00T N1.7 sin táctil no se distinguen en este indicador (+0,00028 rad, IC 95 % de −0,00034 a +0,00102). El modelo con táctil queda +0,00042 rad por encima de π0.5 sin táctil (IC 95 % de +0,00001 a +0,00083, en torno al 2,5 %), aunque en 9 de los 21 episodios es mejor; el autor concluye que no puede afirmarse que el adaptador táctil empeore el error. Poner el táctil a cero desplaza la salida 0,0035 rad de media (frente a 0,0060 rad al resamplear el ruido de denoising), y en fotogramas con variación táctil alta el error sube +0,00125 rad (IC 95 % de +0,00050 a +0,00208): el modelo usa la señal táctil, pero no logra con ella un error menor que el modelo sin táctil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.146 M de parámetros, en precisión completa (fp32) se necesitan del orden de 16,6 GB solo para pesos; en bf16, unos 8,3 GB; en cuantización de 8 bits, unos 4,1 GB. A ello hay que sumar el coste de activaciones y de las tres cámaras RGB más los dos mapas de calor.
- GPU recomendadas: para servicio en bf16, una GPU de 24 GB o más (RTX 4090, L40S, A100 40 GB, H100); para cuantización de 8 bits, GPU de 12-16 GB podrían ser suficientes en teoría, aunque no hay datos publicados de este modelo concreto.
- Cabe en GPU de consumo: probablemente sí en bf16 con 24 GB (RTX 3090, RTX 4090), y en 8 bits en tarjetas de 12-16 GB; no hay mediciones publicadas.
- Opciones de despliegue: la librería indicada es LeRobot, que es la vía natural (carga del checkpoint y del preprocesador/posprocesador guardados). No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para esta política; al ser un VLA con action expert y flow matching, el despliegue pasa por el runtime de LeRobot y el bucle de control del robot.
- Latencia y throughput: no disponibles. La política genera chunks de 16 pasos a 15 Hz (unos 1,07 s de trayectoria por inferencia) con 10 pasos de denoising en la evaluación offline, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE bucle abierto (rad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 + táctil (este modelo) | 4.146 M | no disponible | 0,01687 | gemma | Hugging Face, 22 descargas |
| π0.5 sin táctil (`..._PI05_17D`) | no disponible | no disponible | 0,01645 | gemma (presumible) | Hugging Face |
| GR00T N1.7 | no disponible | no disponible | 0,01617 | no disponible | Hugging Face |
| GR00T N1.7 + táctil | no disponible | no disponible | 0,01594 | no disponible | Hugging Face |

Las cifras de MAE son comparables entre sí (mismos fotogramas, aunque GR00T usa 4 pasos de denoising y π0.5 usa 10). No se dispone de parámetros ni contexto de los modelos GR00T en la información proporcionada.

## Limitaciones y advertencias

- No validado en robot real: todas las métricas son offline y el autor lo indica explícitamente.
- La ventaja del táctil no se ha demostrado: en el indicador global el modelo con táctil es ligeramente peor que sin táctil, y la diferencia está en el límite de la significación estadística.
- Entrenado con una única instrucción fija en inglés; no se ha evaluado su generalización a otras órdenes o tareas.
- Tarea y morfología muy específicas: paletizado de una pila de tres cajas con un robot bimanual de 17 articulaciones; no es reutilizable directamente en otros robots o tareas sin reentrenamiento.
- Dependencia estricta del preprocesado: la cámara de cabeza debe ser el fotograma ojo de pez sin márgenes negros, las imágenes se redimensionan sin respetar el aspecto y los mapas de calor táctiles deben seguir el formato viridis de 80×320 con la rejilla de 8×32 celdas.
- Los episodios grabados con sensor de 12×32 (78 episodios) solo aportan las 8 primeras filas al mapa de calor, lo que introduce una heterogeneidad en los datos de entrenamiento.
- La pérdida de validación empeora a partir del paso 5.000 (mínimo 0,0532) mientras el MAE sigue bajando; el checkpoint elegido (30.000) es el mejor en MAE, no en pérdida, lo que sugiere sobreajuste en la métrica de pérdida.
- Licencia "gemma": conviene revisar los términos de la licencia Gemma antes de un uso comercial, ya que impone condiciones de uso aceptable y obligaciones de atribución.
- Riesgo de alucinación de acciones: como toda política generativa, puede producir trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento; requiere supervisión y paradas de seguridad en producción.
- Solo hay una semilla de entrenamiento por modelo, por lo que la variabilidad entre semillas no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_PI05_17D_Tactile
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de teleoperación: https://huggingface.co/datasets/kimyg119/Igris_Teleop_Box_Palletizing
- Modelo gemelo sin táctil: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_PI05_17D
- Modelo GR00T N1.7 equivalente: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D
- Código de comparación: rama `main` del repositorio, carpeta `comparison/`
