# jrubiosainz/microduck-tug-r65-15e4c5fa

## Resumen

microduck-tug-r65-15e4c5fa es una política de control para robótica publicada por jrubiosainz en Hugging Face, construida como una fusión (merge) de más de veinte políticas anteriores del ecosistema Microduck. Su propósito es participar en la modalidad Tug of War de la Microduck Arena, una competición de simulación de robots cuadrúpedos gestionada por Pollen Robotics, donde cada política controla un robot que debe arrastrar al adversario fuera de una zona.

El modelo se distribuye en formato ONNX y se carga mediante la librería `microduck`, con pipeline `robotics`. No es un modelo de lenguaje ni un controlador para robots reales: la model card indica explícitamente "Simulation only. Not a controller for a real robot". Su relevancia radica en que documenta un proceso de búsqueda iterativa sobre políticas de control, con resultados verificables en cinco "rating bouts" (combates de evaluación) reproducidos en dos procesos independientes.

Arquitectura, número de parámetros, ventana de contexto y licencia no están disponibles en la información proporcionada. El tamaño del repositorio es de 0,0 GB según los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX para simulación robótica) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de acciones; la model card menciona que las primeras 26 acciones de cada combate no se modifican) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible (la model card declara que las fuentes no especifican licencia excepto alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red neuronal (capas, tipo de transformer o red densa, dimensión de observaciones o acciones). Lo que sí se documenta es el proceso de construcción: el modelo es un merge de más de veinte políticas publicadas por autores del ecosistema Microduck (DenRakEiw, alinalabaz, rumezhak, jrubiosainz, alexhegit, entre otros), con `base_model_relation: merge`.

El entrenamiento o ajuste se realizó mediante búsqueda local sobre secuencias de acciones: según la model card, "our search changes a few actions near the end of a bout, replays it on the Arena's own code and keeps the change when it scores higher", y se especifica que las primeras 26 acciones de cada combate permanecen intactas. No se detallan hiperparámetros, número de iteraciones ni función de recompensa más allá de la puntuación en centímetros del combate Tug of War.

## Capacidades

- Control de un robot cuadrúpedo simulado en la modalidad Tug of War de Microduck Arena.
- Generación de secuencias de acciones para combates de arrastre en simulación MuJoCo.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Integración con el runner de la Arena (runner 5).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: el modelo sirve como entrada de referencia para medir el rendimiento de nuevas políticas en la modalidad Tug of War, con una media documentada de 169,007020 cm en cinco seeds.
- Reproducción de experimentos de búsqueda local: los investigadores pueden partir de las secuencias de acciones documentadas y aplicar su propia búsqueda sobre las últimas acciones de cada combate, verificando la mejora mediante replay en el código de la Arena.
- Estudio de merges de políticas: al combinar más de veinte modelos base, este repositorio permite analizar cómo se comporta la fusión de políticas entrenadas por distintos autores en una misma tarea.
- Benchmark de infraestructura de simulación: la model card proporciona versiones exactas de numpy, MuJoCo y ONNX Runtime, lo que permite usar el modelo como prueba de regresión de un entorno de ejecución.
- Validación de reproducibilidad en pipelines de CI: el hash SHA-256 de la política (`15e4c5fa...`) y las dos ejecuciones independientes sirven como caso de prueba para verificar determinismo en entornos Linux x86_64.
- Docencia e investigación en robótica simulada: como ejemplo de optimización de políticas por búsqueda sobre acciones en un entorno de competición, sin necesidad de hardware real.

## Benchmarks y rendimiento

La model card proporciona resultados de los cinco combates de evaluación ("rating bouts") en centímetros:

| Rating bout | Resultado (cm) | Origen del bout base |
|---|---|---|
| Seed 1 | 169,05832 | DenRakEiw `git-pull-force-v17m-169006` (169,05825 cm); mejora de 0,000072 cm |
| Seed 2 | 169,12675 | DenRakEiw `git-pull-force-v17b-169006` (169,12675 cm); mismo resultado, 146 valores de acción ajustados |
| Seed 3 | 168,82380 | alinalabaz `tug-rating-v23` (168,82331 cm); mejora de 0,000489 cm |
| Seed 4 | 169,46833 | DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm); mejora de 0,000066 cm |
| Seed 5 | 168,55790 | DenRakEiw `git-pull-force-v17p-169007` (168,55789 cm); mejora de 0,000006 cm |
| **Media** | **169,007020** | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB según Hugging Face y el formato es ONNX, por lo que la huella debería ser pequeña, pero no se aporta una cifra.
- GPU recomendadas: no disponible. La model card solo documenta ejecuciones en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar hardware.
- Cabe en GPU de consumo: no disponible (no se indica).
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 verificada) sobre el runner de Microduck Arena; también se menciona una variante `microduck-tug-rocm` de alexhegit entre los modelos base, lo que sugiere soporte para ROCm, aunque no se detalla.
- Latencia y throughput: no disponibles. Sí se documenta que la reproducción se realizó en dos procesos separados de la Arena (runner 5).

## Comparativa con modelos similares

| Modelo | Resultado medio (cm) | Formato | Licencia | Notas |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r65-15e4c5fa | 169,007020 | ONNX | no disponible | Merge de >20 políticas |
| DenRakEiw/microduck-git-pull-force-v17m-169006 | 169,05825 (Seed 1) | no disponible | no disponible | Fuente del bout Seed 1 |
| DenRakEiw/microduck-git-pull-force-v17i-169006 | 169,46826 (Seed 4) | no disponible | no disponible | Fuente del bout Seed 4 |
| alinalabaz/microduck-tug-rating-v23 | 168,82331 (Seed 3) | no disponible | no disponible | Fuente del bout Seed 3 |

La comparación se limita a los resultados de los bouts citados en la model card; no se dispone de parámetros, contexto ni otros datos de rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- El modelo es exclusivamente para simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- Las mejoras de esta búsqueda son muy pequeñas (entre 0 y 0,000489 cm sobre los bouts base), por lo que el rendimiento es prácticamente idéntico al de las políticas de origen.
- Licencia no disponible: los autores de las fuentes no declaran licencia (salvo alexhegit, Apache-2.0) y la model card indica que no se re-licencia su trabajo. Cualquier uso comercial debe revisarse caso por caso.
- La model card reconoce que no se pidió permiso a los autores de las políticas base antes de publicar esta entrada, lo que introduce un riesgo reputacional o legal.
- Sesgos y alucinación: no aplica en el sentido habitual de modelos de lenguaje, al no generar texto.
- Reproducibilidad limitada a entornos muy concretos: se verificó en Linux x86_64 con versiones específicas de numpy, MuJoCo y ONNX Runtime; otros entornos pueden producir resultados distintos.
- Los primeros 26 valores de acción de cada bout no han sido optimizados por la búsqueda, lo que limita el margen de mejora.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r65-15e4c5fa
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base destacados:
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17p-169007
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alexhegit/microduck-tug-rocm
