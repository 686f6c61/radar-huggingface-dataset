# cagataydev/microduck-ma-029-diamond-convoy

## Resumen

Diamond Convoy es un modelo de control multiagente para robots MicroDuck desarrollado por el usuario cagataydev, entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) sobre el simulador MuJoCo. Forma parte de la coleccion MicroDuck Multi Agent y corresponde a la entrada 29 de 50, con el rol de "Escort". El modelo coordina a cuatro robots para mover un diamante a lo largo de la diagonal manteniendo la formacion a traves de cambios de rumbo.

El modelo parte del checkpoint Team Crossing y anade entradas para objetivos de equipo, posiciones relativas de companeros e intenciones anunciadas. Un actor compartido por los cuatro robots (2.5 Hz) ajusta rumbo y ritmo, mientras que una marcha congelada de Pollen VelStand convierte esas decisiones en objetivos articulares a 50 Hz. La simulacion corre a 200 Hz con retardo de servo y holgura mecanica.

Es relevante como ejemplo de coordinacion multiagente descentralizada con critico centralizado durante el entrenamiento, y por su evaluacion rigurosa con 16 semillas retenidas y aleatorizacion fisica. No obstante, se trata de un coordinador exclusivamente de simulacion, sin validacion en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico multiagente (MAPPO); actor compartido por 4 robots, critico centralizado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (observacion por paso: objetivo local, movimiento, 3 companeros, reloj de fase) |
| Tipos de cuantizacion | no disponible (pesos en `.npz` para el actor y `.pt` para el critico) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` (actor) y PyTorch `.pt` (critico); runtime con ONNX Runtime para la marcha VelStand |

## Arquitectura y entrenamiento

El modelo es una politica de refuerzo multiagente con arquitectura actor-critico. Un unico actor comparte parametros entre los cuatro robots y observa, en un marco de ruta local, su objetivo, su movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por el equipo y el reloj de fase. Durante el entrenamiento, un critico central ve las cuatro poses, velocidades y metas. El actor opera a 2.5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones a objetivos articulares a 50 Hz. MuJoCo simula a 200 Hz con retardo de servo y holgura.

El entrenamiento usa MAPPO con 24 actualizaciones y 12 mundos de cuatro robots por actualizacion. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. El punto de partida es Team Crossing, con las nuevas entradas inicialmente ponderadas a cero. La aleatorizacion fisica incluye friccion del suelo entre 0.80 y 1.13, suministro entre 7.18 y 7.82 V, y variacion aleatoria de inicio, marcas, rumbo y retardo de motor. El SHA-256 del actor es `a36d7f05d50bdd49dd65ddea2efcff7c7cbc7d92bafe3085ffad17bed9aa3878`.

## Capacidades

- Coordinacion de cuatro robots en formacion de diamante a lo largo de una trayectoria diagonal.
- Mantenimiento de formacion ante cambios de rumbo.
- Control descentralizado con actor compartido: cada robot decide a partir de observaciones locales y de las intenciones anunciadas por sus companeros.
- Generacion de comandos de rumbo y ritmo a 2.5 Hz, traducidos a objetivos articulares a 50 Hz mediante la marcha VelStand.
- Ejecucion de coreografia con checkpoints temporizados: cada pato debe estar a menos de 8.5 cm de su marca en cada plazo.
- Reproduccion determinista de la demo mediante `multi_runtime.play` con semilla fija.
- No soporta tool calling, agentes de texto, razonamiento simbolico, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: el modelo sirve como referencia reproducible de MAPPO con critico centralizado y actor compartido, con codigo fuente, informe de puntuaciones y ensayos emparejados publicados.
- Estudio de formaciones roboticas en simulacion: permite analizar como un equipo de cuatro robots mantiene una geometria de diamante mientras cambia de rumbo, con metricas de error maximo por checkpoint.
- Evaluacion de robustez fisica: la aleatorizacion de friccion, voltaje, retardo de motor y condiciones iniciales permite medir la sensibilidad del controlador a perturbaciones antes de probar en hardware.
- Desarrollo de coordinadores de enjambre para simulacion: el modelo ejemplifica como compartir parametros entre agentes y anunciar intenciones reduce la necesidad de comunicacion compleja.
- Benchmarking de controladores: el informe compara MAPPO con Team Crossing original y con direccion independiente sobre las mismas 16 semillas, lo que permite usarlo como linea base en experimentos propios.
- Generacion de datos sinteticos de trayectorias: la reproduccion de episodios con poses de reproduccion (`episode.json`) permite extraer trayectorias etiquetadas para entrenar otros controladores o modelos de imitacion.
- Docencia en robotica y RL: el caso es autocontenido (MuJoCo, NumPy, ONNX Runtime) y reproducible en un entorno de escritorio, adecuado para practicas de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100–83115) con aleatorizacion fisica y plazos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguidos | Error maximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5.2 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5.1 cm |
| Direccion independiente | 16/16 | 0 | 16/16 | 5.1 cm |

El error maximo se define como la mayor distancia de cualquier marca cuando vence su plazo, promediada sobre las ejecuciones. El autor senala explicitamente que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y los pesos del actor se almacenan en `.npz`, por lo que la huella es minima.
- GPU recomendadas: no disponible; el runtime usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, y no se especifica aceleracion por GPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer o incluso en CPU, dado el reducido tamano de los pesos; no se proporcionan cifras concretas.
- Opciones de despliegue: runtime propio (`multi_runtime.play`) sobre MuJoCo y ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la demo se reproduce a 25 fps; el actor decide a 2.5 Hz y la simulacion corre a 200 Hz. No se publican cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (16 semillas) | Licencia |
|---|---|---|---|---|---|
| Diamond Convoy (MAPPO) | Coordinador multiagente MuJoCo | no disponible | no disponible | 16/16, error 5.2 cm | no disponible |
| Team Crossing original | Coordinador multiagente MuJoCo | no disponible | no disponible | 16/16, error 5.1 cm | no disponible |
| Direccion independiente | Controlador base | no disponible | no disponible | 16/16, error 5.1 cm | no disponible |

Los tres controladores se evaluan bajo las mismas condiciones y obtienen resultados practicamente identicos; Diamond Convoy no supera a las alternativas en esta metrica. No se dispone de comparativas con otros modelos de control multiagente fuera de la coleccion MicroDuck.

## Limitaciones y advertencias

- Es un coordinador exclusivamente de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual; esta disenado para el rol de coordinacion del equipo.
- Las diferencias de coma flotante entre maquinas pueden alterar los contactos simulados y, por tanto, el resultado de una ejecucion.
- El autor advierte que el empate en rendimiento frente a Team Crossing y a la direccion independiente no demuestra mejora por el entrenamiento.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- No hay informacion sobre sesgos, alucinacion ni cobertura idiomatica porque el modelo no procesa lenguaje.
- Requiere la marcha fijada `velstand.onnx` en el directorio extraido del codigo fuente para reproducir la demo.
- El modelo se creo y actualizo en diciembre de 2026 y cuenta con 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la demo: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/replay.mp4
- Poster de la demo: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/poster.jpg
- Actor (`.npz`): https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/actor.npz
- Critico central (`.pt`): https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/source.tar.gz
- Informe de puntuaciones: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-029-diamond-convoy/resolve/main/episode.json
