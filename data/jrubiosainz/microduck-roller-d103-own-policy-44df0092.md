# jrubiosainz/microduck-roller-d103-own-policy-44df0092

## Resumen

`microduck-roller-d103-own-policy-44df0092` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, dentro del ecosistema Microduck y orientada a la competición Microduck Arena 2 m Roller Sprint. No es un modelo de lenguaje: se trata de un artefacto de inferencia en formato ONNX que reproduce trayectorias de locomoción (patinaje) sobre cinco posiciones de salida oficiales del simulador.

El autor indica que la política subyacente fue entrenada con aprendizaje por refuerzo (PPO) en una réplica exacta del simulador de la Arena, partiendo de una red más pequeña que la de su modelo base `a1rb4Ck/microduck-roller-2m` (dos capas ocultas de 256 unidades) y que además observa altura, velocidad y distancia. Las acciones grabadas se optimizaron después mediante una búsqueda propia del autor, obteniendo un tiempo medio de 0,814 s en las cinco salidas oficiales.

Su relevancia es acotada: sirve como entrada de referencia en una competición de simulación y como ejemplo de política PPO destilada a un artefacto ONNX reproducible, pero no es un controlador para robot real ni un modelo generalista. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward para política de control (dos capas ocultas de 256 unidades, según la model card); artefacto exportado en ONNX |
| Parametros totales | No disponible (la model card no publica el recuento; con dos capas de 256 y las entradas/salidas del simulador el orden de magnitud es de cientos de miles, pero no se confirma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible en los metadatos del repositorio; la model card indica que el modelo base `a1rb4Ck/microduck-roller-2m` es Apache-2.0 y que las demás fuentes no declaran licencia |
| Formato de pesos | ONNX (tag `onnx`); el repositorio declara 0.0 GB |

## Arquitectura y entrenamiento

La política es una red neuronal de dos capas ocultas de 256 neuronas que recibe observaciones del simulador (incluyendo altura, velocidad y distancia, según el autor) y produce acciones de control. Se entrenó con PPO en una copia exacta del simulador de la Microduck Arena, sobre las cinco salidas oficiales de la prueba Roller Sprint. El proceso tuvo dos fases: primero imitar el estilo de patinaje de la red incluida en `a1rb4Ck/microduck-roller-2m` (Apache-2.0), y después optimizar para velocidad.

El artefacto publicado no contiene la política en sí: según la model card, la política necesita velocidad y altura que la Arena no proporciona a las entradas, por lo que el archivo **reproduce** las acciones grabadas. Esas grabaciones se pasaron por una búsqueda propia del autor que las aceleró, incluida la salida. El autor cita como inspiración para la idea de búsqueda por vecino más cercano el modelo `a1rb4Ck/microduck-heist`. El fichero `NOTICE` fija cada fuente a su revisión exacta y el hash SHA-256 de la política es `44df0092f3c07a67eda688d379757fe9d5964c1c2a369b572daf0220499310ad`.

## Capacidades

- Reproducción de trayectorias de patinaje sobre las cinco salidas oficiales de la Microduck Arena 2 m Roller Sprint.
- Ejecución en el runner de la Arena (runner 5) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.
- Tiempos registrados por salida: semilla 1 → 0,815 s; semilla 2 → 0,810 s; semilla 3 → 0,815 s; semilla 4 → 0,815 s; semilla 5 → 0,815 s; media 0,814 s.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador para robot real ni un caminante generalista; solo funciona en simulación y sobre las salidas oficiales.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el artefacto sirve como entrada de referencia con tiempos verificables (media 0,814 s) para comparar políticas de otros participantes en la prueba Roller Sprint.
- Reproducción de resultados en CI: al ser un ONNX con hash SHA-256 publicado y un recibo `x86-replay-receipt.json`, permite comprobar de forma determinista que el runner 5 reproduce los mismos tiempos y trazas en Linux x86_64.
- Línea base para entrenamiento con PPO: el autor documenta la receta (red de dos capas de 256, observaciones de altura, velocidad y distancia, inicialización imitando `microduck-roller-2m` y ajuste posterior para velocidad), lo que sirve como punto de partida para nuevas políticas.
- Estudio de búsqueda sobre trayectorias grabadas: el enfoque de grabar acciones y aplicar una búsqueda de vecino más cercano (inspirado en `microduck-heist`) es replicable para acelerar políticas existentes sin reentrenar.
- Docencia y experimentación con MuJoCo + ONNX Runtime: el caso ilustra un pipeline completo de simulación física, exportación a ONNX e inferencia con ONNX Runtime en versiones concretas y fijadas.
- Auditoría de licencias y procedencia: el repositorio incluye `NOTICE` y `CREDITS` que fijan revisiones de las fuentes, útil como ejemplo de trazabilidad en artefactos derivados de modelos de terceros.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,815 | Política propia, grabada y acelerada por la búsqueda del autor, salida incluida |
| 2 | 0,810 | Política propia, grabada y acelerada por la búsqueda del autor, salida incluida |
| 3 | 0,815 | Política propia, grabada y acelerada por la búsqueda del autor, salida incluida |
| 4 | 0,815 | Política propia, grabada y acelerada por la búsqueda del autor, salida incluida |
| 5 | 0,815 | Política propia, grabada y acelerada por la búsqueda del autor, salida incluida |
| Media | 0,814 | Medido dos veces en Linux x86_64 con el runner 5 de la Arena |

No se han publicado resultados de benchmarks en la información disponible más allá de estos tiempos de la prueba Roller Sprint. No hay datos de MMLU, HumanEval, GSM8K ni similares porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB y la red es de dos capas de 256 unidades, por lo que la huella es mínima.
- GPU recomendadas: no disponible. El autor solo documenta ejecución en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de la red, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 dentro del runner 5 de la Microduck Arena, con numpy 2.4.1 y MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; solo se publican los tiempos de finalización de la prueba (media 0,814 s), no latencias de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d103-own-policy-44df0092` | Política ONNX para Roller Sprint | No disponible (dos capas ocultas de 256) | No aplica | Media 0,814 s en 5 salidas | No disponible en metadatos; base Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-roller-2m` | Modelo base de la línea Roller | No disponible | No aplica | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| `a1rb4Ck/microduck-heist` | Modelo de la misma línea, citado por la idea de búsqueda por vecino más cercano | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para robot real.
- No es un caminante generalista: reproduce acciones grabadas en las cinco salidas oficiales y no generaliza fuera de ellas.
- El archivo no contiene la política: la política necesita velocidad y altura que la Arena no entrega a las entradas, de modo que el artefacto solo reproduce lo que la política hizo.
- Riesgo de sobreajuste a las salidas oficiales: el entrenamiento PPO se realizó sobre esas cinco salidas concretas y la búsqueda posterior optimizó esas mismas trayectorias.
- Licencia no declarada en los metadatos del repositorio; el modelo base es Apache-2.0, pero las demás fuentes citadas no declaran licencia y el autor indica que no se relicencia su trabajo. Antes de uso comercial conviene consultar con el autor.
- Dependencia de versiones concretas: los tiempos se midieron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones o plataformas pueden alterar la reproducibilidad.
- Repositorio sin descargas ni likes y con tamaño declarado de 0,0 GB, lo que puede indicar que los pesos no están realmente subidos o que el artefacto es mínimo; conviene verificarlo antes de integrarlo.
- Sin datos de sesgos, alucinación ni idiomas porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d103-own-policy-44df0092
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Modelo citado por la idea de búsqueda: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card: `x86-replay-receipt.json`, `NOTICE`, `CREDITS` (en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
