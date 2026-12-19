# mradermacher/L2-7b-Hermes-dolphin-GGUF

## Resumen

L2-7b-Hermes-dolphin-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo base Lazycuber/L2-7b-Hermes-dolphin, publicado por el usuario mradermacher el 28 de diciembre de 2024. El modelo original es un ajuste fino de 7.000 millones de parametros orientado a instrucciones en ingles, derivado del ecosistema Llama 2 (la nomenclatura "L2" y el prefijo "Hermes" apuntan a una mezcla de fine-tunes sobre Llama 2 7B, aunque la model card no lo confirma explicitamente). El repositorio proporciona 12 variantes cuantizadas estaticas en GGUF, desde Q2_K (2,6 GB) hasta f16 (13,6 GB), pensadas para ejecucion local en CPU, GPU consumer y entornos con memoria limitada.

La relevancia de este repositorio es practica: permite desplegar un modelo de 7B en hardware modesto mediante llama.cpp, Ollama o LM Studio sin necesidad de GPUs de datacenter. El modelo base cuenta con 6.738.415.616 parametros segun los metadatos del Hub, y el repositorio completo ocupa 59,6 GB por acumulacion de todas las variantes. No se dispone de informacion sobre licencia, contexto, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer decoder-only basado en Llama 2, sin confirmar) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del modelo base en formato Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la model card proporcionada. El repositorio es una coleccion de cuantizaciones estaticas generadas por mradermacher a partir de Lazycuber/L2-7b-Hermes-dolphin; la model card indica que las cuantizaciones con imatrix o ponderadas no estaban disponibles en el momento de la publicacion. El nombre del modelo ("L2-7b-Hermes-dolphin") sugiere una combinacion de tecnicas de ajuste fino tipo Hermes (alineamiento por instrucciones) y Dolphin (fine-tuning sin censura) sobre una base Llama 2 de 7B, pero estos detalles no estan confirmados en la informacion disponible.

El proceso de cuantizacion empleado es el estandar de llama.cpp para GGUF, con version de cuantizacion 2 y tensores cuantizados en salida. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Ajuste fino orientado a instrucciones, segun la nomenclatura "Hermes" del modelo base.
- Ejecucion local en CPU y GPU mediante el formato GGUF y llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Ejecucion local en portatiles y equipos de sobremesa: las variantes Q4_K_S (4,0 GB) y Q4_K_M (4,2 GB) caben en GPUs consumer de 6-8 GB de VRAM y permiten generar texto en ingles sin conexion a internet, utiles para prototipos y pruebas de concepto.
- Asistentes de texto en ingles para entornos con recursos limitados: el modelo puede usarse con llama.cpp u Ollama en servidores sin GPU para tareas de generacion de texto y resumen, aprovechando las cuantizaciones Q3 y Q4.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion en un caso controlado.
- Integracion en pipelines de inferencia compatibles con GGUF: las variantes Q8_0 (7,3 GB) y f16 (13,6 GB) sirven para entornos con GPU de 16-24 GB donde se prioriza la fidelidad respecto al modelo original.
- Educacion e investigacion sobre fine-tuning: al estar basado en un modelo de 7B con ajuste fino tipo Hermes/Dolphin, puede emplearse como referencia para estudiar el efecto de tecnicas de alineamiento en modelos pequenos.
- Despliegue en entornos air-gapped: al ser un unico archivo GGUF autocontenido, se puede distribuir en redes aisladas para tareas de generacion de texto en ingles sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,6 GB; Q3_K_S ~3,0 GB; Q3_K_M ~3,4 GB; Q3_K_L ~3,7 GB; IQ4_XS ~3,7 GB; Q4_K_S ~4,0 GB; Q4_K_M ~4,2 GB; Q5_K_S ~4,8 GB; Q5_K_M ~4,9 GB; Q6_K ~5,6 GB; Q8_0 ~7,3 GB; f16 ~13,6 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, las cuantizaciones Q4 caben en RTX 3060 6 GB, RTX 4060 8 GB y RTX 4090 24 GB; las variantes Q8_0 y f16 requieren GPUs de 16-24 GB como RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas con cuantizaciones Q4 o inferiores; en CPU con RAM suficiente tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. La model card enlaza a las instrucciones de TheBloke para el uso de archivos GGUF y la concatenacion de archivos multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se compara con otros modelos de 7B en formato GGUF del mismo ecosistema:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L2-7b-Hermes-dolphin-GGUF | 6.738.415.616 | no disponible | no disponible | GGUF | 12 cuantizaciones estaticas, solo ingles |
| Mistral-7B-Instruct (GGUF, TheBloke) | ~7,2B | 8K (segun model card original) | Apache 2.0 | GGUF | Referencia de la categoria, multilingue |
| Llama-2-7B-chat (GGUF) | ~6,7B | 4K (segun model card original) | Llama 2 Community License | GGUF | Base de la que probablemente deriva este modelo |
| Zephyr-7B-beta (GGUF) | ~7,2B | 32K (segun model card original) | MIT | GGUF | Fine-tune con DPO, buen rendimiento en instrucciones |

Los datos de Mistral, Llama 2 y Zephyr provienen de conocimiento general de la categoria y no de la informacion proporcionada en esta ficha; se incluyen solo como orientacion comparativa y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Lazycuber/L2-7b-Hermes-dolphin antes de cualquier despliegue en produccion.
- Solo ingles: el modelo no declara soporte para castellano ni otros idiomas, por lo que su uso en entornos hispanohablantes requerira traduccion o fine-tuning adicional.
- Sin datos de entrenamiento ni benchmarks: no hay evidencia publicada sobre calidad, sesgos o rendimiento en tareas concretas.
- Riesgo de alucinacion: como todo modelo de 7B sin datos de evaluacion, el riesgo de generar contenido incorrecto es significativo y debe mitigarse con verificacion humana.
- Cuantizaciones de baja precision: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para un equilibrio velocidad/calidad.
- Sin cuantizaciones imatrix: la model card indica que no habia cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- Repositorio de terceros: mradermacher es un cuantizador independiente, no el autor del modelo base; los problemas de calidad o licencia del modelo original se heredan.
- Sin informacion sobre contexto: se desconoce la longitud maxima de contexto soportada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L2-7b-Hermes-dolphin-GGUF
- Modelo base: https://huggingface.co/Lazycuber/L2-7b-Hermes-dolphin
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#L2-7b-Hermes-dolphin-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/
