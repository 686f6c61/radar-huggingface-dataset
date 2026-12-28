# jrubiosainz/microduck-tug-r1136-890255be

## Resumen

`jrubiosainz/microduck-tug-r1136-890255be` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación robótica de código abierto impulsado por el proyecto Microduck de Pollen Robotics. Lo publica el usuario `jrubiosainz` como entrada de la competición y se distribuye en formato ONNX con la librería `microduck`, pensada para ejecutarse dentro del motor de simulación de la arena y no sobre un robot físico.

El modelo es un "remix" construido por fusión de pesos (`base_model_relation: merge`) a partir de veinte políticas publicadas por la comunidad (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit). Su descripción declara resultados por semilla de la prueba de clasificación (*rating bout*): cuatro de las cinco semillas parten de bouts publicados por otros autores y una (Seed 2) procede de un bout propio. La media declarada es de 169,723959 cm, con mejoras marginales de la búsqueda propia del autor (entre 0,000197 cm y 0,012821 cm sobre los bouts de partida).

La relevancia de la ficha es doble: por un lado, documenta el estado del arte comunitario en la tarea Tug of War de Microduck Arena; por otro, es un caso interesante de ensamblaje de políticas mediante fusión de modelos en un dominio de robótica simulada, con trazabilidad explícita de revisiones y licencias mixtas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación robótica, empaquetada en ONNX; no se especifica si es MLP, transformer u otra) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de actuación: los primeros 26 pasos de cada bout no se modifican por la búsqueda) |
| Tipos de cuantización | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | no disponible (el autor indica que las fuentes de la comunidad no declaran licencia; alexhegit declara Apache-2.0 y su texto se incluye en `NOTICE`) |
| Formato de pesos | ONNX (librería `microduck`) |

Metadatos adicionales del repositorio: ID `jrubiosainz/microduck-tug-r1136-890255be`, pipeline `robotics`, librería `microduck`, tamaño del repo 0,0 GB, 0 descargas y 0 likes en la fecha de consulta. Hash SHA-256 de la política: `890255be4d1931072714b28a17722a4f1bb0d76ea0810128e32b0f7a23d240c5`.

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de la política (capas, tipo de red ni número de parámetros). Lo que sí documenta la model card es el proceso de construcción: es un *merge* de veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v123`, `v150`, `v157`, `v170`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `v17-169005`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-r806-21fea38e`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` y `alexhegit/microduck-tug-rocm`.

La búsqueda del autor es un ajuste local sobre los bouts de partida: modifica unas pocas acciones cerca del final de cada bout, las reproduce con el propio código de la Arena y conserva el cambio si mejora la puntuación. No se reoptimizan los primeros 26 pasos de acción. No se especifican datos de entrenamiento (tokens, episodios, curva de recompensa) ni técnicas como RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Generación de acciones de control en el entorno simulado Tug of War de Microduck Arena, rol de política por episodio (*bout*).
- Participación en las pruebas de clasificación (*rating bouts*) en las semillas 1 a 5, con resultados declarados por semilla.
- Participación en *cup bouts*, ejecutando en esos episodios la red de `microduck-tug-cup8-a66-g66-centre`, según los términos del remix.
- Ejecución determinista y trazabilidad: dos procesos Linux x86_64 independientes en el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza (fichero `x86-replay-receipt.json`).
- No disponible: llamada a herramientas, agentes multi-paso, razonamiento en lenguaje natural, visión, audio, multilingüismo o cualquier capacidad fuera de la simulación robótica.

## Casos de uso

- Participar en la Microduck Arena como entrada pública de la competición: la ficha ya declara resultados por semilla y el SHA-256 de la política, de modo que cualquier verificador puede reproducir los bouts con el runner de la arena y comparar con la tabla del README.
- Reproducción determinista de resultados: el par de procesos de la evidencia y el script de replay permiten auditar que las cifras declaradas (por ejemplo, 169,71931 cm en Seed 1 o 170,32471 cm en Seed 4) se obtienen sin dependencias de plataforma.
- Investigación sobre fusión de modelos (*model merging*) en políticas de control: el repo enumera los veinte modelos base y el detalle de qué bout parte de qué fuente y cuánto añade la búsqueda, útil para estudiar cómo se combinan políticas entrenadas con criterios distintos.
- Punto de partida para nuevas búsquedas locales: el propio autor documenta que su método solo ajusta acciones del final del bout; otro investigador puede partir de esta política para aplicar búsquedas más agresivas o reentrenar.
- Evaluación comparada de políticas comunitarias: al estar etiquetada con `microduck-arena` y `microduck-policy`, sirve como entrada de un benchmark reproducible para políticas de simulación robótica.
- Estudio de licencias en modelos derivados: el `NOTICE` y la sección *Credits and licences* documentan un caso mixto (Apache-2.0 para alexhegit, ausencia de licencia en el resto) útil para discutir trazabilidad legal en *model cards* colaborativas.
- No debe usarse como controlador de un robot real: la propia model card indica explícitamente que es "Simulation only" y "Not a controller for a real robot".

## Benchmarks y rendimiento

Resultados declarados por el autor para las pruebas de clasificación (*rating bouts*), en centímetros recorridos, con la contribución de la búsqueda propia:

| Bout | Resultado (cm) | Origen | Aportación de esta búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | 0 (sin cambios) |
| Seed 3 | 170,02001 | `alinalabaz/tug-rating-v170` (170,02001 cm) | 0 (sin cambios) |
| Seed 4 | 170,32471 | `alinalabaz/tug-rating-v157` (170,31189 cm) | +0,012821 |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | 0 (sin cambios) |
| Media | 169,723959 | — | — |

No se han publicado otros resultados de benchmarks (por ejemplo, MMLU, HumanEval, GSM8K) en la información disponible; no aplican a este dominio.

## Requisitos de hardware

- No se publica el tamaño del modelo ni el número de parámetros; el repo indica 0,0 GB de tamaño, por lo que la VRAM estimada no se puede derivar de los metadatos. Indicador indirecto: el runner de la arena ejecuta la política con ONNX Runtime 1.24.4 en CPU sobre Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0), lo que sugiere que la inferencia es viable sin GPU.
- GPU recomendadas: no disponibles; el autor no documenta GPU.
- ¿Cabe en GPU de consumo? No verificable con la información disponible; por el entorno de ejecución reportado (CPU + ONNX Runtime) no debería ser un cuello de botella, pero es una inferencia no confirmada.
- Opciones de despliegue: ONNX Runtime (versión reportada 1.24.4) con el paquete `microduck` y el entorno MuJoCo 3.10.0 de la Arena; no se prestan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y rendimiento: no disponibles. Sí se conoce la reproducibilidad: dos procesos independientes generaron la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado declarado (Seed 1, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1136-890255be` (esta ficha) | Remix/merge, 20 bases | 169,71931 | no disponible (fuentes sin licencia; alexhegit Apache-2.0) | Repo HF público |
| `alinalabaz/microduck-tug-rating-v123` | Política comunitaria | 169,71912 (fuente del bout de Seed 1) | no disponible | Repo HF público |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política comunitaria | 169,23400 (fuente del bout de Seed 2) | no disponible | Repo HF público |
| `alinalabaz/microduck-tug-rating-v157` | Política comunitaria | 170,31189 (fuente del bout de Seed 4) | no disponible | Repo HF público |
| `alinalabaz/microduck-tug-rating-v170` | Política comunitaria | 170,02001 (fuente del bout de Seed 3) | no disponible | Repo HF público |

Los modelos que figuran como base son las alternativas comparables directas en la misma tarea y entorno; la comparación se circunscribe a los bouts citados, ya que no se ofrece un benchmark común con métricas de lenguaje o código.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card advierte que no es un controlador para un robot real. La dinámica simulada en MuJoCo no se traslada necesariamente a hardware físico.
- Licencia mixta y parcialmente indefinida: solo el modelo de alexhegit declara Apache-2.0 (incluido el texto en `NOTICE`); el resto de fuentes no declara licencia y el autor señala explícitamente que no re-licencia su trabajo y que no pidió permiso a los autores. Para uso comercial habría que aclarar los términos con cada fuente.
- Atribución y posible contestación: el propio autor invita a los autores afectados a abrir una discusión si tienen objeciones; un uso en producción debería asumir ese riesgo.
- Mejoras pequeñas y acotadas: las ganancias declaradas sobre la búsqueda son de 0,000197 cm a 0,012821 cm en dos de cinco semillas; en tres semillas no habo cambios y la política hereda el resultado de la fuente.
- Geographic/determinismo: la evidencia de reproducibilidad se limita a dos procesos Linux x86_64 en el runner 5 de la arena; no se documentan pruebas en otras arquitecturas ni frente a versiones distintas de ONNX Runtime/MuJoCo.
- No hay información sobre sesgos más allá de los del entorno de simulación, ni sobre comportamiento fuera de la tarea Tug of War.
- El repo no describe parámetros, arquitectura ni datos de entrenamiento, lo que limita la auditoría técnica más allá del replay del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1136-890255be
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas (repositorios HF):
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v170
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros de evidencia citados en la model card: `x86-replay-receipt.json` y `NOTICE` (dentro del repositorio del modelo).
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
