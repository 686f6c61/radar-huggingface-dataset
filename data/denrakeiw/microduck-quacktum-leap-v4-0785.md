# DenRakEiw/microduck-quacktum-leap-v4-0785

## Resumen

microduck-quacktum-leap-v4-0785 es una política de control para el robot cuadrúpedo de código abierto microduck (desarrollado por Pollen Robotics), publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, exportada a ONNX y pensada para cargarse en un slot de política del demonio `robotctl`.

El modelo es un remix fine-tuneado a partir de dafrost22/microduck-rosscomp-shuffle-v1 (0,789 s), pasando por alinalabaz/microduck-sprint-tape-v5 (0,788 s), y se presenta como entrada de la competición "Arena" en modo simulación. Su enfoque es peculiar: reconocer la pose inicial para seleccionar una de cinco "cintas de acción" fijas, una por semilla oficial, con tiempos declarados de 0,785, 0,790, 0,780, 0,790 y 0,780 s (media 0,785 s).

Es relevante como ejemplo de la ecosistema incipiente de políticas RL para robótica de bajo coste en Hugging Face: repositorios de tamaño 0,0 GB, sin descargas ni likes, sin licencia declarada y con un autor que indica que el código se escribió con agentes de IA. Debe tratarse como una entrada experimental de competición, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política RL para control robótico; entrada de 61 dimensiones, salida de 14 acciones a 50 Hz (arquitectura de red no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política perpetua sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de red (número de capas, dimensión de las capas ocultas ni tipo de bloque). Lo que sí se documenta es la interfaz: observación bruta de 61 dimensiones con normalizador empaquetado dentro del ONNX, 14 acciones de salida y frecuencia de control de 50 Hz. La política es "perpetua": se ejecuta de forma continua hasta que se le indica lo contrario, cargada como marcha en un slot del demonio.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor describe un proceso en dos capas: la base viene de dafrost22/microduck-rosscomp-shuffle-v1 vía alinalabaz/microduck-sprint-tape-v5, y sobre ella se aplicó una búsqueda propia sobre una réplica exacta del evaluador de la Arena que imprime cinco cintas de acción fijas seleccionadas según la pose inicial. Las semillas 1, 3 y 5 mejoran 5 ms respecto a sprint-tape-v5; la semilla 5 mezcla además pasos finales de los runs propios de quacktum-leap-v1. Las semillas 2 y 4 se modificaron y llegan algo antes, pero sus tiempos oficiales no cambian. Para cualquier otra pose inicial, se delega en una red propia anterior, `songkran-duck_6027`, descrita como "caminante".

## Capacidades

- Generación de marchas de locomoción para el robot microduck: emite 14 acciones continuas a 50 Hz a partir de 61 observaciones.
- Reconocimiento de la pose inicial para seleccionar una de cinco cintas de acción predefinidas (una por semilla oficial de la Arena).
- Ejecución perpetua: la política no termina por sí misma y se mantiene activa como gait cargada en un slot.
- Fallback fuera de las poses conocidas: delega en la red `songkran-duck_6027`.
- Integración con el demonio de control mediante `robotctl policy load <slot>` y `manifest.json` v2.
- Ejecución de inferencia en ONNX con normalización de observaciones integrada.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de entradas en la Arena de microduck en simulación: el modelo reproduce exactamente los cinco tiempos declarados (0,785, 0,790, 0,780, 0,790 y 0,780 s) si el evaluador coincide con la réplica usada durante la búsqueda.
- Investigación en competiciones de robótica: sirve como línea base reproductible y como estudio de caso de políticas basadas en cintas de acción y reconocimiento de pose inicial, un enfoque alternativo a la RL continua.
- Experimentación con licenciamiento y reproducibilidad: permite auditar cómo se encadenan fine-tunes sobre un modelo base comunitario (dafrost22 → alinalabaz → DenRakEiw) y qué se hereda en cada paso.
- Pruebas de integración de la cadena `robotctl`: útil para verificar la carga de un ONNX con normalizador embebido y un `manifest.json` conforme al esquema 2 en un entorno de simulación.
- Docencia y demostraciones de RL aplicado a robótica de bajo coste: ilustra el bucle observación-acción a 50 Hz con una interfaz compacta (61 → 14) y una exportación ligera.
- Referencia para ingeniería de búsqueda sobre evaluadores: el autor documenta una réplica exacta del evaluador como herramienta de búsqueda, patrón reutilizable para optimizar políticas en simuladores cerrados.
- Comparación de estrategias de política: contrasta políticas "perpetuas" de marcha continua frente a políticas basadas en cintas, y muestra el coste (5 ms) de pequeños ajustes por semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada son los tiempos de llegada en la Arena, en simulación:

| Semilla | Tiempo en quacktum-leap-v4-0785 | Referencia sprint-tape-v5 | Base rosscomp-shuffle-v1 |
|---|---|---|---|
| 1 | 0,785 s | 0,790 s (+5 ms) | no disponible por semilla |
| 2 | 0,790 s | 0,790 s (oficial igual; llega algo antes) | no disponible por semilla |
| 3 | 0,780 s | 0,785 s (+5 ms) | no disponible por semilla |
| 4 | 0,790 s | 0,790 s (oficial igual; llega algo antes) | no disponible por semilla |
| 5 | 0,780 s | 0,785 s (+5 ms) | no disponible por semilla |
| Media | 0,785 s | 0,788 s | 0,789 s |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y los pesos están en ONNX, por lo que el fichero `policy.onnx` es de tamaño reducido y debería caber en GPU de gama baja o en CPU, aunque no se publica el tamaño exacto.
- GPU recomendadas: no disponible; no se han publicado requisitos de hardware.
- Cabida en GPU de consumo: probable por el tamaño del repositorio (0,0 GB), pero sin dato confirmado ni GPU concreta recomendada.
- Opciones de despliegue: `robotctl policy load <slot>` en el demonio de microduck; ejecución directa mediante runtime ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. La interfaz exige 50 Hz (20 ms por paso), pero no se publican mediciones de latencia real.
- Consideración importante: el autor indica explícitamente que el modelo es "simulation only, not for a real robot", por lo que no debe desplegarse en hardware físico.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v4-0785 | Política RL (ONNX) | no disponible | no aplica | Media Arena 0,785 s | no disponible | 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-shuffle-v1 | Política RL (modelo base) | no disponible | no aplica | 0,789 s | no disponible | pública en HF |
| alinalabaz/microduck-sprint-tape-v5 | Política RL (intermedio) | no disponible | no aplica | 0,788 s | no disponible | pública en HF |
| DenRakEiw/songkran-duck_6027 | Política RL (fallback) | no disponible | no aplica | no disponible | no disponible | pública en HF |

La comparativa se limita a la cadena de fine-tunes del propio autor, ya que no se dispone de información sobre otras políticas comparables ni de características técnicas detalladas de los modelos de referencia.

## Limitaciones y advertencias

- Alcance restringido: el autor declara que es una entrada de Arena, solo simulación y no apta para un robot real.
- Estrategia no generalizante: la política reconoce la pose inicial y ejecuta cintas fijas; fuera de esas cinco poses delega en una red previa (`songkran-duck_6027`), de rendimiento no publicado.
- Dependencia del evaluador: la mejora de 5 ms se obtuvo sobre una réplica del evaluador de la Arena. Si el evaluador real difiere, los tiempos declarados podrían no reproducirse; el autor indica que las semillas 1 y 3 cruzan la línea con un margen muy pequeño.
- Reproducibilidad limitada: el entrenamiento se exportó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), por lo que no hay garantía de réplica exacta.
- Licencia ausente: no se declara licencia, lo que impide asumir derechos de uso comercial o redistribución a pesar de derivar de modelos públicos de la comunidad.
- Creditaje y consentimiento: el autor pide que cualquier autor afectado abra una discusión si objeta al remix, señal de que los permisos de la cadena de fine-tunes no están formalizados.
- Datos no disponibles: no se publican número de parámetros, arquitectura interna, cuantizaciones, latencia real ni idiomas (no aplica).
- Calidad de metadatos: la model card menciona que el código se escribió con agentes de IA y que parte del contenido proviene de runs públicos ajenos; conviene auditar el contenido antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v4-0785
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Modelo intermedio: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio de microduck (URL no disponible en la información proporcionada)
