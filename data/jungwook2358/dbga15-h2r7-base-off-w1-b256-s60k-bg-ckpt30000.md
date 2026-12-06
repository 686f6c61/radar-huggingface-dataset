# jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt30000

## Resumen

dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt30000 es un checkpoint intermedio de un fine-tune de robótica desarrollado por el usuario jungwook2358 sobre el benchmark DexBench, concretamente sobre la variante GA15. El modelo se ha entrenado con una receta de co-entrenamiento que combina datos humanos de EgoPro con datos de robot (esquema H2R), y esta versión concreta corresponde a la línea base con la pérdida point-flow (PF) desactivada, frente a la variante hermana que sí la activa.

Se trata de un checkpoint en el paso 30000 de un total de 60000 de la ejecución `jungwook-dbga15-h2r7-base-off-w1-b256-s60k-g4-bg-1130`, pensado para evaluación o inicialización de pesos más que para reanudar el entrenamiento de forma exacta, ya que no incluye el estado del optimizador. El modelo se publica bajo licencia "other" y su pipeline declarado es robotics, por lo que su ámbito de aplicación es el control de políticas visomotoras en entornos simulados o reales, no la generación de texto.

La relevancia de esta ficha es limitada fuera del contexto de investigación en robótica: se trata de un artefacto de entrenamiento con cero descargas y un único "like" en el momento de la consulta, sin model card detallada sobre capacidades, idiomas o benchmarks. La información disponible se limita a la receta de entrenamiento y a la estructura de los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visomotora para robótica; no se especifica el backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 33 fotogramas RGB por clip, con 9 fotogramas muestreados a stride 4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | other |
| Formato de pesos | torch.distributed.checkpoint (shards `.distcp` + `.metadata`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de transformer, módulos de visión, cabeza de acción, etc.), solo la receta de entrenamiento. El modelo se entrena como una política visomotora que consume 9 fotogramas RGB por clip, muestreados con stride 4 sobre una ventana de 33 fotogramas, lo que produce 3 latentes de vídeo. La entrada visual se compone en un lienzo de 320x256 píxeles: una vista ego de 192x256 en la parte superior y dos teselas de muñeca de 128x128 en la parte inferior, estiradas para encajar.

El entrenamiento se ejecutó sobre 4 GPUs H200 con batch global de 256 (64 clips por rank, sin acumulación de gradiente), 20 workers de carga por rank y semilla 42. Se aplicó color jitter en GPU por tesela (brillo, contraste y saturación 0.3; gamma 0.15) y muestreo por flujo de episodios. La variante "off" desactiva la pérdida point-flow (PF) y sirve como línea base de la ejecución con PF activada (`dbga15-h2r7-base-l36-...`). No se especifican el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, aunque por el dominio se trata de aprendizaje por imitación o co-entrenamiento humano-robot.

## Capacidades

- Control visomotor para robótica: genera acciones a partir de observaciones RGB compuestas (vista ego y dos muñecas).
- Co-entrenamiento humano-robot: la receta H2R combina datos de EgoPro (humano) con datos de robot.
- Procesamiento de secuencias de vídeo cortas: 9 fotogramas por clip con 3 latentes de vídeo.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación de políticas visomotoras en el benchmark DexBench GA15: el checkpoint permite medir el rendimiento de la línea base sin pérdida point-flow frente a la variante con PF activada, usando el contrato de acciones definido en `run_meta/EFFECTIVE_ACTION_CONTRACT.json`.
- Inicialización de pesos para nuevos fine-tunes: al no incluir el estado del optimizador, el checkpoint es adecuado como punto de partida para recetas de entrenamiento posteriores sobre el mismo dominio.
- Reproducción de experimentos de co-entrenamiento humano-robot: permite replicar la receta H2R con la configuración exacta documentada en `PREFLIGHT.json`.
- Análisis de ablación de la pérdida point-flow: comparar esta ejecución "off" con la ejecución "on" para aislar el efecto de dicha pérdida en el rendimiento final.
- Depuración de pipelines de inferencia robótica: la nota de inferencia exige que el servidor de política componga el mismo lienzo de 320x256, lo que sirve para validar el preprocesado visual antes de desplegar políticas en producción.
- Estudio de robustez ante aumentos de color: el color jitter aplicado por tesela permite analizar cómo afecta la variación de brillo, contraste, saturación y gamma a la política entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo).
- GPU recomendadas: el entrenamiento se realizó sobre 4 x H200; para inferencia no se indica hardware objetivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay pesos en GGUF ni integración con vLLM, llama.cpp, Ollama o TGI; el formato es torch.distributed.checkpoint).
- Latencia y throughput: no disponibles.
- Nota de despliegue: el servidor de política debe componer el mismo lienzo de 320x256 (ego 192x256 arriba, dos teselas de muñeca 128x128 abajo) para que la inferencia sea válida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt30000 | no disponible | no disponible | no disponible | other | Hugging Face |
| dbga15-h2r7-base-l36-... (variante PF-on) | no disponible | no disponible | no disponible | no disponible | Referenciada en la model card, sin URL |
| Otros modelos de robótica de DexBench | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 30000 de 60000, por lo que no representa el modelo final de la ejecución.
- No incluye el estado del optimizador (`optim/`, unos 89 GB), de modo que no sirve para reanudar el entrenamiento de forma exacta; solo para evaluación o inicialización de pesos.
- Los cuatro shards `__{0..3}_0.distcp` y el archivo `.metadata` son necesarios para cargar el checkpoint; una carga parcial no es válida.
- La licencia es "other", sin texto de licencia disponible en la información proporcionada; es imprescindible revisar los términos antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es lingüístico; su ámbito es el control robótico.
- La inferencia exige replicar exactamente el preprocesado visual (lienzo de 320x256 con la disposición ego/muñecas indicada); cualquier desviación invalida las predicciones.
- No hay información sobre el dataset de entrenamiento, el número de tokens ni la composición de EgoPro, lo que dificulta evaluar la generalización.
- Cero descargas y un único "like" en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt30000
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
