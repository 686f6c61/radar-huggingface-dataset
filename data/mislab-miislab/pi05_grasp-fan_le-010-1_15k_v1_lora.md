# MISLab-MiiSLab/pi05_grasp-fan_Le-010-1_15k_v1_Lora

## Resumen

`pi05_grasp-fan_Le-010-1_15k_v1_Lora` es un adaptador LoRA publicado por el grupo MISLab-MiiSLab sobre el modelo base `lerobot/pi05_base`. No se trata de un modelo de lenguaje generalista, sino de un ajuste fino orientado a una tarea concreta de robotica (a juzgar por el nombre del repositorio, una tarea de agarre o manipulacion de un ventilador o componente asociado, con identificador de experimento Le-010-1 y 15.000 pasos de entrenamiento). El modelo base pertenece a la familia pi0 de Physical Intelligence, integrada en el ecosistema LeRobot de Hugging Face para politicas vision-lenguaje-accion (VLA).

El repositorio contiene unicamente los pesos del adaptador en formato safetensors bajo la libreria PEFT (version 0.21.0), con un tamano total de 0,2 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo. La model card es la plantilla por defecto de Hugging Face sin cumplimentar: no documenta datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. Cualquier dato no confirmado se marca como "no disponible" en esta ficha.

Su relevancia es acotada: sirve como ejemplo de adaptacion de bajo coste de una politica VLA para una tarea robotica especifica, y es util para quien quiera reproducir el flujo de trabajo de PEFT sobre LeRobot. No debe confundirse con un modelo de proposito general ni usarse fuera del dominio robotico para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `lerobot/pi05_base` (politica vision-lenguaje-accion de la familia pi0) |
| Parametros totales | no disponible (el adaptador ocupa 0,2 GB en safetensors; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT 0.21.0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de bajo rango inyectadas en las capas del modelo base `lerobot/pi05_base`, que a su vez es una politica VLA de la familia pi0 de Physical Intelligence. La familia pi0 combina un backbone vision-lenguaje con un cabezal de accion para generar comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural, pero la model card no aporta detalles sobre la configuracion concreta del backbone, el numero de parametros ni la dimension del espacio de acciones.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens o episodios, la composicion de las trayectorias, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento. El nombre del repositorio sugiere 15.000 pasos de entrenamiento (`15k`) y un identificador de tarea (`grasp-fan_Le-010-1`), pero estos datos no estan confirmados en la documentacion. Tampoco se detallan hiperparametros del LoRA (rango, alpha, dropout) ni la precision de entrenamiento.

## Capacidades

- Control robotico por imitacion: el adaptador esta pensado para generar acciones motoras a partir de observaciones visuales, siguiendo el paradigma VLA del modelo base.
- Ejecucion de una tarea especifica de agarre o manipulacion, segun el identificador del repositorio.
- Reutilizacion del conocimiento del modelo base pi05, que aporta percepcion visual y comprension de instrucciones.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes multi-paso, modo thinking, vision general, audio ni capacidades multilingues en este adaptador concreto.
- No se documentan capacidades de generacion de texto, codigo o matematicas; el adaptador hereda las del modelo base, pero no se especifican.

## Casos de uso

- Investigacion en robotica de manipulacion: reproducir el ajuste fino de una politica VLA sobre una tarea de agarre concreta usando PEFT y LeRobot, comparando el adaptador con el modelo base.
- Prototipado de politicas de agarre en laboratorio: desplegar el adaptador sobre el modelo base pi05 para evaluar el comportamiento en un entorno controlado antes de escalar a produccion.
- Docencia y formacion: usar el repositorio como ejemplo practico de como se estructura un adaptador LoRA para politicas roboticas en Hugging Face.
- Benchmarking interno: medir la mejora del adaptador frente al modelo base en la tarea `grasp-fan` usando las metricas de exito que defina el equipo.
- Integracion en pipelines de LeRobot: cargar el adaptador con la libreria PEFT 0.21.0 y combinarlo con el modelo base para experimentos de evaluacion en simulacion.
- Base para nuevos ajustes: partir de este adaptador como inicializacion para tareas relacionadas y reducir el coste de entrenamiento frente a partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende del modelo base `lerobot/pi05_base`, cuyos requisitos no se documentan en el repositorio.
- GPU recomendadas: no disponible. Al tratarse de una politica VLA, es habitual requerir GPU con memoria suficiente para el backbone visual y el cabezal de accion, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga mediante la libreria PEFT 0.21.0 sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de la misma tarea ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- La model card esta sin cumplimentar: no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- El adaptador solo funciona junto al modelo base `lerobot/pi05_base`; no es un modelo autonomo.
- El nombre del repositorio sugiere una tarea muy especifica (`grasp-fan`), por lo que su generalizacion a otras tareas roboticas es dudosa.
- Riesgo de sobreajuste al entorno de entrenamiento: sin datos de evaluacion no se puede estimar la robustez ante cambios de iluminacion, posicion de objetos o variaciones del entorno.
- Sin informacion sobre idiomas ni capacidades linguisticas; no debe usarse como modelo de lenguaje.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El identificador de fecha del repositorio (2026-12-08) es posterior a la fecha habitual de publicacion; conviene verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-010-1_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Libreria PEFT: https://github.com/huggingface/peft
- Ecosistema LeRobot: https://github.com/huggingface/lerobot
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
