# jibaoyuan/GraSLA-Models

## Resumen

GraSLA-Models es el repositorio oficial de pesos de GraSLA (Grasp-prior Spatial-Language-Action), un modelo de manipulacion robotica condicionado por lenguaje desarrollado por Jibao Yuan y colaboradores. El modelo resuelve el problema de la manipulacion de objetos mediante un enfoque Spatial-Language-Action que incorpora hipotesis de agarre (grasp hypotheses) en 6 grados de libertad como priors geometricos, proporcionando al agente informacion estructural sobre como sujetar un objeto antes de ejecutar la accion.

El checkpoint publicado esta entrenado sobre el benchmark LIBERO y tiene 0,29 mil millones de parametros (1,79 GB en disco). Es un modelo pequeno en comparacion con los VLA habituales, lo que facilita su despliegue en laboratorios con recursos limitados. La relevancia actual radica en que propone una alternativa ligera a los grandes modelos de vision-lenguaje-accion, utilizando priors geometricos explicitos en lugar de escalar el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spatial-Language-Action (SLA) con priors geometricos de agarre 6-DoF; detalles internos no disponibles |
| Parametros totales | 0,29 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por instrucciones en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`grasla_libero.pt`) |

## Arquitectura y entrenamiento

GraSLA es un modelo Spatial-Language-Action que integra hipotesis de agarre en 6 grados de libertad como priors geometricos dentro del bucle de control. Segun la model card, el checkpoint publicado ha sido entrenado sobre el conjunto de datos LIBERO; no se especifican el numero de tokens, la composicion del dataset ni si se emplearon fases de RLHF o DPO. El checkpoint incluye pesos del modelo, pesos EMA, estadisticas de normalizacion y configuracion.

El modelo tiene 0,29 B de parametros y esta disenado como una propuesta ligera frente a los VLA de gran escala. La innovacion principal descrita en el titulo del articulo es el uso de hipotesis de agarre como priors geometricos, lo que sugiere que el modelo combina una representacion espacial con el lenguaje y la accion para guiar la manipulacion fisica. No se dispone de detalles adicionales sobre la arquitectura interna (tipo de encoder visual, decoder de acciones, mecanismo de fusion) en la informacion proporcionada.

## Capacidades

- Manipulacion robotica condicionada por lenguaje natural.
- Generacion de hipotesis de agarre en 6 grados de libertad como prior geometrico.
- Ejecucion de tareas sobre el benchmark LIBERO, LIBERO+ y LIBERO-Pro.
- Integracion con el pipeline de evaluacion `grasla-eval-libero`, `grasla-eval-libero-plus` y `grasla-eval-libero-pro`.
- Tareas espaciales y de interaccion con objetos propios de los entornos LIBERO.
- No se documentan capacidades de tool calling, agentes multi-paso, vision generativa ni audio en la informacion disponible.

## Casos de uso

- Evaluacion academica en manipulacion robotica: el checkpoint permite reproducir resultados sobre LIBERO, LIBERO+ y LIBERO-Pro mediante los scripts oficiales, siendo util para comparar metodos de VLA ligeros.
- Investigacion en priors geometricos: el modelo sirve como base para estudiar como las hipotesis de agarre 6-DoF afectan el rendimiento en tareas de manipulacion condicionadas por lenguaje.
- Despliegue en laboratorios con recursos limitados: con 0,29 B de parametros y 1,79 GB de checkpoint, el modelo se puede cargar en GPUs de gama media y consumer, facilitando experimentos con presupuesto de computo reducido.
- Base para fine-tuning en entornos propios: al estar bajo licencia Apache 2.0 y en formato PyTorch, puede adaptarse a nuevos entornos robotizados partiendo del checkpoint preentrenado.
- Prototipado de politicas de agarre: el modulo de hipotesis 6-DoF puede reutilizarse para generar candidatos de agarre en pipelines de planificacion de movimiento.
- Benchmarking comparativo de VLA: el modelo permite ser integrado en estudios comparativos frente a otros metodos de manipulacion condicionada por lenguaje, aunque no se publican cifras en la model card.
- Validacion en simulacion: las tareas LIBERO permiten validar politicas antes de trasladarlas a un entorno real, dado que la model card incluye un video de demostracion en mundo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Dado el tamano de 0,29 B de parametros y un checkpoint de 1,79 GB (que incluye pesos EMA y estadisticas), la inferencia en precision completa deberia caber comodamente en GPUs consumer de 8-12 GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no especificadas; previsiblemente apta para GPUs consumer (RTX 3060, RTX 4090) y GPUs de datacenter (A100, H100) para entrenamiento y evaluacion.
- Cabe en consumer GPU: si, segun el tamano del checkpoint, aunque no se documenta oficialmente.
- Opciones de despliegue: script propio `grasla-eval-libero` y entorno Python/PyTorch del repositorio GitHub; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| GraSLA | 0,29 B | no disponible | Apache 2.0 | Hugging Face + GitHub + paper |
| Alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado esta entrenado unicamente sobre LIBERO; el rendimiento fuera de ese dominio no esta documentado.
- No se especifican los idiomas soportados en las instrucciones de lenguaje natural ni la cobertura linguistica real.
- No hay datos publicados de benchmarks en la model card, por lo que las afirmaciones de rendimiento no pueden verificarse con cifras.
- Las capacidades de generalizacion a entornos reales no estan cuantificadas; solo existe un video de demostracion.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- Aunque la licencia es Apache 2.0, el uso comercial en produccion robotica real requeriria validacion adicional por no existir datos de rendimiento fuera de simulacion.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica una adopcion todavia muy baja y poca validacion por parte de la comunidad.
- No se detalla la arquitectura interna ni los requisitos de entorno, por lo que la integracion depende de las instrucciones del repositorio GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraSLA-Models
- Paper: https://arxiv.org/abs/2611.15659
- Project Page: https://minakanmi-yuki.github.io/GraSLA/
- GitHub: https://github.com/Minakanmi-Yuki/GraSLA
- Dataset: https://huggingface.co/datasets/jibaoyuan/GraSLA-Datasets
- YouTube: https://youtu.be/FY_sRgdKLm0
