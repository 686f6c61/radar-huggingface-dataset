# lorn666/sft_grpo_forward_inkling2mini_search_r1_policy

## Resumen

Este repositorio contiene una coleccion de adaptadores LoRA de tipo PEFT resultantes de un proceso de ajuste supervisado (SFT) realizado sobre los rollouts de una ejecucion de aprendizaje por refuerzo con GRPO y el framework Search-R1. El modelo base es thinkingmachines/Inkling-2-Mini, y el autor del repositorio es el usuario lorn666. El objetivo del experimento es estudiar como evoluciona la politica de un modelo sometido a RL con busqueda multi-turno en Wikipedia cuando se le aplica SFT sobre sus propias trayectorias, tanto correctas como incorrectas.

El repositorio no contiene pesos completos del modelo, sino instantaneas de adaptadores LoRA (rango 32) exportadas cada 25 pasos de actualizacion, desde el paso 25 hasta el 150. Cada carpeta corresponde a un paso de evaluacion e incluye un fichero export_info.json con metadatos del entrenamiento. Es, por tanto, material de investigacion mas que un modelo listo para produccion.

La relevancia es acotada: se trata de un artefacto de experimentacion sobre tecnicas de RL con herramientas de busqueda (Search-R1) y SFT sobre rollouts propios, sin model card completa, sin licencia declarada y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptadores LoRA de rango 32; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se exportan en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptadores PEFT LoRA en fp32, exportados por save_weights_external de Tinker; fichero export_info.json por paso |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, del que no se proporcionan detalles de arquitectura en la informacion disponible. Sobre el se aplica un adaptador LoRA de rango 32 nuevo, entrenado mediante SFT con el framework Tinker. El entrenamiento consiste en ajuste supervisado sobre los propios rollouts de una ejecucion de RL con GRPO y Search-R1 (busqueda multi-turno en Wikipedia): en cada paso de RL t se genera un conjunto de 128 preguntas por 8 muestras (correctas o incorrectas) y se realiza una actualizacion de SFT con perdida NLL promediada por token sobre los tokens muestreados por el modelo. Se usan el optimizador de la ejecucion de RL (AdamW con betas 0.9 y 0.95, learning rate constante de 1.6e-4) y se guardan instantaneas cada 25 actualizaciones hasta el paso 150.

La innovacion metodologica del experimento es el propio esquema de "SFT sobre rollouts de RL": en lugar de entrenar solo con datos curados, se reentrena la politica con sus propias trayectorias, incluyendo las incorrectas, para estudiar el efecto sobre el comportamiento de busqueda. No se detallan en la informacion disponible innovaciones de arquitectura como atencion lineal, decodificacion especulativa ni modos de razonamiento.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base (no verificables con la informacion disponible).
- Busqueda multi-turno en Wikipedia como parte del flujo entrenado con Search-R1: el modelo aprende a emitir consultas y consumir resultados a lo largo de varios turnos.
- Ajuste fino mediante LoRA cargable sobre el base, lo que permite evaluar distintos pasos de entrenamiento por separado.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el esquema Search-R1 implica interaccion con una herramienta de busqueda.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre RL con herramientas: el repositorio permite reproducir y analizar como evoluciona la politica de busqueda paso a paso, comparando los adaptadores de los pasos 25, 50, ..., 150 sobre el mismo modelo base.
- Estudio de SFT sobre rollouts propios: util para medir si el reentrenamiento supervisado con trayectorias correctas e incorrectas mejora o degrada la calidad de las consultas generadas en tareas de busqueda.
- Analisis de estabilidad del entrenamiento: al disponer de instantaneas cada 25 actualizaciones con el mismo optimizador, se puede trazar la curva de aprendizaje y detectar colapso o sobreajuste.
- Reproduccion de experimentos Search-R1: el adaptador puede cargarse sobre thinkingmachines/Inkling-2-Mini para replicar el pipeline de busqueda multi-turno descrito en el dataset de rollouts asociado.
- Construccion de agentes de busqueda documental: el modelo ajustado podria emplearse como componente de un agente que consulta una base tipo Wikipedia y sintetiza respuestas, aunque requiere validacion previa.
- Docencia y formacion: sirve como ejemplo practico de como se estructura un experimento de RL con GRPO, exportacion de LoRA con Tinker y organizacion de checkpoints por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se indican. Los adaptadores LoRA son ligeros (rango 32, fp32) y anaden un coste marginal.
- GPU recomendadas: no disponible; condicionado por el modelo base.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base (por ejemplo, con transformers y peft); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores LoRA de investigacion sobre politicas de busqueda) ni de datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion, lo que impide su adopcion en produccion sin aclaracion previa.
- Model card incompleta: no hay informacion sobre sesgos, idiomas, contexto, cuantizaciones ni evaluacion de calidad.
- Es un artefacto de investigacion: los adaptadores son instantaneas intermedias de un experimento de RL, no un modelo final validado.
- El adaptador deja base_model_name_or_path vacio en su configuracion; es necesario cargarlo explicitamente sobre thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de busqueda, el modelo puede generar consultas erroneas o sintetizar resultados de forma incorrecta.
- Entrenado sobre rollouts propios, incluidas trayectorias incorrectas: puede heredar y amplificar errores sistematicos de la politica de RL.
- Sin datos de benchmarks ni de evaluacion independiente: no es posible afirmar mejoras de rendimiento frente al modelo base.
- Idiomas y sesgos: no disponibles; no se puede garantizar un comportamiento adecuado fuera del dominio de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lorn666/sft_grpo_forward_inkling2mini_search_r1_policy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts del run de RL: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Instantaneas de la politica de RL en los mismos pasos: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
