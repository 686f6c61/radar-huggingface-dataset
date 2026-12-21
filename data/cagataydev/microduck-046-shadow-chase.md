# cagataydev/microduck-046-shadow-chase

## Resumen

`microduck-046-shadow-chase` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) por el autor cagataydev, publicada en Hugging Face dentro de la colección experimental "microduck" de 100 políticas. Resuelve una tarea concreta de seguimiento visual en simulación: mantener una mancha oscura (sombra) dentro del campo de visión de un robot tipo pato mientras cambia la iluminación, a partir de una tira simulada de 81 lecturas de luz.

El modelo no es un LLM ni una red neuronal de propósito general: es una red pequeña de correcciones motoras acotadas que se aplica sobre una red congelada (`VelStand`) que genera los objetivos de articulación originales. Se exporta en formato ONNX y requiere un host acompañante (`play_host.py` y `manifest.json`) para reproducir la rutina, ya que la secuencia de comandos aporta la temporización y la intención.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de entrenamiento RL en simulación con evaluación rigurosa (96 ensayos frescos, comprobaciones de postura y límites articulares cada 5 ms) y como caso de estudio de que una mejora medida en una semilla no implica ventaja generalizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red congelada (`VelStand`) que aporta los objetivos de articulación; entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 81 lecturas de luz y ventana de extrapolación de las últimas 5 muestras) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | en (etiqueta de idioma de la ficha; el modelo no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor exportado); requiere host acompañante |

## Arquitectura y entrenamiento

La política es una red pequeña que produce correcciones motoras acotadas sobre los objetivos de articulación generados por una red `VelStand` congelada. La entrada proviene de una tira simulada de 81 lecturas de luz con ruido que contiene una mancha oscura en movimiento; el host estima el centroide de contraste y extrapola a partir de las últimas cinco muestras. La tarea se define como un proxy horizontal de mirada: orientación del cuerpo más guiñada de la cabeza, sin imágenes de cámara real.

El entrenamiento usa PPO con recompensas sobre el ángulo de la cabeza y la velocidad de seguimiento. La fuente de comandos aporta la temporización y la intención; no hay muestras de Bluetooth. El entorno es `mjlab` (simulación física) y el pipeline declarado es `robotics`.

## Capacidades

- Seguimiento de una mancha oscura simulada mediante control motor de orientación de cuerpo y cabeza.
- Resistencia a un descenso global de brillo a los 5,37 s (prueba de flicker).
- Extrapolación del centroide de contraste a partir de las últimas cinco muestras de la tira de 81 lecturas.
- Control a 50 Hz mediante generador de comandos compartido con el controlador base.
- Evaluación con comprobaciones de límites articulares y contacto con el suelo cada 5 ms.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No procesa visión real: la "mirada" es un proxy horizontal sobre lecturas de luz simuladas.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: usar la política y su host como banco de pruebas reproducible de PPO sobre una tarea de seguimiento con métricas objetivas (error de cabeza, margen articular, inclinación).
- Estudio de generalización y varianza entre semillas: el propio autor documenta que, en 96 casos, el entrenamiento ganó 0 y perdió 0 ensayos completos frente al base, lo que lo convierte en un caso útil para analizar cuándo una mejora mediana (-0,21° de error de cabeza) no se traduce en ventaja repetible.
- Validación de pipelines de simulación `mjlab`: el evaluador CAD comprueba límites articulares y contacto cada 5 ms, por lo que sirve para verificar la corrección de un entorno antes de entrenar políticas propias.
- Pruebas de robustez a perturbaciones físicas: el conjunto de estrés combina retardo motor fijo de 35 ms con multiplicadores de fricción de 0,71 y 1,29 (32/32 superados por el controlador entrenado y por el base).
- Demostración de despliegue ONNX con host: integrar el actor ONNX en un bucle de control a 50 Hz con el generador de comandos para reproducir la rutina completa (un dashboard de entrada constante no reproduce la secuencia).
- Comparación base frente a entrenado: el par de vídeos y las trazas de movimiento permiten evaluar visualmente el efecto de las correcciones motoras sobre el mismo timing y física.

## Benchmarks y rendimiento

| Metrica | Base walker | Entrenado (PPO) |
|---|---:|---:|
| Ensayos completos (96 casos frescos) | 96/96 | 96/96 |
| Comprobaciones individuales | 384/384 | 384/384 |
| Error mediano de cabeza | 6,72° | 6,53° |
| Inclinación alta o contacto no de pie | 0 | 0 |
| Ocho segundos en objetivo | 96/96 | 96/96 |
| Un segundo continuo | 96/96 | 96/96 |
| Sin pérdida de dos segundos | 96/96 | 96/96 |
| Prueba de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | 32/32 | 32/32 |

Datos adicionales: el controlador entrenado redujo el error de cabeza en 91/96 casos emparejados, con cambio mediano de -0,21° por ensayo. En los ensayos frescos, el tiempo bloqueado mediano fue de 10,00 s, la inclinación máxima de 2,3° y el margen articular mínimo de 16,24° (16,00° en la prueba de estrés). Criterio de aprobación: permanecer dentro de 10° de la mancha real al menos 8 s en total y 1 s continuo en 10 s puntuados, sin interrupciones de 2 s; falla si hay contacto no de pie, inclinación pico superior a 20° o violación de límite articular. Los casos frescos cubren 6,50–8,19 V, dos lados de inicio, tres multiplicadores de fricción y distintos retardos de actuador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el actor es una red pequeña, por lo que la huella esperada es mínima.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer reciente debería bastar para ejecutar el actor ONNX.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido tamaño del actor; no hay requisitos publicados.
- Opciones de despliegue: ejecución del actor ONNX con el host acompañante (`play_host.py`, `manifest.json`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el bucle de control opera a 50 Hz y el evaluador CAD comprueba cada 5 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-046-shadow-chase | Política RL robótica (ONNX) | no disponible | no aplica | 96/96 ensayos; error de cabeza 6,53° | no disponible | Hugging Face (18 descargas) |
| microduck-045-hot-and-cold | Política RL robótica de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-047-floor-is-lava | Política RL robótica de la misma colección | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Base walker (`VelStand` congelado) | Controlador base sin correcciones | no disponible | no aplica | 96/96 ensayos; error de cabeza 6,72° | no disponible | Incluido como referencia en la ficha |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables fuera de la colección microduck.

## Limitaciones y advertencias

- Solo simulación: no hay imágenes de cámara real ni muestras de Bluetooth; la "mirada" es un proxy horizontal (orientación de cuerpo más guiñada de cabeza).
- El actor ONNX no funciona de forma autónoma: necesita el host acompañante y la secuencia de comandos; una entrada constante de dashboard no reproduce la rutina.
- Una sola semilla no permite establecer una ventaja repetible: en los 96 casos emparejados el entrenamiento ganó 0 y perdió 0 ensayos completos frente al base.
- La mejora medida es pequeña (error mediano de cabeza de 6,72° a 6,53°, cambio mediano de -0,21° por ensayo) y se observó en 91/96 casos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Modelo experimental con 18 descargas y 0 likes; sin documentación de sesgos, alucinación o limitaciones de idioma más allá de la etiqueta `en`.
- Los resultados reportados corresponden a condiciones simuladas concretas (6,50–8,19 V, tres multiplicadores de fricción, retardos de actuador); no hay evidencia de transferencia a hardware físico.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-046-shadow-chase
- Colección microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (045 Hot and Cold): https://huggingface.co/cagataydev/microduck-045-hot-and-cold
- Política siguiente (047 Floor Is Lava): https://huggingface.co/cagataydev/microduck-047-floor-is-lava
- Vídeo principal: https://huggingface.co/cagataydev/microduck-046-shadow-chase/resolve/main/shadow.mp4
- Vídeo por capítulos: https://huggingface.co/cagataydev/microduck-046-shadow-chase/resolve/main/media/chapters.mp4
- Replay emparejado (base vs entrenado): https://huggingface.co/cagataydev/microduck-046-shadow-chase/resolve/main/paired.mp4
- Host de reproducción: https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/play_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/shadow.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/evidence/fresh-shadow-120.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/evidence/fresh-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/evidence/stress-shadow-120.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-046-shadow-chase/blob/main/evidence/stress-raw.json
