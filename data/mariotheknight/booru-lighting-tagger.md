# MarioTheKnight/booru-lighting-tagger

## Resumen

Booru Lighting Tagger v2.0.0 es un modelo de clasificación multi-etiqueta de imágenes especializado en iluminación de ilustraciones de estilo anime. Lo desarrolla MarioTheKnight como un fine-tune del WD EVA02-Large Tagger v3 de SmilingWolf, y su función es completar las captions de datasets de imágenes con etiquetas de estilo booru que describan cómo está iluminada la escena: dirección de la luz, contraste, dureza, color y efectos como bloom, rim light o caustics.

El problema que resuelve es concreto: las etiquetas booru describen bien el contenido de una imagen pero rara vez la iluminación, de modo que los modelos generativos entrenados con esas captions carecen de control fiable sobre la luz. Este tagger añade 53 etiquetas de iluminación más una clave tonal (`dark`, `dim_lighting`, `high_key`) para que la iluminación pase a ser un atributo con el que se pueda condicionar el entrenamiento o la generación.

Técnicamente es un EVA02-Large de 24 bloques transformer, de los cuales 16 se han reentrenado bajo una nueva cabeza de clasificación de iluminación. El modelo se destila de las valoraciones de un profesor (Claude Opus 5.5) sobre unas 25.400 imágenes y se valida contra respuestas humanas ciegas. La licencia es Apache 2.0 y el repo ocupa 4,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA02-Large (ViT) con cabeza de clasificación multi-etiqueta de iluminación; 16 de 24 bloques transformer reentrenados |
| Parametros totales | no disponible (repo de 4,9 GB, incluye pesos y artefactos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el script soporta `--precision`) |
| Idiomas soportados | inglés (etiquetas y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; se carga mediante `inference.py` con PyTorch, y descarga el modelo base (1,2 GB) desde el Hub |

## Arquitectura y entrenamiento

El modelo parte del WD EVA02-Large Tagger v3 de SmilingWolf, un clasificador multi-etiqueta basado en el backbone EVA02-Large. Sobre ese backbone se reentrenaron 16 de sus 24 bloques transformer y se añadió una nueva cabeza específica para iluminación, que produce 53 etiquetas booru más tres clases de clave tonal (`dark`, `dim_lighting`, `high_key`).

El entrenamiento es por destilación desde un profesor: Claude Opus 5.5 puntuó de 0 a 10 cada etiqueta en aproximadamente 25.400 imágenes siguiendo una guía escrita, y el tagger aprendió esas puntuaciones. La versión 2.0 añade 14 etiquetas nuevas (entre ellas `soft_lighting`, `hard_lighting`, `bloom`, `light_rays`, `vignetting` y luces de color), revisa la guía y suma unas 6.000 imágenes de entrenamiento adicionales. El autor advierte que las etiquetas de v1.x y v2.x no son consistentes entre sí. La inferencia usa tres semillas por defecto (`--seeds N` permite reducir a menos para ganar velocidad a costa de algo de precisión).

## Capacidades

- Clasificación multi-etiqueta de iluminación en ilustraciones de estilo anime: 53 etiquetas booru más clave tonal.
- Etiquetas de dirección y calidad de luz: `backlighting`, `rim_light`, `sunlight`, `dappled_sunlight`, `candlelight`, `golden_hour`.
- Etiquetas de contraste y dureza: `chiaroscuro`, `hard_lighting`, `soft_lighting`, `dramatic_lighting`, `complex_lighting`.
- Efectos ópticos: `bloom`, `caustics`, `diffraction_spikes`, `light_rays`, `light_particles`, `glowing`, `vignetting`, `overlighting`.
- Luces de color y atmósfera: `cool_lighting`, `blue_light`, `night`, `sunset`, `shade`.
- Clave tonal de la escena: `dark`, `dim_lighting`, `high_key`.
- Puntuaciones continuas por etiqueta (0-10) y probabilidades de clave tonal, exportables a JSON Lines.
- Integración en pipelines de captioning: añade etiquetas a ficheros `.txt` existentes sin duplicar, o escribe un fichero `.lighting.txt` separado.
- Filtrado por etiquetas validadas contra humanos (`--validated-only`, 38 etiquetas).
- No soporta tool calling, agentes, ni generación de texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Curado de datasets de ilustración anime: recorrer un directorio con `--recursive --append-to-captions` para enriquecer las captions existentes con etiquetas de iluminación, de modo que un modelo de difusión pueda aprender a responder a prompts como "rim light" o "chiaroscuro".
- Entrenamiento de modelos generativos con control de iluminación: usar las etiquetas generadas como condicionamiento adicional en el dataset, resolviendo el problema de que las captions booru originales casi nunca describen la luz.
- Etiquetado masivo de colecciones: procesar lotes con `--batch-size` y `--workers`, exportando todos los scores a JSONL para aplicar umbrales propios según el caso de uso.
- Filtrado y búsqueda por iluminación: indexar una biblioteca de imágenes por clave tonal (`dark`, `dim_lighting`, `high_key`) y por efectos concretos para recuperar, por ejemplo, todas las escenas nocturnas con `rim_light`.
- Control de calidad en pipelines de generación: pasar las imágenes generadas por el tagger y comprobar si la iluminación obtenida coincide con la solicitada en el prompt, como verificación automática.
- Análisis de estilo de artistas o series: agregar las distribuciones de etiquetas de iluminación de un conjunto de obras para caracterizar su tratamiento de la luz de forma cuantitativa.

## Benchmarks y rendimiento

| Metrica | Booru Lighting Tagger v2.0.0 | Profesor (Claude Opus 5.5) |
|---|---|---|
| Mean AP frente a respuestas humanas ciegas (51 etiquetas medidas) | 0,85 | 0,77 |
| Etiquetas que alcanzan 70 % de precisión y 30 % de recall (de 53) | 38 | 41 |

El autor indica que el tagger ordena las imágenes mejor que su profesor según las respuestas humanas ciegas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone EVA02-Large más la cabeza de clasificación es manejable en GPUs de consumo, pero el repo incluye tres semillas y artefactos que elevan el tamaño total a 4,9 GB.
- GPU recomendadas: cualquier GPU con CUDA compatible con la build de PyTorch instalada; el script acepta `--device` y `--precision` para ajustar el uso.
- Cabe en GPU de consumo: probablemente sí (el modelo base son 1,2 GB descargados del Hub), aunque el autor no publica cifras de VRAM.
- Opciones de despliegue: script propio `inference.py` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes de este tipo).
- Latencia y throughput: no disponibles; el procesamiento por lotes se controla con `--batch-size` y `--workers`, y `--seeds N` reduce el coste a cambio de algo de precisión.

## Comparativa con modelos similares

| Modelo | Tipo | Etiquetas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Booru Lighting Tagger v2.0.0 | Clasificador de iluminación (fine-tune EVA02-Large) | 53 + clave tonal | Imagen | Apache 2.0 | Hugging Face |
| WD EVA02-Large Tagger v3 (SmilingWolf) | Tagger booru general | Etiquetas generales de contenido | Imagen | no disponible en esta ficha | Hugging Face |
| WD Tagger v3 (variantes ViT/Swin) | Tagger booru general | Etiquetas generales de contenido | Imagen | no disponible en esta ficha | Hugging Face |

La diferencia clave frente a los taggers booru generales es la especialización: este modelo no compite en etiquetado de contenido, sino que añade la dimensión de iluminación que aquellos no cubren. No se dispone de datos de benchmarks comparativos directos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Está entrenado y validado sobre ilustraciones de estilo anime; su comportamiento en fotografía real o en otros estilos no está documentado.
- Las etiquetas de las versiones v1.x y v2.x no son consistentes entre sí; mezclar salidas de ambas versiones en un mismo dataset introduce ruido.
- Solo 38 de las 53 etiquetas están validadas contra respuestas humanas; las demás (barras grises en los ejemplos) no tienen esa validación y deben tratarse con cautela.
- El modelo se destila de las valoraciones de un profesor (Claude Opus 5.5), por lo que hereda sus criterios y posibles sesgos de anotación.
- Riesgo de falsos positivos y negativos en escenas con iluminación ambigua o mixta; el autor ofrece presets de umbral (`recall`) y filtrado por etiquetas validadas para mitigarlo.
- Es un clasificador, no un generador: no produce texto libre ni razonamiento, y no soporta tool calling ni uso como agente.
- Los idiomas de las etiquetas y la documentación son únicamente en inglés.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base de SmilingWolf antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarioTheKnight/booru-lighting-tagger
- Modelo base: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Informe del proyecto (REPORT.md): incluido en el repositorio del modelo
- PyTorch (instalación de builds CUDA): https://pytorch.org/get-started/locally/
