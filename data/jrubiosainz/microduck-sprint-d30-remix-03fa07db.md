# jrubiosainz/microduck-sprint-d30-remix-03fa07db

## Resumen

`microduck-sprint-d30-remix-03fa07db` es una política de control entrenada para robótica, publicada por el usuario jrubiosainz en Hugging Face, concebida como una entrada para la competición Microduck Arena de 2 m de sprint. Se trata de un modelo derivado por fusión (merge) de tres políticas previas: dos entradas anteriores del propio autor (`sprint-d29-remix-0d8e9db5` y `sprint-d28-5b9a2122`) y la política de terceros `rumezhak/microduck-sprint-composite-v7`. El modelo no es un controlador para un robot real: es simulación pura en MuJoCo y reproduce acciones grabadas en las cinco salidas oficiales de la Arena.

La relevancia de esta ficha es, por tanto, diferente a la de un LLM: no avala capacidades generales de lenguaje, sino la validez de una política de locomoción artificial evaluada bajo un runner cerrado (Arena runner 5, con ONNX Runtime 1.24.4 y MuJoCo 3.10.0). El modelo logra un tiempo medio de 0,776 s en el sprint de 2 m, con un rango de 0,770 a 0,785 s entre las cinco semillas, y se distribuye con un hash SHA-256 verificable para la política (`03fa07db...`). Los datos de arquitectura y de licencia no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control representada en ONNX para robótica simulada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato de exportación: ONNX) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible (las fuentes no declaran licencia; no se relicencia el trabajo de terceros) |
| Formato de pesos | ONNX (pesos exportados para inferencia con ONNX Runtime) |

## Arquitectura y entrenamiento

No se dispone de datos precisos sobre la arquitectura interna de la política: la información proporcionada no incluye número de parámetros, tipo de red (MLP, transformer, híbrido) ni detalles del entrenamiento. Lo que sí se documenta es el procedimiento de fusión: la política resultante combina tres modelos base —`jrubiosainz/microduck-sprint-d29-remix-0d8e9db5`, `jrubiosainz/microduck-sprint-d28-5b9a2122` y `rumezhak/microduck-sprint-composite-v7`— mediante una relación de merge. Las semillas 3 y 4 parten del modelo de rumezhak, y en la semilla 4 el autor aplica una búsqueda propia que mejora el tiempo en 5 ms respecto a la fuente original (0,780 s a 0,775 s). Las semillas 1, 2 y 5 reutilizan entradas anteriores sin cambios. Se menciona además que el planteamiento de vecino más próximo (nearest-row lookup) sigue la idea de `a1rb4Ck/microduck-heist`. No consta si hubo RLHF, DPO ni fases de entrenamiento con recompensa, ni datos sobre número de tokens o composición de datos.

## Capacidades

- Reproducción de acciones grabadas de locomoción (sprint de 2 m) en entorno simulado MuJoCo.
- Ejecución de la política en las cinco salidas oficiales de la Arena (una por semilla), con tiempos publicados por semilla.
- Inferencia en ONNX Runtime, compatible con el runner de la Arena (versión 5).
- Fusión de políticas por merge y refinamiento local mediante búsqueda del autor (caso de la semilla 4).
- No es un walker general: no se documenta capacidad de generalización a trayectorias, terrenos o velocidades distintas de las cinco salidas evaluadas.
- No se documenta soporte de tool calling, agentes, multilingüismo, visión, audio ni modos de razonamiento.

## Casos de uso

- Competición en la Microduck Arena (2 m Sprint): como entrada competitiva con tiempos declarados y hash verificable de la política, esta ficha se usa para comparar rendimiento entre políticas en un runner homogéneo.
- Evaluación reproducible de políticas de control: el modelo sirve como baseline documentado (0,776 s de media, cinco semillas) mediante el runner 5 y el recibo `x86-replay-receipt.json`.
- Estudio de técnicas de model merging en robótica: permite analizar cómo combinando tres políticas se obtienen mejoras locales (5 ms en la semilla 4) frente a los modelos base.
- Investigación sobre búsqueda de hiperparámetros de políticas: la semilla 4 documenta explícitamente una mejora con la búsqueda del autor frente a la fuente original.
- Validación de pipelines de verificación en Hugging Face: el repo incluye trazabilidad de revisiones (`NOTICE`), créditos (`CREDITS`) y hash SHA-256, útil para flujos de auditoría de modelos derivados.
- Banco de pruebas de infraestructura de simulación: el modelo se ha medido dos veces en Linux x86_64 con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), útil para comparar runners y entornos.
- Reproducibilidad de publicaciones de terceros: al citar explícitamente a los autores originales y conservar créditos, puede usarse como ejemplo de práctica de atribución en modelos derivados.

## Benchmarks y rendimiento

Resultados del sprint de 2 m en la Microduck Arena (runner 5, Linux x86_64; medido dos veces con idénticos tiempos y traza):

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,775 | jrubiosainz `sprint-d29-remix-0d8e9db5` (sin cambios) |
| 2 | 0,785 | jrubiosainz `sprint-d28-5b9a2122` (sin cambios) |
| 3 | 0,770 | rumezhak `sprint-composite-v7` (mismo tiempo, cambiado por búsqueda) |
| 4 | 0,775 | rumezhak `sprint-composite-v7` (0,780 s original; mejora de 5 ms) |
| 5 | 0,775 | jrubiosainz `sprint-d29-remix-0d8e9db5` (sin cambios) |
| Media | 0,776 | — |

Política SHA-256: `03fa07db0e14c56b6f3eb9cce127d3be86a657c8e39b135fda61bee3cfe46eb7`. No se han publicado tablas comparativas frente a otras políticas de la Arena en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra; el repo pesa 0,0 GB y se ejecuta en ONNX Runtime, por lo que la política es muy pequeña, pero no se documenta un número concreto.
- GPU recomendadas: no disponibles; se documenta la evaluación en Linux x86_64 (entorno de runner, no de GPU).
- Compatibilidad con GPU de consumo: no disponible; el modelo se ejecuta en CPU en el runner de referencia.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, dentro del runner 5 de la Microduck Arena. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: no disponibles como métricas de hardware; el resultado publicado es el tiempo de carrera por semilla (0,770–0,785 s), no latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tiempo (s) | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `microduck-sprint-d30-remix-03fa07db` (este) | 0,776 (media) | no disponible | no aplica | no disponible (fuentes sin licencia declarada) | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-sprint-d29-remix-0d8e9db5` | 0,775 y 0,775 (semillas 1 y 5) | no disponible | no aplica | no disponible | Hugging Face |
| `jrubiosainz/microduck-sprint-d28-5b9a2122` | 0,785 (semilla 2) | no disponible | no aplica | no disponible | Hugging Face |
| `rumezhak/microduck-sprint-composite-v7` | 0,780 original (0,775 tras búsqueda) | no disponible | no aplica | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v2` | no disponible | no disponible | no aplica | no disponible | Hugging Face (autor original citado) |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- No es un walker general: reproduce acciones grabadas en las cinco salidas oficiales y no generaliza a otros escenarios.
- El modelo reutiliza trabajo de terceros sin permiso explícito y sin declaración de licencia; el propio autor indica que si algún autor original objetara, debe abrirse una discusión.
- Licencia no disponible: sin aclaración del autor, no es seguro asumir uso comercial.
- Sesgos y alucinación: no aplica en el sentido habitual de LLM, pero el modelo no debe interpretarse como garantía de robustez fuera de la Arena.
- Métricas limitadas: los tiempos publicados son de un runner concreto (runner 5) y entornos concretos (MuJoCo 3.10.0, ONNX Runtime 1.24.4); la reproducibilidad fuera de ese stack no está garantizada.
- Cero descargas y cero likes en el momento de la consulta: no hay validación de la comunidad más allá de los datos declarados por el autor.
- No hay datos de arquitectura ni de parámetros, lo que impide evaluar coste computacional y requisitos reales de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d30-remix-03fa07db
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sprint-d29-remix-0d8e9db5
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sprint-d28-5b9a2122
- Modelo base 3: https://huggingface.co/rumezhak/microduck-sprint-composite-v7
- Autor citado (rosscomp-shuffle-v2): https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v2
- Idea de nearest-row lookup: https://huggingface.co/a1rb4Ck/microduck-heist
