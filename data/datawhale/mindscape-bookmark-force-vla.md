# Datawhale/mindscape-bookmark-force-vla

## Resumen

Mindscape Bookmark Force-VLA es un conjunto de checkpoints de politica visomotora y sensible a la fuerza basados en la arquitectura pi0.5 (pi05) del ecosistema LeRobot, publicados por Datawhale (equipo Embodied+, UCAS, hackathon DDC 2026). El modelo resuelve una tarea de manipulacion robotica muy concreta: pintar con pincel sobre un marcapaginas de papel con un brazo AIRBOT P7 equipado con pinza G2P y controlador RDK S600, incluyendo caligrafia y acuarela. Se distribuyen dos variantes: una politica puramente visual de 7 grados de libertad y otra enriquecida con senales de fuerza/par de 6 ejes (14 dimensiones de estado, 8 de accion).

La relevancia tecnica esta en el control hibrido fuerza-posicion: la variante force-aware anade un bucle interno de admitancia en Z a 500 Hz y demuestra tolerancia a perturbaciones fisicas (desplazamiento de paleta de +6/-5 mm con error XY de 0,08 mm) y cero sobrepresion en una secuencia encadenada de 7 etapas. El modelo consume exclusivamente RGB a 3x224x224 desde camara cenital y de muneca; no requiere profundidad.

El repositorio ocupa 9,5 GB e incluye pesos en safetensors, configuracion de pre/postprocesado y videos de validacion en Isaac Sim 5.1. La licencia es Apache 2.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) porque no es un modelo de lenguaje: es una politica robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05) vision-language-action, PI05Policy de LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada de imagenes 3x224x224 + vector de estado) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponible (prompts de habilidad en ingles, 4 skills fijas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, policy_preprocessor/postprocessor en json y safetensors) |

## Arquitectura y entrenamiento

Se trata de una politica VLA pi0.5 implementada en LeRobot. La variante `pi05_ab_v2_full` (paso 008000) usa observaciones de dos camaras RGB a 3x224x224 mas un vector de estado de 7 dimensiones (j1..j7) y produce acciones de 7 dimensiones (q_target). Se entreno sobre 399 trayectorias y 34.434 fotogramas durante 8.000 pasos con batch de 24. La variante `pi05_force_v1` (paso 004000) amplia el estado a 14 dimensiones anadiendo fuerzas y pares (fx, fy, fz, tx, ty, tz) y un flag de contacto, y emite 8 dimensiones de accion (7 de posicion mas fz_target). Se entreno durante 4.000 pasos con batch de 24 sobre trayectorias etiquetadas con fuerza.

La innovacion principal es el control hibrido: un bucle interno de admitancia en Z a 500 Hz combinado con calibracion del plano Z por 3 o 5 puntos usando el sensor F/T de 6 ejes, en lugar de mapas de profundidad. El sistema se valido en simulacion Isaac Sim 5.1 con pincel de marta de 10 grados de libertad, ondas de tinta en agua somera y esponja viscoelastica, y en el robot real AIRBOT P7 + G2P. No se documentan detalles sobre volumen de tokens, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de acciones motrices de 7 grados de libertad (posicion articular q_target) condicionadas a imagenes RGB y estado.
- Control sensible a fuerza: prediccion de fz_target y lectura de 6 ejes de fuerza/par mas flag de contacto.
- Ejecucion de 4 habilidades linguisticas: alinear pincel al inicio del marcapaginas, mojar en tintero negro, pintar sol rojo y pintar tallo de bambu.
- Tolerancia a perturbaciones visuales y fisicas: exito del 40% al 100% en perturbaciones no vistas de marcapaginas y paleta (variante visual); error XY de 0,08 mm ante desplazamiento de paleta de +6/-5 mm (variante force).
- Encadenamiento multi-etapa: rollout de 3 capas con 7/7 etapas correctas y cero sobrepresion o colisiones.
- Pintura de gran formato en ruta A: lienzo de 300x225 mm con 7.417 trazos.
- Inferencia rapida: 13,2-15,5 ms por paso en la variante visual; 32,9 ms por paso en la variante force.
- No soporta tool calling, agentes genericos, vision semantica general, audio ni razonamiento multi-paso fuera del dominio de pintura.

## Casos de uso

- Automatizacion de caligrafia y acuarela robotica: el modelo ejecuta trazos de pincel sobre papel con control de presion, adecuado para demostraciones artisticas o produccion de marcapaginas personalizados.
- Investigacion en control hibrido fuerza-posicion: sirve como referencia reproducible para implementar bucles de admitancia a 500 Hz con politicas VLA en brazos de 7 grados de libertad.
- Validacion de tolerancia a perturbaciones en entornos reales: el checkpoint force permite estudiar recuperacion ante desplazamientos de utiles (paleta) y superficies inclinadas o deformadas.
- Benchmark de simulacion a realidad: los videos de Isaac Sim 5.1 y los informes cuantitativos permiten comparar el rendimiento sim-to-real de politicas pi0.5.
- Prototipado de tareas de contacto con sensor F/T: util para equipos que quieran sustituir camaras de profundidad por calibracion de plano Z con 3 o 5 puntos.
- Docencia y hackathons de IA encarnada: el repositorio incluye codigo, servidores HTTP y guias de sustitucion de camaras (RealSense D435i), lo que facilita replicar el montaje con hardware asequible.
- Demostraciones interactivas sin backend: el demo web en vivo permite visualizar el comportamiento de la politica sin infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje. Los datos de rendimiento reportados por el autor son los siguientes:

| Metrica | pi05_ab_v2_full | pi05_force_v1 |
|---|---|---|
| Exito ante perturbacion no vista (marcapaginas/paleta) | 40,0% a 100,0% | no disponible |
| Rollout encadenado de 3 capas | no disponible | 7/7 etapas OK, 0 sobrepresion, 0 colisiones |
| Error XY ante desplazamiento de paleta (+6, -5 mm) | no disponible | 0,08 mm (PASS) |
| Latencia por paso | 13,2-15,5 ms | 32,9 ms |
| Pasos de entrenamiento | 8.000 (bs=24) | 4.000 (bs=24) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 9,5 GB, por lo que se requiere al menos una GPU con 12-16 GB para cargar ambos checkpoints en precision nativa.
- GPU recomendadas: no especificadas por el autor; por el uso de LeRobot y PyTorch con `to("cuda")`, se recomienda RTX 4090, A100 o H100 para servir en tiempo real.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080/4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: LeRobot Python (`PI05Policy.from_pretrained`), servidores HTTP incluidos en el repositorio (`pi05_policy_server.py` y `pi05_force_policy_server.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: 13,2-15,5 ms por paso (variante visual) y 32,9 ms por paso (variante force) medidos por el autor; el bucle de admitancia interno corre a 500 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Datawhale mindscape-bookmark-force-vla | no disponible | no aplica (imagen 224x224) | 100% exito en perturbacion; 0,08 mm error XY | Apache 2.0 | Hugging Face |
| pi0.5 base (LeRobot) | no disponible | no aplica | no disponible | no disponible | LeRobot |
| Otros checkpoints pi0.5 de tareas especificas | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria (politicas VLA para manipulacion con contacto) queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo ejecuta 4 habilidades de pintura con prompts fijos en ingles; no generaliza a otras tareas roboticas ni a lenguaje natural libre.
- Dependencia de hardware concreto: AIRBOT P7 + G2P + RDK S600 y camaras con campos de vision especificos; replicar con otro brazo o camara requiere recalibracion y probablemente reentrenamiento.
- No usa profundidad: la precision depende de la calibracion del plano Z por 3 o 5 puntos con el sensor F/T; errores de calibracion degradan el control de contacto.
- Riesgo de alucinacion motriz: como politica, puede generar trayectorias fuera de distribucion ante objetos o iluminacion no vistas; el autor reporta exito del 40% en la variante visual sin fuerza ante perturbaciones, lo que evidencia fragilidad.
- Sesgos conocidos: no documentados; el dataset es pequeno (399 trayectorias, 34.434 fotogramas) y de un unico entorno de estudio.
- Limitaciones de idioma: prompts solo en ingles y limitados a frases exactas de habilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de la licencia de pi0.5 y LeRobot, que deben verificarse por separado.
- Caveats para produccion: latencia de 32,9 ms por paso en la variante force limita el control a lazos de admitancia internos; el bucle externo de politica es mas lento y requiere supervision de seguridad para evitar sobrepresion en objetos fragiles.

## Enlaces

- Hugging Face: https://huggingface.co/Datawhale/mindscape-bookmark-force-vla
- Codigo fuente y demo interactivo: https://github.com/Ethan-Chen-plus/ddc2026-mindscape-bookmark
- Demo web sin backend: https://ethan-chen-plus.github.io/ddc2026-mindscape-bookmark/
- Video de validacion Route-A (Isaac Sim 5.1): videos/isaac_route_a_shenshan_telemetry_showcase_slow_49s.mp4 (dentro del repositorio)
