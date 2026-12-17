# DenisNikrl/Feryone-acceptance-307m

## Resumen

Feryone-acceptance-307m es un modelo de clasificación de texto y toma de decisiones estructuradas desarrollado por DenisNikrl, afinado a partir del modelo base multilingüe `intfloat/multilingual-e5-base`. Su propósito es evaluar registros de texto o JSON frente a criterios suministrados y devolver una decisión estructurada: seleccionar una etiqueta (`choice`), puntuar un caso en una escala ordenada (`score`) o estimar la probabilidad de una respuesta afirmativa (`noul`). Está orientado a tareas de enrutamiento de soporte, cumplimiento de reglas de política y evaluación de escalas de valoración.

La versión publicada, denominada System One 307M v3, incorpora pesos ternarios al estilo BitNet b1.58 (`-1`, `0`, `+1`) empaquetados a 1,5854 bits por parámetro, lo que reduce el checkpoint a 67,4 MiB para 306.786.560 parámetros. El modelo es bilingüe inglés-ruso y se distribuye bajo licencia Apache 2.0. Su relevancia radica en ofrecer inferencia en CPU con latencias medianas de unos 91 ms en un Xeon E5-1650 v4, lo que lo hace adecuado para decisiones de baja latencia en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `intfloat/multilingual-e5-base`, con pesos ternarios BitNet b1.58 |
| Parámetros totales | 306.786.560 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria BitNet b1.58 (`-1`, `0`, `+1`) empaquetada a 1,5854 bits por parámetro; el loader de PyTorch expande a FP32 para inferencia en CPU |
| Idiomas soportados | Inglés y ruso (`en`, `ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propietario `model.b158` (67,4 MiB) con loader PyTorch incluido; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder transformer multilingüe, y se afina para tareas de decisión estructurada. La innovación principal es el uso de pesos ternarios BitNet b1.58, que almacenan cada parámetro en uno de tres valores (`-1`, `0`, `+1`) empaquetados a 1,5854 bits por parámetro. El checkpoint resultante ocupa 67,4 MiB, incluyendo factores de escala y metadatos, y el loader incluido expande los pesos a FP32 para ejecución en CPU.

El afinado se centró en reglas de política, evidencia faltante, límites numéricos y escalas de valoración. La model card menciona que el paquete incluye la atribución de datos de entrenamiento y el aviso MIT del modelo base, pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada.

## Capacidades

- Toma de decisiones estructuradas: selección de etiqueta (`choice`), puntuación en escala ordenada (`score`) y estimación de probabilidad de respuesta afirmativa (`noul`).
- Evaluación de reglas de política y cumplimiento de criterios suministrados en la consulta.
- Enrutamiento de soporte y clasificación de casos.
- Manejo de evidencia faltante y límites numéricos.
- Identificación de entidades técnicas: números, URL, nombres de usuario, teléfonos, direcciones de correo, direcciones IP, identificadores de registro y fechas u horas.
- Procesamiento de entradas en texto plano o registros JSON.
- Bilingüe inglés-ruso.
- Servidor local con API HTTP (`POST /v1/decisions` en `http://127.0.0.1:8770`).
- No se documentan capacidades de generación libre, tool calling, agentes ni visión.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de criterios y devuelve la etiqueta de departamento o categoría (`choice`), con latencia mediana de 91 ms en CPU, adecuado para clasificación en línea.
- Evaluación de cumplimiento de políticas: se le pasan reglas de negocio y un caso en JSON para obtener una decisión de aceptación o rechazo, útil en flujos de aprobación automatizada.
- Puntuación de escalas de valoración: clasifica reseñas o casos en una escala ordenada (`score`), por ejemplo para priorización de incidencias o evaluación de calidad.
- Extracción de entidades técnicas: identifica URL, correos, IP, teléfonos, fechas e identificadores en registros para normalización o auditoría de datos.
- Filtrado previo en pipelines de datos: al ocupar 67,4 MiB y ejecutarse en CPU, puede desplegarse como paso de cribado en servidores sin GPU antes de modelos mayores.
- Validación de formularios y registros JSON: comprueba campos contra criterios numéricos y de presencia de evidencia, detectando límites numéricos y datos faltantes.
- Clasificación bilingüe inglés-ruso: atención a usuarios o registros en ambos idiomas con un único modelo.

## Benchmarks y rendimiento

La model card publica un benchmark compartido de 60 preguntas en inglés y ruso repartidas en seis categorías, comparando cinco modelos:

| Categoría | System One 62M | 307M v1 | 307M v2 | Feryone (307M v3) | Jev 1.13 |
|---|---:|---:|---:|---:|---:|
| Assistant commands | 2/10 | 9/10 | 9/10 | 9/10 | 10/10 |
| Support routing | 5/10 | 9/10 | 10/10 | 10/10 | 10/10 |
| Policy rules | 3/10 | 5/10 | 6/10 | 7/10 | 10/10 |
| Facts and negation | 7/10 | 7/10 | 8/10 | 8/10 | 10/10 |
| Rating scales | 4/10 | 9/10 | 7/10 | 8/10 | 10/10 |
| Technical data | 1/10 | 3/10 | 9/10 | 9/10 | 10/10 |
| Total correct | 22/60 | 42/60 | 49/60 | 51/60 | 60/60 |
| Accuracy | 36,7% | 70,0% | 81,7% | 85,0% | 100% |
| Latencia mediana | 40,0 ms | 91,9 ms | 90,3 ms | 91,0 ms | 958,6 ms |
| Latencia percentil 95 | 58,6 ms | 270,2 ms | 278,3 ms | 278,2 ms | 2.925,6 ms |

La latencia local se midió en un Intel Xeon E5-1650 v4 con seis hilos de CPU e incluye tokenización, inferencia y formateo de respuesta; la latencia de Jev incluye el viaje de red a su API alojada.

Seguimiento específico en reglas de política y escalas de valoración:

| Categoría | 307M v2 | Feryone (307M v3) |
|---|---:|---:|
| Policy rules | 10/20 | 13/20 |
| Rating scales | 11/20 | 17/20 |
| Total correct | 21/40 | 30/40 |

El informe de benchmark incluye resultados held-out, prototipos anteriores y una comparación CPU/GPU separada para 307M v1. El apéndice de test contiene las 100 preguntas, respuestas de referencia, respuestas de los modelos y tiempos.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el checkpoint ocupa 67,4 MiB y se expande a FP32 en memoria durante la ejecución.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU.
- Cabe en cualquier equipo consumer: sí, al ser un modelo de 307M con pesos ternarios de 67,4 MiB.
- Opciones de despliegue: loader PyTorch incluido (`feryone.py`), servidor local con API HTTP (`POST /v1/decisions` en `http://127.0.0.1:8770`) y script `Start-Local-API.cmd` para Windows. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 91,0 ms y percentil 95 de 278,2 ms en Intel Xeon E5-1650 v4 con seis hilos de CPU, incluyendo tokenización, inferencia y formateo. El throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (benchmark de 60 preguntas) | Latencia mediana | Licencia |
|---|---|---|---|---|---|
| Feryone (307M v3) | 306.786.560 | No disponible | 85,0% (51/60) | 91,0 ms (CPU local) | Apache 2.0 |
| 307M v2 | No disponible | No disponible | 81,7% (49/60) | 90,3 ms (CPU local) | No disponible |
| 307M v1 | No disponible | No disponible | 70,0% (42/60) | 91,9 ms (CPU local) | No disponible |
| System One 62M | No disponible | No disponible | 36,7% (22/60) | 40,0 ms (CPU local) | No disponible |
| Jev 1.13 | No disponible | No disponible | 100% (60/60) | 958,6 ms (API remota) | No disponible |

Los modelos comparados pertenecen a la misma familia de evaluación del autor; no se dispone de comparativas con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Las decisiones de reglas pueden variar según la redacción y la ubicación de la evidencia en el JSON.
- La evaluación detectó errores en códigos faltantes, revocaciones, aprobaciones pendientes y límites numéricos.
- Solo soporta inglés y ruso; no se documentan otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar entradas largas.
- El benchmark de referencia consta de 60 preguntas más un seguimiento de 40, con tamaños de muestra reducidos; la precisión del 85% debe interpretarse con cautela.
- El modelo está orientado a decisiones estructuradas y clasificación, no a generación libre de texto.
- La licencia Apache 2.0 permite uso comercial, pero el paquete incluye el aviso MIT del modelo base `intfloat/multilingual-e5-base`, que debe conservarse.
- El formato de pesos es propietario (`model.b158`) y requiere el loader incluido; no hay conversión documentada a GGUF ni safetensors.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica un uso muy limitado y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenisNikrl/Feryone-acceptance-307m
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Esquema técnico: technical-schema.json (referenciado en la model card)
- Informe de benchmark: reports/Benchmark-Report.pdf (referenciado en la model card)
- Casos de test: reports/Test-Cases.pdf (referenciado en la model card)
- Metadatos del checkpoint: checkpoint-metadata.json (referenciado en la model card)
- Checksums: SHA256SUMS.txt (referenciado en la model card)
- Aviso upstream: LICENSE-E5.txt (referenciado en la model card)
- Fuentes de datos de entrenamiento: docs/Data-Sources.md (referenciado en la model card)
