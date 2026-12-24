# JoyboyXoXo/agent-failure-tagger

## Resumen

Agent Failure Tagger es un modelo pequeno (0.8B parametros) desarrollado por JoyboyXoXo que se especializa en analizar trazas de ejecucion de agentes de IA ya finalizadas para identificar el primer paso donde el agente cometio un error. Su objetivo practico es reducir el trabajo de revision humana: en lugar de que un revisor lea una traza completa desde el principio, el modelo le senala los pasos candidatos donde empezar a mirar, reduciendo la lectura a aproximadamente 3.7 pasos frente a 15.2 en el caso de trazas de codigo.

El modelo parte del base `jaredpalmer/kev-0.8b` (Qwen3.5-0.8B-Base con un LoRA Kev) truncado a sus primeras 12 de 24 capas, y aplica un fine-tune LoRA de rango 16 (5.11M parametros entrenables, 20 MB) junto con cabezas logisticas de scikit-learn sobre los estados ocultos de la capa 12 y TF-IDF del texto de cada paso. Entrenado y ejecutado en una unica GPU RTX 3050 de 6 GB, es un proof of concept orientado a evaluacion y atribucion de fallos en agentes, con resultados reportados frente a un juez alojado (Jev) en tareas de localizacion del primer paso erroneo.

Es relevante ahora porque la evaluacion y depuracion de agentes se ha convertido en un cuello de botella operativo: detectar donde falla un agente requiere leer trazas largas, y este modelo ofrece una alternativa especializada, rapida (78 ms por traza en GPU de portatil) y de bajo coste computacional, aunque con caveats explicitos del autor sobre generalizacion a nuevos frameworks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido de Qwen3.5-0.8B-Base truncado a 12 de 24 capas (bloques de 3 capas Gated DeltaNet de atencion lineal y 1 capa de atencion completa con compuerta); fine-tune LoRA rango 16 sobre las 12 capas; cabezas logisticas (scikit-learn) sobre estados ocultos de capa 12 y TF-IDF del texto de paso |
| Parametros totales | 0.8B en el backbone; 5.11M parametros entrenables en el LoRA (20 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens por traza (las trazas mas largas pierden los tokens mas antiguos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | joblib (modelo serializado); LoRA mergeado en los pesos para scoring |

## Arquitectura y entrenamiento

El modelo reutiliza `jaredpalmer/kev-0.8b` (base Qwen3.5-0.8B-Base mas LoRA Kev) pero corta la red a sus primeras 12 de las 24 capas, dejando tres bloques de tres capas Gated DeltaNet (atencion lineal) mas una capa de atencion completa con compuerta por bloque. Las capas 13 a 24 y la cabeza LM nunca se ejecutan. Sobre esas 12 capas se aplica un LoRA de rango 16 con alpha 32 en todas las proyecciones excepto `in_proj a, b`, que aporta 5.11M parametros entrenables (20 MB) y se mergea en los pesos para la inferencia.

Cada paso de la traza se representa como la media de los estados ocultos de sus tokens en la capa 12. Sobre esos vectores, combinados con TF-IDF del texto del paso, se entrenan regresiones logisticas (scikit-learn) que producen las cuatro salidas del modelo: probabilidad por paso de ser el primero erroneo, lista de pasos candidatos, probabilidad de que la ejecucion haya fallado y probabilidad de que contenga al menos un paso erroneo. Los datos de entrenamiento provienen de cuatro fuentes: AgentProcessBench (MIT), CodeTraceBench (MIT, con las ejecuciones Terminus2 usadas solo como test), Who&When Pro (CC-BY-4.0, mas la version publica antigua) y Who&When (licencia no declarada por el autor del dataset). El autor no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Localizacion del primer paso erroneo en trazas de ejecucion de agentes finalizadas (paso 1 de la lista, con probabilidad por paso).
- Generacion de una lista corta de pasos candidatos calibrada para contener el primer error a una tasa objetivo (80% o 90%).
- Clasificacion de si una ejecucion ha fallado (flag) y de si contiene al menos un paso erroneo (has_error), combinando la senal de error del modelo y un pequeno clasificador de texto sobre los dos ultimos pasos.
- Analisis de trazas de agentes de codigo, uso de herramientas y chats multiagente cercanos a Who&When.
- Funcionamiento en modo zero-shot sobre frameworks de agentes nunca vistos en entrenamiento (autorreportado: ranking de pasos 0.78 en Terminus2).
- Soporte de procesamiento rapido por traza (78 ms medianos por traza en RTX 3050 de portatil).
- No es un modelo generativo generalista: no produce texto libre, solo atribuciones y probabilidades para revision.
- Sin capacidades de vision, audio ni tool calling.

## Casos de uso

- Triage de trazas fallidas en producción: un orquestador o un agente de QA abre las ejecuciones marcadas por `flag` y lee solo los pasos listados en `candidate_steps`, reduciendo el tiempo de revision segun los resultados del autor (3.7 pasos frente a 15.2).
- Depuracion de agentes de codigo: dado un run de agente que modifica un repositorio, el modelo senala el paso exacto donde empezo el error (autorreportado 45% de acierto en 137 runs de codigo frente a 12% de Jev), acelerando la correccion del prompt o de la herramienta implicada.
- Evaluacion automatizada de pipelines de agentes: integrado en un job que recibe trazas terminadas en lotes (9.1 trazas/s en RTX 3050) y genera un ranking de pasos sospechosos para priorizar cual revisar primero.
- Analisis de fallos de uso de herramientas: sobre trazas de tool-use pooled (111 runs reportados), ayuda a distinguir si el fallo esta en la seleccion de herramienta, en los argumentos o en la interpretacion de la observacion.
- Auditoria de chats multiagente: en trazas con varios participantes tipo Who&When, el modelo puntua pasos para localizar que agente introdujo el error (con la advertencia del autor de que en Who&When Pro una linea base TF-IDF empata con el modelo).
- Prototipado de sistemas de QA de agentes: por su tamano (0.8B) y su coste de inferencia bajo, se puede desplegar como filtro previo antes de escalar a un juez LLM mas caro, combinando el orden del modelo con revisión humana o de otro modelo.
- Investigacion en atribucion de fallos: como linea base reproducible para comparar metodos de deteccion del primer error en benchmarks como AgentProcessBench y CodeTraceBench, con codigo y graficas publicos en el repositorio del autor.

## Benchmarks y rendimiento

Resultados autorreportados en conjuntos de test retenidos (no verificado de forma independiente):

| Metrica | Conjunto | Resultado |
|---|---|---|
| Lectura para encontrar el primer error | 187 runs de codigo | 3.7 pasos con lista corta frente a 15.2 leyendo desde el inicio (~4x menos) |
| Acierto exacto del primer paso erroreo a la primera | 248 runs fallidos (tool-use y codigo) | 47% frente a 29% de Jev y 22% de la heuristica de saltar al primer mensaje de error |
| Acierto exacto, solo agentes de codigo | 137 runs | 45% frente a 12% de Jev y 12% de la heuristica |
| Acierto exacto, agentes tool-use | 111 runs | 50% frente a 50% de Jev (empate) |
| Acierto en top-3 | 248 runs fallidos | 76% frente a 54% de Jev (+22.2 puntos [95% CI 14.0, 30.8]) |
| Ranking de paso malo sobre uno bueno (AUROC) | 3.158 pasos | .88 frente a .75 de Jev (+.136 [95% CI .111, .162]) |
| Trazas largas (>19 pasos), acierto exacto | 82 runs | 38% frente a 12% de Jev (+25.6 puntos [95% CI 14.5, 38.4]) |
| Deteccion de ejecucion fallida (AUROC) | 379 runs | .82 frente a .72 de la version anterior |
| Deteccion de que el run tiene un paso erroneo (AUROC) | 385 runs | .75 frente a .76 de Jev (empate) |
| Framework de agente no visto en training (Terminus2) | 4.914 pasos | ranking de pasos .78 (azar .50) |
| Velocidad | RTX 3050 de portatil | 9.1 trazas/s, 78 ms medianos por traza (2.2x el pipeline original); Jev 0.72 s medianos |
| Tiempo de scoring por traza | GPU de portatil | 78 ms frente a 0.72 s de Jev (~9x mas rapido) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el autor lo entrena y ejecuta en una unica GPU RTX 3050 de 6 GB, con el backbone 0.8B truncado a 12 capas.
- GPU recomendadas: RTX 3050 de 6 GB es suficiente como referencia del autor; cualquier GPU consumer moderna (RTX 3060 o superior) cabe con holgura.
- Cabe en GPU consumer: si, incluida la RTX 3050 de 6 GB mencionada de forma explicita.
- Opciones de despliegue: no disponible (el autor no detalla servidores tipo vLLM, llama.cpp, Ollama o TGI; el artefacto publicado es joblib y el codigo de referencia esta en GitHub).
- Latencia y throughput: 78 ms medianos por traza y 9.1 trazas/s en RTX 3050 de portatil.
- No se especifican requisitos de memoria para cuantizacion ni pipelines alternativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Failure Tagger | 0.8B backbone, 5.11M LoRA | 8.192 tokens por traza | 47% acierto exacto pooled; AUROC .88 en ranking de pasos; 78 ms/traza local | MIT | Hugging Face (joblib) + GitHub |
| Jev (juez hospedado, TypeSafe) | no disponible | no disponible | 29% pooled; 45% en codigo; AUROC .75; 0.72 s/traza hospedado | no disponible | Servicio alojado |
| Linea base TF-IDF sobre texto de pasos | no es un modelo neuronal | no aplica | Empata en Who&When Pro (Start@2 .851 frente a .866) | no disponible | Reproducible en el repositorio del autor |
| Heuristica de saltar al primer mensaje de error | no aplica | no aplica | 22% pooled; 12% en codigo | no disponible | Trivial |

Advertencias de comparabilidad: segun el autor, el modelo esta entrenado en los benchmarks mientras Jev es zero-shot, por lo que la comparacion mide un especialista pequeno frente a un juez general hospedado, no los modelos en general. No se han encontrado otros modelos comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- En Who&When Pro un clasificador TF-IDF sobre el texto del paso empata con el modelo (Start@2 .851 frente a .866), por lo que ese resultado no se reclama como habilidad del modelo.
- En la mitad de test antigua de Who&When (87 runs) el paso correcto aparece en el top 3 con menos frecuencia que en la version anterior (.47 frente a .59), como efecto colateral de anadir datos de Who&When Pro.
- El flag detecta bien "la ejecucion fallo", pero no tanto "la ejecucion contiene un paso erroneo": en esa segunda tarea esta a la par que la version anterior.
- Los frameworks de agentes nuevos requieren ejemplos etiquetados: en zero-shot sobre Terminus2 encuentra el primer error exacto en aproximadamente 1 de cada 5 runs; reentrenar la capa de scoring con 227 runs etiquetados de dos benchmarks nuevos elevo la precision en agentes domesticos del 12% al 44%.
- Los conjuntos de test son pequenos y los intervalos de confianza amplios; los cortes de trazas largas se eligieron tras inspeccionar los datos.
- Las trazas de mas de 8.192 tokens pierden los tokens mas antiguos.
- Disenado para trazas finalizadas, no para deteccion en tiempo real.
- Solo procesa trazas en ingles.
- Licencias de datos de entrenamiento no homogeneas: AgentProcessBench y CodeTraceBench son MIT, Who&When Pro es CC-BY-4.0 y Who&When no declara licencia en su tarjeta. La licencia del modelo publicado es MIT, pero conviene revisar la procedencia de los datos si se usa comercialmente.
- Es un proof of concept: el autor lo presenta como tal, con 32 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoyboyXoXo/agent-failure-tagger
- Codigo, resultados completos y graficas: https://github.com/Sudarsh3301/agent-failure-tagger
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Dataset AgentProcessBench: https://huggingface.co/datasets/LulaCola/AgentProcessBench
- Dataset CodeTraceBench: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench
- Dataset Who_and_When: https://huggingface.co/datasets/Kevin355/Who_and_When
- Dataset Who&When Pro: https://huggingface.co/datasets/Leoxx/whowhen_pro
- Graficas citadas en la model card: https://raw.githubusercontent.com/Sudarsh3301/agent-failure-tagger/main/assets/shortcut-light.png, https://raw.githubusercontent.com/Sudarsh3301/agent-failure-tagger/main/assets/stepranking-light.png, https://raw.githubusercontent.com/Sudarsh3301/agent-failure-tagger/main/assets/architecture-light.png
