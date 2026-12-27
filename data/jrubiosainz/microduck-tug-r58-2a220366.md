# jrubiosainz/microduck-tug-r58-2a220366

## Resumen

microduck-tug-r58-2a220366 es una política de control para robótica publicada por el usuario jrubiosainz en la librería `microduck`, orientada a la competición Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: se trata de un artefacto de inferencia neuronal destinado a generar secuencias de acciones en un entorno simulado con MuJoCo, entrenado sobre la trayectoria de un robot simulado. El propio autor advierte explícitamente de que se trata de un modelo solo para simulación y no de un controlador para un robot real.

Su relevancia actual es doble. Por un lado, es un ejemplo de ingeniería de modelos extremadamente ligera y reproducible, ya que el artefacto ocupa 0 GB de repositorio y está empaquetado en ONNX. Por otro lado, muestra un patrón de colaboración abierta incremental: la política parte de veinte modelos predecesores de distintos autores (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit) y aplica una búsqueda propia sobre las acciones finales de cada combate, conservando el resultado solo si la puntuación en la Arena mejora.

Este remix logra una media de 169,007006 cm sobre cinco combates de rating (semillas 1 a 5), partiendo en cada uno de la mejor versión publicada para esa semilla. Los primeros 26 valores de acción de cada combate no se tocan. El detalle técnico decisivo es que las competiciones de copa las juega otra red incorporada, la del modelo `microduck-tug-cup8-a66-g66-centre`, mientras que las puntuaciones de rating se diversifican por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica (tipo no especificado en la model card; ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de acciones; secuencia de acciones por combate, primeros 26 pasos fijos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible (el autor indica que los modelos fuente no declaran licencia y no se relicencia ninguno; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la política | 2a22036612639a794f3bac24ff9f7fac723128da9dcda8f5d893d99c71e27a19 |
| Entorno de ejecucion verificado | Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, anchuras, activaciones ni función de pérdida). Lo que sí se documenta es su papel funcional: es una política que mapea observaciones del entorno simulado a valores de acción para el robot, invocada por el código de la Microduck Arena. El artefacto se distribuye en ONNX y es ejecutable con ONNX Runtime, lo que permite inferencia portable en CPU y GPU.

El entrenamiento no es convencional. El modelo base rumezhak/microduck-tug-cup7-tug14-search-own se apoya en DenRakEiw/microduck-songkran-duck-tug14; sobre esa cadena, alinalabaz realizó un fine-tuning que dio lugar a `microduck-tug-cup8-a66-g66-centre`, y sobre los últimos valores de acción de ese árbol el autor aplicó una búsqueda en cinco combates de rating, tomando como punto de partida la mejor política publicada por semilla y conservando una modificación solo si la puntuación mejora al reejecutar el combate en el código de la Arena. La reproducibilidad se documenta con un fichero `x86-replay-receipt.json` que confirma idénticos resultados en dos procesos independientes.

## Capacidades

- Generación de secuencias de acciones de control en entornos MuJoCo simulados para el juego Tug of War de la Microduck Arena.
- Participación en combates de rating por semilla, con puntuaciones de 169,05827; 169,12675; 168,82380; 169,46833 y 168,55788 cm.
- Ejecución de combates de copa mediante la subred de `microduck-tug-cup8-a66-g66-centre`.
- Ejecución portable en ONNX Runtime sobre Linux x86_64.
- Reproducción verificada y trazable mediante SHA-256 de política y recibos de replay.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en control simulado: usar la política como línea base ejecutable en ONNX Runtime dentro de un bucle MuJoCo para estudiar la sensibilidad de la puntuación a los últimos valores de acción.
- Competiciones en la Microduck Arena: registrar el modelo en el espacio de la Arena para participar en el ranking de Tug of War con las puntuaciones ya obtenidas en cinco semillas.
- Aprendizaje por búsqueda incremental: reproducir el método del autor (búsqueda al final del combate con verificación en el código de la Arena) sobre otras políticas publicadas que compartan interfaz de acciones.
- Reproducción de resultados: validar los 169,007006 cm de media con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 mediante `x86-replay-receipt.json`.
- Educación en cadenas de modelos derivados: ilustrar el linaje de veinte modelos base con relación de merge y cómo se documentan créditos y revisiones en un `NOTICE`.
- Evaluación de infraestructura de inferencia ligera: medirares bajo (repo de 0 GB) en despliegues con ONNX Runtime en servidores sin aceleradores, útil para validar pipelines de CI de evaluación en simulación.

## Benchmarks y rendimiento

| Combate | Resultado (cm) | Modelo de partida | Aportación de esta búsqueda |
|---|---|---|---|
| Semilla 1 | 169,05827 | DenRakEiw/git-pull-force-v17m-169006 (169,05825 cm) | +0,000024 cm |
| Semilla 2 | 169,12675 | DenRakEiw/git-pull-force-v17b-169006 (169,12675 cm) | 0 cm (146 valores de acción ajustados) |
| Semilla 3 | 168,82380 | alinalabaz/tug-rating-v23 sobre DenRakEiw/git-pull-force-v16-169004 (168,82331 cm) | +0,000489 cm |
| Semilla 4 | 169,46833 | DenRakEiw/git-pull-force-v17i-169006 (169,46826 cm) | +0,000066 cm |
| Semilla 5 | 168,55788 | alinalabaz/tug-rating-v42 (168,55788 cm) | Sin cambios |
| Media | 169,007006 | — | — |

No se han publicado resultados de benchmarks en la información disponible fuera de estas puntuaciones de la Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0,0 GB y la política es de tipo ligero, pero no se publica el número de parámetros ni el tamaño de pesos en bytes.
- GPU recomendadas: no disponibles; al distribuirse en ONNX Runtime y ser una política pequeña, es razonable esperar ejecución en CPU, pero el autor no aporta mediciones de GPU.
- Cabe en GPU de consumo: no confirmado por datos publicados; no hay requisitos mínimos documentados.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 verificada) sobre Linux x86_64, con numpy 2.4.1 y MuJoCo 3.10.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican tiempos de inferencia, solo el coste de reejecución de un combate completo en la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r58-2a220366 | Política ONNX para Tug of War | Media 169,007006 cm (5 semillas) | No disponible | Hugging Face (0 descargas, 0 likes) |
| DenRakEiw/microduck-git-pull-force-v17m-169006 | Política para Tug of War | 169,05825 cm (semilla 1) | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v42 | Política para Tug of War | 168,55788 cm (semilla 5) | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política para Tug of War | Juega los combates de copa de este modelo | No disponible | Hugging Face |

La comparativa directa no es más amplia porque ninguno de los predecesores documenta parámetros, contexto o licencia, y todos compiten en el mismo ranking simulado con puntuaciones separadas por fracciones de micrómetro.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real; no debe desplegarse en hardware físico.
- Licencias sin aclarar: los modelos base de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia, y el autor no relicencia su trabajo. Solo la contribución de alexhegit es Apache-2.0. El uso comercial queda sin cobertura legal clara.
- Créditos y consentimiento: el autor reconoce que no pidió permiso a los autores de los modelos base antes de publicar; se ofrece el hilo de discusión del repositorio para objeciones.
- Mejoras marginales: tres de los cinco combates mejoran en cienmilesimas de centímetro (0,000024, 0,000066 y 0,000489 cm); la semilla 2 no mejora y la semilla 5 no se modifica. La ganancia práctica es mínima y sensible al determinismo del entorno.
- Reproducibilidad dependiente del entorno: los resultados solo se verifican con versiones concretas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) en Linux x86_64; otras versiones pueden alterar la puntuación.
- Sin datos de sesgo, alucinación o idioma aplicables por no ser un modelo de lenguaje, pero tampoco existe documentación sobre robustez ante perturbaciones del simulador.
- Repositorio sin documentación de arquitectura: falta especificación de capas, parámetros y proceso de entrenamiento, lo que dificulta evaluar el método de búsqueda de forma independiente.
- Sin métricas de rendimiento en tiempo real ni consumo de recursos, por lo que no se pueden estimar requisitos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r58-2a220366
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de este árbol: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v42
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006
- Modelo base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
