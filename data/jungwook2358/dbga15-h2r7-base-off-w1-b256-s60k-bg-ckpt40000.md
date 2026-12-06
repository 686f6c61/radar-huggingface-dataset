# jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt40000

## Resumen

dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt40000 es un checkpoint intermedio de un fine-tune de robótica sobre el benchmark DexBench, concretamente sobre la tarea GA15. Lo publica el usuario jungwook2358 en Hugging Face y forma parte de una familia de experimentos de co-entrenamiento entre datos humanos (EgoPro) y datos de robot (H2R). El sufijo "off" del nombre indica que esta variante es la línea base sin la pérdida point-flow (PF), pensada como referencia frente a la ejecución hermana con PF activada.

El modelo se presenta como una política de aprendizaje por imitación que consume 9 fotogramas RGB por clip y produce acciones, con una ventana de contexto de 33 fotogramas y un canvas de entrada de 320x256 píxeles compuesto por una vista ego y dos vistas de muñeca. Se trata de un checkpoint en el paso 40000 de 60000 de la ejecución `jungwook-dbga15-h2r7-base-off-w1-b256-s60k-g4-bg-1130`, entrenado con 4 GPU H200 y batch global de 256.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de investigación para evaluación o inicialización de pesos en robótica manipulativa. La información pública disponible es muy escasa (sin métricas de rendimiento ni descripción de la arquitectura interna) y la licencia figura como "other" sin detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica de aprendizaje por imitación; arquitectura interna no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 33 fotogramas de ventana de vídeo; 9 fotogramas RGB muestreados con stride 4; 3 latentes de vídeo por clip |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje declaradas) |
| Licencia | other (sin detalle de términos en la model card) |
| Formato de pesos | torch.distributed.checkpoint (shards `.distcp` `__{0..3}_0.distcp` + `.metadata`); directorios `iter_000040000/model`, `scheduler` y `trainer` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (tipo de backbone, número de capas o parámetros). Lo que sí detalla es el pipeline de entrenamiento: 4 GPU H200, batch global de 256 (64 clips por rango, sin acumulación de gradiente), 9 fotogramas RGB por clip con stride 4 sobre una ventana de 33 fotogramas y 3 latentes de vídeo. La entrada se compone en un canvas de 320x256 con una vista ego de 192x256 arriba y dos tiles de muñeca de 128x128 abajo, estirados, con color jitter aplicado en GPU por tile (brillo, contraste y saturación 0.3, gamma 0.15).

El entrenamiento combina datos humanos (EgoPro) con datos de robot (H2R) en un esquema de co-entrenamiento, con muestreo por flujo de episodios, 20 workers de carga por rango y semilla 42. Esta variante desactiva la pérdida point-flow (PF) y sirve de línea base frente a la ejecución con PF activada. El checkpoint corresponde al paso 40000 de 60000 y no incluye el estado del optimizador (unos 89 GB en `optim/`), por lo que está pensado para evaluación o inicialización de pesos, no para reanudar el entrenamiento de forma exacta. El directorio `run_meta/` incluye `EFFECTIVE_ACTION_CONTRACT.json` (disposición y normalización de acciones y estados), `PREFLIGHT.json` (ajustes resueltos), `FT_PROVENANCE.json` y `RESUME_ARGS.txt`.

## Capacidades

- Generación de acciones de control para manipulación robótica a partir de observaciones visuales multi-cámara (vista ego más dos vistas de muñeca).
- Procesamiento de secuencias de vídeo cortas: 9 fotogramas RGB por clip sobre una ventana de 33 fotogramas.
- Aprendizaje por imitación con co-entrenamiento de datos humanos y de robot.
- Contrato de acciones y estados definido explícitamente en `EFFECTIVE_ACTION_CONTRACT.json`, lo que facilita la integración con el entorno de evaluación.
- No se declaran capacidades de lenguaje, tool calling, agentes, matemáticas, visión general o audio; es un modelo específico de robótica.

## Casos de uso

- Evaluación de políticas de manipulación en DexBench GA15: el checkpoint sirve para medir el rendimiento de la línea base sin pérdida point-flow y compararlo con la variante con PF activada.
- Inicialización de pesos para nuevos fine-tunes: al no incluir estado del optimizador, es adecuado como punto de partida de experimentos posteriores en la misma receta.
- Reproducción de experimentos de co-entrenamiento humano-robot: los ficheros de `run_meta/` permiten reconstruir el contrato de acciones y los ajustes de entrenamiento.
- Ablación de la pérdida point-flow: comparar esta ejecución "off" con la ejecución hermana con PF permite aislar el efecto de dicha pérdida en el rendimiento final.
- Desarrollo de servidores de inferencia compatibles: la nota de la model card exige que el servidor de políticas componga el mismo canvas de 320x256, lo que sirve para validar pipelines de despliegue.
- Investigación en políticas visuomotoras con múltiples cámaras: el formato ego más dos muñecas es un caso de estudio para arquitecturas que fusionan vistas heterogéneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros ni el tamaño de los pesos).
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200; para inferencia no se especifica hardware mínimo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el formato de pesos es torch.distributed.checkpoint, lo que requiere cargarlo con PyTorch y los cuatro shards `.distcp` junto con `.metadata`.
- Latencia y throughput: no disponibles.
- Nota adicional: el servidor de políticas debe componer el mismo canvas de 320x256 que en entrenamiento.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Información pública muy escasa: no se especifican arquitectura, número de parámetros, cuantizaciones ni idiomas.
- Licencia "other" sin términos detallados: es necesario contactar con el autor antes de cualquier uso comercial.
- Checkpoint intermedio (paso 40000 de 60000): no representa el modelo final de la ejecución.
- No incluye estado del optimizador (unos 89 GB en `optim/`): no permite reanudar el entrenamiento de forma exacta, solo evaluación o inicialización.
- Requiere los cuatro shards `.distcp` y el fichero `.metadata` para cargar los pesos; una carga parcial no es válida.
- El servidor de inferencia debe replicar exactamente el canvas de 320x256 y el contrato de acciones de `EFFECTIVE_ACTION_CONTRACT.json`; cualquier desviación invalida los resultados.
- Sin métricas publicadas: no hay evidencia de rendimiento en la tarea GA15 ni riesgo de alucinación evaluado (no es un modelo generativo de texto).
- Sin descargas ni likes en el momento de la consulta: comunidad y soporte inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt40000
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
