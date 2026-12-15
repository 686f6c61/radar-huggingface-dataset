# harsheetsingh35/doodle-derby-controller

## Resumen

Doodle Derby shared controller es un controlador experimental de 58 parámetros basado en una red neuronal de grafos (GNN) que genera acciones para cuerpos simulados con articulaciones y muelles variables en el entorno de física Doodle Derby v2. Lo desarrolla el usuario harsheetsingh35 y se publica como un artefacto de investigación en formato JSON con código JavaScript asociado, no como un modelo de lenguaje.

El modelo resuelve el problema de controlar morfologías variables: una única red produce acciones para un número arbitrario de articulaciones y muelles a partir de puntos y aristas en un sistema de coordenadas 2D normalizado. Se entrenó mediante búsqueda evolutiva (120 generaciones, semilla 9317) sobre un conjunto de cuerpos sintéticos, con evaluación en tres circuitos.

Es relevante como ejemplo reproducible de control neuromórfico ligero (58 parámetros, ejecutable en Node.js 22.12+) para investigación en computación evolutiva y GNNs aplicadas a física simulada. No tiene validación en robots físicos ni resultados de benchmarks estándar de IA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) con codificador de nodos de cuatro canales y agregación de vecinos por arista |
| Parámetros totales | 58 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos de tamaño variable) |
| Tipos de cuantización | No disponible (pesos en JSON, sin cuantización documentada) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`) con código JavaScript (`graph.mjs`, `generated-engine.mjs`) |

## Arquitectura y entrenamiento

La red es una GNN que procesa grafos 2D normalizados donde los nodos son puntos del cuerpo y las aristas son conexiones (muelles o articulaciones). Un codificador de nodos de cuatro canales integra fase, posición relativa, velocidad, holgura respecto al suelo, contacto y terreno próximo. Cada arista combina características de sus extremos con la media de las características vecinas, además de términos de estiramiento y fase espacial. El control se ejecuta a 30 Hz y una única red produce acciones para un número variable de articulaciones y muelles.

El entrenamiento empleó búsqueda evolutiva con semilla 9317: 24 candidatos por generación evaluados sobre un lote común de 12 ejemplos de entrenamiento. Cada cuarta generación, el ganador del lote se evaluaba en las 24 formas de validación y tres circuitos. El criterio de selección fue la media del arcoseno hiperbólico inverso de la distancia, eligiendo la generación 84 de 120. Los datos proceden del dataset `harsheetsingh35/doodle-derby-bodies`, de distribución procedural.

## Capacidades

- Generación de acciones de control para cuerpos simulados con topología variable (número arbitrario de articulaciones y muelles).
- Procesamiento de grafos 2D normalizados con características de nodo y arista.
- Control en tiempo real a 30 Hz en JavaScript (Node.js 22.12 o superior).
- Evaluación reproducible mediante el script `run.mjs` incluido en la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Investigación en computación evolutiva: el modelo sirve como banco de pruebas reproducible para estudiar búsqueda evolutiva con 58 parámetros y criterios de selección basados en distancia (arcsinh), permitiendo replicar el experimento con la semilla 9317.
- Control de morfologías variables en simulación: una única red gestiona cuerpos con distinto número de articulaciones y muelles, útil para prototipar políticas compartidas en entornos de física 2D.
- Evaluación de GNNs en grafos físicos: permite medir el efecto de eliminar características de vecinos (la evaluación reporta caída de desplazamiento medio de 0,181 a 0,093 longitudes de cuerpo), como caso de estudio de ablación.
- Docencia y divulgación: con 58 parámetros y ejecución en Node.js, es adecuado para explicar GNNs y algoritmos evolutivos sin infraestructura de GPU.
- Integración en pipelines de simulación JavaScript: el controlador se puede invocar desde `generated-engine.mjs` en bucles de simulación a 30 Hz para pruebas de física v2.
- Benchmarking de controladores rítmicos: la model card compara contra una línea base de 24 controladores rítmicos aleatorios por dibujo y circuito (desplazamiento medio 0,847), sirviendo como referencia para nuevas políticas.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Simulaciones con avance hacia delante | 121 de 192 (64 dibujos sintéticos retenidos, tres circuitos) |
| Desplazamiento medio | 0,181 longitudes de cuerpo |
| Desplazamiento medio sin características de vecinos en inferencia | 0,093 longitudes de cuerpo |
| Línea base (mejor de 24 controladores rítmicos aleatorios) | 0,847 longitudes de cuerpo |
| Victorias frente a la línea base | 24 de 192 enfrentamientos |

Los resultados corresponden a una única semilla de entrenamiento y a una distribución de datos procedural; las comparaciones tienen presupuestos de inferencia distintos. El modelo tuvo dificultades especiales con bucles cerrados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo tiene 58 parámetros y se ejecuta en CPU con Node.js 22.12 o superior.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo con Node.js 22.12+, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: ejecución directa con Node.js mediante `run.mjs`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: control a 30 Hz documentado; no se publican cifras de latencia ni throughput por simulación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de controladores GNN de 58 parámetros para física 2D. La única referencia cuantitativa es la línea base de 24 controladores rítmicos aleatorios por dibujo y circuito (desplazamiento medio 0,847 frente a 0,181 del modelo), con presupuestos de inferencia distintos.

## Limitaciones y advertencias

- Sin validación en robots físicos; los resultados proceden únicamente de simulación.
- Rendimiento limitado: avance hacia delante en 121 de 192 simulaciones y desplazamiento medio de 0,181 longitudes de cuerpo, muy por debajo de la línea base rítmica (0,847).
- Dificultades específicas con topologías de bucle cerrado.
- Resultados de una única semilla de entrenamiento (9317) y de una distribución procedural, por lo que la generalización no está demostrada.
- Las comparaciones con la línea base usan presupuestos de inferencia distintos, lo que impide una comparación directa justa.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- El modelo depende de archivos JavaScript auxiliares (`graph.mjs`, `generated-engine.mjs`) y de Node.js 22.12+, lo que limita su portabilidad a otros entornos.
- Riesgo de alucinación no aplica (no es un modelo generativo de lenguaje); el riesgo principal es de sobreajuste a la distribución procedural de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harsheetsingh35/doodle-derby-controller
- Dataset: https://huggingface.co/datasets/harsheetsingh35/doodle-derby-bodies
- Código de entrenamiento y benchmarks: https://github.com/harsheet35/doodle-derby/tree/physics-v2/benchmarks
