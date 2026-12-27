# jrubiosainz/microduck-hill-d36-own-policy-64d902d3

## Resumen

`jrubiosainz/microduck-hill-d36-own-policy-64d902d3` es una entrada para la modalidad Hill Climb de 1,5 m de Microduck Arena, un entorno de simulacion de robots y competicion de politicas de control. Lo publica el usuario `jrubiosainz` como fine-tuning de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, y se distribuye en formato ONNX con la libreria `microduck` y el pipeline `robotics`.

El artefacto no es un controlador general ni un modelo de lenguaje: segun la propia model card se trata de una policy de simulacion que reproduce acciones grabadas en los cinco puntos de salida oficiales de la prueba, con un tiempo medio declarado de 0,705 s. La red subyacente se entreno con refuerzo (PPO) en una copia exacta del simulador de la Arena, con dos capas ocultas de 256 unidades y observaciones adicionales de altura, velocidad y distancia.

Su relevancia es acotada pero util para quien investigue control de politicas en entornos de simulacion: documenta de forma reproducible (receipt de reproduccion en Linux x86_64 con MuJoCo, ONNX Runtime y numpy) como se entrena una policy propia que compite en una arena abierta sin copiar ni empalmar las carreras grabadas de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de policy para control en simulacion (dos capas ocultas de 256 unidades), serializada en ONNX como replay de acciones; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el artefacto no genera texto) |
| Licencia | no disponible (los autores declaran en la model card que las fuentes no declaran licencia) |
| Formato de pesos | ONNX |

Datos adicionales del repositorio: pipeline `robotics`, libreria `microduck`, tamano del repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 2026-12-27).

## Arquitectura y entrenamiento

Segun la model card, la policy es una red nueva y mas pequena que la que incluye `dafrost22` en `rosscomp-sprint-get-your-own-policy`, con dos capas ocultas de 256 neuronas y observaciones que incluyen altura, velocidad y distancia. Se entreno con aprendizaje por refuerzo (PPO) sobre un clon exacto del simulador de la Arena, partiendo del comportamiento de la red de dafrost22 como inicializacion; despues se ajusto para velocidad en el Sprint plano de 2 m y, mas tarde, en pendientes de 4, 6, 7 y 8 grados (esta ultima, la del evento).

El artefacto publicado no contiene la policy en si, porque requiere velocidad y altura que la Arena no expone a los participantes: el archivo ONNX reproduce las acciones grabadas de esa policy en los cinco inicios oficiales. Esas grabaciones se revisaron ademas con una busqueda propia que las hizo mas rapidas, "start incluido", segun el autor. La ejecucion se midio dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con tiempos y traza identicos, segun `x86-replay-receipt.json`.

## Capacidades

- Replay de acciones grabadas para la modalidad Hill Climb de 1,5 m en los cinco puntos de salida oficiales de les cinco semillas.
- Tiempo declarado de 0,705 s en cada una de las cinco semillas (media de 0,705 s).
- Competicion dentro de Microduck Arena 1.5 m Hill Climb.
- No es un controlador para un robot real.
- No es un walker general: la model card indica explicitamente que no generaliza fuera de los cinco inicios oficiales.
- No incluye la policy entrenada, solo la trayectoria de acciones resultante.
- No dispone de generacion de texto, razonamiento, codigo, matemticas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Participacion en Microduck Arena 1.5 m Hill Climb: usar el ONNX para registrar una entrada con tiempo declarado de 0,705 s en los cinco inicios oficiales, reproducida con el runner 5 de la Arena.
- Validacion de reproducibilidad de resultados: ejecutar el archivo dos veces con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64 y comparar tiempos y traza contra `x86-replay-receipt.json` (SHA-256 de la policy: `64d902d3d20ea18f57f4928646b61ba2555131261e199e09d4bc596ea591d43b`).
- Linea base para experimentos de RL en simulacion: sirve como referencia de tiempo a batir para nuevas policies entrenadas con PPO sobre el mismo simulador y los mismos cinco inicios.
- Estudio metodologico de entrenamiento con observaciones de altura, velocidad y distancia: documenta como anadir esas variables a una network pequena (2x256) entrenada con PPO mejora el tiempo en rampas de 4 a 8 grados.
- Investigacion sobre comportamiento de policies en pendientes: los datos de pendientes 4, 6, 7 y 8 grados permiten analizar la transferencia del entrenamiento plano (Sprint 2 m) a inclinaciones mayores.
- Auditoria de integridad en competiciones de IA: el receipt x86 y el hash permiten verificar que la ejecucion corresponde al artefacto declarado, sin empalmar carreras de terceros.

Conviene subrayar que el modelo no es un robot autonomo, no walker general y solo opera dentro del simulador de la Arena.

## Benchmarks y rendimiento

Los unicos resultados proporcionados son los tiempos del evento (Hill Climb de 1,5 m, runner 5 de la Arena, Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Semilla | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 0,705 | policy propia, grabada y acelerada por la busqueda del autor (start incluido) |
| 2 | 0,705 | idem |
| 3 | 0,705 | idem |
| 4 | 0,705 | idem |
| 5 | 0,705 | idem |
| Media | 0,705 | idem |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas equivalentes; el artefacto no es un modelo generativo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El archivo es un ONNX de replay de acciones para un entorno de simulacion de robot; el costo dominante es el de ejecutar MuJoCo y el runner, no el de red neuronal.
- GPU recomendadas: no disponible. La evaluacion documentada se hizo en Linux x86_64 con ONNX Runtime 1.24.4 (ejecucion CPU o compatible).
- Compatibilidad con consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: el runner 5 de Microduck Arena con ONNX Runtime; no consta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: el dato equivalente es el tiempo de carrera, 0,705 s por semilla en los cinco inicios oficiales, medido dos veces con resultados identicos (tiempo y traza).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Policy RL (PPO) en ONNX, replay de acciones | no disponible (red 2x256 segun model card) | no aplica | 0,705 s en cada una de 5 semillas | no disponible | Hugging Face, 0 descargas |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Policy RL base, red mas grande | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Policy de referencia (idea de busqueda por fila mas cercana) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

La comparativa se limita a estos tres artefactos porque son los unicos citados en la informacion disponible; no constan alternativas comparables con datos publicos en el material consultado.

## Limitaciones y advertencias

- Solo para simulacion: la model card advierte que no es un controlador para un robot real.
- No es un walker general: reproduce acciones en los cinco inicios oficiales y no generaliza fuera de ellos.
- El archivo ONNX no contiene la policy, solo las acciones grabadas; no se puede reentrenar ni adaptar directamente a partir de el.
- La policy entrenada necesita altura, velocidad y distancia, variables que la Arena no entrega a los participantes; por eso el artefacto publicado es un replay.
- Licencia no disponible: los autores indican que las fuentes no declaran licencia y que no se re-licencia trabajo de terceros; el uso comercial queda sin marco claro y puede requerir contactar con los autores (se menciona un hilo de discusion en la pagina).
- Dependencia de terceros: la policy inicial proviene de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`; la model card agradece a dafrost22 y pide que no se copien, editen ni empalmen sus carreras grabadas; cualquier reutilizacion debe respetar esa peticion.
- Atribucion requerida: se cita a `a1rb4Ck/microduck-heist` por la idea de busqueda por fila mas cercana; `NOTICE` fija las fuentes a revisiones concretas y `CREDITS` lista a los contribuyentes.
- Reproducibilidad dependiente de versiones: los tiempos son validos con el runner 5 de la Arena y las versiones concretas de numpy, MuJoCo y ONNX Runtime; otras combinaciones pueden dar resultados distintos.
- No se han publicado sesgos, tasas de alucinacion ni metricas de idioma porque el artefacto no es un modelo de lenguaje y la informacion no los recoge.
- Exposicion y aceptacion: 0 descargas y 0 likes en el momento de la consulta; su difusion y validacion por la comunidad son todavia nulas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de la idea de busqueda por fila mas cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card (no se proporcionan URLs directas): `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
