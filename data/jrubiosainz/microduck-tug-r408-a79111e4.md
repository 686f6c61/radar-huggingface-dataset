# jrubiosainz/microduck-tug-r408-a79111e4

## Resumen

Microduck tug-r408-a79111e4 es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, pensada exclusivamente para la competición Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot físico: es una red neuronal que genera acciones de control en un entorno de simulación MuJoCo.

El modelo es un remix construido sobre veinte políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinadas mediante fusión de pesos (base_model_relation: merge). Cada combate de puntuación (rating bout) parte de la mejor política publicada para esa semilla y aplica una búsqueda propia que ajusta un pequeño número de acciones cerca del final del episodio, validando cada cambio con el código oficial de la Arena.

Su relevancia es acotada pero clara en el contexto de la robótica open source: demuestra un flujo de trabajo reproducible de fusión de políticas y búsqueda local sobre un benchmark de simulación, con evidencia de reproducibilidad bit a bit (mismo hash SHA-256 y mismo trazado en dos procesos independientes en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4). El repositorio ocupa 0.0 GB y no incluye pesos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para control robótico; formato de despliegue ONNX, librería `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control por episodio, no modelo de contexto) |
| Tipos de cuantizacion | No disponible (artefacto distribuido en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible para el conjunto; alexhegit declara Apache-2.0 y se incluye su texto; el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Tamaño del repositorio | 0.0 GB |
| SHA-256 de la política | a79111e45524af64ee55cd8d7b8323366a0b60b04891a4c73ad963059e64713b |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, dimensiones, función de activación). Se sabe que la política se ejecuta en ONNX Runtime y que actúa en el entorno de simulación de la Microduck Arena, generando secuencias de acciones de control. La política de todos los combates de copa corresponde a `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw, con un ajuste menor añadido por jrubiosainz.

El entrenamiento no es convencional: el modelo se obtiene por fusión de veinte políticas base y por búsqueda local sobre los últimos pasos de cada episodio. La búsqueda modifica un pequeño número de acciones cerca del final del combate, reproduce el episodio con el código de la Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate quedan intactas. La evidencia indica que dos procesos independientes reprodujeron los mismos cinco resultados y el mismo trazado, con un recibo de reproducción en `x86-replay-receipt.json`.

Los datos de entrenamiento originales no están disponibles en la ficha.

## Capacidades

- Generación de acciones de control para la tarea Tug of War en simulación MuJoCo.
- Ejecución determinista y reproducible en Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Fusión de políticas procedentes de múltiples autores como método de mejora.
- Búsqueda local de acciones limitada a los pasos finales del episodio.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No incluye tool calling, function calling, agentes ni modo de razonamiento.
- No tiene capacidades multilingües ni de conversación.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como entrada de la competición Tug of War y se compara su puntuación media (169.022477 cm) con otras políticas del ranking.
- Reproducción de experimentos de fusión de políticas: sirve como referencia para validar pipelines de merge que combinan pesos de varios autores y miden mejoras mediante replay.
- Búsqueda local de acciones en entornos de control: el flujo de ajustar los últimos pasos y conservar solo las mejoras es reutilizable para optimización de políticas en simuladores MuJoCo.
- Auditoría de reproducibilidad: el hash SHA-256 y el recibo de replay permiten verificar que dos máquinas producen las mismas trayectorias en el entorno.
- Investigación en robótica simulada: útil para estudiar la transferencia de políticas entre semillas y la sensibilidad a cambios mínimos de acciones.
- Base para nuevas contribuciones a la Arena: cualquier autor puede partir de esta política y aplicar su propia búsqueda, como hacen los modelos base listados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las puntuaciones de los combates de la Arena:

| Semilla | Puntuación (cm) | Política de partida | Mejora añadida (cm) |
|---|---|---|---|
| Seed 1 | 169.07289 | git-pull-force-v17zs-169009 (169.07144) | 0.001454 |
| Seed 2 | 169.18734 | tug-rating-v66 (169.13251) | 0.054836 |
| Seed 3 | 168.82406 | tug-rating-v69 (168.82384) | 0.000215 |
| Seed 4 | 169.47005 | git-pull-force-v17zm-169009 (169.46935) | 0.000697 |
| Seed 5 | 168.55804 | git-pull-force-v17zt-169011 (168.55804) | 0.000000 |

Media: 169.022477 cm.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la información disponible; el artefacto es una política ONNX pequeña y el repositorio ocupa 0.0 GB.
- La ejecución de referencia se ha hecho en CPU (Linux x86_64) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, por lo que no es imprescindible GPU.
- No se dispone de recomendaciones de GPU concretas (A100, H100, RTX 4090) para este modelo.
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime en Python con MuJoCo; la librería `microduck` y el código de la Microduck Arena.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r408-a79111e4 | Política ONNX, remix de 20 bases | Media 169.022477 cm | No disponible (Alexhegit Apache-2.0) | Pública en Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zs-169009 | Política base | 169.07144 cm (Seed 1) | No disponible | Pública en Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | Política base | 169.13251 cm (Seed 2) | No disponible | Pública en Hugging Face |
| alinalabaz/microduck-tug-rating-v69 | Política base | 168.82384 cm (Seed 3) | No disponible | Pública en Hugging Face |

No hay datos de parámetros ni de contexto para ninguno de los modelos comparados. Todos comparten formato ONNX y participación en la Microduck Arena.

## Limitaciones y advertencias

- El modelo es solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Riesgo de sobreajuste a las cinco semillas de los combates de puntuación; la generalización a otras semillas no está documentada.
- La licencia del conjunto no está disponible; alexhegit aporta Apache-2.0, pero el resto de fuentes no declara licencia y su trabajo no se relicencia aquí.
- El autor no contactó con los autores originales antes de publicar; si alguno objeta, se solicita abrir una discusión en el repositorio.
- Los pesos proceden de una fusión de veinte políticas y de una búsqueda local, por lo que la trazabilidad de qué pesos aporta cada autor depende de las fichas de los modelos base y del archivo `NOTICE`.
- El repositorio tiene 0.0 GB y no se detallan los archivos incluidos, por lo que se recomienda revisar el contenido antes de integrarlo en cualquier pipeline.
- No es un modelo de lenguaje: carece de capacidades de texto, código, traducción, tool calling o agentes.
- No se especifican sesgos ni alucinaciones aplicables; el riesgo relevante es técnico (sobreajuste y dependencia del entorno exacto de la Arena).

## Enlaces

- [Hugging Face: jrubiosainz/microduck-tug-r408-a79111e4](https://huggingface.co/jrubiosainz/microduck-tug-r408-a79111e4)
- [Microduck Arena (Pollen Robotics) en Hugging Face Spaces](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [jrubiosainz/microduck-tug-cup7-rocm-2c9884b2](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2)
- [jrubiosainz/microduck-tug-cup7-rocm-acf0caaa](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa)
- [DenRakEiw/microduck-git-pull-force-v17zs-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009)
- [DenRakEiw/microduck-git-pull-force-v17zm-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009)
- [DenRakEiw/microduck-git-pull-force-v17zt-169011](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [alinalabaz/microduck-tug-rating-v66](https://huggingface.co/alinalabaz/microduck-tug-rating-v66)
- [alinalabaz/microduck-tug-rating-v69](https://huggingface.co/alinalabaz/microduck-tug-rating-v69)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
