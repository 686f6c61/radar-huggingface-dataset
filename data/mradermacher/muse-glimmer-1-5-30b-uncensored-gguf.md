# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante "abliterated" (sin censura) del modelo base Muse-Glimmer 1.5 de Meta. El modelo original cuenta con aproximadamente 27.850 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de ~30B, y esta etiquetado como multimodal por la presencia de ficheros mmproj (proyector multimodal) en el repositorio.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para usar en entornos con recursos limitados: desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), pasando por las recomendadas Q4_K_S y Q4_K_M (16,2 y 17,0 GB). Esto permite ejecutar un modelo de ~28B parametros en GPUs de consumo como la RTX 4090 o incluso en configuraciones con RAM del sistema mediante llama.cpp.

El repositorio acumula 34.488 descargas y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la model card no documenta detalles sobre arquitectura, contexto, datos de entrenamiento ni benchmarks, por lo que esta ficha se limita a los datos verificables en los metadatos y en la informacion de cuantizacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como multimodal, con ficheros mmproj) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; existen tambien quants ponderados/imatrix en repositorio separado) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos indican que el modelo original es multimodal (los ficheros mmproj actuan como proyector multimodal), pero no se especifica si se trata de un transformer denso, un modelo hibrido o una arquitectura con atencion lineal. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: mradermacher genera cuantizaciones estaticas de tipo K-quant e IQ-quant mediante su pipeline (quantize_version 2, output_tensor_quantised 1, convert_type hf). Adicionalmente, el modelo base pertenece a la familia "abliterated", una tecnica de modificacion de pesos que elimina direcciones de rechazo en el espacio de activaciones para reducir los filtros de seguridad del modelo original; sin embargo, no se detalla el metodo exacto aplicado ni el impacto en el rendimiento.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Capacidad multimodal inferida por la presencia de ficheros mmproj-Q8_0 y mmproj-f16, aunque la model card no describe que modalidades concretas soporta (vision, audio, etc.).
- Modelo "uncensored/abliterated": el autor indica que se han reducido los mecanismos de rechazo, lo que permite respuestas sin filtros de seguridad en mayor medida que el modelo base.
- Compatibilidad con endpoints y con `transformers` (etiqueta `endpoints_compatible`).
- Compatibilidad declarada con vLLM en las etiquetas del repositorio, aunque las cuantizaciones GGUF se usan tipicamente con llama.cpp.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.

## Casos de uso

- Inferencia local en equipos de consumo: con la cuantizacion Q4_K_M (17,0 GB) el modelo puede ejecutarse en una RTX 4090 (24 GB VRAM) o en una RTX 3090, permitiendo despliegues privados sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas frente al modelo original en tareas de evaluacion de sesgos y robustez.
- Generacion de texto creativo sin restricciones tematicas: el modelo puede emplearse para escritura de ficcion, guiones o contenido donde los filtros de seguridad del modelo base resultan limitantes, siempre que el usuario asuma la responsabilidad legal del contenido generado.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y la compatibilidad con `transformers` y endpoints facilitan integrar el modelo en demos rapidas mediante llama.cpp o servidores compatibles con la API de OpenAI.
- Evaluacion de cuantizaciones: el repositorio incluye 11 niveles de cuantizacion distintos, lo que permite a desarrolladores medir el compromiso entre tamano, latencia y calidad (perplejidad) para elegir el punto optimo en su hardware.
- Despliegue en entornos con RAM limitada: las cuantizaciones Q2_K (10,8 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en portatiles con 16 GB de RAM mediante llama.cpp, aunque con perdida de calidad apreciable.
- Experimentacion multimodal: los ficheros mmproj (2,2 GB en Q8_0, 3,9 GB en f16) permiten probar las capacidades multimodales del modelo en llama.cpp, siempre que el usuario verifique la compatibilidad de su version de llama.cpp con el proyector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con modelos similares. El unico dato de rendimiento indirecto es la grafica de perplejidad enlazada por el autor (quantpplgraph.png) para comparar tipos de cuantizacion, pero no se proporcionan valores numericos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos):
  - Q2_K: ~10,8 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - A estas cifras hay que sumar el proyector multimodal (2,2 GB en Q8_0 o 3,9 GB en f16) si se usa la capacidad multimodal, mas el overhead de contexto KV cache.
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M, Q5_K_S y Q5_K_M caben con margen para contexto moderado; Q6_K justo con contexto corto.
  - RTX 3090 / 4080 (16-24 GB): Q4_K_S y Q4_K_M son las opciones recomendadas.
  - A100 40GB / H100 80GB: Q8_0 sin problemas y con contexto amplio.
  - GPUs de 12 GB (RTX 3060, 4070): Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M y en GPUs de 16 GB con cuantizaciones Q4_K_S o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), y vLLM segun las etiquetas del repositorio (aunque vLLM soporta GGUF de forma experimental y suele preferir pesos safetensors). No se menciona TGI.
- Latencia y throughput estimados: no disponible. No se proporcionan mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa, ya que no hay benchmarks publicados ni informacion sobre el modelo base Muse-Glimmer 1.5 de Meta en la documentacion proporcionada. A modo orientativo, se puede comparar con otras cuantizaciones GGUF de modelos de ~30B:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal (mmproj) |
| Modelos GGUF de ~30B de la familia Llama (referencia generica) | ~30B | no disponible | Licencia Llama | GGUF | No se dispone de datos concretos en la informacion proporcionada |
| Modelos GGUF de ~27-32B de Mistral (referencia generica) | ~27-32B | no disponible | Apache 2.0 | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se han encontrado en la informacion proporcionada modelos comparables especificos con datos verificables de rendimiento, contexto o licencia. Se recomienda consultar la model card del modelo base (OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored) para obtener datos mas completos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al tratarse de una variante abliterated, es previsible que el modelo reproduzca contenido sesgado o inapropiado con mayor facilidad que el modelo original, pero no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion. Como cualquier modelo de ~28B sin datos de benchmark, el riesgo es no despreciable.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles (`language: en`). La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de un modelo de Meta (etiqueta `meta`), y no se aclara en la informacion proporcionada si la licencia original de Meta impone condiciones adicionales que prevalezcan sobre la Apache 2.0. Se recomienda verificar la licencia del modelo base antes de un despliegue comercial.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. Ademas, el estado "uncensored/abliterated" puede incumplir politicas de contenido de plataformas o entornos corporativos, y traslada al operador la responsabilidad legal sobre las salidas.
- La model card no documenta el proceso de abliteration ni sus efectos sobre el rendimiento en tareas estandar, por lo que no se puede garantizar que el modelo mantenga la calidad del original.
- El repositorio ocupa 197,5 GB en total por incluir todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
