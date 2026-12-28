# jrubiosainz/microduck-tug-r765-9a435fe5

## Resumen

`jrubiosainz/microduck-tug-r765-9a435fe5` es una política de control para robots simulados publicada en el Hub por el usuario `jrubiosainz`, etiquetada con el pipeline `robotics` y la librería `microduck`. Se trata de una entrada para la competición Microduck Arena en la modalidad Tug of War, es decir, una red neuronal que genera acciones de control en un entorno simulado de MuJoCo y que ha sido optimizada mediante una búsqueda local sobre episodios ya existentes de otros autores.

El modelo es un *remix* construido por fusión (`base_model_relation: merge`) de políticas previas de la comunidad (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit`, `jrubiosainz`), sobre las que se ha aplicado una búsqueda que modifica unas pocas acciones cerca del final de cada episodio y conserva el cambio solo si mejora la puntuación al reproducirlo con el código de la Arena. La media declarada en cinco semillas de *rating* es de 169,196333 cm.

Es relevante ahora por dos motivos: por un lado, documenta un método de optimización de políticas compactas (búsqueda local sobre trayectorias con validación determinista) aplicable a entornos simulados; por otro, deja muy claro que no es un controlador para un robot real y que las fuentes mezcladas tienen licencias heterogéneas, con la mayoría sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico simulado; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (episodio de control; las 26 primeras acciones de cada episodio no se modifican en la búsqueda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control, no de texto) |
| Licencia | no disponible (los fuentes declarados no tienen licencia salvo el trabajo de `alexhegit`, que es Apache-2.0) |
| Formato de pesos | ONNX (etiqueta `onnx`; SHA-256 de la política: `9a435fe560ad14540c5ab3a57280e6f5ed4f1c6de9b1be28ea4f4778a09247df`) |

Otros datos del repositorio: tamaño 0.0 GB, descargas 0, likes 0, creado y actualizado el 28 de diciembre de 2026, librería `microduck`, pipeline `robotics`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red: solo se indica que la política se distribuye en ONNX y que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el *runner* 5 de la Arena. No hay datos sobre número de capas, dimensión de las observaciones o acciones, ni sobre volumen o composición de datos de entrenamiento. Lo que sí se documenta es el procedimiento de optimización: la búsqueda modifica un número reducido de valores de acción hacia el final de cada episodio de *rating*, reproduce el episodio con el código propio de la Arena y conserva el cambio únicamente cuando la puntuación mejora. Las 26 primeras acciones de cada episodio permanecen intactas.

Cada episodio de *rating* parte de la mejor trayectoria publicada para su semilla. Para las semillas 1 y 2, la búsqueda añade 0,528264 cm y 0,101483 cm respectivamente sobre las trayectorias de `alinalabaz`; para las semillas 3 y 4 el resultado no cambia; para la semilla 5 la puntuación es idéntica pero se ajustan cuatro valores de acción. El resto de episodios, incluidos todos los de *cup*, se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un *fine-tuning* de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`. Se declara reproducibilidad obtenida con dos procesos Linux x86_64 independientes, con idénticos resultados y traza, documentada en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control en el entorno simulado de Microduck Arena para la prueba Tug of War.
- Inferencia determinista en formato ONNX, reproducible entre ejecuciones (dos procesos x86_64 con los mismos resultados).
- Optimización específica de tramos finales del episodio mediante búsqueda local validada por puntuación.
- Reutilización de redes de otros episodios y modalidades (`cup` y `rating`) según la tabla de fuentes de la model card.
- No soporta tool calling, function calling, generación de texto, código, matemáticas ni visión.
- No se declaran capacidades multilingües; el modelo no procesa lenguaje.

## Casos de uso

- Investigación sobre optimización de políticas en simulación: usar este *remix* como ejemplo reproducible de búsqueda local sobre trayectorias evaluadas con el código de la Arena, comparando las mejoras por semilla (de 0 a 0,528 cm).
- Evaluación reproducibilidad en pipelines de *benchmarking*: ejecutar la política con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 y contrastar la traza con `x86-replay-receipt.json` para validar el entorno de ejecución.
- Participación en la Microduck Arena: presentar la política como entrada de la competición y emplear las puntuaciones de las cinco semillas de *rating* (media 169,196333 cm) como referencia a batir.
- Estudio de *merging* de modelos de control: analizar cómo la combinación de políticas de varios autores y una búsqueda posterior producen mejoras marginales decrecientes (0,528 cm en semilla 1, 0,101 cm en semilla 2, 0 en semillas 3 y 4).
- Banco de pruebas de entornos de simulación: emplear la política como agente fijo contra el que medir cambios en el simulador, el *runner* o las versiones de ONNX Runtime.
- Docencia en robótica simulada: ilustrar el ciclo acción-recompensa en un entorno de bajo coste computacional, con un formato de política ONNX que se ejecuta sin GPU.
- Auditoría de licencias en modelos comunitarios: usar el archivo `NOTICE`, que lista cada fuente con su revisión exacta, como caso práctico de trazabilidad de procedencia en políticas derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre métricas generales como MMLU, HumanEval o GSM8K, que no aplican a este modelo. Los únicos resultados reportados son las puntuaciones de la Arena (en cm) por semilla de *rating*:

| Semilla | Puntuacion (cm) | Fuente de partida | Aportacion de la busqueda |
|---|---|---|---|
| Seed 1 | 169.71909 | `alinalabaz/microduck-tug-rating-v88` (169.19082 cm) | +0.528264 cm |
| Seed 2 | 169.23399 | `alinalabaz/microduck-tug-rating-v66` (169.13251 cm) | +0.101483 cm |
| Seed 3 | 168.93792 | `jrubiosainz/microduck-tug-r613-89c70ab5` (168.93792 cm) | sin cambios |
| Seed 4 | 169.47512 | `alinalabaz/microduck-tug-rating-v121` (169.47512 cm) | sin cambios |
| Seed 5 | 168.61554 | `alinalabaz/microduck-tug-rating-v116` (168.61554 cm) | misma puntuacion, 4 valores de accion ajustados |
| Media | 169.196333 | — | — |

No se han proporcionado datos de otros modelos comparables en el mismo conjunto de semillas.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la inferencia se documenta en CPU (procesos Linux x86_64 con ONNX Runtime), por lo que no se requiere GPU.
- GPU recomendadas: no aplica según la evidencia aportada; el entorno validado es CPU x86_64 con ONNX Runtime 1.24.4.
- GPU de consumo: no se indica compatibilidad con ninguna; la ejecución de referencia se hizo sin GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, que es exactamente la combinación validada en el *runner* 5 de la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Puntuacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r765-9a435fe5` (este) | ONNX | Media 169.196333 cm en 5 semillas | No disponible | Hub de Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | no disponible | 169.19082 cm (semilla 1) | No disponible | Hub de Hugging Face |
| `alinalabaz/microduck-tug-rating-v121` | no disponible | 169.47512 cm (semilla 4) | No disponible | Hub de Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | No disponible | Hub de Hugging Face, base de la red de *cup* |

No se dispone de comparativas con arquitecturas de control alternativas fuera de la familia de políticas de Microduck Arena.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Mejoras marginales: en dos de las cinco semillas la búsqueda no altera el resultado y en otra la puntuación es idéntica con cuatro acciones ajustadas, por lo que la ganancia media sobre las fuentes es pequeña.
- Falta de documentación técnica: sin arquitectura, número de parámetros, datos de entrenamiento ni contexto descritos.
- Licencias heterogéneas: la mayoría de las fuentes no declara licencia y no se han relicenciado; solo el trabajo de `alexhegit` es Apache-2.0. El propio repositorio no declara licencia (`no disponible`), lo que impide asumir uso comercial sin consultar a los autores.
- Procedencia de terceros sin consentimiento previo declarado: la model card indica que no se pidió permiso a los autores antes de publicar la entrada y pide que abran una discusión si hay objeciones.
- Riesgo de sobreajuste al entorno: las puntuaciones dependen de versiones concretas del simulador y del runtime (MuJoCo 3.10.0, ONNX Runtime 1.24.4), por lo que pueden cambiar en otras versiones.
- Sesgos: no se han documentado sesgos, y no aplican sesgos de lenguaje por no ser un modelo de texto.
- Sin idiomas ni contexto textual que evaluar; cualquier expectativa de capacidades generativas generales es infundada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r765-9a435fe5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de la red de episodios `cup`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Fuente semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v121
- Fuente semilla 5: https://huggingface.co/alinalabaz/microduck-tug-r116
- Política base de `cup`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base de `tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Aportacion Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
