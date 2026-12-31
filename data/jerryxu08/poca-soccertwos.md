# jerryxu08/poca-SoccerTwos

## Resumen

`jerryxu08/poca-SoccerTwos` es un agente entrenado con el algoritmo POCA (Policy Optimization with Conditional Actions) mediante autoaprendizaje (*self-play*) sobre el entorno `SoccerTwos` de Unity ML-Agents, dentro del contexto de la Unit 7 del curso de Deep Reinforcement Learning de Hugging Face. El repositorio publica unicamente la politica exportada en formato ONNX junto con los ficheros YAML de configuracion del entrenamiento, por lo que no es un modelo de lenguaje ni un modelo generativo: es una politica de control para un entorno de simulacion 2v2.

No proporciona generacion de texto, razonamiento, codigo ni capacidades multilingues. Su relevancia es exclusivamente educativa y de investigacion en reinforcement learning multiagente: sirve como referencia reproducible de un entrenamiento completo de 5.010.982 pasos con autoaprendizaje y como ejemplo de exportacion de una politica ML-Agents a ONNX para inferencia local.

El repositorio no incluye datos de rendimiento, evaluacion ni licencia declarada, y el propio autor advierte que la tabla de clasificacion IA-vs-IA del curso no es funcional actualmente, por lo que la validacion del modelo debe hacerse localmente en el entorno Unity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de ML-Agents entrenada con POCA (Policy Optimization with Conditional Actions) y autoaprendizaje; arquitectura interna no disponible |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; el fichero ONNX tiene un tamano no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; no aplica (entrada por observaciones del entorno SoccerTwos) |
| Tipos de cuantizacion | No disponible; se distribuye ONNX sin cuantizacion declarada |
| Idiomas soportados | No aplica (modelo de RL, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`), mas `configuration.yaml` y `SoccerTwos.yaml` |

## Arquitectura y entrenamiento

El agente se entrenó con el algoritmo POCA implementado en Unity ML-Agents, una variante de policy gradient que condiciona las acciones en un espacio de acciones discretas y se emplea en los entornos de competicion de ML-Agents. El entrenamiento se realizo en modo *self-play*, de forma que el agente compite contra copias de si mismo en el entorno `SoccerTwos`, un escenario 2 contra 2 con dos equipos de agentes y control por episodios.

Segun la model card, el entrenamiento cubrio los 5.000.000 de pasos completos de la configuracion del curso, con cuatro reanudaciones tras interrupciones del programador, y la politica final se exporto en el paso 5.010.982. No se documentan el numero de tokens (no aplica), la composicion de los datos, ni el uso de RLHF o DPO; tampoco se detalla la arquitectura concreta de la red (capas, unidades, function de activacion) porque remite a los YAML de configuracion. Como innovacion tecnica destaca unicamente la exportacion a ONNX para permitir inferencia fuera del proceso de entrenamiento.

## Capacidades

- Control de agentes en el entorno `SoccerTwos` de Unity ML-Agents (partida 2v2 con autoaprendizaje).
- Inferencia via ONNX Runtime a partir de las observaciones que emite el entorno.
- Exportacion reproducible: se incluyen los YAML de configuracion del entrenamiento (`configuration.yaml` y `SoccerTwos.yaml`).
- No dispone de generacion de texto, vision, audio, tool calling, function calling, razonamiento multietapa ni capacidades multilingues.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Reproduccion del ejercicio de la Unit 7 del curso de Deep RL de Hugging Face: el modelo permite cargar una politica ya entrenada y verificar el resultado del entrenamiento con POCA y self-play sin repetir los 5.010.982 pasos.
- Inferencia local de una politica ML-Agents en Unity: se integraria el `SoccerTwos.onnx` en el target del entorno y se ejecutaria el agente en modo evaluacion para observar su comportamiento en partidos.
- Estudio de exportacion a ONNX: el repositorio ejemplifica el flujo completo de ML-Agents a ONNX e incluye la configuracion, util como plantilla para otros entornos de la misma libreria.
- Linea base para experimentos de RL multiagente: un investigador puede comparar posteriormente otras configuraciones (algoritmos, hiperparametros, arquitecturas de red) contra esta politica y sus ficheros YAML de referencia.
- Docencia y aprendizaje practico: sirve para ilustrar el ciclo entrenar, reanudar, exportar y desplegar en simulacion con interrupciones reales del procesamiento (cuatro reanudaciones).
- Integracion en pruebas de pipelines de simulacion: al ser un fichero ONNX autocontenido, se puede usar como entrada fija en tests de regresion de entorno, sin necesidad de reintrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, para el curso, solo se requiere subir un modelo entrenado y no existe puntuacion minima, y que la clasificacion IA-vs-IA no es operativa en este momento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al distribuirse como ONNX de una politica de ML-Agents, el consumo esperado es bajo y cabria en CPU o en cualquier GPU de gama baja, aunque el tamano exacto no se declara (el repositorio ocupa 0.0 GB).
- GPU recomendadas: no aplica un requisito minimo; cualquier GPU con soporte de ONNX Runtime-GPU serviria, y la CPU resulta suficiente.
- Consumer GPU: si cabria en practicamente cualquier GPU consumer y tambien en CPU; no se dispone de mediciones concretas.
- Opciones de despliegue: ONNX Runtime (proveedor CPU o CUDA), Unity ML-Agents en modo ONNX, y el propio entorno `SoccerTwos` para ejecutar la politica. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se identifican en la informacion modelos comparables de la misma categoria. Como referencia contextual, los propios ejemplos de la Unit 7 (POCA con self-play en `SoccerTwos`) constituyen el mismo tipo de artefacto, pero no se dispone de sus datos de parametros, entrenamiento ni rendimiento.

## Limitaciones y advertencias

- La model card advierte de que la funcionalidad de clasificacion IA-vs-IA del curso no esta operativa, por lo que no hay validacion publica del rendimiento del agente fuera de la ejecucion local.
- No se declara licencia: el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No hay datos de evaluacion ni de numero de victorias o puntuacion, de modo que no puede acreditarse la calidad de la politica ni su generalizacion frente a otros oponentes.
- El entrenamiento sufrio cuatro reanudaciones tras interrupciones del programador; el autor indica que el trabajo final se completo con normalidad, pero no se aporta registro de las metricas intermedias.
- Riesgo de sobreajuste al entorno `SoccerTwos` y a una configuracion concreta de ML-Agents: la politica no es transferible sin reentrenamiento a otros entornos ni tareas.
- No aplican sesgos linguisticos ni riesgo de alucinacion entendidos en sentido de modelos de lenguaje; las principales fuentes de error serian la deriva de la politica frente a oponentes no vistos y la dependencia de la version de ML-Agents y de Unity usadas en el entrenamiento.
- No se documentan las dependencias exactas (version de Unity, version de ML-Agents, arquitectura de red), lo que dificulta la reproduccion fiel.
- No se especifican restricciones de contexto ni de idioma porque el modelo no procesa ni genera texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jerryxu08/poca-SoccerTwos
- Fichero de politica: https://huggingface.co/jerryxu08/poca-SoccerTwos/blob/main/SoccerTwos.onnx
- Ficheros de configuracion: https://huggingface.co/jerryxu08/poca-SoccerTwos/blob/main/configuration.yaml y https://huggingface.co/jerryxu08/poca-SoccerTwos/blob/main/SoccerTwos.yaml
- Curso de Deep Reinforcement Learning de Hugging Face (contexto de la Unit 7): https://huggingface.co/deep-rl-class
- Documentacion de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
