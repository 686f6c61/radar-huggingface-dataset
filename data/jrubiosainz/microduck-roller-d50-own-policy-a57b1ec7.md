# jrubiosainz/microduck-roller-d50-own-policy-a57b1ec7

## Resumen

`jrubiosainz/microduck-roller-d50-own-policy-a57b1ec7` es una entrada para la competición Microduck Arena 2 m Roller Sprint, publicada por el usuario `jrubiosainz` el 27 de diciembre de 2026. No es un modelo de lenguaje: es un artefacto de robótica en formato ONNX (pipeline `robotics`, librería `microduck`) que reproduce en bucle las acciones grabadas de una política propia entrenada con refuerzo para recorrer cinco salidas oficiales del simulador de la Arena.

La política subyacente se entrenó con PPO en una réplica exacta del simulador de la Arena sobre esas cinco posiciones de inicio, partiendo de una red de dos capas ocultas de 256 unidades que observa altura, velocidad y distancia, y que primero imitó el estilo de deslizamiento de la red incluida en `a1rb4Ck/microduck-roller-2m` (Apache-2.0) antes de optimizarse para velocidad. El fichero publicado no contiene la política: contiene la reproducción de sus trayectorias, ya que la Arena no expone las observaciones de velocidad y altura necesarias para ejecutarla en línea.

Su relevancia es acotada: sirve como referencia reproducible de una entrada de la Arena con un tiempo medio declarado de 0,837 s en las cinco salidas, verificado dos veces en Linux x86_64 con el runner 5 de la Arena. El repo ocupa 0,0 GB, no tiene descargas ni likes, y el propio autor advierte de que es solo simulación y no un controlador para un robot real ni un caminante general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con dos capas ocultas de 256 unidades (política PPO); el artefacto publicado es una reproducción de acciones en ONNX, no la política en sí |
| Parametros totales | No disponible (la arquitectura indicada son dos capas ocultas de 256; el recuento exacto no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones de simulación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`onnx` en tags; ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La política es una red pequeña de dos capas ocultas de 256 unidades entrenada con PPO (reinforcement learning) en una copia exacta del simulador de la Arena, sobre las cinco salidas oficiales del Roller Sprint. La red observa altura, velocidad y distancia además de las observaciones estándar, y se entrenó en dos fases: primero aprendió a deslizarse imitando el estilo de la red incluida en `a1rb4Ck/microduck-roller-2m` (Apache-2.0), y después se optimizó para maximizar la velocidad.

El fichero publicado no contiene la política, porque esta requiere las magnitudes de velocidad y altura que la Arena no proporciona a las entradas. En su lugar, el artefacto almacena las acciones grabadas de la política sobre las cinco salidas oficiales, posteriormente aceleradas por una búsqueda propia del autor, incluida la salida. El estilo de deslizamiento es similar al de las ejecuciones públicas de esta línea porque comparten la misma red base, pero no se toma ninguna acción grabada de ellas. El SHA-256 de la política es `a57b1ec7970cbfa9cb6eb7ff3c1564dd1567f8e80c4421b2d6d80bfbfbcf4fcd`.

## Capacidades

- Reproducción determinista de cinco trayectorias de deslizamiento (una por cada salida oficial de la Arena) mediante acciones grabadas en ONNX.
- Ejecución en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) con tiempos y traza reproducibles.
- Tiempos declarados por salida: 0,835 s (semilla 1), 0,840 s (semillas 2, 3 y 4) y 0,830 s (semilla 5), con media de 0,837 s.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes, capacidades multilingües ni modo de pensamiento.
- No es un caminante general: solo cubre las cinco salidas oficiales registradas.
- No es un controlador para un robot real: el autor lo restringe explícitamente a simulación.

## Casos de uso

- Validación de entradas en la Microduck Arena: la entrada se puede ejecutar en el runner 5 para comprobar reproducibilidad de tiempos y traza frente al tiempo medio declarado de 0,837 s.
- Benchmark de referencia para el Roller Sprint: sirve como línea base de tiempos sobre las cinco salidas oficiales al comparar nuevas políticas entrenadas con PPO.
- Pruebas de integración del pipeline de evaluación: el artefacto ONNX permite verificar el funcionamiento de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64 con una carga pequena (repo de 0,0 GB).
- Estudio de imitación de estilo de deslizamiento: las trayectorias grabadas documentan el comportamiento de una política derivada de la red de `a1rb4Ck/microduck-roller-2m`, útil para analizar diferencias de estilo entre políticas.
- Auditoría de reproducibilidad: el repositorio incluye `x86-replay-receipt.json` y el SHA-256 de la política, lo que permite comprobar que la reproducción coincide con lo declarado.
- Material docente sobre RL aplicado a locomoción simulada: ilustra el flujo de imitación seguida de optimización por velocidad con PPO en un entorno de simulador exacto.
- No es adecuado para despliegue en robótica física, control en tiempo real fuera del simulador ni tareas de locomoción general.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Semilla 1 | 0,835 s |
| Semilla 2 | 0,840 s |
| Semilla 3 | 0,840 s |
| Semilla 4 | 0,840 s |
| Semilla 5 | 0,830 s |
| Media | 0,837 s |

Medición realizada dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con los mismos tiempos y la misma traza. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la carga es ONNX, por lo que la huella es mínima.
- GPU recomendadas: no disponible; la evaluación declarada se ejecutó en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del artefacto (0,0 GB) y la naturaleza de la reproducción de acciones, es previsible que quepa en cualquier equipo capaz de ejecutar MuJoCo 3.10.0, pero no se documenta.
- Opciones de despliegue: el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible; solo se publican tiempos de recorrido por semilla (0,830 a 0,840 s) y su media (0,837 s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d50-own-policy-a57b1ec7` | Reproducción ONNX de política PPO en simulación | No disponible (red de 2x256) | No aplica | Media de 0,837 s en 5 salidas oficiales | No disponible | Hugging Face, 0 descargas, 0 likes |
| `a1rb4Ck/microduck-roller-2m` | Modelo base de la línea Roller | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-heist` | Referencia del enfoque de búsqueda por fila más cercana | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se han encontrado en la información disponible otros modelos comparables de la misma categoría (entradas de la Microduck Arena) con datos de rendimiento publicados.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas únicamente en las cinco salidas oficiales.
- El fichero no contiene la política: contiene las acciones grabadas y optimizadas por búsqueda, porque la política necesita velocidad y altura que la Arena no entrega a las entradas.
- Licencia no disponible; además, el autor señala que varias fuentes citadas en `NOTICE` no declaran licencia y que su trabajo no se relicencia aquí, con una invitación a abrir una discusión si algún autor se opone. Esto introduce incertidumbre para uso comercial o redistribución.
- Riesgo de alucinación: no aplica al no ser un modelo generativo de lenguaje; el riesgo equivalente es que la reproducción deje de ser válida fuera de las cinco salidas oficiales o fuera del runner 5 de la Arena.
- Idioma y contexto: no aplican; no hay soporte multilingüe ni ventana de contexto.
- Dependencia de versiones concretas: los resultados se verificaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos pueden alterar la reproducción.
- Cero adopción observada (0 descargas, 0 likes) y actualización inmediata tras la creación, lo que limita la validación independiente.
- Tareas de imitación de estilo: el parecido con las ejecuciones públicas de la línea se debe a que comparten red base, no a que se hayan copiado acciones grabadas.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d50-own-policy-a57b1ec7
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia del enfoque de búsqueda por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card: `x86-replay-receipt.json`, `NOTICE`, `CREDITS` (disponibles en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
