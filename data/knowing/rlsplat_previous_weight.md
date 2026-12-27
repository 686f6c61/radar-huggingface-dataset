# Knowing/RLSplat_previous_weight

## Resumen

RLSplat (versión de pesos previos) es un checkpoint de inferencia desarrollado por el usuario Knowing para la tarea de síntesis de vistas novedosas (novel view synthesis) mediante 3D Gaussian Splatting con una arquitectura feed-forward. Se trata de un modelo de visión por computador, no de un modelo de lenguaje: procesa vistas de contexto y genera representaciones gaussianas 3D para renderizar nuevas vistas de una escena.

El repositorio contiene pesos en formato Safetensors exportados a partir de un checkpoint de entrenamiento de 5.000 pasos sobre el conjunto de datos RE10K (RealEstate10K), con un número dinámico de vistas de contexto de entre 2 y 24 (máximo 24). El peso total del repositorio es de 1,5 GB.

Es relevante señalar que estos pesos corresponden a una versión anterior: fueron entrenados antes de una corrección en el rango de entrada del backbone DVLT, por lo que solo funcionan con el código previo a dicha corrección. Los pesos actuales se encuentran en el repositorio `Knowing/RLSplat`. El modelo no dispone de licencia declarada ni de idiomas soportados, dado que no es un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DVLT con cabeza de 3D Gaussian Splatting, feed-forward |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); vistas de contexto dinamicas entre 2 y 24, maximo 24 |
| Tipos de cuantizacion | no disponible (checkpoint en Safetensors de precision completa) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportado desde checkpoint Lightning) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque feed-forward para 3D Gaussian Splatting: a partir de un conjunto de vistas de contexto de una escena, predice directamente una representacion de gaussianas 3D que permite renderizar vistas novedosas. El backbone empleado es DVLT, sobre el que se ancla la cabeza de prediccion de gaussianas.

El checkpoint fue exportado a partir de un checkpoint de entrenamiento de Lightning de 5.000 pasos sobre RE10K (RealEstate10K). El numero de vistas de contexto es dinamico entre 2 y 24, con un maximo de 24. No se incluyen el estado del optimizador, los metadatos de entrenamiento ni tensores exclusivos de entrenamiento. Esta version concreta fue entrenada antes de una correccion en el rango de entrada del backbone DVLT, de modo que solo es compatible con el codigo anterior a esa correccion; los pesos actuales estan en `Knowing/RLSplat`.

## Capacidades

- Sintesis de vistas novedosas (novel view synthesis) a partir de vistas de contexto de una escena.
- Generacion de representaciones 3D Gaussian Splatting de forma feed-forward, sin optimizacion por escena.
- Manejo de un numero dinamico de vistas de contexto (entre 2 y 24).
- Inferencia exclusiva: el checkpoint es solo para inferencia.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de audio.

## Casos de uso

- Reconstruccion de escenas interiores para realidad aumentada: el modelo genera gaussianas 3D a partir de unas pocas vistas de contexto de una habitacion, permitiendo renderizar nuevos puntos de vista en aplicaciones de AR sin optimizacion por escena.
- Renderizado de recorridos virtuales en inmobiliaria: a partir de fotografias de una vivienda (similar a RE10K), se sintetizan vistas intermedias para generar un tour navegable de forma feed-forward.
- Evaluacion de investigacion en novel view synthesis: el checkpoint sirve como referencia para reproducir resultados sobre RE10K con el codigo de evaluacion oficial.
- Generacion de datos sinteticos para entrenamiento de otros modelos de vision: las vistas novedosas renderizadas pueden ampliar conjuntos de datos de deteccion o segmentacion.
- Prototipado de pipelines de 3D Gaussian Splatting en entornos de investigacion, usando la configuracion de evaluacion `re10k` del repositorio.
- Comparativas de arquitecturas feed-forward frente a metodos de optimizacion por escena, empleando este checkpoint como linea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,5 GB en Safetensors, por lo que los pesos en precision completa ocupan del orden de 1,5 GB y la VRAM total dependera del numero de vistas de contexto y de la resolucion (no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por el tamano del checkpoint (1,5 GB) es plausible en GPUs de consumo con VRAM suficiente, pero no hay dato oficial.
- Opciones de despliegue: inferencia mediante el codigo de evaluacion oficial de RLSplat (PyTorch/Lightning) con `checkpointing.load=hf://Knowing/RLSplat_previous_weight/re10k-24view/model.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (los resultados de busqueda web corresponden a la pelicula "Knowing" y no son relevantes).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLSplat (previous weights) | no disponible | 2-24 vistas | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estos pesos son una version anterior: solo son compatibles con el codigo previo a la correccion del rango de entrada del backbone DVLT. Con el codigo actual pueden producir resultados incorrectos; deben usarse los pesos de `Knowing/RLSplat`.
- Checkpoint solo de inferencia: no incluye estado del optimizador ni metadatos de entrenamiento, por lo que no es apto para reanudar entrenamiento.
- Entrenado exclusivamente sobre RE10K (escenas de interiores/inmobiliarias); el rendimiento en otros dominios no esta documentado.
- Licencia no declarada: existe incertidumbre sobre las condiciones de uso comercial.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, codigo o agentes.
- Riesgo de artefactos visuales o alucinacion geometrica en vistas alejadas de las vistas de contexto: no cuantificado en la informacion disponible.
- Numero de vistas de contexto limitado a un maximo de 24.

## Enlaces

- Hugging Face: https://huggingface.co/Knowing/RLSplat_previous_weight
- Pesos actuales: https://huggingface.co/Knowing/RLSplat
- Codigo de evaluacion: https://github.com/K-nowing/RLSplat/tree/release/evaluation-only-iclr26
