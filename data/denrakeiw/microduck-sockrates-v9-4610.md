# DenRakEiw/microduck-sockrates-v9-4610

## Resumen

`DenRakEiw/microduck-sockrates-v9-4610` es una politica de control por refuerzo para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje, sino una politica perpetua que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, exportada en formato ONNX. Lo publica el usuario DenRakEiw como ajuste fino (fine-tune) de `alinalabaz/microduck-sock-heist-tape-v14`.

Se trata de una entrada de arena de simulacion: la model card indica explicitamente que es "simulation only, not for a real robot". La tarea es una remezcla de cinco tapes de acciones fijas, una por semilla oficial, reconocidas a partir de la pose inicial; los tiempos registrados son 4,495 s (semilla 1), 4,930 s (semilla 2), 4,485 s (semilla 3), 4,490 s (semilla 4) y 4,650 s (semilla 5), con un tiempo de referencia de 4,610 s en el titulo.

Su relevancia es acotada: el repositorio tiene 0 descargas, 0 likes, 0,0 GB de tamano y no dispone de licencia declarada. Es util como ejemplo del ecosistema de politicas intercambiables para microduck y de la trazabilidad de remezclas entre autores (rumezhak, alinalabaz, jrubiosainz), no como referencia tecnica general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (no especificada; probablemente MLP o red pequeña de RL), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (politica sin contexto de texto; observacion de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con `manifest.json` conforme al schema 2 del manifiesto de politicas de microduck |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Se sabe que es una politica de refuerzo perpetua con espacio de observacion de 61 dimensiones y espacio de accion de 14 dimensiones, ejecutada a 50 Hz. El normalizador de observaciones esta incrustado dentro de `policy.onnx`, por lo que el consumidor debe alimentar observaciones en bruto. El manifiesto `manifest.json` sigue el schema 2 del manifiesto de politicas del daemon, definido en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizo con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La informacion disponible indica cinco tapes de acciones fijas, una por semilla oficial, reconocidas por la pose inicial, lo que es coherente con un comportamiento de tipo replay grabado y no con una politica generalizable. La model card no documenta numero de tokens, composicion de dataset, RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de gait (marcha): produce una politica perpetua que corre hasta que se detiene explicitamente.
- Ejecucion de cinco tapes de acciones fijas, una por semilla oficial (1 a 5), seleccionadas por reconocimiento de la pose de inicio.
- Tiempos de finalizacion por semilla: 4,495 s, 4,930 s, 4,485 s, 4,490 s y 4,650 s.
- Integracion con el daemon mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v9-4610`.
- Carga de politicas en slots de politica del robot.
- Comportamiento alternativo: para cualquier otra pose inicial, la red "songkran-duck_6027" (propia, mas antigua) ejecuta la marcha.
- No se mencionan tool calling, function calling, agentes, multilingue, thinking mode, vision ni audio: no aplica a este modelo.

## Casos de uso

- Evaluacion en la arena de simulacion del microduck: la politica esta pensada como entrada de arena, de modo que sirve para reproducir el recorrido de la tarea "sock heist" en un entorno simulado y comparar tiempos con otras entradas.
- Reproduccion de resultados por semilla: para cada una de las cinco semillas oficiales, la politica selecciona un tape concreto y permite verificar los tiempos publicados (entre 4,485 s y 4,930 s).
- Pruebas de integracion del daemon `robotctl`: cargar esta politica en un slot mediante `robotctl policy load` permite validar el flujo de manifiestos schema 2 y la normalizacion incrustada en el ONNX.
- Referencia de trazabilidad de remezclas: la model card documenta la cadena de derivacion (composite-v20, tape-v11 a tape-v14, sock-heist-tide, sock-heist-tide2, composites v18 y v19), util para auditar contribuciones en una cadena de remezclas de politicas.
- Punto de partida para nuevos ajustes de RL: al ser un fine-tune de `alinalabaz/microduck-sock-heist-tape-v14`, puede servir como punto inicial para entrenamientos con el repositorio `pollen-robotics/microduck_rl`.
- Desarrollo de politicas alternativas: la red propia `songkran-duck_6027` actua como marcha de respaldo para poses iniciales no cubiertas por los cinco tapes, lo que permite probar la seleccion por pose en un banco de pruebas.
- Comparacion de motores de inferencia en el robot: al ser un ONNX pequeno con normalizador incrustado, permite validar el pipeline de inferencia a 50 Hz en tiempo real en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta los tiempos de finalizacion por semilla, que no son un benchmark estandarizado:

| Semilla | Tiempo | Procedencia indicada |
|---|---|---|
| 1 | 4,495 s | Tomado sin cambios de `alinalabaz/microduck-sock-heist-tape-v14` |
| 2 | 4,930 s | Nuevo en esta version; parte de `alinalabaz/microduck-sock-heist-tape-v11` |
| 3 | 4,485 s | Propio, heredado de Sockrates v8 (parte de `rumezhak/microduck-sock-heist-composite-v20`) |
| 4 | 4,490 s | Propio, heredado de Sockrates v8 (parte de `rumezhak/microduck-sock-heist-composite-v20`) |
| 5 | 4,650 s | Tomado sin cambios de delmaro/microduck-sock-heist-tape-v14 (mejora de tape-v13) |

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo es un ONNX pequeno (repositorio de 0,0 GB declarado), compatible con ejecucion en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para este tipo de politica en robot de bajo coste.
- Cabe en GPU consumer: no disponible, previsiblemente si, dado el tamano 0,0 GB, aunque la informacion no lo confirma.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v9-4610`; inferencia directa con runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el bucle de control se ejecuta a 50 Hz (20 ms por paso) y el modelo opera como politica perpetua.
- Estado del arte del proyecto: la model card advierte que es "simulation only, not for a real robot".

## Comparativa con modelos similares

| Modelo | Relacion con este modelo | Tiempos | Licencia | Observaciones |
|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v14` | Modelo base directo | Semilla 1 (4,495 s) y semilla 5 (4,650 s) sin cambios | no disponible | Designado como base de este fine-tune |
| `alinalabaz/microduck-sock-heist-tape-v11` | Origen de la semilla 2 | Semilla 2 mejorada en 4,930 s | no disponible | Mejora a su vez `rumezhak/microduck-sock-heist-composite-v20` |
| `rumezhak/microduck-sock-heist-composite-v20` | Origen de las semillas 3 y 4 | No disponible | no disponible | Origen de los runs propios de Sockrates v8 |
| `jrubiosainz/sock-heist-tide-fe6ff63f` | Intermediario de la cadena de la semilla 1 | No disponible | no disponible | Su card cita `alinalabaz/microduck-...tape-v12` |
| `jrubiosainz/sock-heist-tide2-815928ba` | Intermediario de la cadena de la semilla 5 | No disponible | no disponible | Transmite la mejora tape-v13 de alinalabaz |

## Limitaciones y advertencias

- Uso restringido: la model card declara "simulation only, not for a real robot"; no debe desplegarse en hardware fisico.
- Comportamiento de replay: el modelo reconoce la pose inicial y ejecuta uno de cinco tapes fijos, no una politica generalizable a otras poses; fuera de ellas delega en `songkran-duck_6027`.
- Licencia no disponible: sin licencia declarada no se puede asumir permiso para uso comercial ni redistribucion.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validacion.
- Reproducibilidad: exportado desde un checkout con cambios sin confirmar, lo que dificulta reproducir exactamente el artefacto.
- Riesgo de alucinacion: no aplica (no es un modelo de lenguaje); el riesgo equivalente es que la seleccion de tape falle si la pose inicial no se reconoce con precision.
- Idiomas y contexto: no disponible / no aplica.
- Trazabilidad y atribucion: la card cita numerosos autores y versiones previas (rumezhak, alinalabaz, jrubiosainz, bp-tsuji, HlibPlakhtii, lphatnguyen, a1rb4Ck) y pide abrir una discusion en caso de objecion; conviene revisar posibles reclamaciones de autoría antes de reutilizarlo.
- Postura de la semilla 2: la card indica que cruza la linea con "very small margin", por lo que su tiempo de 4,930 s es proximo al limite de exito de la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v9-4610
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon
- Modelos de la cadena citados: `alinalabaz/microduck-sock-heist-tape-v11`, `alinalabaz/microduck-...tape-v12`, `alinalabaz/microduck-sock-heist-tape-v13` (mejora citada), `rumezhak/microduck-sock-heist-composite-v18`, `rumezhak/microduck-sock-heist-composite-v19`, `rumezhak/microduck-sock-heist-composite-v20`, `jrubiosainz/sock-heist-tide-fe6ff63f`, `jrubiosainz/sock-heist-tide2-815928ba`
