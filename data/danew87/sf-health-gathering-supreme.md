# danew87/sf-health-gathering-supreme

## Resumen

`danew87/sf-health-gathering-supreme` es un agente de aprendizaje por refuerzo entrenado con Sample Factory para el entorno `doom_health_gathering_supreme` de ViZDoom. El autor lo describe como un entrenamiento local de 40.960 fotogramas, y la evaluacion publicada corresponde a un controlador hibrido que combina un controlador visual basado en brillo para la navegacion con la politica aprendida como accion de respaldo.

El modelo es relevante como ejemplo pequeno y reproducible de un pipeline RL con Sample Factory sobre ViZDoom, pero no es un modelo de lenguaje ni un sistema general: su unico dominio es la tarea de recoger botiquines en el escenario supremo de Doom. El autor advierte explicitamente de que la puntuacion declarada se aplica solo al controlador combinado y de que la ejecucion de desarrollo se selecciono tras probar varias variantes de direccion, por lo que no constituye una prueba independiente.

La ficha del repositorio no incluye licencia, idiomas ni tamano de pesos (el repositorio ocupa 0.0 GB), y el unico resultado declarado es una recompensa media de 8,01800 +/- 2,67545 sobre diez objetivos verdaderos consecutivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (Sample Factory) combinada con controlador visual basado en brillo |
| Parametros totales | No disponible (repositorio de 0.0 GB; pesos en fichero `.pth` no cuantificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente RL por fotograma; no disponible el numero de fotogramas de historia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.pth` (checkpoint de PyTorch en `training/health/checkpoint_p0`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Sample Factory para aprendizaje por refuerzo profundo sobre ViZDoom: una politica neuronal entrenada con observaciones visuales del juego y recompensa del entorno `doom_health_gathering_supreme`. El autor indica que el entrenamiento fue local, de 40.960 fotogramas, y que se selecciono tras probar varias variantes de direccion; no se documenta la arquitectura exacta de la red (capas, canales, encoder visual) ni el algoritmo concreto (PPO u otro) en la informacion disponible.

La parte destacable es el controlador hibrido de evaluacion: la navegacion se resuelve con un controlador visual basado en brillo y la politica aprendida actua como accion de respaldo. El agente tambien estima la profundidad del suelo a partir de pixeles verdes, segun la model card. El autor remarca que las puntuaciones publicadas corresponden solo al controlador combinado y que la ejecucion no es una prueba independiente. Para replicar la evaluacion se indica usar `guided12.py` y `g12.sh`, colocar `config.json` en `training/health` y el `.pth` en `training/health/checkpoint_p0`, y ejecutar con Sample Factory, OpenCV, PyTorch y ViZDoom en el entorno `doomvenv`.

## Capacidades

- Navegacion y recogida de botiquines en el escenario `doom_health_gathering_supreme` de ViZDoom.
- Control hibrido: controlador visual por brillo para navegacion y politica aprendida como respaldo.
- Estimacion de profundidad del suelo a partir de pixeles verdes.
- Inferencia por fotograma con observaciones visuales del entorno.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en RL visual sobre ViZDoom: usar el checkpoint y los scripts `guided12.py`/`g12.sh` como punto de partida reproducible para experimentos de navegacion basada en recompensa en escenarios de salud.
- Docencia de aprendizaje por refuerzo: demostrar un pipeline completo de Sample Factory con ViZDoom, desde el entrenamiento de 40.960 fotogramas hasta la evaluacion con diez episodios consecutivos.
- Estudio de controladores hibridos: analizar como un controlador heuristica de bajo nivel (brillo y pixeles verdes) se combina con una politica aprendida como respaldo, y medir el efecto en la recompensa media.
- Auditoria de protocolos de evaluacion: usar la advertencia del autor (ejecucion seleccionada tras probar variantes, no prueba independiente) como caso practico para discutir sesgo de seleccion en resultados de RL.
- Baseline de comparacion en entornos Doom: emplear la recompensa media de 8,01800 +/- 2,67545 como referencia para nuevas politicas en `doom_health_gathering_supreme`.
- Pruebas de integracion de entornos: validar instalaciones de Sample Factory, OpenCV, PyTorch y ViZDoom en `doomvenv` ejecutando el checkpoint publicado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados independientemente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reinforcement learning | doom_health_gathering_supreme | Hybrid true objective (mean_reward) | 8,01800 +/- 2,67545 |

Detalle de los diez objetivos verdaderos consecutivos reportados: 10,49; 3,52; 5,24; 7,68; 11,93; 8,59; 4,16; 9,6; 9,69; 9,28. La media y la desviacion tipica poblacional son 8,01800 +/- 2,67545. Los resultados aplican solo al controlador hibrido y la ejecucion se selecciono tras probar varias variantes de direccion, por lo que no es una prueba independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se documenta el tamano de la red ni el consumo de memoria del checkpoint).
- GPU recomendadas: no disponible; al ser un agente RL de entrenamiento corto (40.960 fotogramas) y pesos en `.pth`, es probable que se ejecute en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Sample Factory con PyTorch, OpenCV y ViZDoom en un entorno `doomvenv`, ejecutando `g12.sh` y `guided12.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente RL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en doom_health_gathering_supreme | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| danew87/sf-health-gathering-supreme | Agente RL (Sample Factory + controlador hibrido) | No disponible | No aplica | 8,01800 +/- 2,67545 (10 episodios, no independiente) | No disponible | Hugging Face |
| Otros agentes RL de Sample Factory para ViZDoom | Agentes RL | No disponible | No aplica | No disponible | No disponible | No disponible en la informacion proporcionada |
| Politicas RL de ViZDoom en literatura | Agentes RL | No disponible | No aplica | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; solo controla un agente en `doom_health_gathering_supreme`.
- La evaluacion se hizo sobre el controlador hibrido (brillo + politica de respaldo), no sobre la politica aprendida de forma aislada, por lo que la recompensa no mide la calidad de la politica sola.
- La ejecucion se selecciono tras probar varias variantes de direccion; el autor indica que no es una prueba independiente, lo que introduce sesgo de seleccion.
- Varianza alta entre episodios: los diez objetivos verdaderos van de 3,52 a 11,93.
- Entrenamiento corto (40.960 fotogramas) y local; no se documenta la arquitectura de red ni hiperparametros.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Repositorio de 0.0 GB y sin descargas ni likes en el momento de la consulta; no hay garantia de mantenimiento.
- Dependencias fragiles: requiere Sample Factory, OpenCV, PyTorch y ViZDoom en `doomvenv`, y rutas concretas (`training/health`, `training/health/checkpoint_p0`) y scripts especificos (`g12.sh`, `guided12.py`).
- No se documentan sesgos, idiomas ni riesgos de alucinacion porque el modelo no procesa lenguaje natural.
- El checkpoint no incluye datos de robustez ante cambios de version de ViZDoom ni de semillas de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danew87/sf-health-gathering-supreme
- Sample Factory (framework de entrenamiento): no disponible en la informacion proporcionada
- ViZDoom (entorno): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo (`g12.sh`, `guided12.py`): no disponible en la informacion proporcionada, salvo lo indicado en la model card
