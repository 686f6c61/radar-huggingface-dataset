# cun-research/CunSeg

## Resumen

CunSeg es un modelo ligero de segmentación de palabras en vietnamita desarrollado por cun-research. Su tarea es dividir texto vietnamita en unidades léxicas (sílabas agrupadas en palabras), un paso previo habitual en pipelines de NLP para vietnamita. Se distribuye como modelo ONNX cuantizado en INT8, pensado para inferencia en CPU y dispositivos edge mediante ONNX Runtime.

La arquitectura es una red convolucional temporal (TCN) que opera sobre sílabas y caracteres, con 6 bloques de convolución dilatada y etiquetado B/I. Se ha destilado a partir de RDRsegmenter (licencia Apache-2.0) y se acompaña de un motor nativo basado en reglas que replica el comportamiento de RDRsegmenter. El modelo principal tiene 1.824.890 parámetros y existe una variante compacta de 821.370 parámetros.

Su relevancia radica en ofrecer una alternativa de código abierto, rápida y de bajo consumo de memoria (130 MB de RSS pico, arranque en frío de 0,26 s) frente a VnCoreNLP o RDRsegmenter en Java, con una F1 reportada de 0,9934 en el conjunto de evaluación del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (red convolucional temporal) con 6 bloques de convolución dilatada sobre sílabas y caracteres, etiquetado B/I |
| Parametros totales | 1.824.890 (perfil principal); 821.370 (perfil compacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 sílabas por fragmento (chunk máximo) |
| Tipos de cuantizacion | FP32 (model.onnx) e INT8 (cun-seg.onnx, cun-seg-compact.onnx) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); motor nativo rule-based en binario `cun-seg.bin` |

## Arquitectura y entrenamiento

CunSeg es un modelo de clasificación de tokens basado en una TCN con 6 bloques de convolución dilatada que procesa entradas a nivel de sílaba y carácter, asignando etiquetas B/I para delimitar palabras. Se destiló a partir de RDRsegmenter (Apache-2.0): como no había JDK disponible en el entorno de investigación, las etiquetas del profesor se generaron mediante un port nativo que, según el autor, coincidió con la implementación Java en 193.946 de 193.946 frases medidas.

Los datos de entrenamiento combinan datos plateados etiquetados por el profesor con frases oro verificadas manualmente. Antes de cada ejecución se comprueba que los conjuntos de test congelados no se solapen con los datos de entrenamiento. El autor advierte que el conjunto oro manual se repitió durante el entrenamiento y por tanto no se usa como métrica independiente.

## Capacidades

- Segmentación de palabras en vietnamita con etiquetado B/I a nivel de sílaba.
- Ejecución offline en CPU y dispositivos edge mediante ONNX Runtime.
- Motor nativo basado en reglas compatible con RDRsegmenter, exacto por construcción frente al profesor en los corpus medidos.
- Perfil neuronal destilado con F1 más alta que el profesor en el conjunto oro manual original.
- Variante compacta (821.370 parámetros, 0,86 MB en INT8) para entornos con restricciones severas de memoria.
- Procesamiento por fragmentos de hasta 512 sílabas.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio.

## Casos de uso

- Preprocesado de pipelines de NLP en vietnamita: CunSeg se sitúa como primer paso antes de POS tagging, NER o análisis sintáctico, sustituyendo a VnCoreNLP o RDRsegmenter con un arranque en frío de 0,26 s frente a 20,92 s de VnCoreNLP.
- Procesamiento en dispositivos edge o móviles: el perfil INT8 de 1,88 MB y 130 MB de RSS pico permite ejecutar segmentación en entornos con poca memoria y sin GPU.
- Servicios de búsqueda y recuperación de información en vietnamita: la segmentación correcta de consultas y documentos mejora la coincidencia de términos en índices invertidos y motores de búsqueda.
- Análisis de texto a gran escala en servidores CPU: con 0,929 ms por frase en caliente, el modelo puede procesar corpus masivos sin necesidad de aceleradores.
- Sistemas de moderación y clasificación de contenido: como paso previo a modelos de clasificación de texto que requieren tokenización a nivel de palabra en vietnamita.
- Integración en aplicaciones de escritorio o CLI: el paquete Python del repositorio GitHub es opcional y el modelo puede cargarse directamente con ONNX Runtime, facilitando su inclusión en herramientas locales.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Segmentación de palabras en vietnamita | Cún Research held-out benchmarks (custom) | F1 | 0,9934 |

Tabla de artefactos publicada en la model card:

| Artefacto | Tamano | Silver word F1 | Hard lower exact | Hard lower F1 |
|---|---:|---:|---:|---:|
| `cun-seg.bin` (nativo, compatible RDR) | 170 KB | equivalente al profesor | — | — |
| `model.onnx` (FP32) | 7,32 MB | 0,9975 | 0,770 | 0,9934 |
| `cun-seg.onnx` (INT8, recomendado) | 1,88 MB | 0,9974 | 0,770 | 0,9934 |
| `cun-seg-compact.onnx` (INT8) | 0,86 MB | 0,9970 | 0,705 | 0,9913 |

Comparativa con VnCoreNLP y RDRsegmenter (conjunto oro manual original de 63 frases):

| Backend | Gold word F1 | Gold exact | Warm ms/frase | Cold start | Peak RSS |
|---|---:|---:|---:|---:|---:|
| VnCoreNLP (Java, referencia GPL) | 0,8422 | 0,4127 | 0,254 | 20,92 s | 201 MB |
| RDRsegmenter Java (profesor Apache) | 0,8422 | 0,4127 | 0,421 | — | — |
| CunSeg nativo (port RDR) | 0,8422 | 0,4127 | — | — | — |
| CunSeg v1.0.0 neuronal (INT8) | 0,8524 | 0,4286 | 0,929 | 0,26 s | 130 MB |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en cualquier CPU consumer y en dispositivos edge: el perfil INT8 ocupa 1,88 MB en disco y 130 MB de RSS pico.
- Opciones de despliegue: ONNX Runtime (librería principal), paquete Python `cunseg` del repositorio GitHub (opcional) y motor nativo rule-based incluido en el repositorio.
- Latencia y throughput: 0,929 ms por frase en caliente (INT8), arranque en frío de 0,26 s y pico de RSS de 130 MB según la comparativa del autor.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Licencia | Arranque en frío | Peak RSS | Gold F1 (63 frases) |
|---|---|---|---:|---:|---:|---:|
| CunSeg v1.0.0 neuronal (INT8) | TCN destilada, ONNX | 1,88 MB | Apache-2.0 | 0,26 s | 130 MB | 0,8524 |
| CunSeg compacto (INT8) | TCN destilada, ONNX | 0,86 MB | Apache-2.0 | no disponible | no disponible | no disponible |
| RDRsegmenter (Java) | Basado en reglas | no disponible | Apache-2.0 | no disponible | no disponible | 0,8422 |
| VnCoreNLP (Java) | Basado en reglas | no disponible | GPL | 20,92 s | 201 MB | 0,8422 |

CunSeg neuronal supera ligeramente a RDRsegmenter y VnCoreNLP en el conjunto oro original (0,8524 frente a 0,8422 de F1) con un arranque en frío dos órdenes de magnitud menor y menor consumo de memoria. El motor nativo de CunSeg replica exactamente a RDRsegmenter por construcción.

## Limitaciones y advertencias

- El motor neuronal no es bit-exacto respecto al profesor RDRsegmenter; puede diferir en casos concretos.
- Errores documentados en palabras fuera de vocabulario (OOV), nombres propios raros y contextos específicos.
- El motor nativo basado en reglas solo está disponible en Python.
- Límite de fragmento de 512 sílabas; los textos más largos deben trocearse.
- No corrige errores ortográficos automáticamente.
- Solo soporta vietnamita; no es multilingüe.
- El conjunto oro manual se repitió durante el entrenamiento, por lo que las métricas actuales sobre ese conjunto no son independientes.
- La métrica F1 de 0,9934 del model-index está marcada como no verificada por el autor.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE`, `NOTICE.md` y `MODEL_LICENSE.md` del repositorio.
- El modelo se publicó con 185 descargas y 0 likes en el momento de la consulta; es un proyecto de investigación con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunSeg
- Repositorio GitHub: https://github.com/cun-research/CunSeg
- Contrato ONNX: `docs/ONNX_CONTRACT.md` dentro del repositorio GitHub
- RDRsegmenter (profesor, Apache-2.0): no se proporciona enlace directo en la información disponible
- VnCoreNLP (referencia GPL): no se proporciona enlace directo en la información disponible
