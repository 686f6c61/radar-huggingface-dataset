# cyttic/hmt-trocrscratch-elastic3-s42

## Resumen

`cyttic/hmt-trocrscratch-elastic3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el contexto de un estudio de aumentación de datos denominado *htr-metrics-transfer*. Se trata de un checkpoint concreto de una serie de experimentos: arquitectura TrOCR entrenada desde cero (*trrocrscratch*), con una política de aumentación concreta (*elastic3*) y una semilla fija (42).

El modelo resuelve la transcripción de imágenes de texto manuscrito en hebreo (`he`) mediante un esquema de reconocimiento con decodificación CTC, y se publica como artefacto de investigación para comparar el efecto de distintas estrategias de aumentación sobre métricas HTR. Con 22,4 millones de parámetros y un repositorio de 0,1 GB, es un modelo pequeño, entrenado sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento, excluyendo los escritores de validación).

Su relevancia es acotada y experimental: no es un modelo de propósito general ni un asistente conversacional, sino una línea base reproducible dentro de una evaluación comparativa. Los resultados publicados (CER 0,2153 y WER 0,7411 sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje) deben interpretarse como una referencia interna del estudio, no como un estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (transformer encoder-decoder de visión y texto para HTR), cabecera de decodificación CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR, un enfoque de reconocimiento de texto que combina un codificador de visión tipo transformer con un decodificador de texto autorregresivo. En este caso, las etiquetas del repositorio indican soporte de CTC, de modo que el reconocimiento se resuelve con una salida alineable a nivel de carácter mediante *Connectionist Temporal Classification*, lo que evita la necesidad de un módulo de detección o segmentación previo para la transcripción de la línea de texto.

El entrenamiento parte de cero (*scratch*) sobre el *split* de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que componen el conjunto de validación. La política de aumentación aplicada es `elastic3` y la semilla es 42, parámetros que identifican el experimento dentro del estudio *htr-metrics-transfer*. La model card indica que la evaluación se realizó con decodificación greedy y sin modelo de lenguaje, y remite a un archivo `results.json` para el detalle completo de las métricas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de líneas de texto.
- Decodificación CTC con alineamiento a nivel de carácter, sin necesidad de segmentación previa.
- Trabajo en modo greedy, sin integración de modelo de lenguaje en la configuración evaluada.
- Capacidad multilingüe: no disponible; la model card solo declara hebreo.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi paso: no disponible (no es un modelo de lenguaje generativo general ni un asistente).
- Capacidades de visión, audio o *thinking mode* más allá de la entrada de imagen para HTR: no disponible.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: transcripción automática de líneas escaneadas de documentos históricos o administrativos, aprovechando la decodificación CTC para obtener texto por carácter.
- Línea base de investigación en HTR: comparación reproducible del efecto de la aumentación `elastic3` frente a otras políticas dentro del estudio *htr-metrics-transfer*, gracias a la semilla fija y al identificador de experimento.
- Etiquetado asistido de corpus manuscritos: generación de transcripciones preliminares que después se corrigen manualmente, útil para construir datasets de entrenamiento de mayor tamaño.
- Evaluación de transferencia de métricas: uso del checkpoint para medir cómo se transfieren las métricas de CER y WER entre conjuntos de escritores distintos.
- Análisis de robustez ante aumento de datos: comparación entre experimentos con distintas políticas de aumentación y semillas para cuantificar la varianza del entrenamiento.
- Búsqueda y digitalización por lotes en pipelines de archivo: integración en un flujo de procesamiento de imágenes que devuelva transcripciones por línea para posterior indexación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles en la model card son las métricas sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,2153 | HHD Option-B test, greedy, sin LM |
| WER | 0,7411 | HHD Option-B test, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (comparativas con MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor remite a `results.json` dentro del repositorio para el detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 22,4 millones de parámetros, una carga en fp32 ocupa aproximadamente 90 MB de pesos, por lo que la inferencia cabe con holgura en cualquier GPU orientada a consumo y, según la resolución de imagen, también en CPU.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU moderna con al menos 2-4 GB de VRAM sería suficiente en la práctica, aunque el autor no publica configuraciones de referencia.
- Cabe en tarjeta gráfica de consumo: sí, por el tamaño del repositorio (0,1 GB) y el recuento de parámetros; no se especifica qué modelos concretos (RTX 4090, etc.) han sido validados.
- Opciones de despliegue: no disponible. Al publicarse en `safetensors` sin pipeline declarado en el Hub, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratch-elastic3-s42` | 22,4 M | no disponible | 0,2153 (HHD Option-B, greedy, sin LM) | cc-by-nc-sa-4.0 | Hugging Face (repo de 0,1 GB) |
| Alternativas TrOCR para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints del estudio *htr-metrics-transfer* | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la única referencia del estudio es el propio checkpoint frente a otras políticas de aumentación y semillas no detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrenó sobre un conjunto de escritores concreto (`hhd-optionb-split`), lo que puede limitar la generalización a otros estilos de escritura.
- Riesgo de alucinación: en el contexto de HTR, existe riesgo de transcripciones erróneas o incoherentes, especialmente con WER de 0,7411, que indica una tasa alta de errores a nivel de palabra.
- Limitaciones de contexto o idioma: solo hebreo (`he`); no se declara soporte multilingüe. No hay datos sobre el tamaño de contexto de la decodificación.
- Restricciones de licencia: `cc-by-nc-sa-4.0` impide el uso comercial y obliga a compartir derivados bajo la misma licencia (ShareAlike); cualquier despliegue en producción comercial requiere revisión legal o permiso del autor.
- Caveats para producción: el modelo no tiene pipeline declarado en el Hub ni métricas reproducidas de latencia; el resultado publicado se obtuvo con decodificación greedy y sin modelo de lenguaje, de modo que la integración de un LM cambiaría la configuración y podría variar el rendimiento. El repositorio tiene 0 descargas y 0 *likes*, por lo que no hay evidencia de uso en producción.
- Estado del arte: los valores CER 0,2153 y WER 0,7411 corresponden a una línea base experimental y no deben tratarse como rendimiento optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-elastic3-s42
- Dataset referenciado en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split (según la denominación `cyttic/hhd-optionb-split`)
- Detalle de resultados: `results.json` en el repositorio del modelo (no se proporciona URL directa)
