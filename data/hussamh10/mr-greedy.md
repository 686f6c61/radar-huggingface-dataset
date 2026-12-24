# hussamh10/mr-greedy

## Resumen
Mr Greedy es un modelo de lenguaje de 1.346.240 parámetros entrenado por el usuario hussamh10 desde pesos aleatorios, con arquitectura de estilo Llama (transformer), y publicado bajo licencia Apache 2.0 para la librería transformers. No es un modelo de propósito general: se trata de un "fighter" de la plataforma Cockpit, clasificado como `bantam-text`, que recibe una observación del entorno de juego y devuelve 26 dígitos, uno por cada control de entrada.

El proceso de entrenamiento parte de jugadas encontradas mediante búsqueda en el propio juego, enfrentándose a fighters de la escalera pública y a los fighters de la casa, y después el modelo se entrena para reproducir esas jugadas. Con apenas 1,3 millones de parámetros, su relevancia no está en el rendimiento lingüístico sino como ejemplo didáctico de agente pequeño entrenado por imitación para un entorno concreto.

El contexto, el número de tokens de entrenamiento y los idiomas soportados no están detallados en la información disponible. El autor advierte explícitamente que el modelo "no es para generación de texto general".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama |
| Parametros totales | 1.346.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor evaluó en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer de estilo Llama, con 1.346.240 parámetros totales, entrenada desde inicialización aleatoria. No hay datos publicados sobre la longitud de contexto, la composición del dataset ni el número de tokens vistos durante el entrenamiento.

El método de entrenamiento descrito en la model card es una imitación de jugadas obtenidas por búsqueda: primero se buscaron movimientos dentro del juego Cockpit contra fighters de la escalera pública y fighters de la casa, y después se entrenó el modelo para predecir esas acciones. La salida son 26 dígitos, uno por cada control de la observación. No se menciona RLHF, DPO ni técnicas como decodificación especulativa; el autor tampoco describe innovaciones técnicas adicionales.

## Capacidades
- Generacion de acciones en el entorno Cockpit: recibe una observacion y emite 26 digitos, uno por control.
- Juego contra oponentes de la escalera publica y fighters de la casa.
- No dispone de memoria entre turnos: cada turno se resuelve de forma independiente.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes multi-paso ni razonamiento encadenado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Evaluacion de agentes en entornos de juego: se puede usar como fighter de referencia en Cockpit para medir a otros agentes contra un oponente entrenado por imitacion de jugadas buscadas.
- Pruebas de integracion de pipelines de RL o imitation learning: con 1,3 millones de parametros sirve como baseline minimo que cabe en CPU y permite validar el pipeline completo (observacion, inferencia, accion) a bajo coste.
- Benchmark local de entorno: el propio autor usa `cockpit eval` en Linux x86-64, CPU, bfloat16, y reporta 6 victorias y 0 derrotas contra "Standing" y 55 victorias, 0 empates y 5 derrotas contra "Random" (semillas 100 a 109); se puede reproducir para comparar versiones del entorno.
- Experimentos didacticos sobre entrenamiento desde pesos aleatorios: el modelo demuestra como un transformer diminuto puede aprender una politica de control a partir de acciones generadas por busqueda.
- Investigacion sobre agentes sin memoria: sirve para medir el impacto de la ausencia de historial en un entorno de von lucha, ya que el autor indica explicitamente que no recuerda turnos anteriores.
- Validacion de formatos de salida discretos (26 digitos): util como caso de prueba para sistemas que convierten salidas de un transformer en acciones de un controlador con 26 canales.

## Benchmarks y rendimiento
Los unicos datos disponibles son la evaluacion local del autor con `cockpit eval` (Linux x86-64, CPU, bfloat16):

| Oponente | Victorias | Empates | Derrotas |
|---|---:|---:|---:|
| Standing | 6 | 0 | 0 |
| Random (semillas 100 a 109) | 55 | 0 | 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB. Con 1.346.240 parametros en bfloat16, los pesos ocupan aproximadamente 2,7 MB, por lo que cualquier memoria disponible es sobrada.
- GPU recomendadas: no es necesario usar GPU; el autor ejecuta la evaluacion en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPUs modestas y dispositivos embebidos.
- Opciones de despliegue: transformers (libreria declarada en la model card), text-generation-inference y endpoints compatibles (segun los tags del Hub). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI mas alla de la etiqueta text-generation-inference.
- Latencia y throughput estimados: no disponibles; por el tamano, la inferencia en CPU es de milisegundos a decenas de milisegundos por paso.

## Comparativa con modelos similares
No se dispone de datos publicados de modelos comparables dentro de la informacion proporcionada. No obstante, por tamano y proposito, podria compararse con otros fighters de la clase `bantam-text` de Cockpit, cuyas especificaciones no aparecen en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mr Greedy | 1.346.240 | No disponible | 6-0 contra Standing; 55-0-5 contra Random | Apache 2.0 | Hub de Hugging Face |
| Fighters comparables de Cockpit | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El propio autor indica que el modelo juega un conjunto pequeño de jugadas aprendidas y no es para generacion de texto general.
- No tiene memoria entre turnos, lo que limita estrategias que requieran estado a lo largo de la partida.
- Riesgo de alucinacion: no aplica a generacion abierta, pero el modelo puede producir acciones invalidas o poco efectivas fuera de las observaciones vistas durante el entrenamiento.
- Sesgos conocidos: hereda los del dataset de jugadas halladas por busqueda contra la escalera publica y fighters de la casa; no se documentan otros sesgos.
- Limitaciones de idioma: no se ha especificado ningun idioma soportado; el modelo no esta orientado a texto libre.
- Restricciones de licencia: Apache 2.0, permite uso comercial, aunque la utilidad practica esta restringida al entorno Cockpit.
- Caveats para produccion: con 0 descargas y 0 likes en el Hub, no hay validacion externa; la evaluacion es muy reducida (6 partidas contra Standing y 60 contra Random) y con solo 5 derrotas contra Random conviene tratar el rendimiento como preliminar.
- No se documenta el contexto admitido, por lo que no es posible dimensionar entradas largas.

## Enlaces
- Hugging Face: https://huggingface.co/hussamh10/mr-greedy
- Repositorio Cockpit Gym (mencionado en la model card): https://github.com/ruggsea/cockpit-gym
- Perfil del autor en Bluesky (querido en la model card): https://hussamh10.bsky.social
