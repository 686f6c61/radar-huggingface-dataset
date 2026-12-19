# cagataydev/microduck-ma-018-spiral-out

## Resumen

Spiral Out es un controlador de coordinación multiagente para robots MicroDuck, entrenado mediante MAPPO (Multi-Agent Proximal Policy Optimization) en el simulador MuJoCo. Lo publica el usuario cagataydev dentro de la colección MicroDuck Multi Agent (entrada 18 de 50) y deriva por fine-tuning del modelo base `cagataydev/microduck-team-crossing`. Resuelve un problema concreto de robótica multirobot: mantener la formación de cuatro unidades mientras ejecutan tres arcos expansivos con checkpoints sincronizados.

El modelo no es un LLM: es una política de control (actor) que produce consignas de rumbo y velocidad a 2,5 Hz, delegando la locomoción en una marcha congelada (Pollen VelStand) que convierte dichas consignas en objetivos articulares a 50 Hz sobre un simulador a 200 Hz. Su relevancia es metodológica: demuestra cómo un actor compartido con observaciones locales y un crítico centralizado logran coordinación sin colisiones en escenarios con incertidumbre física (fricción, tensión de alimentación, retardos de motor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (actor compartido por 4 robots, crítico centralizado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; observaciones por paso, no ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | NPZ (actor, cargado con NumPy, `allow_pickle=False`) y PT (crítico); exportación ONNX Runtime para la marcha VelStand |

## Arquitectura y entrenamiento

La política sigue el esquema MAPPO: un actor único con parámetros compartidos entre los cuatro robots y un crítico central durante el entrenamiento que observa las cuatro poses, velocidades y objetivos. Cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand generan objetivos articulares a 50 Hz, con MuJoCo corriendo a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento parte de `microduck-team-crossing` con nuevas entradas inicialmente a peso cero, y se reporta en la actualización 1 de 24, con 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. La evaluación usa 16 semillas retenidas (83100–83115) con aleatorización física: fricción del suelo 0,80–1,13, alimentación 7,18–7,82 V, y variación aleatoria de arranque, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinación de formación de cuatro robots en tres arcos expansivos con checkpoints temporizados (0,0 s, 4,0 s, 9,6 s y 16,0 s).
- Control de rumbo y ritmo a 2,5 Hz con seguimiento de rumbo a 50 Hz mediante marcha VelStand.
- Observación de intenciones de compañeros (vectores de objetivo anunciados) y reloj de fase compartido.
- Mantenimiento de separación y equilibrio: penaliza contactos entre robots y muestras de eje vertical del tronco ≤ 0,75.
- Robustez a incertidumbre física: fricción, tensión de alimentación, retardos de motor y desplazamientos aleatorios de marcas y rumbo inicial.
- Sin capacidades de lenguaje, visión, audio ni tool calling; es un controlador numérico de simulación.

## Casos de uso

- Validación de algoritmos MAPPO en robótica multiagente: el modelo sirve como referencia reproducible para comparar variantes de actor-crítico en tareas de formación con checkpoints y restricciones de contacto.
- Investigación en coordinación sin comunicación explícita: las observaciones incluyen vectores de objetivo anunciados por compañeros, lo que permite estudiar cómo emerge la sincronización con información parcial.
- Benchmark de robustez física en simulación: los rangos de fricción, tensión y retardo permiten evaluar políticas bajo perturbaciones controladas antes de transferir a hardware.
- Generación de datos sintéticos de trayectorias: el archivo `episode.json` con poses de reproducción y el `replay.mp4` permiten construir datasets de demostración para imitación o análisis de formación.
- Estudio de escalabilidad de políticas compartidas: un solo actor para cuatro robots reduce parámetros y facilita analizar el efecto de compartir pesos frente a políticas independientes.
- Docencia en aprendizaje por refuerzo multiagente: el repositorio incluye `report.json`, `trials.json` y el código fuente (`source.tar.gz`), lo que facilita reproducir el entrenamiento y la evaluación paso a paso.
- Integración en pipelines de simulación con ONNX Runtime: la marcha VelStand se exporta a ONNX, lo que permite desplegar la pila de control en entornos de inferencia ligeros.

## Benchmarks y rendimiento

Resultados de evaluación en 16 semillas retenidas (83100–83115), con aleatorización física y plazos idénticos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,4 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,3 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,4 cm |

El autor advierte explícitamente de que un empate no demuestra mejora por entrenamiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una política pequeña cargada en NumPy/ONNX Runtime, por lo que la memoria requerida es mínima (no se reportan cifras).
- GPU recomendadas: no disponible; la inferencia puede ejecutarse en CPU con NumPy y ONNX Runtime, sin necesidad de GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño reducido de la política y el uso de ONNX Runtime.
- Opciones de despliegue: MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con la marcha VelStand en `velstand.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el bucle de control reporta frecuencias de 2,5 Hz (actor), 50 Hz (objetivos articulares) y 200 Hz (simulación), y la reproducción se graba a 25 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spiral Out (este) | Política MAPPO multiagente | No disponible | No aplica | 16/16 equipos, 0 contactos, error 5,4 cm | No disponible | Hugging Face |
| MicroDuck Team Crossing | Política base multiagente | No disponible | No aplica | 16/16 equipos, 0 contactos, error 5,3 cm | No disponible | Hugging Face |
| Independent steering | Controlador independiente | No disponible | No aplica | 16/16 equipos, 0 contactos, error 5,4 cm | No disponible | Referencia en la model card |

No se dispone de comparativas con otros modelos de la misma categoría fuera de los controladores reportados en la model card.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no incluye muestras Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: está diseñado para coordinación de equipo, no para locomoción aislada.
- Diferencias de punto flotante entre máquinas pueden alterar los contactos y, por tanto, la reproducibilidad exacta de las trayectorias.
- El autor señala que el empate en rendimiento frente a la política base no demuestra mejora por entrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo lingüístico.
- Requiere la marcha VelStand fijada (`velstand.onnx`) en el directorio extraído para reproducir la demo; sin ella, la pila de control no funciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-018-spiral-out
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-018-spiral-out/resolve/main/replay.mp4
- Póster de la demo: https://huggingface.co/cagataydev/microduck-ma-018-spiral-out/resolve/main/poster.jpg
