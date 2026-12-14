# bassatbassat/mobileclip2-b-person-text-retrieval

## Resumen

`mobileclip2-b-person-text-retrieval` es un ajuste fino (fine-tuning) del modelo base `timm/MobileCLIP2-B-OpenCLIP` orientado a la tarea de recuperacion texto-persona y texto-video. Lo publica el usuario de Hugging Face `bassatbassat` y emplea una adaptacion LoRA de rango 16 ya fusionada (merged) sobre los pesos del modelo original. No se trata de un modelo generativo de lenguaje, sino de un modelo de representacion multimodal (vision y texto) especializado en alinear descripciones textuales con imagenes o videos de personas.

El modelo parte de MobileCLIP2-B, una arquitectura CLIP de tipo dual-encoder (torre de imagen y torre de texto) disenada para eficiencia computacional en dispositivos con recursos limitados. El ajuste fino se ha realizado con una funcion de perdida de identidad InfoNCE combinada con SDM (probablemente una variante de marginado o destilacion de similitudes), bajo un protocolo interno denominado `shawaf-protocol-1.0` y la ejecucion `mobileclip2_b_20261213`. Los datos de entrenamiento provienen de los splits de entrenamiento de varios conjuntos publicos en Hugging Face Hub: ava_actions, cuhk_pedes, hico_det, icfg_pedes, rstpreid, synth_pedes y tvpreid.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion muy especifico, con licencia solo para investigacion, sin descargas ni validacion externa, y pensado para integrarse en un pipeline propietario (claves de registro `mobileclip2_b_ft` y variables de entorno `SHAWAF_MOBILECLIP2_B_FT` y `SHAWAF_FT_ALPHA`). No hay informacion publica sobre benchmarks completos, idiomas soportados ni formatos de cuantizacion. El mejor resultado reportado es Rank-1 de 55,87 en validacion en la epoca 13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (MobileCLIP2-B, basado en OpenCLIP) con adaptacion LoRA r16 fusionada |
| Parametros totales | no disponible (el modelo base MobileCLIP2-B es de escala "B", sin cifra exacta publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento se realiza sobre datasets en ingles, pero no se declara cobertura linguistica) |
| Licencia | research-only (campo `license: other`, `license_name: research-only`) |
| Formato de pesos | no disponible (repo de 0,6 GB; se menciona `best.pt`, lo que sugiere PyTorch) |

## Arquitectura y entrenamiento

El modelo base es MobileCLIP2-B, una variante de CLIP que emplea un encoder de imagen ligero y un encoder de texto, entrenados de forma contrastiva para alinear pares imagen-texto. Sobre esta base se ha aplicado un ajuste fino con LoRA de rango 16, que posteriormente se ha fusionado en los pesos, de modo que el artefacto final no requiere cargar adaptadores separados. La perdida de entrenamiento combina InfoNCE de identidad con SDM, lo que sugiere un enfasis en discriminar entre identidades de personas y no solo en la similitud generica texto-imagen.

Los datos de entrenamiento se limitan a los splits de entrenamiento de siete conjuntos: ava_actions (acciones en video), cuhk_pedes e icfg_pedes (re-identificacion de peatones), hico_det (interacciones humano-objeto), rstpreid y tvpreid (re-identificacion en video) y synth_pedes (datos sinteticos de peatones). No se especifica el numero de tokens, el numero de pares ni la composicion exacta del dataset. El protocolo `shawaf-protocol-1.0` y la clave de registro `mobileclip2_b_ft` indican que el modelo esta pensado para un entorno de evaluacion propietario, con control del parametro alpha mediante `SHAWAF_FT_ALPHA`.

## Capacidades

- Recuperacion texto-persona: dado un texto descriptivo, recupera imagenes o videos de la persona correspondiente.
- Recuperacion texto-video: alineacion entre descripciones textuales y clips de video de personas.
- Representaciones multimodales: genera embeddings de imagen y de texto comparables en un espacio comun.
- Ajuste especifico de identidad: el uso de InfoNCE de identidad sugiere capacidad para distinguir entre personas distintas.
- No soporta generacion de texto, razonamiento, codigo ni matematicas (no es un modelo de lenguaje).
- No se declara soporte de tool calling, function calling ni agentes.
- Capacidades multilingues: no disponibles.
- No se declara modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda de personas en archivos audiovisuales: indexar un catalogo de videos y recuperar clips que coincidan con una descripcion textual de una persona, usando el espacio embedding compartido del modelo.
- Re-identificacion en videovigilancia (entorno de investigacion): emplear los embeddings para emparejar apariciones de una misma persona entre camaras, apoyandose en el entrenamiento sobre cuhk_pedes, icfg_pedes y tvpreid.
- Anotacion asistida de datasets: generar candidatos texto-video para acelerar el etiquetado manual en proyectos de vision por computador.
- Analisis de contenido deportivo o de acciones: al haberse entrenado con ava_actions, puede usarse para recuperar segmentos de video asociados a descripciones de acciones de personas.
- Prototipos de busqueda multimodal en movil: al derivar de MobileCLIP2-B, esta pensado para escenarios de baja latencia en dispositivos con recursos limitados.
- Filtrado y moderacion de contenido: recuperar clips que coincidan con descripciones textuales para revision humana en flujos de moderacion.
- Investigacion en recuperacion multimodal: servir como baseline ajustado para comparar estrategias de LoRA, InfoNCE y SDM en tareas de recuperacion de personas.

## Benchmarks y rendimiento

Unico dato publicado en la informacion disponible: Rank-1 de 55,87 en validacion en la epoca 13 (mejor epoca). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos.

| Metrica | Valor | Contexto |
|---|---|---|
| Rank-1 (validacion) | 55,87 | Mejor epoca (13), protocolo `shawaf-protocol-1.0` |
| Resto de metricas | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 0,6 GB, lo que sugiere que el modelo en precision completa cabe en GPUs de consumo con holgura (orientativo: menos de 2 GB en fp16 para los pesos, mas memoria para activaciones y batch).
- GPU recomendadas: no disponibles en la informacion; por el diseno MobileCLIP2-B se orienta a GPUs de consumo y a inferencia en dispositivo.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo y la naturaleza del modelo base, aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan; el uso previsto es mediante el registro `mobileclip2_b_ft` y la variable `SHAWAF_MOBILECLIP2_B_FT=best.pt`, lo que implica un pipeline propietario. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobileclip2-b-person-text-retrieval | no disponible (base MobileCLIP2-B) | no disponible | Rank-1 55,87 (validacion propia) | research-only | Hugging Face, 0 descargas |
| MobileCLIP2-B (base) | no disponible | no disponible | no disponible en esta informacion | segun modelo original | Hugging Face (timm) |
| CLIP ViT-B/32 | no disponible | no disponible | no disponible en esta informacion | MIT (original) | Amplia |
| SigLIP base | no disponible | no disponible | no disponible en esta informacion | Apache 2.0 (segun variante) | Amplia |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparativa se limita a la licencia y la disponibilidad.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorizacion explicita del autor.
- Modelo de nicho con 0 descargas y 0 likes: sin validacion externa ni comunidad que reporte fallos.
- Sin informacion sobre sesgos: los datasets de peatones y re-identificacion suelen presentar sesgos demograficos y de escena no documentados aqui.
- Riesgo de alucinacion: en un modelo de recuperacion, el equivalente es recuperar coincidencias falsas cuando la descripcion textual es ambigua o la persona no esta en el corpus.
- Limitaciones de contexto e idioma: no se declara cobertura linguistica; el entrenamiento se apoya en datasets en ingles, por lo que el rendimiento en castellano es incierto.
- Dependencia de un pipeline propietario: requiere las variables `SHAWAF_MOBILECLIP2_B_FT` y `SHAWAF_FT_ALPHA` y la clave de registro `mobileclip2_b_ft`, sin documentacion publica del protocolo.
- El formato de pesos no se especifica; el uso de `best.pt` sugiere PyTorch, pero no se garantiza compatibilidad con herramientas estandar.
- Uso en produccion desaconsejado sin evaluacion propia: no hay benchmarks reproducibles ni conjunto de validacion publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/mobileclip2-b-person-text-retrieval
- Modelo base (referencia): https://huggingface.co/timm/MobileCLIP2-B-OpenCLIP
- Repositorio de MobileCLIP2 (referencia): https://github.com/apple/ml-mobileclip
- Paper de MobileCLIP2 (referencia): no disponible en la informacion proporcionada
- Demo: no disponible
