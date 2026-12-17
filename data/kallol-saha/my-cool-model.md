# kallol-saha/my-cool-model

## Resumen

CODA (Composing Dual Agents) es un proyecto de investigacion sobre coordinacion multi-robot que propone reutilizar una politica de dos agentes congelada (denominada pi_2) para coordinar equipos de N = 3 a 6 robots sin reentrenar la politica base. En lugar de aprender una politica de equipo desde cero, el metodo aprende unicamente que agentes se emparejan en cada paso, de modo que cada par ejecuta la politica dual congelada. El repositorio asociado en Hugging Face (kallol-saha/my-cool-model) ocupa 59,4 GB y contiene, segun la model card, datasets de rollouts duales y segmentos de busqueda beam, no un modelo de lenguaje en el sentido habitual.

La relevancia del trabajo es economica y metodologica: los datos de dos agentes son mucho mas baratos de obtener que los datos de N agentes, y si los pares componen, cualquier politica bimanual o dual-arm preentrenada se convierte en un bloque reutilizable para equipos mayores. El dominio experimental incluye empuje de cajas, transporte de muebles, manipulacion diestra con una mano robotica y, a futuro, manipuladores moviles Kinova en laboratorio. La model card no documenta parametros, arquitectura de red, contexto, licencia ni idiomas del artefacto alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. La model card describe una politica de difusion (diffusion policy) para dos agentes, pi_2, mas un selector de emparejamientos aprendido; no se especifica la arquitectura de red del artefacto alojado |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible. El repositorio contiene datasets en formato `.npz` segun la model card; no se detalla el formato de los pesos |

## Arquitectura y entrenamiento

La model card describe un metodo de composicion de politicas, no un modelo generativo de texto. El componente base, pi_2(a_i, a_j | s), es una politica de difusion entrenada sobre rollouts expertos de dos agentes con etiquetas de exito o fracaso, acompanada de una funcion de valor condicionada por objetivo V(s, g). Durante la ejecucion, cada chunk de acciones divide el equipo en pares disjuntos y cada par muestrea pi_2; la politica pi_2 permanece congelada, sin actualizacion de pesos ni gradientes a traves de ella.

El entrenamiento del selector de emparejamientos se realiza en dos fases. Primero, una busqueda beam sobre divisiones y muestras en el simulador genera los datos de entrenamiento. Despues, se ajusta un valor de accion mediante fitted Q-iteration con una funcion de perdida de ranking, refinado con DAgger. La model card indica que el GNN de valor de division con max-weight matching descrito en el articulo aun no esta implementado. El simulador utilizado es IsaacLab 3 con Newton (MuJoCo-Warp), con un entorno por tarea (push, lift, place, fingers, fold, entre otros). No se especifican volumen de tokens, composicion del dataset ni uso de RLHF o DPO, ya que el dominio no es de lenguaje.

## Capacidades

- Coordinacion de equipos de N = 3 a 6 robots a partir de una politica dual congelada, sin reentrenamiento de la politica base.
- Seleccion aprendida de emparejamientos de agentes en cada chunk de acciones, sin acceso al simulador en tiempo de inferencia.
- Generalizacion a tamanos de equipo no vistos: el selector aprendido alcanza 69,7% a N = 6 en la tarea push, tamano no visto durante el entrenamiento.
- Ejecucion de tareas fisicas simuladas: empuje de cajas (push), transporte de muebles (lift, place), manipulacion diestra con dedos de una mano robotica (fingers) y plegado (fold).
- Entrenamiento de politicas duales con expertos PPO, scripted y expertos ruidosos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes conversacionales ni multilingueismo.

## Casos de uso

- Investigacion en coordinacion multi-robot: el metodo permite estudiar si una politica dual congelada compone a equipos mayores, reduciendo el coste de adquisicion de datos frente a entrenar una politica de equipo desde cero con MAPPO u otros algoritmos MARL.
- Empuje colaborativo de objetos pesados en simulacion: con N = 4 robots, el selector aprendido alcanza 85,0% de exito frente al 87,5% de la busqueda beam, lo que lo hace adecuado para prototipar control de equipos en tareas de fuerza compartida.
- Transporte de muebles con manipuladores moviles: la tarea carry con N = 4 sirve como banco de pruebas para evaluar la brecha entre seleccion aprendida y busqueda beam (15-18% frente a 65,6-75,6%).
- Manipulacion diestra multi-dedo: la tarea fingers trata los dedos de una mano como agentes, lo que permite estudiar reorientacion de objetos con politicas retargeteadas desde datos bimanuales.
- Planificacion de experimentos con presupuesto de simulacion limitado: el metodo esta disenado para necesitar menos transiciones de simulador que aprender una politica de equipo desde cero, util en laboratorios con recursos de computo restringidos.
- Transferencia a hardware real (planificada): la model card preve tres brazos Kinova sobre bases moviles con acciones de efector final para facilitar la transferencia de las politicas; el montaje real aun no esta configurado.
- Generacion de datasets de rollouts duales y segmentos de busqueda beam para reutilizacion por otros grupos, dado que el repositorio de 59,4 GB se sincroniza con Hugging Face.

## Benchmarks y rendimiento

Los unicos resultados numericos disponibles en la model card son tasas de exito en simulacion:

| Tarea | Metodo | N | Tasa de exito |
|---|---|---|---|
| Push | Selector aprendido | 4 | 85,0% |
| Push | Busqueda beam | 4 | 87,5% |
| Push | Selector aprendido | 6 | 69,7% |
| Carry | Selector aprendido | 4 | 15-18% |
| Carry | Busqueda beam | 4 | 65,6-75,6% |
| Carry | MAPPO desde cero | 4 | 36,9% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se especifican parametros ni formato de pesos del artefacto.
- GPU recomendadas: no disponible. El simulador citado (IsaacLab 3 con Newton/MuJoCo-Warp) requiere GPU con soporte de aceleracion fisica, pero la model card no indica modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 59,4 GB, principalmente por los datasets `.npz` sincronizados con Hugging Face, lo que implica requisitos de almacenamiento considerables para su descarga.

## Comparativa con modelos similares

La model card cita trabajos relacionados, pero no ofrece comparativas numericas con ellos:

| Alternativa | Enfoque | Datos necesarios | Aprendizaje de equipo | Licencia |
|---|---|---|---|---|
| CODA (este trabajo) | Politica dual congelada + selector de emparejamientos | Solo datos de dos agentes | Solo el selector | No disponible |
| MAPPO desde cero | MARL con politica de equipo | Demostraciones o recompensa de N agentes | Politica completa | No disponible |
| QMIX / deep coordination graphs | MARL con descomposicion de valor | Recompensa de equipo | Politica completa | No disponible |
| Multi-agent diffusion policies | Aprendizaje a partir de demostraciones de equipo | Demostraciones de N agentes | Politica completa | No disponible |
| AnyBimanual / ALTER | Composicion de politicas con fine-tuning | Datos de dos agentes mas ajuste | Fine-tuning | No disponible |

## Limitaciones y advertencias

- La tarea carry con N = 4 muestra una brecha grande entre el selector aprendido (15-18%) y la busqueda beam (65,6-75,6%), inferior incluso a MAPPO desde cero (36,9%); el metodo no funciona igual de bien en todas las tareas.
- El componente GNN de valor de division con max-weight matching descrito en el articulo no esta implementado en el codigo actual.
- El montaje en mundo real no esta configurado: no hay resultados de transferencia a los brazos Kinova.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido.
- El artefacto no es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni desplegarse con servidores de inferencia LLM.
- El metodo asume acceso a un simulador de caja negra durante el entrenamiento y solo senal de exito como retroalimentacion; no hay recompensa densa.
- El repositorio de 59,4 GB contiene principalmente datos, con los costes de almacenamiento y ancho de banda asociados.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el dominio no es linguistico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kallol-saha/my-cool-model
- No se han encontrado en la informacion disponible enlaces a paper, blog, repositorio de codigo ni demos adicionales.
