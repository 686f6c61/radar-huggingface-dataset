# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una publicacion de cuantizacion en formato GGUF subida por el usuario IsValorum a Hugging Face el 30 de diciembre de 2026. Segun los metadatos, deriva del modelo base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, una fusion (merge) "10 en 1" de variantes de la familia Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun se deduce del nombre del repositorio.

El repositorio se distribuye como pesos GGUF para su uso con llama.cpp, con etiquetas que indican cuantizacion mediante imatrix, una variante "abliterated" (eliminacion de direcciones de rechazo) y soporte multimodal con fichero `mmproj` para la tarea image-text-to-text. La nomenclatura incluye marcas como APEX, MicroPlus, V3, FrankenStein, MTP, PLE, ngram y Strata, propias de fusiones comunitarias experimentales, sin documentacion tecnica asociada en la informacion disponible.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta y la ficha no incluye model card detallada. Cualquier dato tecnico no especificado aqui debe considerarse no disponible y verificarse contra el repositorio base antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el sufijo A3B del nombre; detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun el nombre del repositorio) |
| Parametros activos | 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; etiqueta "imatrix" presente; niveles concretos (Q4, Q8, etc.) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun los metadatos); el campo de licencia de la ficha aparece como no disponible |
| Formato de pesos | GGUF (llama.cpp), incluye fichero mmproj para entrada multimodal |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo base se llama Uni-Merge-Qwen4-35B-A3B-General-10in1, lo que sugiere una fusion de diez variantes del modelo Qwen4-35B-A3B de arquitectura MoE. El sufijo A3B indica activacion de aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, un patron habitual en modelos MoE eficientes.

Las etiquetas del repositorio mencionan MTP (multi-token prediction), PLE, ngram, Strata y "abliterated". El termino abliterated indica que se han aplicado tecnicas de edicion de pesos para eliminar direcciones de rechazo, lo que reduce las negativas del modelo pero degrada su calibracion de seguridad. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, si hubo RLHF o DPO, ni detalles sobre la fusion o la decodificacion especulativa. Toda esta informacion esta no disponible.

## Capacidades

- Generacion de texto y modelos de lenguaje de la familia Qwen4 según el modelo base (capacidades detalladas no disponibles).
- Entrada de imagen y texto: la tarea image-text-to-text y la etiqueta multimodal lo confirman, con fichero mmproj para multimodalidad en llama.cpp.
- Razonamiento y generacion de codigo: presumibles del modelo base Qwen4, sin evidencia documental disponible.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades multilingues: no disponibles.
- Modelo base plano "General 10in1": fusion orientada a proposito general, segun el nombre.

## Casos de uso

- Inferencia local multimodal en escritorio: al estar en formato GGUF con soporte mmproj, puede cargarse con llama.cpp o servidores compatibles para describir imagenes y mantener conversaciones en una sola GPU de consumidor con cuantizacion adecuada.
- Prototipado rapido de asistentes: la activacion de solo 3.000 millones de parametros por token en un MoE de 35.000 millones reduce el coste computacional por token frente a modelos densos del mismo tamano, lo que permite iterar en desarrollo.
- Experimentacion con fusiones comunitarias para evaluar calidad: util para investigadores interesados en el rendimiento de tecnicas de merge, abliteration e imatrix en modelos MoE.
- Entorno offline y privado: los pesos GGUF pueden ejecutarse sin conexion en estaciones de trabajo, adecuado para datos que no deben salir de la organizacion.
- Narracion o analisis tecnico de imagenes: la entrada de imagen y texto permite clasificacion y descripcion de capturas, documentacion o graficos, aunque sin benchmarks que respalden calidad.
- Investigacion sobre seguridad y alineacion: una variante "abliterated" resulta util como objeto de estudio para medir cambios en la tasa de rechazos y sesgos, no para despliegues de cara al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; un modelo MoE de 35.000 millones totales en GGUF ocupa en disco y memoria aproximadamente 20 GB en Q4 y 35 GB en Q8, pero los niveles publicados no constan.
- GPU recomendadas: no disponible en la informacion; por tamano, se espera que requiera GPU con al menos 24 GB de VRAM para cuantizaciones bajas, como RTX 4090, RTX 3090 o A6000.
- Consumer GPU: plausible en tarjetas de 24 GB con cuantizacion baja, sin confirmacion documental.
- Opciones de despliegue: llama.cpp (etiqueta presente) y servidores compatibles con GGUF; vLLM, TGI y Ollama no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IsValorum Uni-Merge-Qwen4-35B-A3B GGUF | 35B totales / 3B activos (segun nombre) | no disponible | sin benchmarks | apache-2.0 (metadatos) | HF, 0 descargas |
| Qwen4-35B-A3B (modelo base conocido) | 35B / 3B | no disponible | no disponible | no disponible | no disponible |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | no disponible | no disponible | no disponible | no disponible | referenciado como base |

No se dispone de datos verificados de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: desconocido y presumiblemente elevado en un modelo fusionado sin documentacion ni benchmarks.
- Abliteration: la eliminacion de direcciones de rechazo elimina salvaguardas y degrada la calibracion de seguridad; no es adecuado para aplicaciones expuestas al publico sin filtros adicionales.
- Documentacion ausente: no hay model card, ficha IPA ni benchmarks; no deben asumirse capacidades concretas de Qwen4.
- Contexto e idiomas desconocidos: no hay datos sobre ventana de contexto ni idiomas, lo que impide garantizar calidad multilingue.
- Licencia: los metadatos indican apache-2.0, pero la ficha muestra el campo como no disponible; conviene verificar la licencia real del modelo base y de los componentes fusionados antes de uso comercial.
- Disponibilidad: 0 descargas y 0 likes; no hay validacion comunitaria ni casos de uso publicados.
- Fusion experimental: el nombre incluye FrankenStein, termino que sugiere un montaje experimental no revisado.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base referenciado: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (no se proporciona URL directa en la informacion)
- Otros enlaces (paper, blog, repos, demos): no disponibles
