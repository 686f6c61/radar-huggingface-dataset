# jhlee0619/unstick

## Resumen

Unstick es un conjunto de checkpoints de modelos del mundo basados en JEPA (Joint Embedding Predictive Architecture) afinados por Junhyeok Lee, Dongheon Lee y Kyu Sung Choi (Seoul National University) para el articulo "Stuck in Place: Stall Diagnosis and Remedies for JEPA Planners". El trabajo diagnostica por que los planificadores que usan modelos del mundo JEPA fallan en tareas de empuje (pushing): en la mayoria de los casos el agente se queda bloqueado (stall), el objeto no se mueve, pero el modelo predice progreso y el planificador con arranque en caliente devuelve practicamente el mismo plan. Unstick rompe ese punto fijo sin actualizar pesos en tiempo de test.

El repositorio no contiene un modelo de lenguaje, sino pesos de modelos del mundo visuales (world models) entrenados sobre entornos de manipulacion tipo PushObj y PushT, mas variantes de laberinto. Se distribuyen seis carpetas de checkpoints afinados a partir de tres bases distintas: AdaJEPA, DINO-WM y Temporal Straightening. El tamano del repo es de 2,5 GB y los pesos son modulos PyTorch serializados con pickle que deben cargarse con el codigo del repositorio.

La relevancia actual radica en que propone dos remedios practicos (memoria residual y reinicializacion aleatoria del plan) que mejoran la tasa de exito de planificadores JEPA entre 15 y 30 puntos porcentuales en varios escenarios, acercandose a metodos con actualizaciones de pesos en test (AdaJEPA) pero sin ese coste computacional adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos del mundo JEPA (encoder visual + predictor latente); variantes basadas en AdaJEPA, DINO-WM (DINOv2 ViT-S/14) y Temporal Straightening |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (planificacion por chunks sobre trayectorias; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual/robótico, sin interfaz de lenguaje) |
| Licencia | MIT (los pesos DINOv2 incluidos son Apache 2.0) |
| Formato de pesos | PyTorch pickled (`checkpoints/model_latest.pth`) con configuracion `hydra.yaml` |

## Arquitectura y entrenamiento

Los checkpoints son modelos del mundo JEPA: un encoder visual que proyecta observaciones a un espacio latente y un predictor que estima el coste latente futuro de planes candidatos. Se parte de tres familias base: AdaJEPA, DINO-WM (que incorpora pesos DINOv2 ViT-S/14, Apache 2.0) y Temporal Straightening. El ajuste se realiza on-policy: antes del despliegue, el modelo se afina sobre las propias ejecuciones del planificador base en episodios separados, porque el planificador visita estados que los datos offline no cubren. En `diversemaze_layout_shift` se usan estadisticas de normalizacion de validacion (`--norm-stats val`).

Sobre esa base afinada se aplican dos remedios que no requieren actualizar pesos en test. La memoria residual (Mem) almacena los errores de prediccion a un paso sobre los chunks ejecutados y los suma de vuelta a las predicciones cercanas, de modo que un chunk de "quedarse quieto" repropuesto se predice correctamente como estancamiento. La reinicializacion aleatoria (ReInit) arranca cada replanificacion desde un plan aleatorio en lugar del arranque en caliente, evitando que el mismo estado produzca el mismo plan. Unstick-Mem combina ajuste fino y memoria; Unstick-ReInit combina ajuste fino y reinicializacion.

## Capacidades

- Planificacion basada en modelo del mundo en tareas de empuje de objetos (PushObj, PushT) con observaciones visuales.
- Prediccion de coste latente de planes candidatos para seleccion de acciones en bucle MPC.
- Diagnostico y correccion de estancamientos (stalls) del planificador sin actualizaciones de pesos en test.
- Generalizacion a formas no vistas (T, L, Z, cross, I, small T, square) y a cambios visuales (desenfoque, ruido sal y pimienta, oscurecimiento, recoloreado de agente, meta y bloque).
- Variantes para entornos de laberinto (`mediummaze_dynamics_shift`, `diversemaze_layout_shift`).
- No dispone de generacion de texto, tool calling, capacidades multilingues ni modos de razonamiento linguistico.

## Casos de uso

- Investigacion en planificacion con modelos del mundo: usar los checkpoints para reproducir los experimentos del articulo y comparar estrategias de anti-estancamiento en entornos de empuje.
- Robotica de manipulacion en simulacion: integrar Unstick-Mem como planificador MPC para tareas de empuje donde el planificador base se bloquea, mejorando la tasa de exito de 53,3 a 78,7 % en PushObj-T.
- Evaluacion de robustez visual: emplear las variantes afinadas para medir el comportamiento bajo desenfoque, ruido u oscurecimiento, con mejoras de 64,0 a 80,7 % en PushT limpio y de 11,3 a valores superiores en el caso de bloque recoloreado.
- Navegacion en laberintos simulados: usar `mediummaze_dynamics_shift` y `diversemaze_layout_shift` para estudiar cambios de dinamica y de layout en tareas de planificacion de trayectorias.
- Benchmarking de metodos de test-time adaptation: comparar Unstick (sin actualizacion de pesos) frente a AdaJEPA (con actualizacion) en coste y exito, ya que el articulo reporta 78,7 % frente a 84,7 % en PushObj-T.
- Docencia y divulgacion: analizar el fenomeno de stall como caso de estudio de desalineacion entre coste predicho y coste simulado en planificadores aprendidos.
- Desarrollo de sistemas de control basados en DINOv2: reutilizar la variante `dinowm_pusht` como punto de partida para experimentos con representaciones visuales preentrenadas.

## Benchmarks y rendimiento

Exito (%) en formas vistas y no vistas (PushObj):

| Metodo | T | L | Z | cross | I | small T | square |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Base | 53,3 ±6,8 | 50,7 ±6,6 | 44,7 ±5,0 | 52,0 ±4,3 | 26,0 ±5,7 | 42,7 ±5,2 | 23,3 ±3,4 |
| Unstick-Mem | 78,7 ±5,7 | 82,0 ±4,3 | 78,7 ±3,8 | 77,3 ±3,8 | 40,7 ±1,9 | 68,7 ±3,8 | 36,0 ±3,3 |
| Unstick-ReInit | 76,0 ±4,3 | 71,3 ±2,5 | 76,7 ±1,9 | 71,3 ±5,7 | 50,0 ±11,8 | 68,0 ±5,9 | 42,7 ±0,9 |
| AdaJEPA (test-time weights) | 84,7 ±5,7 | 86,7 ±3,8 | 79,3 ±5,0 | 78,7 ±1,9 | 48,0 ±8,6 | 65,3 ±3,4 | 36,7 ±2,5 |

Exito (%) bajo cambios visuales (PushT):

| Metodo | clean | blur | snp | dark 0.9 | red agent | red goal | red block |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Base | 64,0 ±1,6 | 56,0 ±3,3 | 64,7 ±1,9 | 63,3 ±1,9 | 44,0 ±9,1 | 34,7 ±5,2 | 11,3 ±2,5 |
| Unstick-Mem | 80,7 ±0,9 | 76,7 ±... | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de cambios visuales para Unstick-Mem estan truncados en la informacion disponible; solo se dispone de los valores de `clean` (80,7 ±0,9) y `blur` (76,7, desviacion truncada). El articulo reporta ademas que al menos el 96 % de los fallos del planificador base son stalls en 12 de 15 configuraciones de empuje, y que el modelo sobrevalora quedarse quieto en el 98 % de los stalls analizados en T.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 2,5 GB y contiene seis carpetas de checkpoints, por lo que cada modelo individual es de escala reducida (encoder DINOv2 ViT-S/14 mas predictor), apto para GPU de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar el ViT-S/14 y el predictor; no se especifican modelos concretos. Una RTX 4090 o superior es holgada; GPUs de gama media probablemente suficientes.
- Cabe en GPU de consumo: si, por el tamano del repo y la arquitectura basada en ViT-S/14.
- Despliegue: requiere el codigo de GitHub (`jhlee0619/unstick`) y carga de modulos PyTorch con pickle; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Actualizacion de pesos en test | Exito PushObj-T | Exito PushT clean | Licencia |
|---|---|:---:|:---:|:---:|---|
| Unstick-Mem | AdaJEPA | No | 78,7 % | 80,7 % | MIT |
| Unstick-ReInit | AdaJEPA | No | 76,0 % | no disponible | MIT |
| AdaJEPA | - | Si | 84,7 % | 84,0 % | MIT |
| DINO-WM (base) | - | No | no disponible | no disponible | MIT |
| Planificador base (GD) | - | No | 53,3 % | 64,0 % | - |

Unstick se posiciona como alternativa sin coste de adaptacion en test, con exito cercano a AdaJEPA en PushObj-T (78,7 frente a 84,7 %) y en PushT limpio (80,7 frente a 84,0 %).

## Limitaciones y advertencias

- Los checkpoints son modulos PyTorch serializados con pickle; cargarlos implica ejecutar codigo arbitrario, por lo que solo deben usarse con el codigo del repositorio y de fuentes de confianza.
- El alcance esta limitado a entornos de empuje y laberinto en simulacion; no hay evidencia de transferencia a robotica real.
- El rendimiento depende del planificador base y de la configuracion de MPC; los numeros reportados son especificos de los entornos del articulo.
- La memoria residual requiere almacenar errores de prediccion de chunks ejecutados, lo que anade estado en tiempo de ejecucion.
- La reinicializacion aleatoria puede degradar el rendimiento en algunas formas (por ejemplo, L baja de 82,0 a 71,3 % respecto a Unstick-Mem).
- Los modelos basados en DINOv2 incorporan pesos con licencia Apache 2.0, que debe respetarse ademas de la MIT del conjunto.
- No hay datos de sesgos, alucinacion o comportamiento multilingue porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jhlee0619/unstick
- Articulo (arXiv): https://arxiv.org/abs/2611.25415
- Pagina del proyecto: https://jhlee0619.github.io/unstick/
- Codigo en GitHub: https://github.com/jhlee0619/unstick
- AdaJEPA: https://github.com/agentic-learning-ai-lab/adajepa
- DINO-WM: https://github.com/gaoyuezhou/dino_wm
- Temporal Straightening: https://github.com/agentic-learning-ai-lab/temporal-straightening
