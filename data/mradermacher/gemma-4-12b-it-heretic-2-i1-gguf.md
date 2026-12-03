# mradermacher/gemma-4-12B-it-heretic-2-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-heretic-2-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `sh0ck0r/gemma-4-12B-it-heretic-2`, una variante "abliterated" o "decensored" de Gemma 4 12B instruct. El modelo subyacente parte de la familia Gemma 4 de Google (licencia Apache 2.0 segun la model card) y ha sido modificado mediante tecnicas de abliteration para eliminar los mecanismos de rechazo y censura del modelo original, orientandose a generacion conversacional sin restricciones tematicas.

El trabajo de cuantizacion lo firma mradermacher, un prolifico publicador de GGUF en Hugging Face, que ofrece aqui la variante "i1" con fichero imatrix y un amplio abanico de tipos de cuantizacion (desde IQ1_S de 3,1 GB hasta Q6_K de 9,9 GB). El modelo cuenta con 11.907.350.576 parametros totales (aproximadamente 11,9 mil millones), esta etiquetado como modelo de vision (se mencionan ficheros mmproj en el repositorio estatico) y declara soporte unicamente para ingles.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional de ~12B en hardware de consumo con llama.cpp u Ollama, y que buscan una variante sin filtros de rechazo para tareas creativas, de rol o de investigacion sobre alineamiento. Conviene senalar que la model card es extremadamente escasa: no aporta contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles concretos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (enlace a licencia Gemma 4 en la model card) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en formato HF/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base pertenece a la familia Gemma 4 y que el pipeline declarado es de tipo conversacional. El modelo es una modificacion "heretic" / "abliterated" del Gemma 4 12B instruct original: estas tecnicas suelen aplicarse mediante intervenciones en las direcciones de activacion o en los pesos de las capas de atencion/MLP para suprimir el comportamiento de rechazo, sin reentrenamiento completo. La model card no especifica el metodo exacto, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicional.

La contribucion tecnica de este repositorio concreto es la cuantizacion con imatrix (importance matrix), que permite generar cuantizaciones de baja precision (IQ1 a IQ3) con menor perdida de perplejidad que las cuantizaciones estaticas equivalentes. El autor incluye ademas el fichero `.imatrix.gguf` para que terceros puedan generar sus propias cuantizaciones. El modelo base se etiqueta como multimodal (vision), y los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Comportamiento "uncensored": ausencia (o supresion parcial) de rechazos ante peticiones que el modelo original declinaria.
- Capacidades de vision segun la model card (modelo etiquetado como vision model; ficheros mmproj en el repositorio estatico), aunque no se detallan tareas concretas.
- Razonamiento y generacion de codigo heredados del Gemma 4 12B instruct base (no verificados en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la etiqueta de idioma.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (7,5 GB) o i1-Q5_K_M (8,6 GB) caben en GPUs de 12-16 GB de VRAM y permiten ejecutar un modelo de ~12B con llama.cpp u Ollama sin conexion a la nube.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles donde un modelo alineado rechazaria la peticion; la variante heretic evita interrupciones por rechazo.
- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo abliterated frente al Gemma 4 original para estudiar que comportamientos se ven afectados por la supresion de rechazos.
- Role-play y asistentes de personaje: conversaciones largas multi-turno en ingles con menor probabilidad de respuestas evasivas, adecuado para prototipos de chatbots de entretenimiento.
- Procesamiento por lotes en CPU o hardware modesto: las cuantizaciones IQ2/IQ3 (3,7-6,7 GB) permiten ejecucion en CPU con RAM limitada para tareas de generacion de texto no criticas en cuanto a calidad.
- Base para fine-tuning o experimentacion con tecnicas de cuantizacion: el fichero imatrix publicado permite a otros autores generar cuantizaciones propias con la misma matriz de importancia.
- Analisis de imagenes en local (si se descargan los ficheros mmproj del repositorio estatico): descripcion o interpretacion de imagenes en ingles sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero + overhead de contexto/KV cache):
  - i1-IQ1_S: ~3,1 GB; i1-IQ2_M: ~4,5 GB; i1-IQ3_M: ~5,8 GB.
  - i1-Q4_K_M: ~7,5 GB; i1-Q5_K_M: ~8,6 GB; i1-Q6_K: ~9,9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones Q4-Q6; A100/H100 solo si se busca throughput alto o precision maxima en FP16 (el modelo completo en FP16 ronda los 24 GB).
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones IQ2/IQ3 hasta 12-16 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se usa el repositorio original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-2-i1-GGUF (este) | ~11,9B | no disponible | apache-2.0 | GGUF (multiples quants) | Variante abliterated de Gemma 4 12B, solo ingles, con vision |
| sh0ck0r/gemma-4-12B-it-heretic-2 (base) | ~11,9B | no disponible | apache-2.0 | safetensors/transformers | Modelo original sin cuantizar del que deriva este repositorio |
| mradermacher/gemma-4-12B-it-heretic-2-GGUF (estatico) | ~11,9B | no disponible | apache-2.0 | GGUF estatico | Mismo modelo con cuantizaciones estaticas (sin imatrix) y ficheros mmproj |
| Gemma 4 12B instruct original (Google) | ~11,9B | no disponible | Gemma 4 license | safetensors, GGUF de terceros | Version alineada con rechazos; referencia para comparar el efecto de la abliteration |

## Limitaciones y advertencias

- La model card no documenta el metodo de abliteration ni los datos usados, por lo que no hay garantia de que el modelo mantenga las capacidades del Gemma 4 original en razonamiento, codigo o matematicas.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado en las cuantizaciones de baja precision (IQ1, IQ2, Q2_K), que el propio autor describe como "for the desperate" o "very low quality".
- Modelo solo en ingles: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser una variante "uncensored", puede generar contenido ofensivo, ilegal o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La licencia se declara como apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar los terminos reales de uso comercial del modelo base antes de desplegarlo en produccion.
- La cuantizacion degrada la calidad respecto al modelo en FP16; para tareas sensibles a la precision debe usarse Q5_K_M, Q6_K o el modelo base sin cuantizar.
- No hay informacion sobre contexto maximo, soporte de tool calling ni rendimiento medido, lo que dificulta evaluar su idoneidad para pipelines de agentes.
- El repositorio ocupa 140,4 GB por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-2-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/gemma-4-12B-it-heretic-2
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-heretic-2-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
