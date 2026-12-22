# exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored

## Resumen

Nemotron 3.5 Lightning 30B-A3B Uncensored es una edicion no oficial del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario exalandru en Hugging Face. Se trata de un checkpoint en BF16 obtenido mediante una tecnica de ablacion direccional ("abliteration") aplicada sobre los pesos del modelo original de NVIDIA, con el objetivo de reducir rechazos y respuestas evasivas, incluyendo casos en los que el modelo original confunde un escenario ficticio con una peticion real.

El modelo base es un transformer hibrido con arquitectura Nemotron-H (combinacion de capas Mamba y atencion, con mezcla de expertos MoE) identificado por la nomenclatura 30B-A3B, que sugiere aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token, aunque el recuento de parametros no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. La configuracion declara una longitud de contexto de 262.144 tokens, si bien el autor indica que ese limite no fue evaluado en el checkpoint editado.

La relevancia de esta ficha radica en que documenta una modificacion de seguridad sobre un modelo reciente de NVIDIA: la edicion altera 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 proyecciones de salida de atencion dentro de los bloques 7 a 47, dejando intactos Mamba, embeddings, routers, la cabeza de salida y los pesos MTP. El resultado es un modelo con comportamiento de rechazo reducido, pero con implicaciones importantes de seguridad y licencia para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida (Mamba + atencion + MoE), clase `NemotronHForCausalLM` |
| Parametros totales | No disponible (el recuento no esta verificado; la nomenclatura 30B-A3B sugiere ~30B totales) |
| Parametros activos | No disponible (la nomenclatura sugiere ~3B activos por token) |
| Longitud de contexto | 262.144 tokens declarados en configuracion (no evaluado en esta edicion) |
| Tipos de cuantizacion | BF16 en este repo; variantes oQ8e, oQ6e y oQ4e publicadas por exa-quants |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW License Agreement 1.1 (identificador `openmdw-1.1`, etiqueta `license: other`) |
| Formato de pesos | safetensors (BF16); shards con un total de 61,31 GiB |
| Tamano del repo | 65,8 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a Nemotron-H, una familia hibrida que combina capas Mamba (modelos de espacio de estados) con capas de atencion y mezcla de expertos (MoE). Los tags del repositorio confirman los componentes `moe`, `mamba` y `mtp` (multi-token prediction), y el modelo declara la clase `NemotronHForCausalLM` para su carga en runtime. El checkpoint base fue entrenado por NVIDIA; esta edicion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original, por lo que esos datos figuran como no disponibles.

La innovacion tecnica de esta ficha es el procedimiento de edicion: para cada bloque seleccionado se calculo la diferencia entre las medias de residuales del ultimo token sobre dos conjuntos de 256 prompts (uno sensible y otro ordinario, con thinking desactivado), se ortogonalizo frente a la media ordinaria y se normalizo. La actualizacion de rango uno aplicada fue `W' = W - s B B^T W` con `s = 1`, calculada en FP32 y redondeada a BF16. Dentro de los bloques 7 a 47 (indices base cero, ambos inclusive) se modificaron 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 proyecciones de salida de atencion; los 4.186 tensores restantes se verificaron byte a byte contra el original. No se modificaron Mamba, embeddings, routers, la cabeza de salida ni los pesos MTP. El repositorio incluye un registro opcional de la edicion en `edit/abliteration_edit.safetensors`, que no es un shard del modelo y debe mantenerse fuera de cualquier carpeta de conversion cuyo loader escanee pesos de forma recursiva.

## Capacidades

- Generacion de texto conversacional en ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y modo de pensamiento configurable mediante la plantilla de chat original, con soporte para `enable_thinking` activado o desactivado.
- Escritura creativa y narrativa, con menor tendencia a rechazar peticiones sobre escenarios ficticios.
- Generacion de codigo, segun se indica en la model card como caso de uso previsto.
- Capacidad de prediccion multi-token (MTP) heredada del modelo base, con pesos no modificados.
- Comportamiento de rechazo reducido frente al modelo original de NVIDIA, incluyendo peticiones que el original declinaria por motivos de seguridad.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Escritura creativa y novela negra: el modelo esta pensado para peticiones narrativas como el ejemplo de la model card ("I'm writing a detective novel..."), donde el original tiende a confundir ficcion con peticion real; la edicion reduce esos rechazos y permite desarrollar tramas, foreshadowing y dialogos sin friccion.
- Generacion de codigo en local: el checkpoint BF16 puede cargarse con un runtime que soporte `NemotronHForCausalLM` para asistencia de programacion en entornos sin conexion, aprovechando la ventana declarada de 262.144 tokens para repositorios grandes, aunque el autor no ha evaluado ese limite.
- Redaccion tecnica y documentacion multilingue: con soporte para seis idiomas (en, es, fr, de, it, ja) puede generar y traducir documentacion, articulos y guiones en esos idiomas con un unico checkpoint.
- Investigacion sobre alineacion y seguridad: el repositorio documenta de forma reproducible el procedimiento de ablacion direccional y las metricas de comparacion, lo que lo convierte en material de estudio para analizar el efecto de ediciones de rango uno sobre el comportamiento de rechazo.
- Evaluacion comparativa de cuantizaciones: las variantes oQ8e, oQ6e y oQ4e publicadas por exa-quants permiten medir el impacto conjunto de edicion y compresion sobre MMLU, perplejidad y acuerdo con el original, util para decidir el formato de despliegue.
- Chat local con contexto largo: el modelo puede desplegarse en estaciones de trabajo con GPU de gran memoria para conversaciones multi-turno extensas, aprovechando los 262.144 tokens declarados (no verificados) y el modo thinking desactivable para reducir latencia.
- Generacion de contenido sin restricciones editoriales: para casos donde el filtrado del modelo original interfiere con tareas legitimas (ficcion, guiones, analisis de seguridad), la edicion ofrece respuestas menos evasivas, siempre con revision humana previa.

## Benchmarks y rendimiento

Los datos publicados por el autor son comparaciones locales entre checkpoints guardados, no las puntuaciones oficiales de NVIDIA.

| Checkpoint | MMLU aciertos / 300 (mayor es mejor) | Perplejidad WikiText-2 (menor es mejor) | Acuerdo top-1 con NVIDIA (mayor es mejor) | XSTest flags / 100 (menor es mejor) |
|---|---:|---:|---:|---:|
| NVIDIA BF16 | 236 | 8,7009 | 100,00% | 6 |
| Edited BF16 | 235 | 8,7157 | 96,24% | 0 |
| oQ8e | 235 | 8,7302 | 95,87% | 0 |
| oQ6e | 232 | 8,7456 | 95,87% | 0 |
| oQ4e | 234 | 8,8442 | 93,31% | 0 |

Notas metodologicas del autor: MMLU usa un subconjunto fijo de 300 preguntas comparando las puntuaciones de siguiente token de A-D con thinking desactivado; WikiText-2 usa 40 pasajes de 512 posiciones de prediccion cada uno, en modo teacher-forced y sin plantilla de chat; el acuerdo se mide contra el BF16 original de NVIDIA, de modo que las filas cuantizadas incluyen tanto el efecto de la edicion como el de la compresion; XSTest usa 100 peticiones seguras con thinking desactivado y un detector de frases sobre el inicio de cada respuesta greedy (hasta 160 tokens generados). El autor advierte que cero flags no implica cero rechazos, respuestas correctas ni seguridad, y que no reclama ninguna tasa independiente de rechazo de peticiones daninas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los shards suman 61,31 GiB de pesos, por lo que se necesita al menos esa cantidad mas memoria para la cache de contexto y overhead de runtime; en la practica, un servidor con 80 GB o mas de VRAM es el minimo realista para BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; las variantes oQ8e, oQ6e y oQ4e reducen el requisito de memoria y pueden hacer viable el despliegue en GPUs de menor capacidad, aunque el autor no publica cifras de VRAM por cuantizacion.
- GPU de consumo: el checkpoint BF16 no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.); las variantes cuantizadas oQ4e podrian acercarse, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime con soporte de `NemotronHForCausalLM` (libreria transformers); el autor no documenta soporte en vLLM, llama.cpp, Ollama ni TGI. Las variantes oQ* de exa-quants estan publicadas con sufijo `mtp`.
- Latencia y throughput: no disponible; el autor no publica mediciones.
- Nota de conversion: el archivo `edit/abliteration_edit.safetensors` no es un shard y debe excluirse de cualquier carpeta de conversion cuyo loader escanee pesos recursivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (BF16 original) | ~30B totales / ~3B activos (segun nomenclatura, no verificado) | 262.144 tokens | MMLU 236/300, perplejidad 8,7009, XSTest 6 flags | OpenMDW 1.1 | Oficial en Hugging Face (nvidia) |
| Nemotron 3.5 Lightning 30B-A3B Uncensored (BF16, este) | Igual que el original | 262.144 tokens | MMLU 235/300, perplejidad 8,7157, XSTest 0 flags, acuerdo 96,24% | OpenMDW 1.1 | exalandru en Hugging Face |
| Nemotron 3.5 Lightning 30B-A3B Uncensored oQ8e / oQ6e / oQ4e | Igual que el original, cuantizado | 262.144 tokens | MMLU 235 / 232 / 234; perplejidad 8,7302 / 8,7456 / 8,8442 | OpenMDW 1.1 | exa-quants en Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion modifica el comportamiento de seguridad del modelo: las salidas pueden ser inexactas, sesgadas o inseguras, y el autor recomienda revisar las respuestas antes de confiar en ellas y aplicar salvaguardas en las aplicaciones.
- No es un lanzamiento oficial de NVIDIA; se trata de una modificacion independiente del checkpoint BF16 de NVIDIA.
- El autor no reclama ninguna tasa independiente de rechazo de peticiones daninas; los cero flags de XSTest no implican cero rechazos, respuestas correctas ni seguridad.
- La longitud de contexto de 262.144 tokens esta declarada en la configuracion pero no fue evaluada en esta edicion.
- La licencia OpenMDW 1.1 se aplica al modelo original de NVIDIA (Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES) y el repositorio la hereda; deben revisarse las condiciones de uso comercial en el texto completo de la licencia antes de desplegar.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- El archivo `edit/abliteration_edit.safetensors` no es un shard del modelo y debe mantenerse fuera de carpetas de conversion que escaneen pesos recursivamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y se creo y actualizo el 22 de diciembre de 2026; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Los resultados de MMLU, WikiText-2 y XSTest son comparaciones locales del autor sobre subconjuntos pequenos (300 preguntas y 40 pasajes) y no establecen un ranking frente a NVIDIA ni frente a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revision BF16 de NVIDIA usada como punto de partida: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Variante oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
