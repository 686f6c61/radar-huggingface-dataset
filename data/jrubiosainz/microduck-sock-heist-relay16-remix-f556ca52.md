# jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52

## Resumen

`jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52` es una politica de control para robotica simulada, publicada por el usuario jrubiosainz dentro del ecosistema Microduck y orientada a la prueba "Microduck Arena 6 m Sock Heist". No es un modelo de lenguaje: se distribuye como grafo ONNX que reproduce acciones grabadas sobre cinco posiciones de salida oficiales, con un tiempo medio de 4,475 s medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

Se trata de un "remix" construido como fusion de dos entradas previas: `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` y `DenRakEiw/microduck-sockrates-v15-4476`. El autor declara que solo mejoro la semilla 1 (de 4,300 s a 4,295 s, una ganancia de 5 ms) mediante busqueda propia; las semillas 2, 3, 4 y 5 se mantienen sin cambios respecto a sus fuentes.

Es relevante como ejemplo del patron de "merge +politica de repeticion" en benchmarks de robotica simulada: el propio autor advierte de que el modelo no es un controlador para un robot real ni un caminante general, sino una politica que repite acciones registradas sobre los arranques oficiales. El fichero de politica conserva la red neuronal de DenRakEiw (4 capas, 197.774 parametros), segun la correccion publicada el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas empaquetada como grafo ONNX (politica de control); sin arquitectura transformer ni MoE |
| Parametros totales | 197.774 (red de DenRakEiw `sockrates-v15-4476` reutilizada sin cambios) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control en bucle cerrado de simulacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; las fuentes declaran no tener licencia y el autor indica que no se relicencia nada de ellas |
| Formato de pesos | ONNX; SHA-256 de la politica: `f556ca52c1fb78cbafedd07d50001b93a8ef5d46e0544ca2ec79255e39a61e2d` |

## Arquitectura y entrenamiento

La politica es un grafo ONNX de la libreria `microduck` que encapsula una red neuronal de 4 capas y 197.774 parametros, heredada sin modificaciones de `DenRakEiw/microduck-sockrates-v15-4476`. El comportamiento de navegacion se basa en una idea de busqueda por vecino mas cercano ("nearest-row lookup") atribuida a `a1rb4Ck/microduck-heist`: la politica reproduce acciones grabadas sobre los cinco arranques oficiales del recorrido de 6 m del "Sock Heist".

No hay datos publicados sobre volumen de tokens, composicion de dataset, optimizador ni uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje. El trabajo propio declarado en esta version se limita a una busqueda que reduce el tiempo de la semilla 1 en 5 ms (de 4,300 s a 4,295 s); el resto de las semillas proviene intacto de las dos fuentes fusionadas. El fichero `NOTICE` fija cada fuente a su revision exacta y el repositorio incluye un recibo de ejecucion (`x86-replay-receipt.json`) con los tiempos y trazas de la medicion repetida.

## Capacidades

- Repeticion de trayectorias de recogida de calcetines en el escenario Microduck Arena 6 m Sock Heist, sobre las cinco salidas oficiales.
- Ejecucion como politica ONNX dentro del runner de la Arena 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Tiempos verificados por semilla: 4,295 s (1), 4,780 s (2), 4,375 s (3), 4,450 s (4) y 4,475 s (5), con media de 4,475 s.
- Reproducibilidad: hash SHA-256 de la politica y recibo de replay en x86_64 Linux.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No es un caminante general: el propio autor indica que solo reproduce acciones grabadas sobre los arranques oficiales.

## Casos de uso

- Evaluacion comparativa en Microduck Arena: la politica sirve como entrada de referencia en la prueba de 6 m Sock Heist para medir tiempos de otras politicas bajo el mismo runner 5.
- Replay determinista en CI: el recibo `x86-replay-receipt.json` y el hash de la politica permiten fijar una linea base reproducible en pipelines de integracion que validen cambios del entorno de simulacion.
- Analisis de estrategias de merge de politicas: al combinar semillas de dos fuentes con un retoque de 5 ms, funciona como caso de estudio de fusion por semilla en benchmarks de robotica simulada.
- Investigacion sobre busqueda por vecino mas cercano: ejemplifica la aplicacion de la idea de `a1rb4Ck/microduck-heist` a un escenario de manipulacion movil simulado.
- Validacion de entornos MuJoCo y ONNX Runtime: util para comprobar que una version concreta del runner (5) mantiene tiempos y trazas al reproducir la politica.
- Docencia en robotica simulada: sirve para ilustrar la diferencia entre una politica de repeticion sobre arranques fijos y un controlador general, dado que el autor lo advierte explicitamente.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,295 | `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` (4,300 s) mas busqueda propia (-5 ms) |
| 2 | 4,780 | `DenRakEiw/microduck-sockrates-v15-4476` (sin cambios) |
| 3 | 4,375 | `DenRakEiw/microduck-sockrates-v15-4476` (sin cambios) |
| 4 | 4,450 | `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` (sin cambios) |
| 5 | 4,475 | `DenRakEiw/microduck-sockrates-v15-4476` (sin cambios) |
| Media | 4,475 | Medida dos veces en Linux x86_64 con runner 5 y trazas identicas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la informacion disponible; esta politica no es un modelo de lenguaje. El unico benchmark relevante es el tiempo de recorrido del Sock Heist delimitado por la Arena.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 197.774 parametros y formato ONNX, la huella es minima y cabe en CPU.
- GPU recomendadas: no disponible; la medicion oficial es en CPU Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: si, dado el tamano de la red, cualquier GPU de consumo puede ejecutarla.
- Opciones de despliegue: ONNX Runtime con el runner 5 de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de recorrido medio de 4,475 s; latencia por paso no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Sock Heist | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52` | 197.774 (red de DenRakEiw) | no aplica | Media 4,475 s | no disponible (sin relicencia) | Hugging Face, entry de la Arena |
| `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` | no disponible | no aplica | Semilla 1 de 4,300 s (fuente de la semilla 1 y 4 de esta entry) | no disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v15-4476` | 197.774 (red original) | no aplica | Semillas 2, 3 y 5 de esta entry (4,780 s, 4,375 s, 4,475 s) | no disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | no disponible | no aplica | Referencia de la idea de busqueda por vecino mas cercano | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es "simulation only" y que no es un controlador para un robot real; no es un caminante general.
- Solo funciona sobre las cinco salidas oficiales del escenario Microduck Arena 6 m Sock Heist; fuera de ese escenario no hay garantia alguna.
- La red neuronal incluida es de `DenRakEiw/microduck-sockrates-v15-4476` (4 capas, 197.774 parametros), reutilizada sin cambios; la primera version de la model card decia erróneamente que no incluia pesos de red y fue corregida el 26 de diciembre de 2026.
- Las fuentes no declaran licencia y el autor no relicencia su trabajo; no se pidio permiso a los autores, por lo que el uso comercial queda sin marco claro y puede ser objeto de reclamacion.
- El rendimiento medido depende de la version del runner (5) y de las versiones de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; con otras versiones los tiempos y las trazas podrian no coincidir.
- Sesgos, riesgo de alucinacion y limitaciones de idioma no aplican ni estan documentados por tratarse de una politica de control; no hay informacion sobre distribucion de fallos fuera de las semillas medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v15-4476
- Referencia de la idea de busqueda por vecino mas cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Archivos citados en la model card: `x86-replay-receipt.json`, `CREDITS`, `NOTICE` (en el repositorio del modelo)
- Parametro `session` no disponible
