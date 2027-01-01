# Grawnch/nemochonk-sparrow-3stream-wip

## Resumen

`nemochonk-sparrow-3stream-wip` es un repositorio de pesos delta (deltas de pesos portables y reutilizables) publicado por el usuario Grawnch, no un modelo base completo. El paquete contiene ficheros `sparrow_dw_*.safetensors` que implementan lo que el autor denomina "SPARROW 3-stream weight deltas", un eje `fisher_lda` + `per_stream_meandiff` cacheado sobre 40 capas con patron `[1, 0, 1]`, y deltas de ronda `FoldVector` de Stage-2 aplicados a las capas `L23..L35`. El estado es explícitamente trabajo en progreso (`wip`) y la descripción lo vincula a la técnica de parcheo de tiers de "Weave NemoChonk" en cuantizaciones de 3,01 bpw, 2,25 bpw, 1,74 bpw y 3,51 bpw (Slip-Knot).

El problema que aborda es la reutilización de adaptaciones de pesos en rangos de cuantización extremadamente bajos (en torno a 2-3 bits por peso), donde los deltas se aplican sobre un modelo cuantizado en lugar de reentrenar o redistribuir pesos completos. El paquete ocupa 2,2 GB en el repositorio, coherente con deltas sobre un modelo de varios miles de millones de parámetros, pero la model card no documenta el modelo base sobre el que se aplican.

Su relevancia es limitada en el estado actual: cero descargas, cero likes, publicación y actualización dentro del mismo minuto (2027-01-01 00:45 a 00:46 UTC), sin pipeline declarado, sin idiomas documentados y con licencia `other` sin texto de condiciones. Se trata de un artefacto de investigación recién subido y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deltas sobre modelo base no especificado; eje `[1, 0, 1]` sobre 40 capas) |
| Parametros totales | no disponible (el repo pesa 2,2 GB en deltas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | tiers referenciados a 3,01 bpw, 2,25 bpw, 1,74 bpw y 3,51 bpw (Slip-Knot) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (`sparrow_dw_*.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino deltas de pesos para parchear un modelo cuantizado. La model card describe dos componentes: (1) los deltas SPARROW de "3 streams" (`sparrow_dw_*.safetensors`), con un eje cacheado sobre 40 capas de patron `[1, 0, 1]` combinando `fisher_lda` y `per_stream_meandiff`; y (2) deltas de ronda `FoldVector` de Stage-2 restringidos a las capas `L23..L35`. No se documenta el modelo base, el número de parámetros, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Se indican dos artefactos concretos como candidatos: el delta recomendado de release (`Stage-2 R2 s=0.75`), fichero `sparrow_dw_cd525e2181b2.safetensors`, y un segundo candidato para ejecución con cadena de pensamiento corta (`Stage-2 R1 s=1.00`), fichero `sparrow_dw_bed0c46a573a.safetensors`. Los parámetros `s` sugieren un factor de escala aplicado al delta, y la referencia a "Short-CoT" implica que los deltas se evalúan sobre el comportamiento de razonamiento del modelo base, pero no se aportan detalles del procedimiento de entrenamiento ni de la función de pérdida.

## Capacidades

- Aplicación de deltas de pesos sobre un modelo base cuantizado, sin redistribuir el modelo completo.
- Compatibilidad declarada con los tiers de cuantización de NemoChonk a 3,01 bpw, 2,25 bpw, 1,74 bpw y 3,51 bpw (Slip-Knot).
- Variante orientada a cadena de pensamiento corta (`Stage-2 R1 s=1.00`) y variante de release (`Stage-2 R2 s=0.75`).
- Capacidad de generación de texto, razonamiento, código, matemáticas, vision, tool calling o agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Ninguna capacidad especial adicional documentada (modo pensamiento, visión, audio o similares).

## Casos de uso

- Evaluación de compresión extrema a 1,74-3,01 bpw: aplicar el delta recomendado sobre un modelo NemoChonk cuantizado y medir la recuperación de calidad frente al modelo sin parchear, para decidir si el coste de bits adicionales merece la pena.
- Reproducción de resultados de investigación: el paquete incluye resúmenes de evaluación y deltas con nombre hash, lo que permite replicar experimentos de parcheo de pesos en laboratorio sin reentrenar.
- Experimentación con adaptaciones portables: al ser deltas en safetensors y no pesos completos, se pueden distribuir entre máquinas con el mismo modelo base y tier de cuantización, reduciendo el ancho de banda de 2,2 GB por experimento frente a decenas de GB de un modelo completo.
- Comparativa de variantes de razonamiento: usar el delta `Stage-2 R1 s=1.00` frente al `Stage-2 R2 s=0.75` para medir el efecto de la cadena de pensamiento corta en el modelo parcheado.
- Banco de pruebas de pipelines de cuantización: integrar los deltas en un pipeline de conversión GGUF/safetensors para validar que el parcheo sobre capas `L23..L35` no rompe la carga del modelo.
- Investigación en interpretabilidad: el eje `fisher_lda` + `per_stream_meandiff` sobre 40 capas con patron `[1, 0, 1]` permite estudiar qué capas concentran la información recuperada por los deltas en modelos de baja precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "evaluation summaries" incluidos en el repositorio, pero no se reproducen tablas, métricas (MMLU, HumanEval, GSM8K) ni números de comparación.

## Requisitos de hardware

- VRAM para los deltas: 2,2 GB en disco en safetensors; durante la aplicación del parche se requiere memoria adicional proporcional al tamaño de los tensores afectados (40 capas y `L23..L35`), pero no se especifica.
- VRAM del modelo base: no disponible, ya que el modelo base no está identificado. Los tiers cuantizados a 1,74-3,51 bpw implican que el modelo base está diseñado para ejecutarse en cotas bajas de memoria, sin cifras confirmadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; los rangos de bpw citados son compatibles con GPUs de 8-24 GB en función del tamaño del modelo base, pero no se documenta.
- Opciones de despliegue: no se indica ninguna; los ficheros son safetensors y requieren un cargador específico que entienda el formato de deltas SPARROW y los datos de eje `fisher_lda`/`per_stream_meandiff`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base ni modelos comparables de la misma categoría (deltas de pesos portables sobre modelos cuantizados a 1,74-3,51 bpw).

## Limitaciones y advertencias

- Es un artefacto en desarrollo (`wip`), no una release estable; el autor recomienda un delta concreto pero no documenta el proceso de validación.
- El modelo base no está identificado en la model card: sin él, los deltas no son utilizables, y no hay garantía de que funcionen con otra versión o tier distinto.
- Licencia `other` sin texto de condiciones: no se aclara si el uso comercial está permitido ni si los deltas heredan las restricciones del modelo base.
- Cero descargas y cero likes en el momento de la consulta, con publicación y actualización dentro del mismo minuto: ausencia total de validación por terceros.
- Sin documentación de idiomas, pipeline ni sesgos conocidos; riesgo de alucinación y sesgos heredados del modelo base no evaluado.
- Los parámetros de entrenamiento (tokens, dataset, RLHF/DPO) y el procedimiento de construcción de los ejes `fisher_lda`/`per_stream_meandiff` no se explican, lo que dificulta la reproducibilidad.
- El repositorio pesa 2,2 GB y no se indica checksum ni procedencia de los ficheros; verificar integridad antes de cargarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/nemochonk-sparrow-3stream-wip
- Ficheros citados en la model card: `sparrow_dw_cd525e2181b2.safetensors` (release recomendada, Stage-2 R2 s=0.75) y `sparrow_dw_bed0c46a573a.safetensors` (cadena de pensamiento corta, Stage-2 R1 s=1.00)
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
