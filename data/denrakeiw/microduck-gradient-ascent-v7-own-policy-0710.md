# DenRakEiw/microduck-gradient-ascent-v7-own-policy-0710

## Resumen

`microduck-gradient-ascent-v7-own-policy-0710` es una política de control para el robot bípedo de bajo coste microduck (61 dimensiones de observación, 14 acciones, 50 Hz), publicada por el usuario DenRakEiw en Hugging Face. Se trata de un ajuste fino (finetune) del checkpoint `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, entrenado con PPO en una réplica GPU de la física del entorno Arena y optimizado para velocidad mediante una búsqueda propia.

El modelo no es un modelo de lenguaje: es una política neuronal exportada en ONNX que reproduce cinco trayectorias grabadas sobre los cinco puntos de inicio oficiales del Arena. La red entrenada propiamente dicha (dos capas ocultas de 256 unidades, con entradas adicionales de altura, velocidad y distancia) no se incluye en el repositorio, ya que el Arena no expone esas variables a las entradas. Para cualquier otro punto de inicio, el sistema recurre a una política anterior del mismo autor (`songkran-duck_6027`).

Su relevancia es acotada: es una entrada de competición en simulación, no un modelo utilizable en un robot real, y el repositorio ocupa 0,0 GB con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected, dos capas ocultas de 256 unidades (política de control, no transformer) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (salida de 14 acciones continuas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones integrado; `manifest.json` según esquema 2 |

Otras especificaciones relevantes: 61-D observación, 14 acciones, frecuencia de control 50 Hz, modelo base `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, biblioteca `microduck`, pipeline `robotics`, tamaño del repo 0,0 GB.

## Arquitectura y entrenamiento

La política es una red feed-forward pequeña de dos capas ocultas de 256 neuronas que recibe 61 dimensiones de observación y produce 14 acciones a 50 Hz. Respecto a la red base de dafrost22, añade entradas de altura, velocidad y distancia. El entrenamiento se realizó en dos fases: primero aprendió a caminar a partir de la red base, y después se optimizó para velocidad con PPO sobre una copia GPU de la física del Arena.

Durante parte del entrenamiento se usó como referencia el ritmo (distancia sobre tiempo) de tres políticas de jrubiosainz (`microduck-hill-d36-own-policy-64d902d3`, `microduck-hill-d46-own-policy-d22fe3a6` y `microduck-hill-d49-own-policy-9e9856ae`), sin reutilizar acciones grabadas de estas. Tampoco se emplean carreras grabadas de dafrost22. Las cinco trayectorias oficiales se aceleraron con una búsqueda propia. El entrenamiento se documenta en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor indica que el código se escribió con agentes de IA.

Importante: la red entrenada no está en el archivo. El ONNX publicado reproduce las cinco carreras grabadas, reconocidas a partir de la pose inicial; para cualquier otro punto de inicio se usa la política anterior `songkran-duck_6027`.

## Capacidades

- Control locomotor bípedo en simulación: marcha perpetua hasta recibir orden de parada, cargada en una ranura de política.
- Reproducción de cinco trayectorias grabadas sobre los cinco puntos de inicio oficiales del Arena, identificadas por pose inicial.
- Entrada de observaciones en bruto: el normalizador está integrado en `policy.onnx`.
- Exportación ONNX con manifiesto conforme al esquema 2 del manifiesto de políticas de microduck.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de pensamiento, visión ni audio.

## Casos de uso

- Evaluación comparativa en el Arena de microduck: cargar la política con `robotctl policy load` y medir tiempos sobre los cinco puntos de inicio oficiales para contrastar con otras entradas.
- Punto de partida para ajuste fino: el autor permite explícitamente usar la política como maestra para entrenar políticas propias sin condiciones.
- Estudio de PPO sobre física simulada: el flujo de entrenamiento (repositorio `microduck_rl`, rama `denrakeiw-070`) sirve de referencia para replicar el pipeline en GPU.
- Remezcla de trayectorias grabadas: editar o empalmar las cinco carreras registradas es una vía rápida para generar variantes de entrada.
- Análisis de generalización por pose inicial: comparar el comportamiento en los cinco inicios soportados frente al fallback `songkran-duck_6027` en el resto.
- Docencia sobre control por refuerzo en robótica de bajo coste: ejemplo compacto de política de 61-D a 14 acciones a 50 Hz con normalización embebida.
- Integración en pipelines de simulación con ONNX Runtime: el formato ONNX y el manifiesto esquema 2 facilitan la carga en el daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es el tiempo de 0,710 s en la entrada del Arena (denominación `gradient-ascent-v7-own-policy-0710`), sin tabla comparativa ni condiciones de medida detalladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es una red de dos capas de 256 unidades, por lo que la huella es mínima.
- GPU recomendadas: no disponible; el entrenamiento se hizo en GPU sobre una copia de la física del Arena, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de la red, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime y el daemon de microduck mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v7-own-policy-0710`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponible; el control opera a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-gradient-ascent-v7-own-policy-0710` | Política RL (ONNX, replay de 5 carreras) | 61-D / 14 acciones, 50 Hz | 0,710 s en Arena | No disponible | Hugging Face, 0 descargas |
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Política RL base | 61-D / 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face (modelo base) |
| `jrubiosainz/microduck-hill-d36-own-policy-64d902d3` | Política RL | 61-D / 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face (referencia de ritmo) |
| `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` | Política RL | 61-D / 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face (referencia de ritmo) |
| `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` | Política RL | 61-D / 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face (referencia de ritmo) |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es para un robot real.
- El ONNX no contiene la red entrenada, sino la reproducción de cinco carreras grabadas reconocidas por pose inicial; fuera de esos cinco inicios actúa la política anterior `songkran-duck_6027`.
- Dependencia de entradas no disponibles en el Arena (altura, velocidad y distancia) para la red real.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- El autor impone una regla de honor no vinculante jurídicamente: si se pulen, editan o empalman sus carreras, la política resultante debe llamarse "DenRakEiw's Unpaid Intern".
- Riesgo de sobreajuste a los cinco puntos de inicio oficiales y a la física concreta de la copia GPU del Arena.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que dificulta la reproducibilidad exacta.
- Sin descargas ni likes: no hay evidencia externa de validación independiente.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v7-own-policy-0710
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo d36: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo d46: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo d49: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); sin URL directa en la información disponible
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon; sin URL directa en la información disponible
