# binhpham/gemma-4-26B-A4B-abc-code-as-policy

## Resumen

Gemma-4-26B-A4B-abc-code-as-policy es un ajuste fino de `google/gemma-4-26B-A4B-it` orientado a control robótico mediante generación de código. El modelo desarrollado por binhpham maneja los dos brazos del simulador ABC-Sim sobre MuJoCo escribiendo celdas de Python contra un SDK reducido: leer una cámara, consultar el estado del robot, mover un brazo, abrir o cerrar una pinza y llamar a `done()`. En cada turno recibe una imagen cenital de la mesa, el estado del robot y una instrucción en lenguaje natural, y responde con un plan breve y una celda ejecutable; después observa la salida y las nuevas imágenes y genera la siguiente celda.

El checkpoint presentado es el resultado de tres etapas de post-entrenamiento con el framework Halo: un SFT inicial (`one-3980`), un GRPO ambiental sobre el simulador (`long12`, paso 70) y un segundo SFT sobre las propias victorias del modelo (`selfwin`, paso 1486). Las tres etapas están fusionadas en los pesos base porque vLLM no puede cargar el LoRA experto de Halo como adaptador, de modo que este repositorio contiene los pesos listos para servir.

Es relevante porque demuestra que un modelo multimodal de 25.800 millones de parámetros totales puede aprender una política de control robótico de ciclo cerrado sin marcadores visuales, sin ayudas externas de localización de la pinza y sin señal de éxito en tiempo de inferencia: el modelo debe verificar el resultado con sus propios ojos y decidir cuándo terminar. La tasa de éxito media en la evaluación juzgada sube del 5,33 % del modelo base al 61,83 % en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), variante MoE con 26B totales y 4B activos segun el nombre del modelo base; no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | no disponible con precision (el identificador A4B sugiere ~4B activos, sin confirmar en la model card) |
| Longitud de contexto | 24.576 tokens usados como `max_length` en el SFT; limite maximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con enlace a la licencia de Gemma 4 de Google |
| Formato de pesos | safetensors (transformers); tamano del repo 51,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un transformer multimodal de tipo image-text-to-text con mezcla de expertos. El post-entrenamiento se realizo en tres fases con Halo:

- **Etapa 1, SFT (`one-3980`).** Datos del config `sft` del dataset `binhpham/abc-code-as-policy`: 31.838 filas de entrenamiento y 1.721 de validacion, generadas integramente por un profesor scriptado en el simulador, sin filas producidas por modelos. LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion mas el LoRA experto nativo de Halo, learning rate 1e-4 con schedule coseno, 8 filas por paso de optimizador, una epoca (3.980 pasos), `max_length` 24.576, ZeRO-3 sobre 4 H100 de 80 GB y semilla 0.
- **Etapa 2, GRPO (`long12`, paso 70).** GRPO ambiental de Halo en el entorno `abc_code` partiendo de `one-3980`: LoRA de rango 64 y alpha 128 sobre q/k/v/o, perdida DAPO con beta 0, grupos de 8, 96 episodios por paso sobre 8 H100 (6 rangos de entrenamiento y 2 servidores de rollout), temperatura de muestreo 1.0, learning rate 3e-6 con 10 pasos de calentamiento y schedule coseno sobre un horizonte de 90 pasos, detenido en el 70. Los episodios terminaban solo por `done()` del modelo, por un tope silencioso de 12 turnos o por el presupuesto fisico; la recompensa es la medida de exito propia de la tarea, leida tras estabilizarse la escena. Se excluyeron de la perdida las filas de turno de mas de 18.000 tokens (pasos 1-5) y de mas de 15.500 tokens (pasos 6-70).
- **Etapa 3, SFT sobre victorias propias (`selfwin`, paso 1486).** El modelo de la etapa 2 jugo 18.926 episodios en modo despliegue (solo `done()`, tope silencioso de 20 turnos o presupuesto fisico) sobre escenas no usadas por evaluaciones, episodios del profesor ni pasos de GRPO. De los 10.489 episodios que terminaron con `done()` correcto se conservaron los 8.340 con un numero de turnos igual o inferior a la mediana de una victoria en su nivel, mezclados con 4.170 filas de datos del profesor de la etapa 1. LoRA nuevo de rango 32 sobre el modelo fusionado de la etapa 2, learning rate 5e-5, una epoca (1.486 pasos) sobre 4 H100 de 80 GB.

Las tres etapas estan fusionadas en los pesos publicados. El modelo opera sin marcadores en los dedos, sin ayudante que informe de la posicion de la pinza en la imagen, sin contador de turnos y sin ninguna senal externa de exito.

## Capacidades

- Generacion de codigo Python ejecutable contra un SDK robotico reducido (camara, estado del robot, movimiento de brazo, apertura y cierre de pinza, `done()`).
- Razonamiento multimodal: interpreta imagenes cenitales de una mesa junto con el estado numerico del robot.
- Planificacion de multiples pasos en bucle cerrado: escribe un plan breve, ejecuta una celda, observa el resultado impreso y las nuevas imagenes, y decide el siguiente paso.
- Autoevaluacion visual: comprueba por si mismo si la tarea se ha completado y decide cuando llamar a `done()`.
- Control de dos brazos roboticos en el simulador ABC-Sim sobre MuJoCo.
- Manejo de tareas de manipulacion: alcanzar objetos, tocar, agarrar y levantar, y tareas completas compuestas.
- Conversacion multiturno con historial de observaciones (pipeline `image-text-to-text`, tag `conversational`).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicionales: no disponible; solo se confirma la entrada image-text-to-text.

## Casos de uso

- **Investigacion en code-as-policy para robotica:** usar el modelo como referencia de politica que escribe codigo en lugar de emitir acciones continuas, comparando su tasa de exito del 61,83 % con la del modelo base (5,33 %) en el mismo banco de evaluacion.
- **Manipulacion de objetos en simulador MuJoCo:** desplegar el modelo sobre ABC-Sim para tareas de recogida y levantamiento de objetos; en modo despliegue con tope de 20 turnos alcanza 0,660 de exito en los 100 items fijos de la evaluacion.
- **Generacion de datos sinteticos de robotica:** ejecutar el modelo en bucle sobre escenas nuevas para producir episodios etiquetados con exito o fracaso, reutilizables como datos de entrenamiento para otras politicas.
- **Prototipado rapido de tareas nuevas:** definir una instruccion en lenguaje natural ("coge la botella mas lejana y sujetala en el aire") y un evaluador de exito, y medir la tasa de exito del modelo sin reentrenar.
- **Evaluacion de frameworks de RL ambiental:** emplear el checkpoint como punto de partida para reproducir el pipeline de Halo (SFT, GRPO y selfwin) y validar mejoras sobre el mismo banco de 600 items con intervalos de confianza pareados.
- **Benchmark de modelos multimodales en control:** usar las filas fijas de tarea en modo despliegue (reach, reach_above, touch, grasp_lift y tareas completas) como prueba estandar para comparar modelos de vision-lenguaje en control de brazos.
- **Docencia y demostraciones:** ilustrar como un modelo de lenguaje multimodal traduce instrucciones en lenguaje natural a codigo de control verificable en un simulador reproducible con MuJoCo.

## Benchmarks y rendimiento

Evaluacion juzgada (metrica de la competicion): 200 items de tipo reach por semilla (los mismos 100 items fijos mas 50 de evaluacion nuevos y 50 reservados nuevos extraidos de la semilla), tope silencioso de 20 turnos, el episodio termina cuando la tarea pasa, temperatura 0.7, una muestra por item; semillas 1, 2 y 3.

| Modelo | Semilla 1 | Semilla 2 | Semilla 3 | Media |
|---|---|---|---|---|
| Modelo base | 0.070 | 0.035 | 0.055 | 0.0533 |
| Tras SFT (`one-3980`) | 0.570 | 0.515 | 0.480 | 0.5217 |
| Tras GRPO (`long12`, paso 70) | 0.595 | 0.535 | 0.565 | 0.5650 |
| Este checkpoint (`selfwin`, paso 1486) | 0.630 | 0.625 | 0.600 | 0.6183 |

Desglose por subconjunto (media de semillas):

| Modelo | Fijos 100 | Evaluacion nuevos 50 | Reservados nuevos 50 |
|---|---|---|---|
| Modelo base | 0.057 | 0.047 | 0.053 |
| Tras SFT | 0.563 | 0.520 | 0.440 |
| Tras GRPO | 0.647 | 0.473 | 0.493 |
| Este checkpoint | 0.660 | 0.593 | 0.560 |

Comparaciones pareadas sobre los mismos 600 items (intervalos del 95 %): este checkpoint menos el base +0.565 (+0.525 a +0.605), y en los reservados nuevos +0.507 (+0.420 a +0.587). SFT menos base +0.468 (+0.427 a +0.512). GRPO menos SFT +0.043 (+0.002 a +0.088), concentrado en los 100 items fijos (+0.083, +0.020 a +0.150); en los items nuevos el cambio del GRPO incluye el cero. Este checkpoint menos GRPO +0.053 (+0.017 a +0.092): fijos +0.013 (-0.040 a +0.067), evaluacion nuevos +0.120 (+0.047 a +0.200), reservados nuevos +0.067 (-0.013 a +0.147).

Filas fijas de tarea en modo despliegue (8 muestras por fila, pareadas por fila); medidas para la etapa GRPO, aun no para este checkpoint:

| Nivel (filas) | Tras SFT | Tras GRPO | Diferencia, intervalo 95 % |
|---|---|---|---|
| reach (50) | 0.593 | 0.647 | +0.055 (+0.005 a +0.102) |
| reach_above (50) | 0.652 | 0.632 | -0.020 (-0.077 a +0.035) |
| touch (17) | 0.706 | 0.750 | +0.044 (-0.088 a +0.162) |
| grasp_lift (15) | 0.317 | 0.425 | +0.108 (+0.008 a +0.217) |
| tareas completas (42) | 0.116 | 0.155 | +0.039 (+0.006 a +0.077) |

El modelo base no se ejecuto en las filas fijas de tarea.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el repo safetensors ocupa 51,6 GB, lo que en precision nativa requiere al menos 2 GPU de 80 GB o una GPU con mas de 52 GB de memoria libre; en cuantizacion de 8 bits se estima alrededor de 26 GB y en 4 bits alrededor de 13-15 GB (estimaciones, no confirmadas en la model card).
- **GPU recomendadas:** el entrenamiento se realizo sobre 4 H100 de 80 GB (SFT y selfwin) y 8 H100 de 80 GB (GRPO con 6 rangos de entrenamiento y 2 servidores de rollout). Para inferencia se recomienda A100 80 GB, H100 80 GB o H200.
- **Consumer GPU:** en cuantizacion de 4 bits podria caber en una RTX 4090 de 24 GB, aunque con margen ajustado; en precision nativa no cabe en ninguna GPU de consumo.
- **Opciones de despliegue:** vLLM es el servidor previsto (los pesos se publican fusionados precisamente porque vLLM no carga el LoRA experto de Halo como adaptador). La libreria indicada es transformers; llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en evaluacion juzgada (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-abc-code-as-policy (este) | 25.800 M totales | 24.576 tokens usados en SFT | 0.6183 | Apache 2.0 | Hugging Face |
| Gemma-4-26B-A4B-it (base) | 25.800 M totales | no disponible | 0.0533 | Apache 2.0 | Hugging Face (Google) |
| `one-3980` (SFT intermedio) | 25.800 M totales | 24.576 | 0.5217 | Apache 2.0 | no publicado como checkpoint independiente |
| `long12` paso 70 (GRPO intermedio) | 25.800 M totales | 24.576 | 0.5650 | Apache 2.0 | no publicado como checkpoint independiente |

No se dispone de datos de otros modelos de code-as-policy comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Dominio restringido:** el modelo esta entrenado exclusivamente para el simulador ABC-Sim sobre MuJoCo y su SDK robotico concreto; no hay evidencia de transferencia a robots fisicos ni a otros simuladores.
- **Riesgo de alucinacion:** puede generar celdas de codigo con llamadas invalidas al SDK o planes que no corresponden a lo que observa en la imagen; la tasa de exito del 61,83 % implica que cerca del 38 % de los episodios falla.
- **Sesgos conocidos:** no documentados en la informacion disponible.
- **Limitacion de idioma:** los idiomas soportados no estan declarados; las instrucciones del entrenamiento estan en ingles.
- **Contexto y turnos:** el SFT uso `max_length` 24.576 y el despliegue aplica un tope silencioso de 20 turnos; tareas que requieran mas turnos o contextos mayores no estan cubiertas.
- **Licencia:** Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma 4 para uso comercial, ya que la model card solo enlaza la licencia sin resumir sus restricciones.
- **Madurez del artefacto:** el repositorio tiene 0 descargas y 0 likes, se creo el 2026-12-10 y se actualizo el 2026-12-11; es un checkpoint de competicion, no un modelo validado en produccion.
- **Resultados parciales:** las filas fijas de tarea en modo despliegue se midieron para la etapa GRPO, no para este checkpoint; las mejoras del GRPO sobre SFT en items nuevos incluyen el cero en su intervalo de confianza.
- **Despliegue:** requiere servir los pesos fusionados; no se puede cargar el LoRA experto de Halo como adaptador en vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binhpham/gemma-4-26B-A4B-abc-code-as-policy
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/binhpham/abc-code-as-policy
- Framework Halo (original): https://github.com/whitecircle/halo
- Fork de Halo con el codigo de la submission: https://github.com/pham-tuan-binh/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
