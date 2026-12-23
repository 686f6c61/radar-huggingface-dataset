# alea-institute/alea-dory-2p5b-phase0-sw64k

## Resumen

ALEA Dory 2.49B es una vista previa de investigación de un modelo de lenguaje recurrente desarrollado por alea-institute, entrenado con el tokenizador SW64K. Se trata de una expansión del modelo de 1.16B del mismo autor, ampliado en el paso 21.000 y posteriormente entrenado sobre el currículo "SW64K Phase 0" con los datos barajados. El checkpoint publicado corresponde al paso 0 (step-000000) con 0 posiciones de entrada procesadas, es decir, un punto de partida del entrenamiento y no un modelo final.

La arquitectura es de tipo Dory, un diseño recurrente que reutiliza tres pasadas por los bloques intermedios compartidos, con un batch global de 262.144 tokens. El modelo cuenta con 2.493.976.576 parámetros totales y se distribuye en formato safetensors bajo la librería transformers, con un tamaño de repositorio de 10,0 GB. Al ser un research preview sin licencia declarada ni idiomas especificados, su relevancia es principalmente experimental: sirve para estudiar el comportamiento de arquitecturas recurrentes con tokenizadores de vocabulario amplio (SW64K) y currículos por fases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente tipo Dory (tres pasadas por bloques intermedios compartidos) |
| Parametros totales | 2.493.976.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura recurrente denominada Dory, en la que los bloques intermedios se comparten y se recorren tres veces por pasada, lo que reduce el número de parámetros únicos respecto a un transformer denso equivalente. El tokenizador utilizado es SW64K, un vocabulario de 64.000 tokens. El entrenamiento se realizó sobre el currículo "SW64K Phase 0" con los datos barajados y un batch global de 262.144 tokens.

El checkpoint publicado es el paso 0 (step-000000), con 0 posiciones de entrada procesadas, por lo que representa el inicio del entrenamiento y no un modelo convergido. El modelo se expandió desde el modelo de 1.16B en el paso 21.000. La carga debe hacerse con el soporte estándar de Dory en Transformers y con `trust_remote_code=False`. El repositorio incluye un archivo `training_progress.json` con el manifiesto de datos y los ajustes de entrenamiento. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints estándar (`endpoints_compatible`).
- Soporte de carga mediante la librería transformers con `trust_remote_code=False`.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Tool calling, function calling y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking) y capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas recurrentes: el modelo permite estudiar cómo se comporta un diseño Dory con tres pasadas por bloques compartidos frente a transformers densos de tamaño comparable, usando el checkpoint como base para experimentos de escalado.
- Evaluación de tokenizadores de vocabulario amplio: al emplear SW64K (64.000 tokens), sirve para analizar el impacto del tamaño de vocabulario en eficiencia de codificación y calidad de generación.
- Reproducción de currículos por fases: el archivo `training_progress.json` y el diseño por fases (Phase 0) permiten reproducir y comparar estrategias de entrenamiento curricular.
- Experimentos de expansión de modelos: al haberse expandido desde un modelo de 1.16B, es un caso de estudio para técnicas de model growth y su efecto en el rendimiento.
- Base para fine-tuning experimental: aunque es un checkpoint inicial, puede usarse como punto de partida para probar protocolos de ajuste en entornos de investigación.
- Benchmarking de eficiencia paramétrica: con 2,49B parámetros y bloques compartidos, resulta adecuado para medir la relación entre parámetros efectivos y calidad en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de 2,49B parámetros, en fp16 requeriría aproximadamente 5 GB de pesos más overhead, y en cuantizaciones de 8 bits o 4 bits podría reducirse a unos 2,5-3 GB y 1,5-2 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers con soporte Dory; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (recurrentes tipo Dory con tokenizador SW64K) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Es un research preview y el checkpoint corresponde al paso 0 con 0 posiciones de entrada procesadas: no es un modelo entrenado ni listo para producción.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no especificados.
- Longitud de contexto no disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Requiere soporte específico de Dory en Transformers; no se garantiza compatibilidad con otros runtimes.
- No hay benchmarks publicados que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-dory-2p5b-phase0-sw64k
- Repositorio del modelo (archivo de entrenamiento): `training_progress.json` en el repositorio de Hugging Face.
- No se han encontrado otros enlaces relevantes en la búsqueda web (los resultados corresponden a entidades homónimas sin relación con el modelo).
