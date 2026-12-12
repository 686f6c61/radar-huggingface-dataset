# jordykieto/ppo-hyrule

## Resumen

`jordykieto/ppo-hyrule` es una coleccion de politicas y modelos auxiliares entrenados para jugar a *The Legend of Zelda: Ocarina of Time* bajo un emulador Dolphin sin modificar. No es un modelo de lenguaje: es un conjunto de checkpoints de aprendizaje por refuerzo (PPO), clonacion de conducta e imitacion, y modelos de mundo, empaquetados como artefactos de investigacion. El agente no procesa pixeles; lee directamente la memoria del emulador y recibe un vector de observacion con posiciones, velocidades, salud y rutinas de animacion decodificadas de todos los actores de la escena.

El estudio aborda dos tareas: un combate cuerpo a cuerpo contra tres enemigos (Deku Babas), que el autor declara resuelto, y la pelea contra el jefe Queen Gohma, que no lo esta. El repositorio incluye tanto los mejores checkpoints como resultados negativos explicitos (un modelo de mundo que no supera la prediccion trivial, y un codificador auto-supervisado que solo gana en sondas congeladas). El valor del artefacto es metodologico: documenta con detalle que alternativas al gradiente de politica fallaron bajo condiciones equiparadas.

El tamano del repositorio es de 0,2 GB y los pesos se distribuyen como ficheros `.pt` de PyTorch. La model card no declara licencia ni idiomas, y no hay descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico recurrente con factorizacion por entidades (politica principal); encoder de prediccion enmascarada y modelo de mundo en espacio de observacion (modelos auxiliares) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es un vector de 1.033 numeros en la version v7 y 483 en la v4) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=False`) |
| Acciones | 108 en la politica de Gohma; 63 en la politica de melee |
| Entorno | Dolphin emulator sin modificar, The Legend of Zelda: Ocarina of Time |
| Dataset asociado | `jordykieto/ppo-hyrule-data` |

## Arquitectura y entrenamiento

La politica principal (`gohma-kl-v15.pt`) es un actor-critico recurrente con observacion factorizada por entidades: cada actor de la escena se representa con sus atributos (posicion, velocidad, salud, rutina de animacion decodificada) y el modelo agrega esa informacion en lugar de tratar el vector de 1.033 numeros como una entrada plana. El espacio de acciones tiene 108 opciones discretas. El entrenamiento usa PPO con un termino de divergencia KL, segun el nombre del checkpoint (rango 4, actualizacion 40). La politica de melee (`deku-baba-g150.pt`) usa una observacion mas antigua y reducida (v4, 483 numeros) y 63 acciones, con actualizacion global 150.

El resto de checkpoints documentan lineas de investigacion paralelas: `bc-human-100-strat.pt` es un clon de conducta estratificado por eventos sobre 100 victorias humanas; `rvs-m5.pt` es clonacion de conducta condicionada por retorno, sin gradiente de politica; `sjepa-p1.pt` es un encoder de prediccion enmascarada sobre el estado bruto de 363 campos (epoch 12); y `wm-obs-epoch120.pt` es un modelo de mundo en espacio de observacion (epoch 120), publicado como resultado negativo. El coste declarado del proyecto completo es de 1.381 USD y 509,6 millones de pasos; la tarea de melee costo 51 USD, 4 h 52 m y 41,8 millones de pasos.

## Capacidades

- Juego de accion en tiempo real sobre *Ocarina of Time* mediante lectura directa de memoria del emulador, sin vision por computador.
- Combate cuerpo a cuerpo contra tres Deku Babas: 10 de 10 estados iniciales superados, 0 muertes en una episodio observado por estado.
- Pelea contra el jefe Queen Gohma: 8,33% de exito en 456 episodios emparejados, con 3,53 de salud restante de 10 de media.
- Percepcion implicita a partir de hechos no etiquetados: el agente infiere la situacion de combate a partir de posiciones, velocidades y animaciones decodificadas.
- Clonacion de conducta a partir de demostraciones humanas (100 victorias grabadas), con estratificacion por eventos.
- Modelado de mundo en espacio de observacion, aunque sin capacidad de planificacion util (ver limitaciones).
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo sobre videojuegos: el paquete incluye entorno, manifiesto de savestates y rastreador de recompensas en el repositorio de GitHub, lo que permite reproducir los experimentos y comparar variantes de PPO bajo condiciones equiparadas.
- Estudio de percepcion sin pixeles: sirve como banco de pruebas para evaluar si un agente puede explotar hechos estructurados de memoria de emulador (posiciones, velocidades, salud) sin etiquetas semanticas, midiendo cuanto de la tarea es percepcion y cuanto es control.
- Analisis de diseno de recompensas: la model card documenta que la bandera de vulnerabilidad del motor solo se activa en 9 de 678 eventos de dano, lo que convierte este artefacto en un caso de estudio sobre recompensas enganosas y senales escasas.
- Docencia de RL aplicado: los checkpoints resueltos y fallidos, con md5 y manifiesto, permiten montar practicas donde el alumnado inspecciona politicas entrenadas y reproduce curvas de aprendizaje.
- Comparacion de algoritmos de imitacion frente a gradiente de politica: `bc-human-100-strat.pt` y `rvs-m5.pt` ofrecen lineas base concretas (0,53 y 1,76 de dano respectivamente) contra las que medir metodos nuevos.
- Referencia para evaluacion de modelos de mundo: `wm-obs-epoch120.pt` se publica como resultado negativo y sirve para calibrar metricas de prediccion (sensibilidad a la accion, distancia a la prediccion trivial) en entornos con dinamica compleja.
- Reproduccion de entornos de emulador: el codigo de adhesion a memoria de Dolphin (con la advertencia de interprete firmado en macOS) es reutilizable para otros juegos de la misma consola.

## Benchmarks y rendimiento

Los datos disponibles son resultados de tarea, no benchmarks estandarizados de modelos de lenguaje. Se presentan tal cual los reporta la model card.

| Metrica | Melee (Deku Babas) | Queen Gohma |
|---|---|---|
| Mejor politica | `deku-baba-g150.pt` | `gohma-kl-v15.pt` |
| Exito | 10 de 10 estados iniciales, 0 muertes | 8,33% de 456 episodios emparejados |
| Salud restante media | no disponible | 3,53 de 10 |
| Dispersion por estado inicial | no aplica | 28,95% hasta 0 de 76 |
| Coste de entrenamiento | 51 USD, 4 h 52 m, 41,8 M pasos | parte de 1.381 USD y 509,6 M pasos totales |

| Linea base | Resultado |
|---|---|
| Clon de conducta estratificado (`bc-human-100-strat.pt`) | 0,53 de 10 de salud de Gohma |
| Clonacion condicionada por retorno (`rvs-m5.pt`) | 1,76 de dano, 8 derrotas en 240 episodios |
| Encoder enmascarado (`sjepa-p1.pt`) | supera a red sin entrenar y a control de senal libre en 9 de 10 sondas congeladas, una sola semilla |

Datos de mecanica del jefe extraidos de 100 victorias humanas: 678 de 678 eventos de dano requieren aturdimiento; la bandera de vulnerabilidad del motor solo aparece en 9 de 678; un impacto de proyectil convierte en aturdimiento el 40,6% de las veces con el ojo rojo en el techo y el 0% en 71 intentos con la jefa en reposo o en movimiento; los impactos a larvas correlacionan -0,598 con el dano infligido.

## Requisitos de hardware

- VRAM estimada: no disponible; los checkpoints son pequenos (repositorio total de 0,2 GB) y la politica opera sobre vectores de 1.033 numeros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente para la inferencia. El cuello de botella es la emulacion de Dolphin, no la red.
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU para la inferencia de la politica.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=False`) y el script `scripts/play.py` del repositorio de GitHub, que conecta con el emulador. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste declarado es de entrenamiento (51 USD para melee), no de inferencia.
- Nota de plataforma: la adhesion a memoria del emulador requiere un interprete firmado con codigo en macOS; en Linux no es necesario.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Las alternativas dentro del propio repositorio (clon de conducta, clonacion condicionada por retorno, encoder enmascarado y modelo de mundo) se han detallado en la seccion de benchmarks. No hay datos de otros agentes de *Ocarina of Time* ni de politicas equivalentes con los que establecer una comparacion.

## Limitaciones y advertencias

- Sin generalizacion demostrada: los cuatro estados iniciales excluidos del entrenamiento estan todos a media salud y a mas de 368 unidades, de modo que "reservado" es colineal con "lejano" y no existe comparacion emparejada.
- La tarea del jefe no esta resuelta: 8,33% de exito y una dispersion de 28,95% a 0 de 76 segun el estado inicial, lo que indica alta dependencia de las condiciones de arranque.
- `sjepa-p1.pt` se entreno con una sola semilla y su propio objetivo de entrenamiento pierde frente a un control trivial, aunque las sondas congeladas superen al suyo; son dos conclusiones distintas y no deben confundirse.
- `wm-obs-epoch120.pt` es un resultado negativo: barajar la accion cambia sus predicciones en un factor de 1,00 en el horizonte evaluado, por lo que no sirve para planificar.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni para redistribucion; hay que contactar con el autor.
- Sin idiomas ni capacidades de lenguaje: no es adecuado para tareas de NLP, atencion al cliente ni generacion de texto.
- Riesgo de sobreajuste al emulador y a la version del juego: la observacion depende de la decodificacion de memoria de Dolphin, que puede romperse con otras versiones del emulador o de la ROM.
- Los checkpoints se identifican por md5 en `artifacts/MANIFEST.json`; el autor advierte que existen copias con el mismo nombre en su S3 que corresponden a ejecuciones distintas, por lo que hay que verificar el hash antes de usar un fichero.
- La model card no reporta sesgos sociales ni de alucinacion en el sentido habitual; el riesgo relevante es la fragilidad de la politica ante estados no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordykieto/ppo-hyrule
- Dataset: https://huggingface.co/datasets/jordykieto/ppo-hyrule-data
- Repositorio de codigo: https://github.com/JordyKieto/ppo-hyrule
- Paper: https://github.com/JordyKieto/ppo-hyrule/blob/main/paper/paper.md
- Demo de la pelea completa contra Queen Gohma: https://youtu.be/FBD1wEsdY3E
- Demo de Deku Babas: https://youtu.be/fMMvd1HmMjI
- Investigacion relacionada (PufferMoBA-Dyna): https://github.com/JordyKieto/puffermoba-dyna
- Investigacion relacionada (neural-simulators): https://github.com/JordyKieto/neural-simulators
- Investigacion relacionada (carla-imitation-learning): https://github.com/JordyKieto/carla-imitation-learning
- Pagina de investigacion del autor: https://jordykieto.tech/research
