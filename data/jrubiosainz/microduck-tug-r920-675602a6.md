# jrubiosainz/microduck-tug-r920-675602a6

## Resumen

`jrubiosainz/microduck-tug-r920-675602a6` es una politica de control para el entorno de simulacion "Tug of War" de la Microduck Arena, un banco de pruebas de robotica organizado por Pollen Robotics en Hugging Face Spaces. El modelo ha sido publicado por el usuario `jrubiosainz` como una entrada de la categoria "rating" de dicha arena y esta etiquetado con el pipeline `robotics` y la libreria `microduck`. No es un modelo de lenguaje: es un controlador neuronal que genera acciones motoras para un robot simulado, y el propio autor advierte explicitamente de que solo debe usarse en simulacion y nunca como controlador de un robot real.

El modelo es el resultado de un merge de hasta veinte politicas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit) seguido de una busqueda local que ajusta un numero reducido de acciones al final de cada combate. En la tabla declarada por el autor, las cinco "rating bouts" (semillas 1 a 5) alcanzan entre 169,234 y 170,307 cm, con una media de 169,641836 cm. La politica se distribuye en formato ONNX y su SHA-256 es `675602a6abb8c9228baccd0f15945238ebe1a8556181a253e4c269a3357a031a`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una entrada de la Arena, documenta el linaje completo de merges y permite a otros participantes evaluar mejoras marginales sobre politicas existentes (algunas del orden de 0,000018 a 0,832105 cm). El repositorio aparece practicamente vacio en el momento de la ficha (tamano 0,0 GB, 0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control (arquitectura interna no detallada; inferencia mediante ONNX Runtime) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (politica de control episodica; el autor indica que las primeras 26 acciones de cada combate no se modifican) |
| Tipos de cuantizacion | No disponible; se publica en ONNX |
| Idiomas soportados | No aplica (modelo de robotica, no de lenguaje) |
| Licencia | No disponible para el modelo; los componentes heredados combinan obras sin licencia declarada y una obra Apache-2.0 (alexhegit) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red mas alla de identificarla como una politica preentrenada y exportada a ONNX. Por los datos disponibles, se trata de un modelo de control por aprendizaje reforzado o imitacion entrenado dentro del simulador de la Microduck Arena, no de un transformer ni de un modelo de lenguaje. La inferencia se valida con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1, en procesos Linux x86_64.

El proceso de construccion consta de dos fases documentadas. Primero, un merge (`base_model_relation: merge`) que combina veinte politicas: `alinalabaz/microduck-tug-rating-v123`, `-v66`, `-v139`, `-v116`, `-v136`, `-v22`, `-v21`, `-v20`, `-v19`, `-v7`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `-v16-169004`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `-acf0caaa` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. Segundo, una busqueda local que modifica un pequeno numero de valores de accion en las ultimas fases de cada combate (por ejemplo, 140 valores de accion ajustados en la semilla 5) y conserva el cambio solo si la repeticion en el codigo oficial de la Arena mejora la puntuacion.

Todos los combates de la categoria "cup" se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeno ajuste propio del autor.

## Capacidades

- Control de politica en simulacion para el entorno "Tug of War" de la Microduck Arena.
- Generacion de secuencias de acciones motoras episodicas por combate (rating bouts por semilla).
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza (recibo `x86-replay-receipt.json`).
- Trazabilidad de mejoras: la model card desglosa, por semilla, la puntuacion de partida y la ganancia anadida por la busqueda local.
- Compatibilidad con el formato ONNX y con el codigo oficial de la Arena (MuJoCo, ONNX Runtime, NumPy).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: la politica puede someterse a los combates oficiales del entorno para obtener una puntuacion reproducible por semilla y compararla con otras entradas publicadas.
- Referencia reproducible de puntuaciones: las cinco "rating bouts" con sus centimetros y el SHA-256 de la politica permiten verificar resultados en el runner de la Arena con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- Estudio del efecto del merge de politicas: los veinte modelos base documentados permiten analizar que combinaciones de politicas contribuyen a las puntuaciones finales.
- Investigacion de busqueda local sobre politicas ya entrenadas: la metodologia descrita (ajustar pocas acciones finales y validar con el codigo oficial) sirve como plantilla para experimentos de optimizacion a posteriori.
- Trazabilidad de licencias en modelos derivados: el archivo `NOTICE` con las revisiones exactas de cada fuente y el texto Apache-2.0 de alexhegit sirven de ejemplo de gestion de atribucion en merges.
- Validacion de infraestructura de simulacion: el recibo de replay en dos procesos separados permite comprobar la determinismo del entorno (MuJoCo 3.10.0 + ONNX Runtime 1.24.4) en el runner de la Arena.

## Benchmarks y rendimiento

Resultados declarados por el autor en los combates de la categoria rating de la Arena (distancia en centimetros, mayor es mejor):

| Semilla | Puntuacion (cm) | Punto de partida | Ganancia de la busqueda |
|---|---|---|---|
| 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912) | 0,000197 |
| 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251) | 0,101489 |
| 3 | 169,62749 | `alinalabaz/tug-rating-v139` (169,62747) | 0,000018 |
| 4 | 170,30665 | `alinalabaz/tug-rating-v116` (169,47455) | 0,832105 |
| 5 | 169,32173 | `alinalabaz/tug-rating-v136` (169,32173) | 0 (140 valores de accion ajustados) |
| Media | 169,641836 | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, previsiblemente del orden de megabytes a decenas de megabytes al ser una politica pequena en ONNX; el autor no publica cifras.
- GPU recomendadas: no disponible; la validacion registrada se hizo en procesos Linux x86_64, lo que sugiere ejecucion viable en CPU.
- Ejecucion en GPU de consumo: no se aporta dato especifico; dado el formato ONNX y el tamano del artefacto, no se esperan requisitos elevados, pero no esta confirmado.
- Opciones de despliegue: ONNX Runtime (version validada 1.24.4) sobre MuJoCo 3.10.0 y NumPy 2.4.1; integracion con el codigo de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Repositorio: tamano 0,0 GB, 0 descargas y 0 likes en el momento de la ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r920-675602a6` | Politica ONNX, merge de 20 modelos | Media 169,641836 cm en rating (5 semillas) | No disponible | Publico en HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Politica de rating, fuente de la semilla 1 | 169,71912 cm en esa semilla | No declarada | Publico en HF |
| `alinalabaz/microduck-tug-rating-v66` | Politica de rating, fuente de la semilla 2 | 169,13251 cm en esa semilla | No declarada | Publico en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica de cup, base del linaje cup | No detallada en los datos disponibles | No declarada | Publico en HF |

La comparativa se limita a las fuentes citadas en la model card; no se dispone de datos independientes de otros modelos de la misma categoria fuera de este linaje.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es solo para simulacion y no es un controlador valido para un robot real; usarlo en hardware fisico puede provocar daños.
- Sesgos conocidos: no disponible; no se documentan sesgos ni analisis de robustez frente a variaciones del entorno.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero si existe riesgo de sobreajuste a las semillas evaluadas, ya que la busqueda local solo valida contra los combates de rating de la Arena.
- Restricciones de licencia: el modelo no declara licencia propia; las fuentes combinan obras sin licencia declarada (alinalabaz, DenRakEiw, rumezhak, GinDuck, jrubiosainz) y una obra Apache-2.0 de alexhegit. El autor aclara que no se relicencia ninguna obra ajena y que no pidio permiso previo a los autores; si algun autor presenta objecion, el autor pide abrir una discusion en el repositorio. En consecuencia, el uso comercial o la redistribucion requieren revisar caso por caso las licencias de cada componente.
- La model card no documenta arquitectura, numero de parametros, requisitos de hardware ni latencia, por lo que la evaluacion tecnica independiente es limitada.
- La metodologia de busqueda local ajusta unicamente valores de accion tardios (las primeras 26 acciones de cada combate quedan intactas), lo que reduce el alcance de las mejoras (del orden de 0,000018 a 0,832105 cm).
- El repositorio figura con 0 descargas, 0 likes y tamano 0,0 GB, lo que puede indicar que los pesos no estan subidos o que el despliegue esta incompleto; conviene verificar los archivos antes de integrarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r920-675602a6)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [alinalabaz/microduck-tug-rating-v123](https://huggingface.co/alinalabaz/microduck-tug-rating-v123)
- [alinalabaz/microduck-tug-rating-v66](https://huggingface.co/alinalabaz/microduck-tug-rating-v66)
- [alinalabaz/microduck-tug-rating-v139](https://huggingface.co/alinalabaz/microduck-tug-rating-v139)
- [alinalabaz/microduck-tug-rating-v116](https://huggingface.co/alinalabaz/microduck-tug-rating-v116)
- [alinalabaz/microduck-tug-rating-v136](https://huggingface.co/alinalabaz/microduck-tug-rating-v136)
- [alinalabaz/microduck-tug-cup8](https://huggingface.co/alinalabaz/microduck-tug-cup8)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
