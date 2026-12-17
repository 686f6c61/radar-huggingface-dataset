# KhaoDoesDev/doom-health-gathering-short

## Resumen

`KhaoDoesDev/doom-health-gathering-short` es un checkpoint de aprendizaje por refuerzo entrenado con Sample Factory sobre el entorno ViZDoom "Health Gathering Supreme". El autor lo describe explicitamente como una prueba de humo (smoke run) de APPO con 24.576 pasos de entorno, un unico worker y dos entornos, destinada a verificar que el pipeline de entrenamiento y evaluacion genera artefactos correctamente. No es una politica competitiva.

El modelo no es un LLM ni un modelo de lenguaje: es un agente de reinforcement learning para un entorno de videojuego en primera persona. Su relevancia es practica para quien necesite un ejemplo minimo reproducible de entrenamiento APPO con Sample Factory y ViZDoom, con el que validar instalacion, configuracion de workers, generacion de logs de TensorBoard y grabacion de replays antes de lanzar experimentos mayores.

El repositorio ocupa aproximadamente 0,1 GB y se publica bajo la libreria `sample-factory`, con pipeline `reinforcement-learning`. No se declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning (APPO, Sample Factory) sobre observaciones de ViZDoom; arquitectura de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de Sample Factory, ~0,1 GB) |

## Arquitectura y entrenamiento

El agente se entrena con APPO (Asynchronous Proximal Policy Optimization), el algoritmo implementado en Sample Factory, sobre el entorno ViZDoom "Health Gathering Supreme". La model card indica una configuracion minima: 24.576 pasos de entorno, un solo worker y dos entornos en paralelo. No se especifica la red neuronal empleada (tipo de encoder visual, capas, dimensiones de las capas ocultas) ni hiperparametros como tasa de aprendizaje, tamano de lote, coeficiente de entropia o numero de epochs por actualizacion.

Tampoco se documenta ningun esquema de recompensa adicional, curriculum, preentrenamiento ni tecnicas de exploracion mas alla de las propias de APPO. El objetivo declarado del run es unicamente comprobar la generacion de artefactos de entrenamiento y evaluacion, incluyendo un video de replay tras ejecutar un episodio de evaluacion local.

## Capacidades

- Control de un agente en el entorno ViZDoom "Health Gathering Supreme" a partir de observaciones del juego.
- Entrenamiento y evaluacion mediante Sample Factory con el algoritmo APPO.
- Generacion de logs compatibles con TensorBoard durante el entrenamiento.
- Generacion de un video de replay del episodio de evaluacion.
- No soporta generacion de texto, codigo, matematicas, vision general ni tool calling.
- No es un modelo de lenguaje: no tiene capacidades multilingues ni modo de razonamiento.
- No esta pensado para uso como agente en produccion ni para transferencia a otros entornos sin reentrenamiento.

## Casos de uso

- Validacion de instalacion de Sample Factory y ViZDoom: sirve para comprobar que el entorno, las dependencias graficas y la libreria funcionan antes de invertir en entrenamientos largos.
- Prueba de humo de pipelines de CI: permite verificar en pocos minutos que el flujo de entrenamiento produce checkpoints, logs de TensorBoard y replays sin errores.
- Referencia minima de configuracion APPO: util para comparar hiperparametros y estructura de configuracion frente a runs propios con mas workers y mas pasos.
- Depuracion de grabacion de video: el replay generado permite comprobar que la integracion de grabacion de episodios funciona en el entorno concreto.
- Docencia y tutoriales de RL: ejemplo pequeno y reproducible para explicar el ciclo entrenamiento-evaluacion-replay en Sample Factory.
- Base para experimentos posteriores: punto de partida para escalar a un numero mayor de pasos y workers sobre el mismo entorno, aunque el checkpoint en si no aporta una politica util.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que se ejecuto un episodio de evaluacion local y se genero un video de replay, sin reportar recompensa media, tasa de exito ni comparacion con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una politica de RL para ViZDoom, el requisito depende de la red no documentada y del renderizado del entorno.
- GPU recomendadas: no disponibles en la informacion proporcionada. ViZDoom puede ejecutarse en CPU, pero Sample Factory esta orientado a GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,1 GB) y la configuracion minima (un worker, dos entornos), aunque no se confirma en la model card.
- Opciones de despliegue: Sample Factory para entrenamiento y evaluacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El unico dato de entrenamiento es 24.576 pasos de entorno con un worker y dos entornos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints de ViZDoom ni resultados que permitan comparar parametros, rendimiento o licencia con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no es una politica competitiva: 24.576 pasos de entorno con un worker y dos entornos es un presupuesto de entrenamiento minimo.
- No hay licencia declarada, por lo que el uso comercial y la redistribucion quedan sin marco legal claro.
- No se documenta la arquitectura de red ni los hiperparametros, lo que dificulta reproducir el entrenamiento con exactitud.
- El checkpoint esta ligado al entorno ViZDoom "Health Gathering Supreme"; no se espera transferencia directa a otras tareas.
- No se reportan metricas de rendimiento, por lo que no es posible evaluar su calidad mas alla de la verificacion de artefactos.
- Al ser un run de verificacion, el riesgo de sobreajuste al episodio de evaluacion o de comportamiento degenerado es alto y no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/doom-health-gathering-short
- Sample Factory (libreria referenciada en la model card): no se incluye enlace en la informacion proporcionada
- ViZDoom (entorno referenciado en la model card): no se incluye enlace en la informacion proporcionada
