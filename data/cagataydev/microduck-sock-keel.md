# cagataydev/microduck-sock-keel

## Resumen

`cagataydev/microduck-sock-keel` es un artefacto de simulación robótica publicado en Hugging Face dentro del MicroDuck Sock Challenge. Consiste en un grafo ONNX que reproduce la temporización del pico ("jaw") de una única simulación del robot MicroDuck, con una duración de 12,08 segundos y una frecuencia de perfilado de 50 Hz. No es un modelo de lenguaje ni un modelo fundacional: es una política de control de movimiento en bucle abierto para un actuador concreto en un entorno simulado.

El modelo deriva de VelStand, una política de Pollen Robotics adaptada bajo licencia Apache 2.0, y se distribuye junto a un manifiesto, una traza de ángulos y 22 comprobaciones de cualificación de simulación. Su relevancia es acotada: sirve como referencia de temporización y como ejemplo reproducible de integración de políticas ONNX en el visor 3D del desafío, no como componente listo para producción ni para hardware real.

El autor advierte explícitamente de que el modelo solo controla el pico en posición estática: no tiene aproximación, marcha, seguimiento de cabeza ni detección de agarre, y no ha sido validado en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de control de movimiento (política de simulación derivada de VelStand) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de reproducción de 12,08 s a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la ficha; el grafo adapta VelStand de Pollen Robotics bajo Apache 2.0, y el vídeo y el póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz); artefactos auxiliares en JSON (manifest, trajectory, qualification) y vídeo/póster |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX que reproduce la temporización del pico de una simulación concreta de Keel. El perfil sigue los ángulos simulados del pico a 50 Hz, con límites de −5° a 22° y un máximo de 0,017 radianes por paso. El cuerpo ejecuta VelStand con comando de marcha cero. El pico vacío dispone de 1,3 segundos para estabilizarse, y las diez lecturas finales deben quedar en 4° o menos con postura y realimentación válidas. Un reset que borre acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior, y perder solo la memoria recurrente puede parecer un reinicio limpio. El último segundo del vídeo muestra la recuperación a la posición de pie.

El grafo de pie adapta VelStand de Pollen Robotics bajo Apache 2.0. El selector Newton, incluido en el repositorio, usa distancia estimada y tracción simulada para elegir dos trayectorias de almohadilla; esta vista previa de pie emplea el movimiento 61 del conjunto A, mundo 71, como referencia fija de temporización. Arc, Bow y Edge comparten la misma temporización de pico en sus ejemplos seleccionados, aunque sus controladores de simulación pueden elegir movimientos distintos. La prueba Newton usa un pliegue compacto de 11 g y una marcha prescrita. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, por tratarse de una política de control y no de un modelo entrenado sobre texto.

## Capacidades

- Reproducción de la temporización del pico de una simulación concreta durante 12,08 segundos a 50 Hz.
- Control de ángulos del pico dentro de límites de −5° a 22° y 0,017 radianes por paso.
- Estabilización del pico vacío en 1,3 segundos con verificación de postura y realimentación.
- Ejecución de VelStand con comando de marcha cero (cuerpo estático).
- Cancelación de la reproducción ante un reset que borre acciones previas.
- Integración con el visor 3D del MicroDuck Sock Challenge y con el selector Newton.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión, audio, modo de pensamiento ni detección de agarre.
- No puede recoger ni colocar un calcetín; no tiene aproximación, marcha ni seguimiento de cabeza.

## Casos de uso

- Referencia de temporización en simulación: usar el grafo como patrón fijo de los ángulos del pico (movimiento 61, conjunto A, mundo 71) para comparar el comportamiento de otras políticas del desafío bajo la misma secuencia de referencia.
- Validación de integración ONNX en el visor: cargar `cagataydev/microduck-sock-keel` en Teach → Find moves → Hub search, comprobar el nombre `sock-keel-jaw-only` y ejecutar Simulate para verificar que el pipeline de reproducción del visor funciona de extremo a extremo.
- Pruebas de cualificación de simulación: ejecutar las 22 comprobaciones de `jaw/qualification.json` como conjunto de regresión para detectar cambios en el entorno de simulación que alteren la estabilización del pico.
- Análisis de trazas de ángulos: cargar `jaw/trajectory.json` para estudiar la evolución de los ángulos a 50 Hz y calibrar límites de velocidad o de ángulo en controladores propios.
- Comparación de controladores Arc, Bow y Edge: al compartir la misma temporización de pico en sus ejemplos seleccionados, el grafo sirve de base común para aislar el efecto de los distintos controladores de simulación sobre el resto del cuerpo.
- Docencia y demostración de políticas de control en bucle abierto: ilustrar en un aula o taller cómo una política ONNX de tamaño reducido puede reproducirse en un visor 3D sin hardware, con la advertencia de que no hay validación física.
- No es adecuado para control de un robot real, para tareas de manipulación de calcetines ni para despliegue en producción con motores activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de cualificación de simulación: 12,08 segundos de duración de la habilidad, 1,3 segundos de estabilización del pico vacío, umbral final de 4° en las diez últimas lecturas, límites de −5° a 22° y 0,017 radianes por paso, y 22 comprobaciones de cualificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el grafo ONNX es de tamaño reducido, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del artefacto, aunque no hay datos publicados de consumo de memoria.
- Opciones de despliegue: el grafo ONNX se ejecuta mediante el visor del MicroDuck Sock Challenge (Teach → Find moves → Hub search → Simulate) y mediante el selector Newton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible; el perfilado se ejecuta a 50 Hz en simulación.
- Advertencia: la model card indica que "Run now" puede activar motores y que debe mantenerse el movimiento desactivado; no hay validación en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Duración / perfilado | Licencia | Disponibilidad |
|---|---|---|---|---|
| cagataydev/microduck-sock-keel | Grafo ONNX de control del pico, simulación de pie | 12,08 s a 50 Hz | No disponible en la ficha; adapta VelStand bajo Apache 2.0 | Hugging Face, dentro del MicroDuck Sock Challenge |
| Pollen Robotics VelStand (microduck-policies) | Política de control de cuerpo completo en simulación | No disponible | Apache 2.0 | Hugging Face, repositorio pollen-robotics/microduck-policies |
| Arc / Bow / Edge (MicroDuck Sock Challenge) | Políticas de simulación con la misma temporización de pico | No disponible | No disponible | Repositorio cagataydev/microduck-sock-models |
| Selector Newton | Componente de selección de trayectorias de almohadilla | No disponible | No disponible | Repositorio cagataydev/microduck-sock-models |

No se dispone de datos de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo controla el pico en posición estática: no puede recoger ni colocar un calcetín, y carece de aproximación, marcha, seguimiento de cabeza y detección de agarre.
- No ha sido validado en hardware; las trayectorias de almohadilla no pueden operar un robot real.
- La model card advierte de que "Run now" puede activar motores y de que debe mantenerse el movimiento desactivado.
- Un reset que borre acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior, y perder solo la memoria recurrente puede parecer un reinicio limpio.
- La licencia del artefacto no está indicada en la ficha; el grafo adapta VelStand bajo Apache 2.0, pero el vídeo y el póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma, ya que no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o mantenimiento por parte de la comunidad.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de optimización, lo que impide evaluar la generalización de la política fuera del escenario simulado descrito.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/cagataydev/microduck-sock-keel)
- [Vídeo de la simulación de pie](https://huggingface.co/cagataydev/microduck-sock-keel/resolve/main/jaw/replay.mp4)
- [Póster de la simulación](https://huggingface.co/cagataydev/microduck-sock-keel/resolve/main/jaw/poster.jpg)
- [Manifiesto](https://huggingface.co/cagataydev/microduck-sock-keel/blob/main/manifest.json)
- [Traza de ángulos](https://huggingface.co/cagataydev/microduck-sock-keel/blob/main/jaw/trajectory.json)
- [Comprobaciones de cualificación de simulación](https://huggingface.co/cagataydev/microduck-sock-keel/blob/main/jaw/qualification.json)
- [Selector Newton](https://huggingface.co/cagataydev/microduck-sock-keel/tree/main/newton)
- [Visor 3D del MicroDuck Sock Challenge](https://cagataydev-microduck-sock-challenge.hf.space/newton/?policy=keel&set=A&world=71&view=3d)
- [Políticas VelStand de Pollen Robotics](https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644)
- [Geometría de Pollen Robotics (microduck_rl)](https://github.com/pollen-robotics/microduck_rl)
- [Licencia CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- [Descarga de todas las políticas de simulación y visor 3D](https://huggingface.co/cagataydev/microduck-sock-models)
