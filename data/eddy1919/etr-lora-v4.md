# Eddy1919/etr-lora-v4

## Resumen
`etr-lora-v4` es un adaptador LoRA desarrollado por Eddy1919 que ajusta la proyección de vocabulario del lado etrusco de un codificador multilingüe basado en XLM-R-base, usando LaBSE como ancla cross-lingual del lado latino y griego. El objetivo es llevar palabras etruscas al mismo espacio semántico de 768 dimensiones que el resto del vocabulario multilingüe, mejorando la recuperación de vecinos semánticos y cognados entre etrusco y latín.

El modelo se entrenó sobre el corpus OpenEtruscan v1 (6.633 inscripciones unificadas y unas 8.905 formas etruscas únicas normalizadas) y se orienta a tareas de detección de cognados y préstamos, alineamiento de teónimos y topónimos latinizados, y exploración de campos semánticos en una lengua antigua de bajos recursos. No es un sistema de traducción mecánica ni un diccionario: devuelve listas ordenadas de candidatos para juicio filológico posterior.

Es relevante porque aborda explícitamente el problema de datos escasos y vocabulario no cubierto en lenguas de bajos recursos, y porque documenta de forma transparente sus límites, incluido el hecho de que el adaptador v4 aún no ha sido evaluado de forma independiente en el benchmark `rosetta-eval-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre XLM-R-base (768 dimensiones), con LaBSE como ancla cross-lingual |
| Parametros totales | No disponible (adaptador LoRA; no se indica rango ni número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Etrusco (ett), latin (la) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento
El sistema es un adaptador LoRA entrenado sobre XLM-R-base, con dimensión oculta de 768, y utiliza LaBSE como ancla cross-lingual en el lado latino/griego. El adaptador se entrenó en Vertex AI (proyecto GCP `openetruscan-rosetta`), y el repositorio del adaptador y el vocabulario etrusco re-embebido (8.905 filas × 768 dimensiones) están documentados en rutas de GCS. El pipeline está orientado a recuperación de vecindad semántica sobre una lengua antigua de bajos recursos, no a equivalencia léxica exacta.

Los datos provienen del corpus OpenEtruscan v1 (DOI Zenodo 10.5281/zenodo.20075836), con 6.633 inscripciones unificadas extraídas principalmente del *Larth Dataset* (Vico & Spanakis 2023; ~71% de las filas) y de las extracciones del *Corpus Inscriptionum Etruscarum* Vol. I (~29%). Tras la normalización de divisores se obtienen unas 8.905 formas etruscas únicas. En el entrenamiento solo se utilizan transcripciones crudas; las equivalencias filológicas de Bonfante & Bonfante (2002), Wallace (2008) y Pallottino (1968) se reservan para la evaluación en `rosetta-eval-v1`. La model card indica que no se ha publicado aún la evaluación del adaptador v4 y que los números existentes corresponden únicamente a la línea base LaBSE.

## Capacidades
- Codificación de texto en espacio semántico de 768 dimensiones compatible con `sentence-transformers`.
- Detección de cognados y préstamos entre etrusco y latín o griego (por ejemplo, `histrio`, `popa`, `subulo`, `satura`).
- Alineamiento de teónimos y topónimos latinizados (por ejemplo, `menrva→minerva`, `hercle→hercules`, `fanu→fanum`), con resultados orientativos.
- Exploración de campos semánticos dentro del etrusco, devolviendo vecinos latinos relacionados aunque el lema exacto no coincida.
- Búsqueda de vecinos más cercanos multilingüe, con una capa de almacenamiento y API diseñada para admitir otras lenguas antiguas en el futuro (fenicio, falisco, osco), aunque actualmente solo hay corpus etrusco ingestado.
- No soporta tool calling ni function calling, agentes, visión o audio; no hay modo "thinking" ni etiquetas think en la model card.

## Casos de uso
- Detección de préstamos etruscos al latín: consultar palabras etruscas concretas (como `histrio` o `satura`) para obtener vecinos latinos ordenados y filtrar candidatos a préstamo con criterio filológico.
- Alineamiento de nombres de dioses y lugares: consultar formas latinizadas de teónimos y topónimos para recuperar posibles correspondencias etruscas y priorizar la revisión manual.
- Exploración de campos semánticos en inscripciones: introducir una palabra etrusca y revisar los vecinos latinos devueltos para identificar familias semánticas en corpus fragmentarios.
- Apoyo a tareas de epigrafía asistida: combinar las listas de candidatos del modelo con fuentes primarias y diccionarios filológicos para acelerar el cotejo manual.
- Validación de hipótesis filológicas: usar el ranking de vecinos como señal adicional frente a correspondencias propuestas en la literatura, sabiendo que el modelo no resuelve equivalencias léxicas no observadas en el entrenamiento.
- Integración en un sistema de búsqueda y navegación sobre el corpus OpenEtruscan: desplegar el encoder mediante la API de investigación local (`src/openetruscan/api`) y servir consultas de vecindad semántica con el `embedder` configurado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios de `etr-lora-v4` en la información disponible. La model card indica explícitamente que el adaptador v4 aún no ha sido evaluado y que los números de `rosetta-eval-v1` corresponden a la línea base LaBSE, no al adaptador. Menciona de forma cualitativa un campo de teónimos con precisión@10 aproximada de 0,33 sobre n=3, calificado como indicativo y no fiable.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; el adaptador se apoya en XLM-R-base/LaBSE de 768 dimensiones y el tamaño del repo figura como 0.0 GB.
- GPU recomendadas: no especificadas por el autor.
- Cabe en GPU de consumo: no confirmado en la información disponible (depende del modelo base XLM-R-base/LABSE sobre el que se aplica el adaptador).
- Opciones de despliegue: `sentence-transformers` en Python y una API de investigación local (`src/openetruscan/api`). El endpoint alojado `api.openetruscan.com` está retirado y la API pública actual no expone la recuperación Rosetta.
- Latencia y throughput: no disponibles.
- Nota: la model card advierte de que el valor `embedder=xlmr-lora-v4` se acepta pero todavía no es funcional y devuelve resultados de LaBSE (pendiente de la tarea T2.3).

## Comparativa con modelos similares
No se han identificado modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| etr-lora-v4 | No disponible (LoRA sobre XLM-R-base) | No disponible | No evaluado (v4 pendiente) | apache-2.0 | Hugging Face y API local |
| LaBSE (línea base) | No indicado en la información | No disponible | Único con resultados en `rosetta-eval-v1` | No disponible en la información | Disponible como `sentence-transformers/LaBSE` |
| XLM-R-base | No indicado en la información | No disponible | No disponible | No disponible en la información | No indicada en la información |

## Limitaciones y advertencias
- El adaptador v4 no está evaluado de forma independiente; los datos de `rosetta-eval-v1` son de LaBSE, no del adaptador. No se deben citar como rendimiento de `etr-lora-v4`.
- El modelo no realiza traducción mecánica etrusco→latín entre formas superficiales no relacionadas (por ejemplo, `clan→filius`, `puia→uxor`, `lautn→familia`); ese tipo de señal no está en el corpus de entrenamiento.
- No sirve para descifrar palabras etruscas desconocidas: los resultados top-k son vecinos ortográficos y semánticos, no equivalencias semánticas autorizadas.
- No es un diccionario; la salida es una lista corta ordenada para juicio filológico humano.
- Los resultados de alineamiento de teónimos se califican como sugerentes y no fiables (precisión@10 ≈ 0,33, n=3).
- El valor `embedder=xlmr-lora-v4` en la API local acepta la petición pero devuelve resultados de LaBSE hasta que se complete la tarea T2.3.
- El endpoint alojado `api.openetruscan.com` está retirado y la API pública actual no expone la recuperación Rosetta.
- Cobertura idiomática limitada a etrusco y latín; no hay corpus ingestado de otras lenguas antiguas todavía.
- Licencia Apache 2.0: no se describen restricciones específicas adicionales en la información disponible, aunque conviene verificar la procedencia del corpus subyacente (Larth Dataset, CIE) antes de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Eddy1919/etr-lora-v4
- Corpus OpenEtruscan v1 (Zenodo): https://doi.org/10.5281/zenodo.20075836
- Repositorio en GitHub: https://github.com/Eddy1919/openEtruscan
- Bibliografía del proyecto: https://github.com/Eddy1919/openEtruscan/blob/main/research/BIBLIOGRAPHY.md
- Hallazgos de investigación: https://github.com/Eddy1919/openEtruscan/blob/main/research/FINDINGS.md
- Modelo base: https://huggingface.co/sentence-transformers/LaBSE
