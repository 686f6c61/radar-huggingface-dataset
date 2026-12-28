# jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8

## Resumen

`jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` es una política de control para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck Arena (prueba "2 m Roller Sprint"). No es un modelo de lenguaje: es un artefacto de inferencia en formato ONNX que contiene una política entrenada con refuerzo (PPO) y calibrada para cinco posiciones de salida oficiales del simulador.

El entrenamiento parte de la arquitectura de la red de `a1rb4Ck/microduck-roller-2m` y la sustituye por una red más pequeña de dos capas ocultas de 256 unidades que observa altura, velocidad y distancia. Tras imitar el patrón de deslizamiento ("skating") de la red original, se optimizó para velocidad, logrando un tiempo medio de 0,828 s en las cinco salidas oficiales.

Su relevancia es limitada y muy específica: sirve como entrada de referencia y reproducible para la Microduck Arena, con recibos de repetición (`x86-replay-receipt.json`) y verificación de traza. El propio autor advierte que el archivo no contiene la política en sí, sino una reproducción de las acciones grabadas, porque la política necesita señales (velocidad y altura) que la Arena no expone a las entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de control con dos capas ocultas de 256 unidades (según model card); se distribuye como grafo ONNX |
| Parametros totales | No disponible (la model card no indica el recuento exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la ficha de Hugging Face; el modelo base `a1rb4Ck/microduck-roller-2m` es Apache-2.0 y el resto de fuentes declaradas no especifican licencia |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de una política de control para simulación física: red pequeña con dos capas ocultas de 256 neuronas que consume observaciones ampliadas respecto a la red original (altura, velocidad y distancia). El entrenamiento se realizó con aprendizaje por refuerzo mediante PPO en una copia exacta del simulador de la Arena, sobre las cinco posiciones de salida oficiales. El procedimiento fue en dos fases: primero imitar el estilo de deslizamiento de la red contenida en `a1rb4Ck/microduck-roller-2m` (Apache-2.0), y después optimizar para velocidad.

Un detalle técnico importante es que el fichero publicado no ejecuta la política en tiempo real: al necesitar señales (velocidad y altura) que la Arena no proporciona a las entradas, el autor grabó las trayectorias producidas por su política y las reemplazó por acciones reproducidas, aplicando después una búsqueda propia sobre esas trazas para acelerarlas, incluida la fase de salida. La verificación se documentó con una ejecución doble en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo tiempos y trazas idénticos. La idea de búsqueda por vecino más cercano (`nearest-row lookup`) procede de `a1rb4Ck/microduck-heist`.

## Capacidades

- Control locomotor simulado: genera acciones de deslizamiento para un cuerpo rodante de 2 m en el simulador de la Microduck Arena.
- Reproducción de trayectorias: reproduce las cinco salidas oficiales (semillas 1 a 5) con los tiempos registrados.
- Entrada de competición: pensado como entrada válida del runner de la Arena (`microduck-arena`, `microduck-policy`).
- Inferencia en ONNX Runtime, con ejecución determinista en x86_64 según el recibo publicado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni soporte multilingüe.
- No es una política general de caminado ni un controlador de robot real.

## Casos de uso

- Participación en la Microduck Arena (2 m Roller Sprint): el artefacto sirve como entrada lista para ejecutar en el runner 5 y obtener un tiempo medio de 0,828 s en las cinco salidas oficiales.
- Reproducibilidad de resultados: el recibo `x86-replay-receipt.json` permite verificar en una máquina x86_64 que los tiempos y la traza coinciden con los publicados, útil para auditar entradas de competición.
- Línea base de comparación en investigación de RL: los tiempos por semilla (0,820 s a 0,835 s) sirven como referencia cuantitativa frente a políticas propias entrenadas con PPO en el mismo simulador.
- Estudio de imitación más optimización de velocidad: el método en dos fases (imitar el estilo de la red original y después optimizar velocidad) es replicable como receta de entrenamiento sobre el mismo entorno.
- Integración en pipelines de simulación con ONNX Runtime: al ser un grafo ONNX con tiempos de ejecución muy bajos (subsegundo por episodio completo), encaja en bucles de evaluación automatizados.
- Benchmarking de búsqueda sobre acciones grabadas: la idea de vecino más cercano aplicada a trazas puede reutilizarse para acelerar episodios de otras entradas de la Arena.
- Docencia en simuladores MuJoCo: ejemplo de artefacto mínimo (dos capas de 256) que ilustra el ciclo completo de política, grabación y reproducción.

## Benchmarks y rendimiento

Resultados publicados en la model card (tiempos por semilla en la Microduck Arena 2 m Roller Sprint, medidos dos veces con el runner 5):

| Semilla | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 0,820 | política propia, grabada y acelerada después por la búsqueda del autor |
| 2 | 0,825 | política propia, grabada y acelerada después por la búsqueda del autor |
| 3 | 0,835 | política propia, grabada y acelerada después por la búsqueda del autor |
| 4 | 0,830 | política propia, grabada y acelerada después por la búsqueda del autor |
| 5 | 0,830 | política propia, grabada y acelerada después por la búsqueda del autor |
| Media | 0,828 | runner 5 de la Arena; numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no se indica cifra en la model card; por el tamaño de la red descrita (dos capas de 256 unidades y un grafo ONNX pequeño), la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100 o H100) podría ejecutarlo, pero no se aportan datos de rendimiento en GPU.
- Consumo en GPU de consumo: el modelo cabe con holgura en cualquier GPU de consumo; no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (verificado con la versión 1.24.4) y el runner 5 de la Microduck Arena sobre MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: los episodios de la Arena se completan en entorno a 0,83 s cada uno según los tiempos publicados; no se informa de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` | Política RL simulada (ONNX) | No disponible (dos capas de 256) | No aplica | Media de 0,828 s en 5 semillas | No disponible | Hugging Face |
| `a1rb4Ck/microduck-roller-2m` | Política base de la que deriva el finetune | No disponible | No aplica | No disponible en la información | Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-heist` | Política de la que se adapta la idea de búsqueda por vecino más cercano | No disponible | No aplica | No disponible en la información | No disponible | Hugging Face |
| Otras entradas de la línea Microduck (suraj-phanindra, juicenv, namenu) | Políticas de la misma Arena | No disponible | No aplica | No disponible en la información | No disponible | Hugging Face |

No hay más modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Uso restringido a cinco salidas: reproduce acciones grabadas en las cinco posiciones oficiales y no es un caminador general; fuera de esas salidas no hay garantía de comportamiento.
- El fichero no contiene la política: contiene una reproducción de las acciones registradas, porque la política real necesita altura y velocidad que la Arena no entrega a las entradas.
- Los tiempos reportados corresponden a trazas aceleradas por una búsqueda propia del autor, incluida la salida; no representan la política entrenada tal cual se ejecutó.
- Licencia: no declarada en la ficha de Hugging Face. El modelo base es Apache-2.0, pero las demás fuentes citadas no declaran licencia y el autor indica que no se relicencia nada de ellas, lo que deja en incertidumbre el uso comercial.
- Sesgos: no disponibles.
- Riesgo de alucinación: no aplica a un modelo de lenguaje; el riesgo equivalente es de desviación de trayectoria fuera de las condiciones oficiales.
- Restricciones de idioma y contexto: no aplican, al no ser un modelo lingüístico.
- Caveat para producción: el autor pide abrir una discusión en el repositorio si algún autor de las fuentes originales presenta objeciones, lo que introduce incertidumbre sobre la redistribución del artefacto.
- Se recomienda verificar la integridad con el SHA-256 declarado de la política: `4e8c00c8ea89d081c56366f19329aaef4ba1d91b3c1b5f8bfe854561a1b522fa`.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio de la idea de búsqueda por vecino más cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Papers, blogs y repos adicionales: no disponibles en la información proporcionada.
