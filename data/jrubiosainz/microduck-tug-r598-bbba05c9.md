# jrubiosainz/microduck-tug-r598-bbba05c9

## Resumen
`microduck-tug-r598-bbba05c9` es una policy de robotica para el entorno simulado Tug of War de Microduck Arena, publicada por el usuario jrubiosainz. No es un modelo de lenguaje ni un controlador valido para un robot fisico: se trata de un modelo de inferencia (policy) exportado en ONNX que se evalua compitiendo en la Arena, una competicion de Sim-to-Real simulada sobre MuJoCo donde varios agentes compiten por arrastrar un objeto o contrincante.

El modelo es un remix de trabajo propio sobre policies precedentes: cada asalto (rating bout) parte del mejor resultado publicado para esa semilla y la busqueda del autor anade pequenos ajustes en acciones cercanas al final del asalto. Su biblioteca es `microduck`, el pipeline declarado es `robotics`, y el repositorio pesa 0.0 GB, lo que es consistente con una policy de red neuronal muy pequena en lugar de un checkpoint de gran tamano.

Es relevante en el contexto de investigacion abierta en robotica y aprendizado por refuerzo porque muestra una practica de optimizacion sobre simulacion reproducible: la policy incluye un SHA-256 y un recibo de replay en dos procesos Linux independientes. La ficha se centra en esa evidencia y en los resultados reportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (policy de red neuronal, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los trabajos fuente declaran ausencia de licencia; `alexhegit` es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX |

Otros datos relevantes: ID `jrubiosainz/microduck-tug-r598-bbba05c9`, pipeline `robotics`, libreria `microduck`, tamano del repo 0.0 GB, creado y actualizado el 2026-12-28, 0 descargas y 0 likes.

## Arquitectura y entrenamiento
La model card no describe la arquitectura de red (capas, dimensiones, tipo de parametrizacion de acciones) ni los datos de entrenamiento. Lo que si se documenta es el proceso de construccion: el modelo es un `merge` y remix sobre 19 modelos base, entre ellos `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v94`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre` y `alexhegit/microduck-tug-rocm`.

El procedimiento de busqueda es explicito en la tarjeta: cada asalto parte del mejor resultado publicado para la semilla y la busqueda del autor ajusta un numero reducido de acciones cerca del final del episodio. Ese cambio se reejecuta con el propio codigo de la Arena y se conserva solo si mejora la puntuacion. Las primeras 26 acciones de cada asalto quedan intactas. En los asaltos de rating, las mejoras anadidas son de 0.519711 cm, 0.085908 cm, 0.000173 cm y 0.001121 cm segun la semilla, mas un quinto asalto con puntuacion identica pero 12 valores de accion ajustados.

La evidencia de reproducibilidad incluye el hash SHA-256 de la policy (`bbba05c9bd8688be742cefa2565d83e9f0b7544d028b09c514caf96b259fac30`) y la ejecucion en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, con resultados y traza identicos (`x86-replay-receipt.json`).

## Capacidades
- Generacion de acciones de control en simulacion para el entorno Tug of War de Microduck Arena.
- Ejecucion en bucle de control por episodio, con las primeras 26 acciones determinadas por el asalto base y ajustes en la parte final.
- Inferencia via ONNX Runtime sobre CPU x86_64 (verificada con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4).
- Despliegue mixto: los asaltos de rating usan esta policy; el resto de asaltos (incluidos los de copa) usan la red de `microduck-tug-cup8-a66-g66-centre`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte multilingue.

## Casos de uso
- Evaluacion comparativa en Microduck Arena: la policy sirve para medir puntuaciones de arrastre (en cm) en las cinco semillas de rating y compararlas con entradas de otros autores mediante el propio runner de la Arena.
- Reproduccion de resultados de investigacion: el SHA-256 y el recibo de replay permiten a terceros verificar los 169.179125 cm de media y la traza en un entorno con versiones fijadas de MuJoCo, ONNX Runtime y numpy.
- Punto de partida para nuevas busquedas: el procedimiento de ajuste de las ultimas acciones es reutilizable como receta para partir de una policy conocida y buscar mejoras marginales sin alterar las primeras 26 acciones.
- Banco de pruebas de pipelines de inferencia ONNX: el modelo permite validar compatibilidad entre versiones de ONNX Runtime en dos procesos independientes en Linux x86_64.
- Estudio de politicas de control en simulacion fisica: sirve como artefacto de referencia para analizar como ajustes detallados al final de un episodio afectan las puntuaciones de arrastre.
- Integracion en entornos de simulacion con MuJoCo: permite lanzar episodios de Tug of War en CI siempre que se use el codigo de la Arena y la version 3.10.0 de MuJoCo reportada.

## Benchmarks y rendimiento
Unicamente se reportan resultados del benchmark interno de Microduck Arena (Tug of War, en centimetros):

| Semilla | Resultado (cm) | Origen del asalto | Mejora aportada por esta policy |
|---|---|---|---|
| Seed 1 | 169.71053 | `alinalabaz/tug-rating-v88` (169.19082 cm) | +0.519711 cm |
| Seed 2 | 169.21842 | `alinalabaz/tug-rating-v66` (169.13251 cm) | +0.085908 cm |
| Seed 3 | 168.93792 | `alinalabaz/tug-rating-v88` (168.93774 cm) | +0.000173 cm |
| Seed 4 | 169.47047 | `DenRakEiw/git-pull-force-v17zm-169009` (169.46935 cm) | +0.001121 cm |
| Seed 5 | 168.55829 | `alinalabaz/tug-rating-v94` (168.55829 cm) | misma puntuacion; 12 acciones ajustadas |
| Media | 169.179125 | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamano del repositorio es 0.0 GB, lo que sugiere que cabe con facilidad en memoria, pero no hay datos de paramteros.
- GPU recomendadas: no disponibles; la evidencia de la tarjeta es sobre CPU Linux x86_64.
- Cabe en GPU consumer: no confirmado por el autor, aunque por tamano de repositorio es probable; sin datos de parametros no puede afirmarse.
- Despliegue: ONNX Runtime 1.24.4 como runtime de referencia, con numpy 2.4.1 y MuJoCo 3.10.0 para el entorno de simulacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r598-bbba05c9` | Policy ONNX para Tug of War | Media 169.179125 cm en rating | no disponible (fuentes sin licencia declarada, `alexhegit` Apache-2.0) | Publico en Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v88` | Policy ONNX Tug of War | 169.19082 cm (seed 1) y 168.93774 cm (seed 3) | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Policy ONNX Tug of War | 169.13251 cm (seed 2) | no disponible | Publico en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Policy ONNX Tug of War | 169.46935 cm (seed 4) | no disponible | Publico en Hugging Face |

La comparativa se limita a los modelos base citados en la tarjeta; no hay datos publicados de parametros, contexto ni rendimiento en tareas fuera de la Arena.

## Limitaciones y advertencias
- Solo simulacion: la propia tarjeta indica explicitamente que no es un controlador para un robot real.
- Dependencia de versiones: la reproducibilidad se garantiza con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden alterar los resultados.
- Licencias: los modelos fuente distintos de `alexhegit` no declaran licencia y el autor indica que no se pidio permiso antes de publicar; para uso comercial o redistribucion debe abrirse una discusion con los autores.
- La mejora sobre las policies base es marginal en varias semillas (0.000173 cm, 0.001121 cm) y nula en la Seed 5 en puntuacion, aunque con 12 acciones ajustadas.
- La tarjeta no describe arquitectura, numero de parametros, datos de entrenamiento ni sesgos; cualquier evaluacion de generalizacion o robustez queda fuera de lo documentado.
- La policy no cubre asaltos de copa: esos episodios los juega la red de `microduck-tug-cup8-a66-g66-centre`.
- Riesgo de alucinacion no aplica al ser una policy de control; no obstante, no existe informacion sobre calidad de las acciones fuera del entorno de evaluacion descrito.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r598-bbba05c9
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Autor de los creditos: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
