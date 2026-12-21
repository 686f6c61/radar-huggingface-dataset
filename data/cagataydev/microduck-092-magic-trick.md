# cagataydev/microduck-092-magic-trick

## Resumen

Microduck 092 "Magic Trick" es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot articulado tipo pato de la familia Microduck. El modelo aprende a ejecutar una rutina de ilusión óptica de 9 segundos: el pato observa una bola dorada, mantiene la mirada durante la primera revelación, gira la cabeza cuando el objeto desaparece en la segunda y realiza un segundo vistazo tras una ausencia sostenida. Lo desarrolla el usuario cagataydev dentro de una colección de 100 políticas experimentales (numeradas 091 a 093 en este tramo).

Técnicamente no es un modelo de lenguaje, sino un actor de control exportado a ONNX que se ejecuta junto a un host de simulación (stage_host.py) y una fuente de comandos sintética que define el timing de la rutina. Se apoya en una red base congelada (VelStand) que aporta los objetivos articulares originales, sobre la que se entrena una red pequeña de correcciones motoras acotadas. El entrenamiento se realizó en mjlab con 1.024 mundos paralelos, 128 actualizaciones PPO y un rollout de 32 pasos.

Su relevancia es acotada: se trata de un artefacto experimental de simulación, sin interacción física real con los objetos de la ilusión (la bola y el ocultador son gráficos de señalización), orientado a demostrar pipelines de RL para control motor de robots de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de correcciones motoras acotadas sobre política base congelada (VelStand), entrenada con PPO en mjlab |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control en tiempo real a 50 Hz) |
| Tipos de cuantización | no disponible (exportación ONNX) |
| Idiomas soportados | inglés (etiquetas y documentación) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un actor de control para un robot articulado con patas y cabeza móvil. La arquitectura combina una red base congelada (VelStand) que genera los objetivos articulares nominales con una red pequeña entrenada que produce correcciones motoras dentro de límites acotados. La fuente de comandos utiliza una traza sintética de visibilidad con una regla de persistencia de nueve fotogramas: suprime un dropout de cuatro fotogramas y solicita un segundo vistazo tras una ausencia sostenida. El entrenamiento con PPO sigue el giro y el balanceo solicitados por dicha fuente.

El entrenamiento se ejecutó en mjlab con 1.024 mundos paralelos, 128 actualizaciones PPO, rollout de 32 y semilla 328903. Una ejecución separada de arranque con 64 mundos validó la tarea y la exportación a ONNX, con cuatro checkpoints compitiendo. No se emplearon muestras de Bluetooth. El ONNX exportado requiere el host acompañante para reproducir la rutina completa; una entrada constante de panel de control no puede reproducir la secuencia. La política opera a 50 Hz con un evaluador CAD completo que comprueba límites articulares y contacto con el suelo cada 5 ms.

## Capacidades

- Control motor de un robot articulado tipo pato en simulación física (mjlab).
- Ejecución de una rutina coreografiada de 9 segundos con timing de distracción y revelación.
- Seguimiento de comandos de giro y balanceo de cabeza y cuello mediante PPO.
- Regla de persistencia de visibilidad de nueve fotogramas con supresión de dropout de cuatro fotogramas.
- Segundo vistazo condicionado a ausencia sostenida del objeto.
- Exportación a ONNX para despliegue con host de simulación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.
- No dispone de visión real: la bola y el ocultador son gráficos de señalización sin interacción física.

## Casos de uso

- Investigación en aprendizaje por refuerzo para control motor: el modelo sirve como referencia reproducible de un pipeline PPO con mjlab, 1.024 mundos paralelos y exportación ONNX, útil para validar infraestructura de entrenamiento antes de escalar a tareas más complejas.
- Demostración de control de atención visual simulada: la rutina de "magic trick" ejemplifica cómo una política puede gestionar timing de mirada, distracción y segundo vistazo con una regla de persistencia de nueve fotogramas, aplicable al diseño de comportamientos de seguimiento de objetos en robots de compañía.
- Benchmark de robustez física en simulación: los conjuntos de prueba con voltaje variable (6,50–8,19 V), tres multiplicadores de fricción y retardos de actuador de 35 ms permiten evaluar la estabilidad de políticas de control bajo perturbaciones.
- Integración en pipelines de simulación a gran escala: el ONNX y el host acompañante permiten ejecutar la política en entornos de evaluación automatizada con comprobaciones CAD cada 5 ms de límites articulares y contacto con el suelo.
- Desarrollo de robots de bajo coste tipo Microduck: la política base VelStand más correcciones acotadas ofrece un patrón de transferencia de habilidades donde una red congelada aporta el comportamiento nominal y una red pequeña añade la tarea específica.
- Educación y divulgación técnica: la rutina de 9 segundos con vídeos comparativos base vs. entrenado sirve para explicar conceptos de RL, timing de comandos y evaluación de políticas en simulación.

## Benchmarks y rendimiento

| Métrica | Base walker | Entrenado (Magic-127) |
|---|---:|---:|
| Ensayos completos (96 casos) | 96/96 | 96/96 |
| Comprobaciones individuales | 672/672 | 672/672 |
| Error medio de cabeza (RMS, alineación 100 ms) | 7,26° | 6,99° |
| Tilt alto o contacto no podal | 0 | 0 |
| Prueba de estrés (32 casos, retardo 35 ms, fricción 0,71/1,29) | 32/32 | 32/32 |
| Margen articular mínimo (estrés) | no disponible | 13,33° |

En la tabla principal de la model card se reporta además: 96/96 ensayos completos, segundo vistazo mediano de 52,5°, tilt máximo de 3,8° y margen articular mínimo de 13,65° sobre ensayos frescos con comandos y condiciones físicas distintas. La comparación base vs. entrenado muestra que ambos pasan el mismo número de ensayos (0 ganados, 0 perdidos); con una sola semilla no se puede establecer una ventaja repetible. El error medio de cabeza mejora ligeramente de 7,26° a 6,99°.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y se trata de una red pequeña de correcciones motoras exportada a ONNX, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; por el tamaño del artefacto, cualquier GPU con soporte ONNX Runtime es suficiente, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,0 GB) y la naturaleza de la política.
- Opciones de despliegue: ONNX Runtime junto al host de simulación (stage_host.py) y el entorno mjlab; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput estimados: la política opera a 50 Hz (periodo de 20 ms) y el evaluador CAD comprueba límites y contacto cada 5 ms; no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck 092 Magic Trick | Política RL (ONNX) | no disponible | no aplica | 96/96 ensayos; error cabeza 6,99° | no disponible | Hugging Face |
| Microduck 091 Drama Queen | Política RL (ONNX) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Microduck 093 Victory Lap | Política RL (ONNX) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| VelStand (red base congelada) | Política base | no disponible | no aplica | 96/96 ensayos; error cabeza 7,26° | no disponible | Referenciada en la model card |

Las alternativas más cercanas son las políticas hermanas de la misma colección Microduck (091, 093) y la red base VelStand, que comparten infraestructura y metodología. No se dispone de datos comparativos con políticas de control de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto experimental de simulación: no se ha validado en hardware físico ni con muestras de Bluetooth.
- La ilusión es puramente gráfica: la bola y el ocultador son gráficos de señalización sin interacción física, por lo que no demuestra manipulación real de objetos.
- El ONNX exportado necesita el host acompañante (stage_host.py) y la secuencia de comandos; una entrada constante de panel de control no reproduce la rutina.
- La evaluación asume una traza de objeto preexistente; no hay percepción visual real.
- La comparación base vs. entrenado no muestra ventaja repetible: 0 ensayos ganados y 0 perdidos con una sola semilla.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido.
- El modelo solo está documentado en inglés y su ámbito es una única rutina de 9 segundos.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de fallo de la política ante condiciones físicas fuera del rango evaluado (6,50–8,19 V, tres multiplicadores de fricción, retardos de hasta 35 ms).
- Los ensayos fallidos se definen por contacto no podal con el suelo, tilt pico superior a 20° o violación de límites articulares; fuera de esas condiciones no hay garantía de comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-092-magic-trick
- Colección completa (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (091 Drama Queen): https://huggingface.co/cagataydev/microduck-091-drama-queen
- Política siguiente (093 Victory Lap): https://huggingface.co/cagataydev/microduck-093-victory-lap
- Job de entrenamiento mjlab PPO: https://huggingface.co/jobs/cagataydev/6b258859b24e6835cb584752
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-092-magic-trick/resolve/main/magic.mp4
- Vídeo comparativo base vs. entrenado: https://huggingface.co/cagataydev/microduck-092-magic-trick/resolve/main/paired.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-092-magic-trick/resolve/main/media/chapters.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/stage_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/magic.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/evidence/fresh-magic-127.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-092-magic-trick/blob/main/evidence/stress-magic-127.json
