# DudePerson12/WolfAI-Navigation

## Resumen

WolfAI Navigation es un agente de refuerzo experimental que juega a Wolfenstein 3D a partir unicamente de pixeles renderizados. Lo desarrolla DudePerson12 como un fine-tune del modelo base WolfAI, y no es un modelo de lenguaje: emite controles de juego (movimiento, disparo, apertura de puertas) en lugar de tokens de texto. Su relevancia radica en que demuestra un pipeline completo de aprendizaje por refuerzo visual sobre un emulador real (AutoWolf/Wolf4SDL) con un presupuesto de parametros muy reducido, unos 1,85 millones en total, ejecutable en CPU en FP16 sin GPU ni profesor externo.

Arquitectura: encoder visual mas memoria recurrente mas un bloque de acciones tipo mezcla de expertos (MoE) compartido de tres pasadas. El checkpoint se entrena en dos etapas: una primera fase con recompensa y una segunda de navegacion con 39.354 transiciones en vivo y 270 actualizaciones PPO sobre las cabezas del actor y el critico. En la etapa de navegacion se premia el progreso hacia la salida por primera vez y las limpiezas reales del nivel.

El modelo es relevante como referencia de agente visual de bajo coste y como ejemplo de evaluacion honesta: el autor publica resultados reservados (8/36 limpiezas en E1M1, dificultad mas facil) y advierte explicitamente de que no es una mejora de tasa de exito ni evidencia de habilidad en la campana completa. No hay datos de benchmarks estandar de IA, solo metricas de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual + memoria recurrente + bloque de acciones MoE de tres pasadas (no transformer de texto) |
| Parametros totales | 1.849.449 (1,85 M) |
| Parametros activos | no disponible (el bloque MoE es compartido; no se publica el reparto por experto) |
| Longitud de contexto | no aplica (memoria recurrente; cada intento se limita a 2.000 observaciones) |
| Tipos de cuantizacion | no disponible; checkpoint publicado en FP16 |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | safetensors (indexado, `model.safetensors.index.json`) |
| Modelo base | DudePerson12/WolfAI (revision 4f191c2e49b376ff3b77bb1d5f2d8d33ac7a8756) |
| Pipeline | reinforcement-learning |
| Entorno | AutoWolf / Wolf4SDL, Wolfenstein 3D Episode 1 v1.4 (WL1) |
| Entradas en inferencia | solo pixeles renderizados y controles previos del propio agente |

## Arquitectura y entrenamiento

El modelo combina un encoder visual que procesa los pixeles del frame con una memoria recurrente que mantiene el estado a lo largo del episodio, y un bloque de acciones tipo mezcla de expertos compartido que se evalua en tres pasadas. El resultado son controles de juego discretos, no texto. El checkpoint completo en FP16 cabe en CPU y no requiere profesor, API ni grabaciones de entrada externas.

El entrenamiento es un fine-tune en dos etapas sobre los pesos originales de WolfAI. La etapa de navegacion utilizo 39.354 transiciones en vivo y 270 actualizaciones PPO aplicadas a las cabezas del actor y del critico. La senal de recompensa, solo durante entrenamiento, premia el primer progreso hacia la salida y las limpiezas reales del nivel. En evaluacion el agente recibe unicamente pixeles y sus propios controles previos, nunca datos del mapa ni estado privilegiado; el bot scriptado de AutoWolf/Wolf4SDL permanece desactivado. Cada intento es una sesion continua de juego limitada a 2.000 observaciones, con cuatro ticks de juego autenticos por observacion y sin reinicio de estado guardado.

## Capacidades

- Navegacion visual en primera persona dentro de E1M1 de Wolfenstein 3D a partir solo de pixeles.
- Emision de controles de juego: movimiento, giro, disparo y apertura de puertas.
- Memoria recurrente que sostiene el estado del episodio a lo largo de hasta 2.000 observaciones.
- Aprendizaje por refuerzo con PPO sobre cabezas de actor y critico.
- Politica autonoma sin profesor ni estado privilegiado en inferencia.
- Ejecucion en CPU sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle de juego.
- No tiene capacidades multilingues ni procesamiento de lenguaje.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo visual: sirve como banco de pruebas reproducible de un agente pixel-only sobre un emulador real, con pesos de 1,85 M y ejecucion en CPU, ideal para experimentar con recompensas y PPO a bajo coste.
- Docencia y divulgacion de RL: el checkpoint y los scripts permiten mostrar el ciclo completo observacion-accion-recompensa en un videojuego clasico sin infraestructura de GPU.
- Reproduccion de resultados: el repositorio incluye `reports/test.json`, `reports/selection.json` y `reports/training.json`, lo que facilita replicar la evaluacion reservada de 36 intentos en E1M1.
- Generacion de demostraciones en video: `render_navigation.py` permite grabar una partida medida con una semilla concreta y producir un MP4, util para material docente o articulos tecnicos.
- Estudio de arquitecturas MoE en agentes pequenos: el bloque de acciones compartido de tres pasadas es un objeto de analisis para comparar eficiencia frente a politicas densas de tamano similar.
- Punto de partida para nuevos fine-tunes: al ser un fine-tune sobre WolfAI, se puede reutilizar como inicializacion para experimentos de navegacion en otros mapas o niveles.
- Evaluacion de robustez de politicas visuales: las semillas publicadas (153 y 234 exitosas; 146 y 151 fallidas o agotadas) permiten estudiar varianza y modos de fallo.

## Benchmarks y rendimiento

Resultados de juego medidos por el autor en E1M1, dificultad mas facil, intentos reservados:

| Intento | Resultado | Tiempo en juego |
|---|---|---:|
| Semilla 153 | Limpieza | 44,63 s |
| Semilla 234 | Limpieza | 43,14 s |
| Semilla 146 | Muerte | 41,54 s |
| Semilla 151 | Tiempo agotado | 114,29 s |

Agregado: 8/36 limpiezas en los intentos reservados de E1M1. Tiempo mediano entre ejecuciones exitosas unicamente: 44,17 s para este checkpoint y 47,60 s para su predecesor inmediato. El autor advierte que esto no es una mejora de tasa de exito, ni un resultado oficial de SpeedrunBench, ni evidencia de habilidad en la campana completa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 GB; el checkpoint FP16 (1,85 M de parametros) se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; puede ejecutarse en cualquier GPU por su tamano minimo.
- Software necesario: Python 3.12, compilador C/C++, Git, CMake, Linux o WSL, y FFmpeg y DejaVu Sans si se graba video.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con `play.py` y `render_navigation.py` sobre AutoWolf/Wolf4SDL compilado con los parches incluidos.
- Latencia y throughput: no disponibles; dependen del hardware y de la compilacion. El autor advierte de que los resultados exactos pueden variar entre hardware y builds de software.
- Requisito adicional: ficheros legitimos de Wolfenstein 3D Episode 1 v1.4 (WL1), que no se distribuyen con el modelo.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Como referencia interna, el predecesor inmediato (WolfAI con ajuste de recompensa) logro tambien 8/36 limpiezas en los mismos intentos reservados, con tiempo mediano de 47,60 s frente a 44,17 s de este checkpoint.

| Modelo | Parametros | Contexto | Limpiezas E1M1 | Licencia |
|---|---|---|---|---|
| WolfAI Navigation | 1,85 M | no aplica (2.000 observaciones por intento) | 8/36 | GPL-2.0 |
| WolfAI (predecesor) | no disponible | no aplica | 8/36 | GPL-2.0 |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se evalua en E1M1 y en dificultad mas facil; no hay evidencia de habilidad en la campana completa.
- Tasa de exito baja: 8/36 limpiezas en los intentos reservados; el autor insiste en que no es una mejora de tasa de exito.
- Alta varianza entre semillas: resultados de limpieza, muerte y tiempo agotado en intentos distintos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso fuera del juego.
- Requiere ficheros de juego legitimos que no se redistribuyen; sin ellos no se puede ejecutar.
- Dependencia de un emulador concreto (AutoWolf/Wolf4SDL) y de parches y revisiones fijas; los resultados pueden variar segun hardware y build.
- Licencia GPL-2.0: impone obligaciones de copyleft si se redistribuye o modifica; revisar compatibilidad con uso comercial.
- El arte y las marcas del juego pertenecen a sus titulares; el clip de demostracion es fan art y no implica respaldo de id Software ni Bethesda.
- Riesgo de sobreajuste a la semilla y al mapa; no hay datos de generalizacion a otros niveles.
- No se han publicado sesgos, riesgos de alucinacion ni evaluaciones de robustez mas alla de los intentos de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DudePerson12/WolfAI-Navigation
- Modelo base WolfAI: https://huggingface.co/DudePerson12/WolfAI
- Video de limpieza (semilla 153): https://huggingface.co/DudePerson12/WolfAI-Navigation/resolve/main/examples/e1m1-seed153.mp4
- Video de intento fallido (semilla 146): https://huggingface.co/DudePerson12/WolfAI-Navigation/resolve/main/examples/e1m1-seed146.mp4
- Resultados de test: reports/test.json (en el repositorio)
- Seleccion de checkpoint: reports/selection.json (en el repositorio)
- Resumen de entrenamiento: reports/training.json (en el repositorio)
- Emulador AutoWolf: https://github.com/ioan-chera/AutoWolf
- Politica de recompensa: reward_policy.py (en el repositorio)
- Script de reproduccion: play.py (en el repositorio)
- Script de grabacion: render_navigation.py (en el repositorio)
