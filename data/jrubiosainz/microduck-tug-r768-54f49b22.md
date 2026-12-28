# jrubiosainz/microduck-tug-r768-54f49b22

## Resumen

`jrubiosainz/microduck-tug-r768-54f49b22` es una política neuronal para el entorno de simulación Tug of War de Microduck Arena, publicada por el usuario jrubiosainz el 28 de diciembre de 2026. Se trata de un modelo de robótica orientado a control de políticas, formato ONNX y librería `microduck`, que no controla un robot real: la propia model card advierte explícitamente de que es únicamente para simulación ("Simulation only. Not a controller for a real robot").

El modelo es un *remix* o fusión (relación `merge` en los metadatos) construido a partir de veinte modelos base de distintos autores del ecosistema Microduck (alinalabaz, DenRakEiw, rumezhak, alexhegit y del propio autor). Su objetivo es maximizar la distancia recorrida en centímetros en cada uno de los cinco *rating bouts* del torneo, partiendo en cada semilla de la mejor política publicada hasta ese momento y aplicando una búsqueda local sobre las últimas acciones de cada combate.

La relevancia actual es acotada pero específica: se inscribe en el ecosistema de la Microduck Arena, un espacio comunitario de competición de políticas de control para robótica educativa. No hay información sobre arquitectura de red, número de parámetros, contexto, idiomas ni benchmarks estándar, por lo que las secciones siguientes marcan esos datos como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; política de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según tags y librería `microduck`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red (capas, dimensiones, activaciones). Las etiquetas del repositorio indican `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, y la librería declarada es `microduck`, por lo que se trata de una política exportada a ONNX Runtime. El SHA-256 de la política está documentado: `54f49b22a5c6684f2f87a375943d5dacaec7dd5e9445cfe6b5441b548d259d01`.

El proceso de construcción es una fusión de veinte modelos base con `base_model_relation: merge`, cada uno de ellos proveniente de contribuciones previas de la comunidad. Sobre esa base se aplica una búsqueda local que modifica un pequeño número de acciones cerca del final de cada *bout*, reproducida con el código propio de la Arena (entorno MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4) y aceptada únicamente si mejora la puntuación. La model card especifica que las primeras 26 acciones de cada *bout* no se modifican. Además, los demás *bouts* (todos los de tipo *cup*) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

No hay información sobre datos de entrenamiento (número de tokens, número de episodios, composición del dataset) ni sobre métodos de optimización como RLHF o DPO, que en este dominio no aplican en su forma habitual.

## Capacidades

- Ejecución de una política de control para el entorno de simulación Tug of War de Microduck Arena.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`).
- Optimización por búsqueda local de acciones finales en cada *bout* (las primeras 26 acciones permanecen intactas).
- Integración en el flujo de evaluación con el código de la Arena (MuJoCo, numpy, ONNX Runtime).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de soporte de *tool calling*, agentes ni razonamiento multi-paso.
- No hay capacidades multilingües ni modo *thinking* (etiquetas think) en la información proporcionada.

## Casos de uso

- Competición en Microduck Arena: la política se publica como entrada para el torneo Tug of War; cada *bout* se evalúa con el código de la Arena y los resultados (en centímetros) se registran en la tabla de la model card.
- Reproducción de evaluaciones de la comunidad: investigadores que deseen verificar los cinco resultados publicados pueden reejecutar la política con las mismas versiones (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y comparar la traza.
- Punto de partida para nuevas políticas: al ser un *merge* de veinte modelos base, sirve como semilla para búsquedas locales adicionales de otros autores.
- Estudio de técnicas de búsqueda local sobre políticas de control continuo: la estrategia documentada (modificar pocas acciones al final del *bout*, aceptar solo si mejora) es un caso concreto y reproducible de *policy search*.
- Benchmarking comparativo entre políticas de la Arena: la métrica de centímetros recorridos por semilla permite comparar objetivamente distintas versiones publicadas.
- Análisis de fusión de modelos (*merging*) en el dominio robótico: se puede estudiar cómo la combinación de veinte políticas produce un comportamiento superior al de los componentes individuales.

## Benchmarks y rendimiento

La model card publica los resultados por semilla del torneo Tug of War:

| Bout | Distancia (cm) | Origen y mejora de la búsqueda propia |
|---|---:|---|
| Seed 1 | 169,71911 | parte de `alinalabaz/tug-rating-v88` (169,19082 cm); la búsqueda añade 0,528282 cm |
| Seed 2 | 169,23399 | parte de `alinalabaz/tug-rating-v66` (169,13251 cm); la búsqueda añade 0,101483 cm |
| Seed 3 | 168,93792 | parte de `jrubiosainz/tug-r613-89c70ab5` (168,93792 cm); sin cambios |
| Seed 4 | 169,47522 | parte de `alinalabaz/tug-rating-v122` (169,47522 cm); sin cambios |
| Seed 5 | 168,61554 | parte de `alinalabaz/tug-rating-v116` (168,61554 cm); sin cambios |

Media de los cinco bouts: 169,196355 cm.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere artefactos de tamaño muy reducido (política ONNX ligera).
- GPU recomendadas: no disponible en la documentación; la evaluación documentada se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del artefacto, pero no hay confirmación explícita en la model card.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 documentada) con MuJoCo 3.10.0 y numpy 2.4.1, dentro del código de la Microduck Arena. No hay información sobre vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Arena | Licencia | Librería |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r768-54f49b22` (este) | merge + búsqueda local | Media 169,196355 cm (5 bouts) | no disponible | microduck / ONNX |
| `alinalabaz/microduck-tug-rating-v88` | política base de Seed 1 | 169,19082 cm | no disponible | microduck |
| `alinalabaz/microduck-tug-rating-v66` | política base de Seed 2 | 169,13251 cm | no disponible | microduck |
| `alinalabaz/microduck-tug-rating-v122` | política base de Seed 4 | 169,47522 cm | no disponible | microduck |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | política para bouts *cup* | no disponible | no disponible | microduck |

Los modelos base individuales se usan en bouts específicos y no son directamente comparables en media global, ya que cada uno está optimizado para su semilla correspondiente. En el resto de bouts *cup*, la política empleada es la de `microduck-tug-cup8-a66-g66-centre`.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- Licencia no disponible: la model card indica que la mayoría de las fuentes no declaran licencia y que su trabajo no se relicencia aquí; el autor señala que no pidió permiso a los autores originales antes de publicar. Solo la obra de alexhegit es Apache-2.0.
- Riesgo de reclamaciones de licencia: la documentación recomienda abrir una discusión si algún autor original presenta objeción.
- Contexto limitado a 26 acciones inmutables: la búsqueda local solo actúa sobre acciones posteriores a las primeras 26 de cada *bout*.
- Reproducibilidad dependiente del entorno: los resultados documentados corresponden a versiones específicas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y al runner 5 de la Arena; otros entornos podrían diferir.
- Sin idiomas, capacidades generativas ni benchmarks estándar, no debe evaluarse como un modelo de lenguaje general.
- Sin información sobre sesgos, alucinación o limitaciones de contexto aplicables al dominio de control.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r768-54f49b22
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base referenciados (entre otros):
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v122
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de reproducción citado en la model card: `x86-replay-receipt.json` (en el propio repositorio).
