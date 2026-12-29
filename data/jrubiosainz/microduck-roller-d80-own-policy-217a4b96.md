# jrubiosainz/microduck-roller-d80-own-policy-217a4b96

## Resumen

Microduck-roller-d80-own-policy-217a4b96 es un artefacto de política robótica en formato ONNX publicado por el usuario jrubiosainz en el ecosistema Microduck, una línea de modelos pensada para tareas de locomoción simulada. El modelo es un fine-tuning de a1rb4Ck/microduck-roller-2m y se presenta como entrada para la prueba Microduck Arena 2 m Roller Sprint, es decir, una carrera de 2 metros en un simulador MuJoCo. Su propósito no es controlar un robot real, sino reproducir en el simulador una política entrenada específicamente para esa prueba.

La relevancia del artefacto es acotada: se trata de una política diminuta que repliega acciones grabadas en cinco arranques oficiales, y que el autor indica explícitamente que no está contenida como red en el fichero, porque necesita información de velocidad y altura que la arena no entrega a las entradas. Los resultados declarados son cinco ejecuciones con un tiempo medio de 0,820 s y una precisión de 5 ms.

No es un modelo generativo de lenguaje ni un foundation model: no tiene parámetros lingüísticos, contexto de texto ni capacidades de razonamiento. Esta ficha lo documenta como lo que es —un artefacto de política para simulación— y no inventa especificaciones que no consten en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con dos capas ocultas de 256 neuronas (política de control entrenada con PPO; reemplazada en el artefacto por repetición de acciones grabadas en ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (pipeline de robótica) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Modelo base | a1rb4Ck/microduck-roller-2m (Apache-2.0) |
| Pipeline | robotics |
| Librería | microduck |
| Tamaño del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La política descrita en la model card es una red nueva y más pequeña que la red del modelo base, con dos capas ocultas de 256 unidades, entrenada mediante aprendizaje por refuerzo con PPO en una copia exacta del simulador de la Arena y sobre los cinco arranques oficiales. Como entradas adicionales, la red observa altura, velocidad y distancia. El entrenamiento se hizo en dos fases: primero imitando el estilo de patinaje de la red pública incluida en microduck-roller-2m (Apache-2.0), y después optimizando para velocidad.

El artefacto distribuido, sin embargo, no contiene esa política en forma de red: según el autor, el fichero reproduce las acciones grabadas que la política produjo, y una búsqueda propia del autor hizo esas ejecuciones más rápidas, incluido el arranque. La idea de la búsqueda por vecino más cercano se inspira en a1rb4Ck/microduck-heist. La ficha declara además el SHA-256 de la política: `217a4b960b08d7243d3d7491a7859306be721b99fa858a72c69702ba9002ca41`.

## Capacidades

- Reproducción de acciones en el simulador de Microduck Arena para la prueba 2 m Roller Sprint.
- Ejecución sobre los cinco arranques oficiales con tiempos registrados.
- Tarea exclusivamente de simulación: la model card indica explícitamente que no sirve como controlador para un robot real.
- No es un caminante general: el autor lo describe como una política específica de esta prueba.
- Capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes y multilingüismo: no aplicables.

## Casos de uso

- Reproducción de resultados de la Arena: permite a un evaluador verificar los tiempos declarados (0,815–0,825 s) ejecutando los cinco arranques oficiales con el runner de la Arena.
- Validación de protocolos de evaluación: útil para comprobar que un runner (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) reproduce trazas y tiempos de forma determinista, según el recibo x86-replay-receipt.json.
- Investigación sobre políticas ligeras: la red de dos capas ocultas de 256 unidades sirve como referencia para estudiar hasta dónde llega una política muy reducida entrenada con PPO en un entorno específico.
- Conjunto de comparación en la categoría Roller Sprint: los tiempos registrados pueden usarse como línea base frente a otras entradas de la Arena.
- Estudio de búsqueda sobre acciones grabadas: el método de búsqueda por vecino más cercano (inspirado en microduck-heist) es un caso concreto de optimización a posteriori de trayectorias simuladas.
- Documentación reproducible de experimentos: el recibo x86-replay-receipt.json permite auditar el entorno de ejecución y las condiciones de medición.

## Benchmarks y rendimiento

Los únicos resultados publicados son los tiempos de la prueba de sprint, medidos dos veces en Linux x86_64 con el runner 5 de la Arena:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.815 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 2 | 0.820 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 3 | 0.820 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 4 | 0.820 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 5 | 0.825 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| Media | 0.820 | — |

No consta comparación con modelos de lenguaje ni benchmarks del tipo MMLU, HumanEval o GSM8K, que no son aplicables a este artefacto.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la información disponible.
- El entorno de ejecución declarado es CPU: Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Por tratarse de un artefacto ONNX de una política pequeña (dos capas ocultas de 256 unidades), es razonable esperar ejecución en CPU sin GPU, aunque no se publican latencias ni throughput.
- No hay datos sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI; esas herramientas no son aplicables a un pipeline de robótica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-roller-d80-own-policy-217a4b96 | No disponible | No aplica | Media 0,820 s en la prueba de sprint (5 arranques) | No disponible | Hugging Face (ONNX) |
| a1rb4Ck/microduck-roller-2m | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| a1rb4Ck/microduck-heist | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face (inspiración del método de búsqueda) |

Los modelos comparables pertenecen a la misma línea Microduck y no son modelos de lenguaje; no se dispone de sus tiempos declarados en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de que el artefacto no es un controlador para un robot real.
- No es un caminante general: está limitado a cinco arranques oficiales y reproduce acciones grabadas en lugar de ejecutar una política en línea.
- La política no está incluida en el fichero: requiere velocidad y altura que la Arena no proporciona a las entradas; el artefacto solo reproduce lo que la política hizo.
- Licencia no disponible: no se puede asumir uso comercial libre con el artefacto. Las fuentes citadas en el NOTICE declaran licencias distintas; el modelo base es Apache-2.0, pero las demás fuentes no declaran licencia y no se relicencia nada.
- Sesgos y alucinación: no aplican en el sentido habitual de un LLM, pero sí existe el riesgo de sobreajuste extremo al simulador y a los cinco arranques concretos.
- Riesgo de reproducibilidad: los tiempos dependen del runner 5 y de las versiones exactas de numpy, MuJoCo y ONNX Runtime; cambios de versión podrían alterar las mediciones.
- El autor pide discreción: si algún autor de las fuentes se opone, solicita abrir una discusión en la page del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d80-own-policy-217a4b96
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Inspiración del método de búsqueda: https://huggingface.co/a1rb4Ck/microduck-heist
- Créditos: no disponible (referenciado como CREDITS en la model card)
- NOTICE: no disponible (referenciado en la model card)
- Recibo de ejecución: x86-replay-receipt.json (referenciado en la model card, sin URL directa)
