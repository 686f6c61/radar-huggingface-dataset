# jjwilkin/island-pilot-skates

## Resumen

Island Skater es un modelo de control robótico (pilot) entrenado con PPO (Proximal Policy Optimization) por el usuario jjwilkin para el entorno MicroDuck Wipeout, un espacio de Hugging Face que simula pruebas de navegacion con un pato. El modelo actua como politica de control en formato ONNX dentro de un pipeline de tipo robotics.

Su funcion concreta es decidir cuando desplegar las cuchillas de unos patines: con las cuchillas bajadas, la habilidad de patinaje preexistente ("stock skate skill") gobierna las articulaciones del agente. Las entradas sensoriales declaradas son el recorrido (course) y la superficie (surface); las salidas son decisiones sobre las habilidades de conduccion.

El repo no contiene pesos con tamano registrado (0.0 GB) ni documentacion sobre arquitectura, datasets o evaluacion, por lo que la ficha se limita estrictamente a lo declarado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de control entrenada con PPO, exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (formato ONNX; se desconoce si hay cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Entradas sensoriales | Course, surface |
| Salidas | Decisiones sobre skills (activar/desactivar cuchillas) |
| Biblioteca | onnx |
| Tamano del repositorio | 0.0 GB (no se reportan pesos) |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

La model card indica que el pilot fue entrenado con PPO, un algoritmo de aprendizaje por refuerzo on-policy. El agente actua en los niveles de isla ("island levels") del entorno MicroDuck Wipeout vistiendo patines. La politica aprendida decide cuando bajar las cuchillas; una vez bajadas, el comportamiento motor lo determina la habilidad de patinaje preexistente ("stock skate skill"), de modo que el modelo aprende una politica de alto nivel sobre primitivas de movimiento ya disponibles.

No se proporcionan datos sobre la red neuronal empleada (capas, tamano, funcion de activacion), el numero de pasos de entrenamiento, la composicion del entorno ni el procedimiento de evaluacion. La exportacion esta en formato ONNX con library_name onnx, lo que sugiere inferencia integrable en runtimes compatibles (ONNX Runtime), pero no se detalla el protocolo de entrada/salida mas alla de las sensaciones y drives declarados.

## Capacidades

- Politica de control para el entorno MicroDuck Wipeout (niveles de isla).
- Decision binaria o de habilidad sobre el uso de cuchillas de patinaje.
- Percepcion de dos modalidades declaradas: course y surface.
- Accionamiento de un conjunto de "drives" o habilidades, entre ellas la skill de patinaje preinstalada.
- Ejecucion en formato ONNX para integracion en pipelines de inferencia de robotica.
- No se declaran capacidades de generacion de texto, vision por computador general, tool calling, agentes linguisticos, matematicas ni multilingue.

## Casos de uso

- Simulacion de agentes en MicroDuck Wipeout: cargar el modelo ONNX en el espacio microduck-wipeout y dejar que el pilot controle cuando desplegar cuchillas en los niveles de isla, reduciendo la deriva respecto a una politica base.
- Investigacion sobre aprendizaje por refuerzo jerarquico: usar el pilot como ejemplo de politica de alto nivel que solo decide sobre una primitiva motora ya entrenada, reutilizable para estudiar composicion de habilidades.
- Entrenamiento de curriculum en entornos de patinaje: emplear la politica entrenada con PPO como punto de partida (pesos ONNX o reentrenamiento) para variantes del entorno con superficies o recorridos distintos.
- Benchmark de exportacion ONNX para robotica: medir latencia y estabilidad de una politica PPO convertida a ONNX en distintos runtimes (ONNX Runtime, TensorRT, etc.).
- Docencia de refuerzo aplicado: ilustrar de forma concreta como un agente aprende cuando activar un "gear" (patines) con observaciones reducidas (course, surface).
- Integracion en pipelines de simulacion o evaluacion automatica: incorporar el pilot a un arnes de pruebas en Python que alimente las observaciones de course y surface y registre las decisiones de skill para analisis de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio no reporta pesos y el tamano es 0.0 GB).
- GPU recomendadas: no disponible; por el contexto (politica de control de robotica en ONNX) es probable que sea ejecutable en CPU, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos sobre el tamano del modelo.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) deducido del formato; el entorno destino es el espacio microduck-wipeout. No se indican vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se aportan referencias a otros pilots del mismo entorno ni a modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no muestra pesos con tamano registrado (0.0 GB), por lo que no se garantiza que el artefacto ONNX sea descargable o ejecutable tal cual.
- La licencia no esta declarada: no hay autorizacion explicita para uso comercial ni redistribucion.
- El modelo esta entrenado para los niveles de isla de un entorno concreto (MicroDuck Wipeout); no hay evidencia de generalizacion a otras superficies o tareas.
- La politica depende de la implementacion del "stock skate skill" del entorno anfitrion; cambios en esa habilidad pueden invalidar su comportamiento.
- No hay informacion sobre sesgos, alucinacion (no aplica a un modelo de control) ni evaluacion cuantitativa de rendimiento.
- No se documentan entradas/salidas exactas (shapes, tipos y normalizacion), lo que dificulta su uso fuera del espacio indicado.
- No hay datos de idiomas ni contexto porque no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjwilkin/island-pilot-skates
- Entorno MicroDuck Wipeout: https://huggingface.co/spaces/jjwilkin/microduck-wipeout
