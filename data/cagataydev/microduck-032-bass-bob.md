# cagataydev/microduck-032-bass-bob

## Resumen

`microduck-032-bass-bob` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) y publicada por el usuario `cagataydev` dentro de la colección MicroDuck, un conjunto de 100 políticas experimentales para un robot tipo pato simulado en mjlab (entorno de simulación basado en MuJoCo). La política ejecuta una rutina coreográfica de 12 segundos llamada "Bass Bob", en la que el robot mueve la cabeza al ritmo de una pista de bajo sintética con tres cambios de nivel, sincronizando el cabeceo con la envolvente del componente de 100 Hz de la señal.

Técnicamente no es un modelo de lenguaje, sino una red neuronal pequeña exportada en ONNX que genera correcciones motoras acotadas sobre las consignas articulares de una red congelada denominada VelStand (un controlador de marcha base). El entrenamiento se realiza con mjlab PPO sobre 1.024 mundos paralelos, 128 actualizaciones y un rollout de 32 pasos, con semilla 310123. El resultado se evalúa en 96 ensayos físicos aleatorizados (tensiones de 6,50–8,19 V, dos lados de arranque, tres multiplicadores de fricción y retardos de actuador variables), con una correlación de nivel de 0,999 y una inclinación máxima de 4,1°.

Su relevancia es acotada: se trata de un artefacto experimental de simulación, sin datos de licencia declarados, con 27 descargas y 0 likes, pensado para reproducir una animación concreta y no para uso general. Es útil como ejemplo reproducible de entrenamiento RL de bajo coste sobre un controlador base congelado y de evaluación rigurosa de rutinas rítmicas en simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre un controlador base congelado (VelStand); no es un transformer ni un LLM |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; bucle de control a 50 Hz con medición cada 20 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta de metadatos; no aplica a un modelo de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Entorno de simulación | mjlab (MuJoCo) |
| Método de entrenamiento | PPO (mjlab PPO) |
| Duración de la rutina | 12 segundos |
| Frecuencia de consigna | 50 Hz (generador de comandos) |
| Evaluador físico | CAD evaluator a 5 ms (límites articulares y contacto con el suelo) |

## Arquitectura y entrenamiento

La política no es un modelo generativo: es una red pequeña que produce correcciones motoras acotadas sobre las consignas articulares originales proporcionadas por una red VelStand congelada. El flujo de control funciona así: una fuente de comandos suministra el tempo y la intención; cada 20 ms el reproductor mide el componente de 100 Hz de una pista sintética y suaviza los últimos siete niveles; la envolvente resultante define los objetivos de pitch de cabeza, cuello y desplazamiento vertical. La recompensa pondera posición y velocidad del pitch. No hay muestras de Bluetooth ni estimación de tempo en vivo: el tempo se proporciona externamente.

El entrenamiento se realizó con mjlab PPO sobre 1.024 mundos paralelos, 128 actualizaciones de PPO, rollout de 32 pasos y semilla 310123. El ONNX exportado requiere el host acompañante (`stage_host.py`) y la secuencia de comandos para reproducir la rutina completa; una entrada constante de dashboard no reproduce la película. La evaluación compara el actor entrenado con el walker base en los mismos 96 casos: ambos pasan 96/96 ensayos completos y 672/672 comprobaciones individuales, con error mediano de cabeza de 8,08° (entrenado) frente a 8,82° (base). El autor indica explícitamente que una sola semilla no establece una ventaja repetible, ya que el entrenamiento ganó 0 y perdió 0 ensayos respecto al base.

## Capacidades

- Ejecución de una rutina coreográfica rítmica de 12 segundos ("Bass Bob") con tres cambios de nivel de bajo.
- Sincronización de pitch de cabeza, cuello y desplazamiento vertical con la envolvente de nivel de la pista (componente de 100 Hz, suavizado de 7 muestras).
- Generación de correcciones motoras acotadas sobre consignas de un controlador base congelado (VelStand).
- Operación en bucle de control a 50 Hz con medición de señal cada 20 ms.
- Ejecución en simulación mjlab/MuJoCo; no hay capacidades de visión, audio, lenguaje, tool calling ni razonamiento multi-paso.
- No soporta agentes, function calling ni capacidades multilingües (las etiquetas de idioma son metadatos).
- Requiere el host acompañante (`stage_host.py`) para reproducir la rutina; el ONNX aislado no es autosuficiente.

## Casos de uso

- Reproducción de coreografías rítmicas en simulación: el modelo ejecuta la rutina "Bass Bob" sincronizada con la pista sintética, útil para validar pipelines de animación procedimental en robots simulados.
- Evaluación de controladores base: sirve como banco de pruebas para medir si una red de correcciones mejora o iguala a un walker base (VelStand) en tareas de seguimiento de consignas.
- Investigación en RL de bajo coste: ejemplo reproducible de PPO con 1.024 mundos paralelos y 128 actualizaciones sobre un controlador congelado, útil para estudiar estabilidad y varianza entre semillas.
- Validación de robustez física: los ensayos con tensiones de 6,50–8,19 V, tres multiplicadores de fricción y retardos de actuador de 35 ms permiten probar políticas bajo condiciones variables.
- Integración en pipelines de simulación a robot real (sim-to-real exploratorio): el ONNX exportado y el host de comandos pueden servir de base para portar la rutina a hardware, aunque el autor solo valida simulación.
- Docencia y demostraciones: la rutina de 12 segundos con vídeos comparativos (base vs. entrenado) es un material didáctico claro sobre entrenamiento RL y criterios de evaluación física.
- Benchmarking de evaluadores: el conjunto de 96 ensayos frescos y 32 ensayos de estrés (retardo de 35 ms, fricción 0,71 y 1,29) sirve para comparar evaluadores CAD a 5 ms.

## Benchmarks y rendimiento

| Métrica | Actor entrenado | Walker base |
|---|---|---|
| Ensayos completos (96 casos) | 96/96 | 96/96 |
| Comprobaciones individuales | 672/672 | 672/672 |
| Error mediano de cabeza (RMS tras alineación de 100 ms) | 8,08° | 8,82° |
| Inclinación alta o contacto no podálico | 0 | 0 |
| Correlación de nivel (mediana sobre ensayos frescos) | 0,999 | no disponible |
| Inclinación máxima | 4,1° | no disponible |
| Margen articular mínimo | 15,99° | no disponible |
| Ensayos de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | 32/32 | 32/32 |
| Margen articular mínimo en estrés | 15,93° | no disponible |
| Banderas de inclinación alta o contacto en estrés | 0 | no disponible |

Criterios de aprobación de la rutina: ajuste sinusoidal al pitch registrado en cada ventana activa, con cambios con signo superiores a 0,008 rad, amplitud de pico superior a 0,08 rad, correlación mínima de 0,85 con los cuatro niveles de entrada, consistencia de fase mínima de 0,73 y rango de pitch en el intervalo silencioso inferior a 0,07 rad. Un ensayo falla si hay contacto no podálico, inclinación máxima superior a 20° o violación de límite articular; en rutinas estacionarias se exige además un desplazamiento planar máximo de 40 mm desde la posición asentada. El autor señala que el entrenamiento no mostró ventaja repetible sobre el base con una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una red pequeña exportada en ONNX y el repositorio ocupa 0,0 GB según metadatos, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; al ser una política pequeña en ONNX, puede ejecutarse en CPU o en cualquier GPU consumer, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto, aunque no se especifican requisitos.
- Opciones de despliegue: ONNX Runtime con el host acompañante (`stage_host.py`); el entorno de simulación es mjlab/MuJoCo.
- Latencia y throughput estimados: no disponible; el bucle de control opera a 50 Hz con medición cada 20 ms, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-032-bass-bob | Política RL de control robótico (ONNX) | no disponible | no aplica | 96/96 ensayos, correlación 0,999 | no disponible | Hugging Face, 27 descargas |
| microduck-031-marching-band | Política RL de control robótico (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-033-ballet-solo | Política RL de control robótico (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Walker base VelStand | Controlador base congelado | no disponible | no aplica | 96/96 ensayos, error de cabeza 8,82° | no disponible | Referenciado en la model card |

Los modelos comparables son las políticas hermanas de la colección MicroDuck (100 políticas en total) y el walker base VelStand. No se dispone de datos de benchmarks de las políticas 031 y 033 en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y de simulación únicamente: el autor indica explícitamente "Simulation only"; no hay validación en robot real.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- Requiere el host acompañante (`stage_host.py`) y la secuencia de comandos; el ONNX aislado no reproduce la rutina.
- No hay estimación de tempo en vivo ni uso de micrófono: el tempo y la intención se suministran externamente; no se ha probado entrada de audio real.
- Ventaja no demostrada: con una sola semilla, el actor entrenado no supera al walker base (0 ensayos ganados, 0 perdidos); el autor advierte que no se puede establecer una ventaja repetible.
- Riesgo de sobreajuste a las condiciones de entrenamiento: los ensayos cubren tensiones de 6,50–8,19 V, dos lados de arranque, tres multiplicadores de fricción y retardos variables, pero no condiciones fuera de ese rango.
- Sin datos de parámetros, cuantización ni latencia: no es posible estimar coste de despliegue ni requisitos de hardware con precisión.
- Etiqueta de idioma "en" en metadatos sin relevancia funcional; el modelo no procesa lenguaje.
- Sin soporte de tool calling, agentes, visión ni razonamiento multi-paso; no debe evaluarse como modelo de lenguaje.
- Repositorio con 0,0 GB y 27 descargas: ecosistema mínimo, sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-032-bass-bob
- Colección MicroDuck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política 031 Marching Band: https://huggingface.co/cagataydev/microduck-031-marching-band
- Política 033 Ballet Solo: https://huggingface.co/cagataydev/microduck-033-ballet-solo
- Job de entrenamiento mjlab PPO: https://huggingface.co/jobs/cagataydev/6b2588591ba84414f28403b3
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/bass.mp4
- Vídeo comparativo base vs. entrenado: https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/paired.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/media/chapters.mp4
- Detalles de ensayo: https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/bass.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/evidence/fresh-bass-127.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/evidence/fresh-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/evidence/stress-bass-127.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-032-bass-bob/resolve/main/evidence/stress-raw.json
