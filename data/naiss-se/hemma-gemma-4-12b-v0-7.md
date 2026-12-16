# naiss-se/hemma-gemma-4-12b-v0.7

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.7` es un ajuste fino (post-entrenamiento) del modelo Gemma-4-12B de Google, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) para mejorar el rendimiento en sueco. La versión 0.7 continúa directamente desde `hemma-gemma-4-12b-v0.6` y aplica 600 pasos de GRPO directo con KL ultrabajo (`KL = 0.00062`, `lr = 1.0e-6`) sobre más de 250 entornos de RL verificables en sueco, incluyendo estadísticas oficiales de Kolada API v3 y SCB PxWebAPI 2.0.

El modelo tiene 11.959.730.224 parámetros (aproximadamente 12B) y se distribuye en formato safetensors bajo la librería `transformers`, con una arquitectura de tipo `gemma4_unified` que soporta entrada de imagen y texto (`image-text-to-text`). El repositorio ocupa 24,0 GB.

Su relevancia radica en ser un modelo especializado en sueco con entrenamiento por refuerzo verificable (RLVR) sobre datos públicos suecos, alcanzando una media de 57,46 en las 27 tareas de EuroEval Swedish y un 85,0% (51/60) en tareas de datos abiertos suecos con cero fuga de datos. Está mantenido por NAISS y entrenado en el supercomputador Berzelius (Linköping University).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, image-text-to-text) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (según el ejemplo de servicio con vLLM `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el ejemplo de servicio usa `bfloat16`) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma4_unified` de Google, un transformer multimodal que acepta entrada de imagen y texto (`image-text-to-text`). El checkpoint parte de `naiss-se/hemma-gemma-4-12b-v0.6`, que a su vez aplicó un Delta SFT con 30% de replay (cero regresión) seguido de 300 pasos de GRPO sobre `v0.5`.

La etapa específica de la versión 0.7 consiste en 600 pasos de Direct GRPO con `r=16`, `lr=1.0e-6` y `KL = 0.00062`, ejecutados en 10 horas y 00 minutos sobre Berzelius H200. El conjunto de RL verificable comprende 7.573 tareas suecas en más de 250 entornos (`naiss-se/svenska-rl`), entornos de agencias y oficinas suecas, RAG anclado a documentos reales y estadísticas oficiales de Kolada v3 y SCB PxWebAPI 2.0. Se excluyen estrictamente EuroEval, `COURTS` y `JO`. Los datos de post-entrenamiento son de licencia abierta o de dominio público sueco (CC0 / PSI); se excluyen libros con derechos de autor, sentencias judiciales suecas (`COURTS`), decisiones del JO (`jo_tillsyn`) y todos los conjuntos de evaluación EuroEval / MTEB.

## Capacidades

- Generación de texto y conversación multi-turno en sueco e inglés.
- Razonamiento y resolución de problemas verificables (GRPO/RLVR sobre entornos programáticos).
- Capacidad multimodal de entrada imagen-texto (`image-text-to-text`).
- RAG anclado a documentos reales (contextos de `swedish-dynaword`).
- Consulta y razonamiento sobre estadísticas oficiales suecas (Kolada API v3 y SCB PxWebAPI 2.0).
- Evaluaciones de conocimiento sueco (`swedish-facts`), gramática, lectura/NLI, clínica y médica, sector público y derecho, y seguridad en sueco.
- Soporte de etiquetas think mencionado en la model card (el servicio con vLLM debe hacerse sin `--reasoning-parser gemma4`; el modo estándar no-reasoning alcanza los resultados reportados).
- Compatible con endpoints (`endpoints_compatible`).

## Casos de uso

- Atención al público en sueco: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 16384 tokens, adecuado para consultas sobre trámites y servicios públicos suecos gracias a su entrenamiento en entornos de agencias y oficinas suecas.
- Consultas sobre estadísticas oficiales: integrado con Kolada API v3 y SCB PxWebAPI 2.0, permite responder preguntas sobre datos municipales y nacionales suecos con respuestas verificadas por Python (85,0% en el conjunto de test held-out de 60 tareas).
- RAG sobre documentos públicos suecos: su entrenamiento con contextos reales de `swedish-dynaword` lo hace adecuado para sistemas de recuperación aumentada sobre corpus de dominio público en sueco.
- Evaluación de conocimiento y gramática sueca: útil en herramientas educativas o de corrección lingüística, con 100% en las pruebas de gramática sueca de `sv-eval quick`.
- Procesamiento de documentos con imagen: al soportar entrada imagen-texto, puede emplearse en tareas de extracción o descripción de contenido visual acompañado de texto en sueco.
- Investigación en RLVR y post-entrenamiento: como checkpoint intermedio de una cadena documentada (v0.5 → v0.6 → v0.7), sirve de referencia para estudiar GRPO de bajo KL sobre datos públicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (EuroEval Swedish, 27 tareas):

| Metrica / Tarea | v0.5 | v0.6 | v0.7 | Delta (v0.7 vs v0.6) |
|---|---:|---:|---:|---:|
| Media EuroEval SV (27 tareas) | 57.21 | 57.43 | 57.46 | +0.03 (+0.25 vs v0.5) |
| `valeu-sv` (0-shot) | — | 28.98 | 33.59 | +4.61 |
| `winogrande-sv` (0-shot) | — | 38.62 | 40.26 | +1.64 |
| `zebra-puzzles-easy-sv` (0-shot) | — | 77.38 | 78.48 | +1.10 |
| `swedish-facts` (0-shot) | 25.82 | 26.67 | 27.01 | +0.34 |
| `multi-ifeval-sv` (0-shot) | 85.60 | 87.87 | 87.23 | -0.64 |
| `ragtruth-sv` alucinación ↓ | 0.64% | 0.44% | 0.60% | +0.16% |

Evaluaciones adicionales:

- `sv-eval quick` (30 sondas deterministas en 10 pilares suecos): 24/30 (80,0%), con 100% en gramática sueca, lectura/NLI, clínica y médica, sector público y derecho, RAG de tablas anclado y seguridad sueca.
- `naiss-se/sv-open-data-rl` v2 test held-out (60 tareas Kolada v3 + SCB PxWebAPI 2.0 con cero fuga): 51/60 (85,0%) en 102,3 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11.959.730.224 parámetros en bfloat16 (2 bytes/parámetro) se requieren aproximadamente 24 GB solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: el entrenamiento se realizó en H200 (Berzelius). Para inferencia en bfloat16 se necesita al menos una GPU con ~24 GB o más (por ejemplo A100 40/80 GB, H100, H200).
- Cabe en GPU de consumo: no disponible de forma confirmada; en bfloat16 completo no cabe en GPUs de consumo típicas (24 GB es el límite exacto de pesos sin margen para KV cache). No se documentan cuantizaciones alternativas.
- Opciones de despliegue: vLLM (ejemplo oficial con `--dtype bfloat16 --max-model-len 16384`), `transformers`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el test de 60 tareas se completó en 102,3 s, pero no se detalla la configuración de hardware para esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/hemma-gemma-4-12b-v0.7` | ~12B | 16384 (según ejemplo vLLM) | EuroEval SV mean 57.46; sv-open-data 85.0% | gemma | Hugging Face |
| `naiss-se/hemma-gemma-4-12b-v0.6` | ~12B | no disponible | EuroEval SV mean 57.43 | gemma | Hugging Face |
| `naiss-se/hemma-gemma-4-12b-v0.5` | ~12B | no disponible | EuroEval SV mean 57.21 | gemma | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, Gemma-4-12B base) en la información proporcionada; por tanto, la comparativa se limita a la cadena de versiones del propio proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: la métrica `ragtruth-sv` reporta 0.60% de alucinación en v0.7 (frente a 0.44% en v0.6), lo que supone un ligero aumento de 0.16 puntos respecto a la versión anterior.
- Limitaciones de contexto o idioma: el modelo está especializado en sueco e inglés; el contexto de servicio documentado es de 16384 tokens. No se garantiza buen rendimiento en otros idiomas.
- Restricciones de licencia: licencia `gemma`, que impone condiciones de uso comercial y restricciones propias de la familia Gemma de Google; es necesario revisar los términos antes de uso comercial.
- Caveats para producción: el servicio con vLLM debe realizarse sin `--reasoning-parser gemma4` para obtener los resultados reportados; el modo estándar no-reasoning es el que alcanza la media de 57.46. El modelo se entrenó excluyendo EuroEval, `COURTS` y `JO`, por lo que su rendimiento en dominios judiciales suecos no está validado. Las cuantizaciones disponibles no están documentadas, lo que limita el despliegue en hardware de menor VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Modelo base (v0.6): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Dataset de RL sueco: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de datos abiertos suecos: https://huggingface.co/datasets/naiss-se/sv-open-data-rl
- Dataset `swedish-dynaword`: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Panel de ejecuciones en vivo: https://learn.renaissancelabs.eu/runs/
- Organización NAISS: https://huggingface.co/naiss-se
