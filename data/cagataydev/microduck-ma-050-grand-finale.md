# cagataydev/microduck-ma-050-grand-finale

## Resumen

MicroDuck MA 050 Grand Finale es un controlador de aprendizaje por refuerzo multi-agente para un equipo de cuatro robots cuadrúpedos MicroDuck (Pollen Robotics) en simulación MuJoCo. Lo publica el autor cagataydev como el episodio 50 de una colección de 50 tareas multi-agente, y se presenta como la versión final de la serie. No es un modelo de lenguaje: es una política de coordinación que asigna trayectorias, ritmo y rumbo a cuatro robots para que recorran una coreografía de checkpoints en forma de estrella sin colisionar entre ellos.

El modelo se entrena con MAPPO (multi-agent PPO) y una política guiada por un planificador de rutas compartido: el planificador asigna un arco y un instante de salida a cada pato en cada checkpoint, y el actor aprende ajustes locales de rumbo y velocidad a 2,5 Hz. Las decisiones de bajo nivel se traducen en objetivos articulares mediante la marcha congelada VelStand, ejecutada por MuJoCo a 200 Hz con retardo de servo y holgura mecánica.

Es relevante porque documenta de forma muy transparente un caso de coordinación multi-robot con métricas de éxito en semillas no vistas, controles de ablación (planificador solo, MAPPO inicial, controlador original) y artefactos reproducibles (actor, crítico, código fuente, informe de puntuación). El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO sobre observaciones locales; actor compartido entre 4 robots, crítico centralizado solo en entrenamiento |
| Parametros totales | No disponible (no se publica el número de parámetros; el actor se distribuye como `actor.npz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación local por agente (posición y velocidad propias, tres compañeros, vectores objetivo anunciados y reloj de fase) |
| Tipos de cuantizacion | No disponible (pesos en NumPy `.npz` y crítico en PyTorch `.pt`; no se documenta cuantización) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `velstand.onnx` (ONNX Runtime) y archivo `source.tar.gz` |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico de dos niveles. En el nivel alto, un actor compartido por los cuatro robots emite a 2,5 Hz ajustes de rumbo y ritmo; observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores objetivo anunciados y el reloj de fase. Un crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento. En el nivel bajo, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura.

El entrenamiento parte del modelo base `microduck-team-crossing` con nuevas entradas inicialmente a peso cero. La versión seleccionada, "Guided MAPPO", entrenó 14 actualizaciones con 12 mundos de cuatro robots por actualización (el actor seleccionado corresponde a la actualización 5 de 14); la primera pasada entrenó 24 actualizaciones sin planificador. El planificador compartido asigna un arco y un instante de liberación por pato en cada checkpoint, y el actor aprende ajustes locales sobre esa ruta. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. La aleatorización física cubre fricción del suelo 0,80–1,13, alimentación 7,18–7,82 V, y posiciones, marcas, rumbo y retardo de motor aleatorizados.

## Capacidades

- Coordinación multi-agente de cuatro robots en una coreografía de checkpoints con plazos temporales (0,0 s, 7,2 s, 17,2 s y 22,0 s).
- Planificación de rutas con arcos y tiempos de liberación asignados por pato y checkpoint.
- Ajuste local de rumbo y velocidad a 2,5 Hz sobre la ruta planificada.
- Control de bajo nivel mediante la marcha VelStand a 50 Hz sobre simulación MuJoCo a 200 Hz.
- Evitación de colisiones entre patos y mantenimiento de la verticalidad (se falla si un contacto entre patos o un eje vertical muestreado ≤ 0,75).
- Observación de intenciones de compañeros (vectores objetivo anunciados) y reloj de fase.
- Reproducción determinista de episodios con grabación de poses (`episode.json`) y vídeo (`replay.mp4`).
- No soporta tool calling, agentes de texto, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Coordinación de flotas de robots en simulación: el controlador sirve como referencia para entrenar políticas MAPPO con planificador de rutas en tareas de formación y relevo, usando las métricas de éxito por semilla como criterio de aceptación.
- Investigación en aprendizaje multi-agente: la comparación entre MAPPO guiado, MAPPO inicial, planificador solo y controlador original permite estudiar cuánto aporta el aprendizaje frente a la planificación pura en una tarea de coordinación con plazos.
- Validación de pipelines de simulación: el paquete fija versiones (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y permite reproducir el episodio con `multi_guide.guided_play(Path("."), 50, 1, weights, record=True)`, útil para comprobar que el entorno de simulación es estable entre máquinas.
- Generación de datos de demostración para imitación: los episodios grabados (`episode.json`, `replay.mp4`) sirven como trayectorias expertas para entrenar políticas de imitación o para depurar controladores de bajo nivel.
- Evaluación de robustez física: la aleatorización de fricción, tensión y retardo de motor permite medir la sensibilidad de una política a perturbaciones antes de trasladarla a hardware.
- Benchmark interno de coordinación: las 16 semillas reservadas (83100–83115) con métricas de pases de equipo, contactos, verticalidad y error máximo ofrecen un protocolo reproducible para comparar variantes de política.
- Docencia en robótica y RL: el caso ilustra de forma compacta la separación entre planificador, actor de alto nivel y controlador de marcha congelado, con ablaciones publicadas.

## Benchmarks y rendimiento

Resultados sobre 16 semillas reservadas (83100–83115) con aleatorización física y plazos idénticos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Vertical | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,4 cm |
| First MAPPO pass | 8/16 | 8 | 16/16 | 16,9 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,5 cm |
| Original Team Crossing | 0/16 | 16 | 13/16 | 60,0 cm |
| Independent steering | 0/16 | 16 | 9/16 | 54,6 cm |

El error máximo es la mayor distancia de cualquier pato a su marca cuando vence el plazo, promediada sobre las ejecuciones. El autor advierte de que un empate no demuestra mejora por entrenamiento: Guided MAPPO y el planificador solo empatan en pases, contactos y verticalidad, con 4,4 cm frente a 4,5 cm de error.

## Requisitos de hardware

- No se especifica VRAM ni GPU recomendada; el actor es un archivo NumPy pequeño y el crítico solo se usa en entrenamiento.
- La inferencia del actor y de la marcha VelStand (ONNX Runtime) es viable en CPU; el cuello de botella es la simulación MuJoCo a 200 Hz con 4 robots.
- No hay datos publicados de latencia o throughput; el episodio de demostración dura 22,0 s simulados y el vídeo se graba a 25 fps.
- Opciones de despliegue: ejecución directa con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32 mediante el código de `source.tar.gz`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- El archivo `velstand.onnx` debe colocarse en el directorio extraído del código fuente.
- Diferencias de coma flotante entre máquinas pueden alterar los contactos, por lo que la reproducibilidad exacta no está garantizada.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Pases de equipo (16 semillas) | Contactos | Licencia |
|---|---|---|---:|---:|---|
| MicroDuck MA 050 Grand Finale (Guided MAPPO) | Coordinador multi-agente simulado | MAPPO guiado por planificador | 16/16 | 0 | No disponible |
| MicroDuck MA 050 (First MAPPO pass) | Coordinador multi-agente simulado | MAPPO sin planificador | 8/16 | 8 | No disponible |
| MicroDuck MA 050 (Planner alone) | Planificador | Rutas fijas sin aprendizaje | 16/16 | 0 | No disponible |
| MicroDuck Team Crossing (base) | Coordinador multi-agente simulado | Modelo base de la serie | 0/16 | 16 | No disponible |
| Independent steering | Controlador reactivo | Dirección independiente por pato | 0/16 | 16 | No disponible |

No se dispone de comparación con controladores externos a la colección MicroDuck.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en hardware real ni comandos de robot.
- El actor no debe usarse en un slot de marcha individual; está entrenado para el rol de coordinador de equipo.
- Requiere la marcha VelStand fijada y versiones concretas de MuJoCo, NumPy y ONNX Runtime; otras versiones pueden invalidar los resultados.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se publica el número de parámetros ni detalles de la arquitectura de las capas ocultas más allá de que reutiliza las de Team Crossing con una cabeza de salida inicializada a cero.
- El éxito depende de umbrales estrictos: 8,5 cm de tolerancia por marca y fallo total ante un solo contacto o un eje vertical ≤ 0,75.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecución.
- El empate con el planificador solo sugiere que el aprendizaje aporta poco margen sobre la planificación en esta tarea concreta.
- No hay datos de sesgo, alucinación ni multilingüismo porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/blob/main/episode.json
- Ejecución original (revisión anterior): https://huggingface.co/cagataydev/microduck-ma-050-grand-finale/tree/1c407ca9ba8dce1ee2ca83d0db5b189047b01b10
