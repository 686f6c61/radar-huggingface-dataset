# levossadtchi/HTLM-B-Base-8K-Clean

## Resumen

HTLM-B Base-8K Clean es un modelo de lenguaje en desarrollo publicado por el usuario levossadtchi en Hugging Face. El repositorio, de 175,3 GB, contiene checkpoints intermedios de un entrenamiento activo, no un modelo final. La model card describe el proceso de entrenamiento (inicialización con semilla 19, contextos completos intercalados desde la posición cero, evaluaciones sobre un corpus fijo de 902.467 tokens en nueve géneros) pero no detalla la arquitectura interna ni los datos de preentrenamiento más allá del conjunto de evaluación.

El nombre sugiere una ventana de contexto de 8K tokens y una variante "Base" orientada a continuación de texto. El sufijo "Clean" parece referirse a la exclusión de la categoría reference-ru del corpus padre cribado, que dejó 1.852 documentos retenidos. No hay información publicada sobre el número de parámetros, la composición del dataset de entrenamiento ni los resultados de benchmarks.

Por su estado (entrenamiento en curso, cero descargas, cero likes, sin licencia declarada) y por la ausencia de especificaciones técnicas en la model card, el modelo no es apto para uso en producción. Es relevante únicamente como artefacto de investigación para seguir la evolución de un entrenamiento reproducible con receipts de publicación verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer decoder-only; sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8K tokens (inferido del nombre; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de evaluación incluye una categoría reference-ru, lo que sugiere presencia de ruso) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 175,3 GB, probablemente safetensors sin confirmar) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. El nombre "HTLM" no corresponde a ninguna familia conocida y no se aclara su significado. El proceso de entrenamiento documentado es el siguiente: inicialización fresca con semilla 19, contextos completos intercalados desde la posición cero y evaluación de cada snapshot planificado sobre un conjunto fijado antes de la inicialización (commit `02e9ada52aa124b8a07d8ba314bbd924d137bd42`). El corpus de evaluación consta de 902.467 tokens en nueve géneros y 1.852 documentos, con exclusión de la categoría reference-ru del corpus padre cribado.

El bootstrap verificó once checkpoints (pasos 0 a 10) contra receipts de publicación; el paso 0 tiene hash `41e4fcd7d1f5d9ba5cd865f1e861d2463b87fa4f` y el paso 10 completo `8c2a48a28349bbdefd78d8191d0510aa4055020c`. El entrenador se restauró desde el paso 10 público y completó la actualización 11 (2.883.584 posiciones). Un run anterior terminó en el paso 99.000 en su propio repositorio, pero sus pesos no se usaron para la inicialización. Hasta el paso 3.900 la evaluación se ejecutó en la GPU de entrenamiento; a partir del siguiente snapshot pasó a ser asíncrona en Apple Metal en BF16, restaurando el entrenamiento desde el paso 3.900 completo con el mismo optimizador, schedule y orden de datos. No se documenta el uso de RLHF, DPO ni ninguna innovación técnica de atención o decodificación.

## Capacidades

- Generación de texto: presumiblemente continuación y generación autoregresiva, aunque no se documenta explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no confirmadas; la presencia de la categoría reference-ru en el corpus de evaluación sugiere manejo de ruso, sin garantías.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre reproducibilidad de entrenamientos: el repositorio documenta receipts de publicación, hashes de checkpoints y un conjunto de evaluación congelado, lo que permite auditar el proceso paso a paso.
- Estudio de dinámicas de entrenamiento temprano: los checkpoints de los pasos 0 a 11 permiten analizar cómo evoluciona la pérdida y la calidad de generación en las primeras fases.
- Evaluación de estrategias de handoff de hardware: el traslado de la evaluación de la GPU de entrenamiento a Apple Metal en BF16 a partir del paso 3.900 es un caso documentado de medición emparejada entre dispositivos.
- Análisis de cribado de corpus: la exclusión de la categoría reference-ru y la retención de 1.852 documentos en nueve géneros sirven como ejemplo de filtrado de datasets multilingües.
- Docencia sobre ciclos de vida de modelos: útil para ilustrar por qué un checkpoint intermedio no debe desplegarse, con un caso real de entrenamiento activo.
- No se recomienda ningún caso de uso en producción: el modelo no tiene licencia, evaluación de capacidades ni benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona evaluaciones internas sobre un corpus fijo de 902.467 tokens en nueve géneros, sin reportar métricas numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del número de parámetros, que no se declara. El tamaño del repo (175,3 GB) sugiere pesos en precisión alta y un modelo de gran tamaño, pero no permite calcular VRAM con fiabilidad.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se confirma formato GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El único dato de infraestructura es que la evaluación corre en Apple Metal en BF16 de forma asíncrona.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la familia HTLM ni se han publicado especificaciones que permitan emparejarlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo en entrenamiento activo: los checkpoints publicados son intermedios y no representan un modelo final.
- Sin licencia declarada: no hay permiso explícito de uso comercial ni de redistribución.
- Sin especificaciones técnicas: se desconocen parámetros, arquitectura, tokenizador y composición del dataset de preentrenamiento.
- Sin benchmarks: no hay evidencia publicada de calidad, razonamiento, código o multilingüismo.
- Riesgo de alucinación: no evaluado; cualquier generación debe tratarse como no fiable.
- Sesgos: no documentados; el cribado del corpus padre (exclusión de reference-ru) no se explica en detalle.
- Idiomas: no confirmados; la única pista es la categoría reference-ru del corpus de evaluación.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Repositorio de 175,3 GB: coste de almacenamiento y descarga elevado para un artefacto sin garantías.
- No apto para producción en ningún escenario.

## Enlaces

- Hugging Face: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean
- Commit de bootstrap y fuentes del entrenador: `02e9ada52aa124b8a07d8ba314bbd924d137bd42` (referenciado en la model card)
- Receipt del paso 0: `41e4fcd7d1f5d9ba5cd865f1e861d2463b87fa4f`
- Receipt del paso 10 completo: `8c2a48a28349bbdefd78d8191d0510aa4055020c`
- Handoff de evaluación en Apple Metal: `operations/metal/metal-handoff.json` (ruta interna del repositorio)
- Procedencia de la evaluación: `evaluation/freeze.json` (ruta interna del repositorio)
- Paper, blog, demo o repositorio adicional: no disponible
