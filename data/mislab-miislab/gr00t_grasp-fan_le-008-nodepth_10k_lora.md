# MISLab-MiiSLab/gr00t_grasp-fan_Le-008-noDepth_10k_LoRA

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo de visión-lenguaje-acción (VLA) orientado a robótica. El adaptador pertenece a la organizacion MISLab-MiiSLab y su nomenclatura sugiere una tarea de agarre ("grasp") sobre un objeto tipo ventilador ("fan"), en la variante Le-008, sin entrada de profundidad ("noDepth") y con 10k pasos o muestras de entrenamiento.

El modelo no es un modelo de lenguaje generalista: es un adaptador de ajuste fino paramétrico eficiente que modifica el comportamiento del modelo base GR00T-N1.7-3B para una tarea robótica concreta de manipulación. Su relevancia radica en que demuestra el patrón habitual de especializacion de modelos VLA fundacionales mediante LoRA, lo que permite adaptar un modelo de 3B parámetros a un dominio específico con un artefacto de apenas 0,8 GB.

La informacion publicada es muy escasa: la model card conserva la plantilla sin rellenar, no se declara licencia, idiomas ni pipeline, y no hay resultados de evaluación. Cualquier uso en produccion requiere inspeccionar el adaptador y el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base NVIDIA GR00T-N1.7-3B (arquitectura del base no disponible en la informacion) |
| Parametros totales | No disponible (el modelo base tiene 3B; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria peft) |

Otros datos del repositorio:

| Parametro | Valor |
|---|---|
| ID | MISLab-MiiSLab/gr00t_grasp-fan_Le-008-noDepth_10k_LoRA |
| Autor | MISLab-MiiSLab |
| Modelo base referenciado | nvidia/GR00T-N1.7-3B (ruta local en snapshot 373d34e2723d928870157d07dc216a19a624b5bb) |
| Version de PEFT | 0.21.0 |
| Tamano del repositorio | 0,8 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-24 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango insertadas en las capas del modelo base que se entrenan mientras los pesos originales permanecen congelados. El modelo base declarado es NVIDIA GR00T-N1.7-3B, un modelo de la familia GR00T (Generalist Robot 00 Technology) de NVIDIA orientado a control robótico y manipulación. La arquitectura interna del base (composicion de codificador visual, backbone de lenguaje y cabezal de acciones) no esta detallada en la informacion disponible.

La nomenclatura del repositorio indica las condiciones del ajuste: tarea de agarre de un ventilador, variante "Le-008", entrenamiento sin observaciones de profundidad ("noDepth") y 10k (pasos de entrenamiento o episodios, no se especifica cual). No se documentan hiperparametros de LoRA (rango, alpha, capas objetivo), ni datos de entrenamiento, ni si hubo etapas de RLHF o DPO. El numero arxiv:1910.09700 presente en los tags corresponde a la referencia de la calculadora de impacto ambiental de Lacoste et al., no a un paper del modelo.

## Capacidades

- Control robótico de manipulación: adaptador especializado en una tarea de agarre ("grasp") sobre el objeto "fan", segun la nomenclatura del repositorio.
- Funcionamiento sin entrada de profundidad: la variante "noDepth" sugiere que el modelo opera con observaciones visuales RGB (u observaciones sin canal de profundidad), aunque no se detalla el formato de entrada.
- Integracion con el ecosistema PEFT: el adaptador se carga sobre el modelo base GR00T-N1.7-3B mediante la libreria PEFT.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes o multilingues propiamente dichas; el alcance declarado es la tarea robótica ajustada.

## Casos de uso

- Investigacion en modelos VLA: el adaptador sirve como ejemplo reproducible de ajuste fino LoRA de GR00T-N1.7-3B para una tarea de agarre concreta, permitiendo comparar configuraciones (con y sin profundidad, distintos pasos de entrenamiento) dentro de un mismo laboratorio.
- Manipulación robótica en laboratorio: el modelo se usaria para ejecutar politicas de agarre sobre el objeto "fan" en un entorno de experimentacion, siempre cargando el adaptador sobre el modelo base original.
- Evaluacion de especializacion low-rank: al ocupar solo 0,8 GB, permite auditar cuanta capacidad nueva aporta un LoRA frente al base congelado en una tarea de contacto físico.
- Estudio de sensibilidad a la modalidad de entrada: la variante "noDepth" facilita comparar rendimiento del mismo base con y sin canal de profundidad, útil para abaratar el hardware de percepcion del robot.
- Base para nuevos ajustes incrementales: el adaptador puede servir de punto de partida para entrenar LoRAs adicionales sobre tareas relacionadas (por ejemplo, otros objetos o condiciones de iluminacion).
- Benchmark interno de pipelines PEFT/GR00T: útil para validar versiones de la libreria PEFT (documentada en 0.21.0) y flujos de carga de adaptadores en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada. Como referencia, el adaptador pesa 0,8 GB y el modelo base GR00T-N1.7-3B tiene 3B parametros; a bf16 el base requeria aproximadamente 6 GB solo para pesos, mas activaciones y el adaptador.
- GPU recomendadas: no disponibles. No hay datos de pruebas en A100, H100, RTX 4090 u otras.
- Encaje en GPU de consumo: no confirmado; depende del base GR00T y de las dependencias de simulacion o robotica del entorno de inferencia.
- Opciones de despliegue: carga mediante PEFT sobre Hugging Face Transformers con el modelo base GR00T-N1.7-3B. No se documentan vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MISLab-MiiSLab/gr00t_grasp-fan_Le-008-noDepth_10k_LoRA | Adaptador LoRA sobre base 3B (adaptador no especificado) | No disponible | No disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | No disponible | No disponible | Referenciado como base; licencia no consultada en esta ficha |
| Otros adaptadores LoRA VLA | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma tarea (agarre de "fan" sin profundidad) con resultados publicados.

## Limitaciones y advertencias

- Model card vacia: la plantilla no ha sido rellenada, por lo que se desconocen detalles de entrenamiento, datos, evaluacion y uso previsto.
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion; hay que verificar por separado la licencia del adaptador y la de NVIDIA GR00T-N1.7-3B.
- Dependencia del modelo base: el adaptador es inutil sin los pesos del base GR00T-N1.7-3B en la version exacta del snapshot referenciado; incompatibilidades de version pueden romper la carga.
- Sin metricas de rendimiento: no existe evidencia publicada de tasa de exito del agarre ni de generalizacion a objetos o condiciones distintas de las de entrenamiento.
- Ambito muy restringido: el nombre indica ausencia de profundidad y una tarea concreta ("grasp-fan"); extrapolar a manipulacion general no esta respaldado.
- Riesgo en entornos fisicos: al tratarse de control robótico, fallos del modelo pueden causar daños materiales o incidentes de seguridad; se requiere validacion en simulacion y limites de seguridad en hardware real.
- Sin informacion sobre sesgos: no hay analisis de sesgos ni de robustez frente a cambios de iluminacion, camara u objeto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-008-noDepth_10k_LoRA
- Modelo base referenciado (NVIDIA GR00T-N1.7-3B): https://huggingface.co/nvidia/GR00T-N1.7-3B
- Libreria PEFT: https://github.com/huggingface/peft
- Referencia citada en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
