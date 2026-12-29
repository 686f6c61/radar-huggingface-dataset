# 1bit-MONSTER/Llama-3.3-70B-Instruct-GGUF

## Resumen

Este repositorio es un mirror de la cuantización GGUF Q4_K_M de Llama-3.3-70B-Instruct, re-alojado sin modificaciones respecto a la versión publicada por bartowski en su commit `b6c5c9f176f3279204034e1d16d393105e95cb88`. El modelo base, `meta-llama/Llama-3.3-70B-Instruct`, es un transformer denso de 70.553.706.560 parámetros (unos 70,5 B) desarrollado por Meta, orientado a instrucciones y conversación.

El interés del repositorio no está en el modelo en sí (que es el mismo que el original), sino en la publicación de mediciones de rendimiento con el motor 1bit en hardware AMD Strix Halo (Ryzen AI MAX+ 395 con GPU Radeon 8060S y NPU XDNA 2), lo que da una referencia práctica para quien quiera ejecutar un 70B cuantizado a Q4_K_M en una plataforma de memoria unificada.

El tamaño del repositorio es de 42,5 GB y contiene un único archivo GGUF de 39,6 GiB. No se especifican ni longitud de contexto ni idiomas soportados en la información disponible del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama-3.3-70B-Instruct); no se detalla en la información proporcionada |
| Parametros totales | 70.553.706.560 (~70,5 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF), generada por bartowski; el repo solo re-aloja esa cuantización |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | GGUF (`Llama-3.3-70B-Instruct-Q4_K_M.gguf`, 39,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 70,5 B parámetros de la familia Llama 3.3 de Meta. La cuantización Q4_K_M aplica cuantización de 4 bits con esquema K (bloques mixtos), reduciendo los pesos a un archivo GGUF de 39,6 GiB. El autor del repo indica usar `imatrix` como etiqueta, lo que apunta a cuantización con matriz de importancia, aunque el README no da detalles del proceso de cuantización más allá de atribuirlo a bartowski.

No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, procesos de RLHF/DPO ni innovaciones técnicas del modelo base en la información disponible. El autor declara explícitamente que no ha cuantizado, convertido ni reescrito la model card original: re-aloja los bytes de bartowski sin cambios.

## Capacidades

- Generación de texto y conversación instruccional (modelo `-Instruct`, pipeline conversacional según las etiquetas del Hub).
- El repo no documenta capacidades adicionales (razonamiento, código, matemáticas, tool calling o agentes) en la información proporcionada.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Soporte multilingüe: no disponible en la información proporcionada.
- El README menciona ejecución con el motor 1bit en la ruta HRX GPU (llama.cpp GGUF) sobre Strix Halo.

## Casos de uso

- Ejecución local de un 70B en memoria unificada: con 39,6 GiB de peso en Q4_K_M y ~40 GiB de memoria residente, el modelo cabe en un sistema AMD Strix Halo (Ryzen AI MAX+ 395) y permite inferencia offline sin GPU discreta de gama alta.
- Prototipado de asistentes conversacionales en local: el formato Instruct permite conversación multi-turno, aunque la longitud de contexto no está documentada en este repo y habría que consultarla en la model card del modelo base.
- Evaluación comparativa de motores de inferencia: los datos medidos (pp512: 88 tok/s, tg128: 4,6 tok/s en Vulkan) sirven como referencia para comparar el motor 1bit con llama.cpp estándar en la misma plataforma.
- Despliegue en entornos con restricción de red o datos: al ser un GGUF autocontenido y re-alojado, puede descargarse y ejecutarse sin depender del Hub de Meta ni de conversiones adicionales.
- Integración vía API compatible con endpoints: la etiqueta `endpoints_compatible` sugiere uso tras un servidor de inferencia tipo OpenAI-compatible, útil para sustituir un endpoint remoto por uno local.
- Reproducibilidad de cuantizaciones: al re-alojar los bytes exactos de bartowski con el commit de referencia, sirve para auditar o fijar una versión concreta de la cuantización Q4_K_M en pipelines internos.

## Benchmarks y rendimiento

| Metrica | Valor | Plataforma | Notas |
|---|---|---|---|
| pp512 | 88 tok/s | Strix Halo, backend Vulkan | Medido en 2026-09 con el motor 1bit |
| tg128 | 4,6 tok/s | Strix Halo, backend Vulkan | Medido en 2026-09 con el motor 1bit |
| Memoria residente | ~40 GiB | Strix Halo | Requisito indicado por el autor |

El autor advierte que el backend Vulkan fue eliminado del motor y que las mediciones con la ruta HRX GPU están pendientes de repetirse. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: ~40 GiB de memoria residente para el archivo Q4_K_M de 39,6 GiB.
- GPU recomendadas: el autor solo documenta AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S, NPU XDNA 2). No hay datos para A100, H100 ni RTX 4090 en la información proporcionada.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos (RTX 4090 incluida) por el tamaño del archivo; encaja en plataformas de memoria unificada de 64 GB o más.
- Despliegue: motor 1bit (`1bit serve -m Llama-3.3-70B-Instruct-Q4_K_M.gguf --device hrx`), ruta llama.cpp GGUF. Al ser un GGUF estándar, es compatible con el ecosistema llama.cpp aunque el repo no lo documente explícitamente para otras herramientas.
- Latencia y throughput: 88 tok/s de prompt processing (pp512) y 4,6 tok/s de generación (tg128) en Strix Halo con Vulkan; el autor lo describe como el modelo denso más grande de su colección, "usable pero el más lento".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Llama-3.3-70B-Instruct Q4_K_M, mirror) | 70,5 B | No disponible | 88 tok/s pp512, 4,6 tok/s tg128 (Strix Halo, Vulkan) | Llama 3.3 Community License | Hugging Face, 811 descargas |
| bartowski/Llama-3.3-70B-Instruct-GGUF (origen) | 70,5 B | No disponible en esta ficha | No documentado aquí | Llama 3.3 Community License | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct (base) | 70,5 B | No disponible en esta ficha | No documentado aquí | Llama 3.3 Community License | Hugging Face |

No se dispone de datos de modelos alternativos de la misma categoría (otros 70B cuantizados) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Licencia: Llama 3.3 Community License obliga a la atribución "Built with Llama" y exige una licencia separada si el producto o servicio supera los 700 millones de usuarios activos mensuales. Además aplica la Acceptable Use Policy de Meta, que no se incluye en el repo.
- Este repositorio no es un modelo nuevo ni una cuantización propia: es un mirror de bartowski, por lo que no añade mejoras sobre el GGUF original.
- Rendimiento de generación bajo: 4,6 tok/s en Strix Halo limita su uso interactivo en tiempo real; es adecuado para tareas batch o entornos donde la privacidad y el hardware disponible pesan más que la velocidad.
- Las mediciones publicadas se hicieron con un backend (Vulkan) que el autor ya ha retirado; las cifras con la ruta HRX GPU no estaban actualizadas en el momento de la model card.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto en la información proporcionada; para uso en producción conviene consultar la model card del modelo base de Meta.
- Riesgo de alucinación y sesgos: inherentes al modelo base; no hay evaluación específica en este repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.3-70B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Cuantización original de bartowski: https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF (commit `b6c5c9f176f3279204034e1d16d393105e95cb88`)
- Licencia Llama 3.3: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE
- Acceptable Use Policy de Meta: https://www.llama.com/llama3-3/use-policy/
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
