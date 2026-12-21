# cagataydev/microduck-035-encore

## Resumen

Microduck 035 Encore es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot tipo pato denominado Microduck, desarrollada por el usuario cagataydev dentro de una colección de 100 políticas experimentales. El modelo resuelve una tarea de control reactivo: tras ejecutar un movimiento de balanceo y reverencia, el controlador debe detectar una ráfaga válida de aplausos en audio sintético y, solo entonces, iniciar una segunda rutina de baile. La política se exporta en formato ONNX y requiere un host de simulación que aporte la secuencia de comandos y la detección de eventos de audio.

Técnicamente, no es un modelo de lenguaje sino una red neuronal pequeña de correcciones motoras acotadas que se aplica sobre una red congelada (VelStand) que suministra los objetivos articulares originales. El entrenamiento se realiza en simulación (mjlab) con recompensas PPO sobre cuello, pitch, velocidad y equilibrio, y se evalúa con un evaluador CAD que comprueba límites articulares y contacto con el suelo cada 5 ms. Es relevante como ejemplo reproducible de control reactivo multimodal (audio + comandos) en robótica simulada, aunque su alcance es estrictamente experimental y limitado a un único comportamiento.

El repositorio ocupa 0.0 GB, tiene 18 descargas y 0 likes, y la model card no declara licencia. La información disponible describe únicamente el comportamiento entrenado, los criterios de éxito y los resultados de las pruebas en simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red congelada VelStand (no es un transformer ni un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; control por pasos a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; no aplica a un controlador) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor exportado) |

## Arquitectura y entrenamiento

El modelo es una política de control para robótica simulada. Una red congelada denominada VelStand proporciona los objetivos articulares originales, y sobre ella se entrena una red pequeña que produce correcciones motoras acotadas. El entrenamiento utiliza PPO con recompensas sobre el cuello, el pitch, la velocidad y el equilibrio. Durante las reverencias de ambos actores se eliminó el pitch del torso tras una prueba en CAD que mostró que reducía la inclinación visible.

La fuente de comandos aporta el timing y la intención; no se usan muestras de Bluetooth. El host detecta tres ataques de alta frecuencia que abarcan entre 0,24 y 0,60 segundos en audio sintético a 16 kHz después de la primera reverencia; los aplausos tempranos y un aplauso aislado posterior actúan como señuelos. Las dos danzas están preescritas. El actor ONNX exportado necesita el host acompañante para reproducir la rutina. El generador de comandos funciona a 50 Hz y el evaluador CAD comprueba límites articulares y contacto con el suelo cada 5 ms.

## Capacidades

- Control reactivo en simulación: ejecuta un balanceo y una reverencia, escucha y, si detecta una ráfaga válida de aplausos, inicia una segunda rutina de baile.
- Detección de eventos de audio sintético a 16 kHz: identifica tres ataques de alta frecuencia en una ventana de 0,24–0,60 s y descarta señuelos (aplausos tempranos y un aplauso aislado posterior).
- Seguimiento de comandos de cabeza y cuello: mide el error RMS frente a cuatro desplazamientos comandados tras una alineación fija de 100 ms.
- Control de postura y equilibrio: mantiene límites articulares y evita contacto no podal con el suelo.
- Ejecución de rutinas preescritas: las dos danzas están definidas de antemano; el modelo no genera movimientos nuevos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Validación de controladores reactivos en simulación: el modelo sirve como referencia para comprobar que una política responde a una señal externa (ráfaga de aplausos) solo cuando es válida, gracias a su detector de eventos y a las comprobaciones de postura.
- Investigación en aprendizaje por refuerzo aplicado a robótica: permite reproducir el entrenamiento PPO con correcciones motoras acotadas sobre una red congelada y comparar el actor entrenado con el walker base en los mismos 96 casos.
- Pruebas de robustez frente a condiciones físicas: los ensayos cubren voltajes de 6,50–8,19 V, dos lados de arranque, tres multiplicadores de fricción y distintos retardos de actuador, lo que lo hace útil para estudiar sensibilidad a perturbaciones.
- Evaluación de detección de audio en lazo cerrado: el host sintetiza audio a 16 kHz con señuelos y el modelo debe distinguir una ráfaga válida; sirve para probar pipelines de detección de eventos integrados en control.
- Benchmarking de evaluadores CAD: el evaluador comprueba límites articulares y contacto con el suelo cada 5 ms y falla si hay contacto no podal, inclinación pico superior a 20° o violación de límites; el modelo actúa como caso de prueba para validar dicho evaluador.
- Docencia y demostración de control reactivo multimodal: los vídeos y las trazas de movimiento permiten ilustrar cómo una política pequeña modifica el comportamiento de un walker base cuando cambia la señal de entrada.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a ensayos en simulación, no a benchmarks de lenguaje.

| Prueba | Resultado |
|---|---|
| Ensayos completos (96 casos frescos) | 96/96 |
| Reverencia más pequeña (mediana) | 31,2 mm |
| Inclinación máxima | 7,5° |
| Margen articular mínimo | 11,16° |
| Comprobaciones individuales | 618/618 |
| Error de cabeza (mediana) | 7,47° (walker base: 7,88°) |
| Inclinación alta o contacto no podal | 0 |
| Prueba de estrés (32 casos, retardo de 35 ms, fricción 0,71 y 1,29) | 32/32 (base: 32/32) |
| Margen articular mínimo en estrés | 10,62° |

| Actor | Completos | Comprobaciones individuales | Error de cabeza | Inclinación alta o contacto no podal |
|---|---:|---:|---:|---:|
| Walker base | 96/96 | 618/618 | 7,88° | 0 |
| Entrenado | 96/96 | 618/618 | 7,47° | 0 |

| Comprobación individual | Base | PPO |
|---|---:|---:|
| Reverencias | 165/165 | 165/165 |
| Periodos de escucha | 96/96 | 96/96 |
| Segundas danzas | 69/69 | 69/69 |

PPO redujo el error de cabeza en 95 de 96 casos emparejados, con un cambio mediano por ensayo de -0,43°. En los mismos 96 casos, el entrenamiento no ganó ni perdió ensayos completos; un solo seed no establece una ventaja repetible. Criterios de éxito: balanceo superior a 1,18 radianes; cada reverencia debe bajar el pico 20 mm y alcanzar más de 0,29 radianes de pitch; la escucha permite menos de 0,115 radianes de rango de pitch tras la recuperación; una ráfaga válida debe añadir un movimiento de pitch y roll y una segunda reverencia; las pistas silenciosas deben producir una sola reverencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El actor es una red pequeña exportada en ONNX y el repositorio ocupa 0.0 GB, por lo que la inferencia no requiere GPU dedicada en la práctica.
- GPU recomendadas: no disponibles. No se especifican requisitos de GPU; el cuello de botella es la simulación física y el evaluador CAD, no la inferencia del actor.
- Encaje en GPU de consumo: el actor ONNX cabe con toda probabilidad en CPU; no hay datos publicados sobre GPU concretas.
- Opciones de despliegue: el actor ONNX se ejecuta junto con el host de simulación (play_host.py) y el manifiesto de entrada (manifest.json); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El generador de comandos funciona a 50 Hz y el evaluador CAD comprueba cada 5 ms.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otras políticas de la colección Microduck ni con controladores externos. La única comparación interna es frente al walker base congelado, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Alcance estrictamente experimental y de simulación: la model card indica "Simulation only"; no hay evidencia de transferencia a hardware real.
- El detector de audio solo se ha probado con audio sintético a 16 kHz; no hay validación con grabaciones reales ni con ruido de entorno.
- Las dos danzas están preescritas: el modelo no genera rutinas nuevas ni generaliza a otras secuencias de movimiento.
- El actor ONNX requiere el host acompañante para reproducir la rutina; una entrada constante del panel de control no reproduce el comportamiento completo.
- Un solo seed de entrenamiento no permite establecer una ventaja repetible frente al walker base; en los 96 casos emparejados no hubo ganancias ni pérdidas en ensayos completos.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial o redistribución.
- El repositorio es de tamaño 0.0 GB y tiene 18 descargas y 0 likes; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No aplica como modelo de lenguaje: no tiene contexto, idiomas, cuantizaciones ni capacidades de generación de texto, código o razonamiento.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo relevante es el fallo de detección de la ráfaga de aplausos o la violación de límites articulares, que el evaluador CAD marca como fallo de ensayo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-035-encore
- Colección completa de 100 políticas: https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (034 Dance Telephone): https://huggingface.co/cagataydev/microduck-034-dance-telephone
- Política siguiente (036 Penalty Artist): https://huggingface.co/cagataydev/microduck-036-penalty-artist
- Vídeo de la simulación: https://huggingface.co/cagataydev/microduck-035-encore/resolve/main/encore.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-035-encore/resolve/main/media/chapters.mp4
- Vídeo comparativo base frente a entrenado: https://huggingface.co/cagataydev/microduck-035-encore/resolve/main/paired.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-035-encore/blob/main/play_host.py
- Manifiesto de entrada: https://huggingface.co/cagataydev/microduck-035-encore/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-035-encore/blob/main/encore.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-035-encore/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-035-encore/blob/main/evidence/fresh-encore-159.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-035-encore/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-035-encore/blob/main/evidence/stress-encore-159.json
