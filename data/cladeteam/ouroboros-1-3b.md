# CladeTeam/Ouroboros-1.3B

## Resumen

Ouroboros-1.3B es un modelo bimodal de código abierto desarrollado por CladeTeam, especializado en tareas de proteínas: anotación unidireccional protein-to-text y diseño text-to-protein. Se construye sobre dos pilas T5 independientes (una para secuencias proteicas, otra para texto en inglés) con 24 capas de encoder y decoder, anchura de 1024, FFN de 4096 y 16 cabezas de atención, sumando 1.242.241.024 parámetros únicos, aunque el metadato del Hub indica 1.543.755.776 parámetros de pesos completos tras materializar alias compartidos.

Esta versión, etiquetada como Large Fix y publicada el 9 de diciembre de 2026, sustituye al checkpoint Large V5 original por una selección final de la ejecución `large_qkvo_fix_8gpu_20261011-r2`. Es relevante porque ofrece una base general bimodal para flujos biológicos de texto y secuencia en un único checkpoint open weights, con contexto de 512 tokens y exportación lossless en FP32.

El modelo no mantiene compatibilidad con el adaptador PETase ni con el archivo SAE previos, que requieren la revisión histórica de Ouroboros-1.2B. El repositorio incluye un runtime propio en GitHub; no es cargable directamente con `AutoModel.from_pretrained`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual T5 (encoder-decoder) bimodal para proteína y texto, con attention de 16 cabezas, anchura 1024, FFN 4096, 24 capas de encoder y 24 de decoder |
| Parámetros totales | 1.242.241.024 parámetros independientes; 1.543.755.776 parámetros de pesos completos según el Hub (alias compartidos serializados explícitamente) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No se documentan cuantizaciones publicadas; inferencia por defecto en FP32 y opción `bfloat16` en GPU compatibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | `model.safetensors` en FP32 (formato declarado `ouroboros-dual-v1`); repo de 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo dual T5 con dos pilas completas: una rama de proteína y una rama de texto en inglés, cada una con encoder y decoder T5 de 24 capas, dimensión 1024, FFN 4096 y 16 cabezas de atención. Dentro de cada modalidad, los pesos de self-attention Q/K/V/O y sus LayerNorm están compartidos entre encoder y decoder, mientras que los pesos FFN son independientes. La proyección cross-modal inversa se corresponde con la transpuesta viva de la proyección directa durante el entrenamiento y se materializa como esa transpuesta exacta para inferencia. El checkpoint se exporta en FP32 de forma lossless y los alias compartidos se serializan explícitamente, por lo que el tamaño en disco supera el almacenamiento de parámetros únicos.

Los datos de entrenamiento no están detallados en la información disponible: no hay número de tokens, composición del dataset ni indicación de RLHF o DPO. La única referencia de proceso es la ejecución de entrenamiento `large_qkvo_fix_8gpu_20261011-r2`, de la que no constan hiperparámetros, volumen de datos ni hardware. Los tokenizadores no forman parte del checkpooint y se descargan por separado desde `Rostlab/prot_t5_xl_uniref50` para la rama proteica y `google-t5/t5-base` para la rama de texto; también se pueden pasar directorios locales.

## Capacidades

- Traducción protein-to-text: generación de anotaciones y descripciones textuales a partir de secuencias de aminoácidos, con el ejemplo de inferencia `prot2text`.
- Traducción text-to-protein: diseño y generación de secuencias proteicas a partir de una descripción en inglés, con el ejemplo de inferencia `text2prot`.
- Procesamiento bimodal con un único checkpoint, no mediante dos modelos separados ni adaptadores.
- Tokenización específica de proteínas con el tokenizador `prot_t5_xl_uniref50` y tokenización de texto con `t5-base`.
- Opción de baja precisión (`bfloat16`) en GPU compatibles para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Anotación masiva de secuencias proteicas: usar la cabeza `prot2text` para generar descripciones funcionales en inglés de secuencias de un catálogo, útil como primer filtro de curación en bases de datos biológicas antes de revisión humana.
- Búsqueda semántica de proteínas: convertir secuencias a texto con `prot2text` e indexar las descripciones generadas para recuperar candidatas por consulta en lenguaje natural, complementando la búsqueda por alineamiento.
- Diseño guiado por descripción funcional: emplear `text2prot` para proponer secuencias candidatas a partir de especificaciones textuales (familia, motivo, propiedad deseada) y priorizar las más plausibles para ensayo in vitro.
- Aumento de conjuntos de datos de anotación: generar borradores de anotación protein-to-text que luego se validan por expertos, reduciendo el coste de etiquetado en proyectos con miles de secuencias.
- Investigación en modelos bimodales de biología: el checkpoint permite reproducir y extender experimentos sobre representaciones conjuntas proteína-texto con un diseño dual T5 de parámetros compartidos.
- Evaluación de hipótesis funcionales: generar anotaciones candidatas de secuencias de interés y contrastarlas con anotaciones experimentales existentes para detectar discrepancias que orienten nueva experimentación.
- Integración en pipelines de bioinformática: la inferencia admite FP32 y `bfloat16` y se ejecuta con el runtime propio, lo que permite empaquetar el modelo en scripts de análisis por lotes sobre entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que los resultados históricos del paper no cambian con esta release y que las secuencias y anotaciones generadas requieren evaluación específica por tarea.

## Requisitos de hardware

- VRAM para inferencia en FP32: los pesos totales del repositorio ocupan 9,3 GB en disco, por lo que se debe preveer al menos ese orden de memoria más overhead de activaciones y KV cache para contexto de 512 tokens.
- VRAM en `bfloat16`: aproximadamente la mitad del espacio de pesos, siempre que la GPU soporte bfloat16.
- GPU recomendadas: no hay recomendación explícita en la model card. Dado el tamaño, caben en A100, H100 y otras GPU de datacenter; en GPU de consumo encajan modelos de 24 GB (por ejemplo, RTX 4090) en `bfloat16`, pero en FP32 quedan muy ajustadas y no se garantiza margen para activaciones.
- Despliegue: el modelo usa el runtime Ouroboros (`scripts/download_weights.py`, `quickstart.sh`), no `AutoModel.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el adaptador PETase solo funciona con la revisión histórica de Ouroboros-1.2B `9e468dd9f470a1969f9ca073cb29c573d1d53dbd`, no con Large Fix.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ouroboros-1.3B | Dual T5 bimodal protein-to-text / text-to-protein | 1,24e9 únicos; 1,54e9 de pesos | 512 tokens | Exclusivo proteína-texto | No disponible | Hub de Hugging Face + repo GitHub CladeTeam |
| Protect T5 / Protein T5-lineage (referencia de tokenizador `Rostlab/prot_t5_xl_uniref50`) | T5 para proteínas | No disponible | No disponible | Proteína | No disponible | Hugging Face |
| T5-base (`google-t5/t5-base`) | T5 texto | 223e6 | 512 tokens | Texto general | Apache 2.0 | Hugging Face |
| ESM-lineage / modelos de proteína tipo ESM-2 | Transformer encoder proteico | 150e6 a 15e9 según variante | No disponible | Representación y predicción proteica | MIT para algunos checkpoints (según variante) | Hugging Face |

Comparativa limitada a modelos documentados en la información disponible; rendimiento y licencias de alternativas deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Idiomas limitados a inglés: las anotaciones generadas estarán en ese idioma y no se garantiza calidad en otros.
- Contexto de 512 tokens: secuencias o descripciones más largas deben fragmentarse y no se garantiza calidad en entradas truncadas.
- Riesgo de alucinación: la model card advierte de que las secuencias y anotaciones generadas requieren evaluación por tarea y que una inferencia correcta no establece función experimental.
- Licencia no disponible: antes de uso comercial o redistribución hay que obtener confirmación de CladeTeam; no se debe asumir permiso de uso comercial.
- Sin compatibilidad con adaptador PETase ni con el archivo SAE de la release anterior; los pipelines existentes deben fijar la revisión histórica `9e468dd9f470a1969f9ca073cb29c573d1d53dbd` de Ouroboros-1.2B.
- No se documenta cuantización ni soporte en runtimes estándar como vLLM, llama.cpp o TGI, lo que limita despliegues habituales.
- Tokenizadores externos obligatorios (`Rostlab/prot_t5_xl_uniref50` y `google-t5/t5-base`), lo que añade una dependencia y un paso de instalación adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado hace menos de un mes: poca validación comunitaria y riesgo de cambios de API o de checkpoint.
- Parámetros únicos de la arquitectura (1,24e9) no coinciden con el metadato del Hub (1,54e9) por la serialización explícita de alias; hay que contabilizar el tamaño del repositorio (9,3 GB), no solo los parámetros únicos, al planificar almacenamiento y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.3B
- Código y runtime Ouroboros: https://github.com/CladeTeam/ouroboros
- Tokenizador proteico: https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizador de texto: https://huggingface.co/google-t5/t5-base
- Revisión histórica de Ouroboros-1.2B: `9e468dd9f470a1969f9ca073cb29c573d1d53dbd`
- Paper: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
