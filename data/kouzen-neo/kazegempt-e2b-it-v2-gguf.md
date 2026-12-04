# kouzen-neo/KazeGemPT-E2B-it-v2-GGUF

## Resumen

KazeGemPT-E2B-it-v2-GGUF es la distribucion en formato GGUF del modelo KazeGemPT-E2B-it-v2, un ajuste fino (fine-tune) de texto de `google/gemma-4-E2B-it` desarrollado por el usuario kouzen-neo. Esta especializado en la traduccion de texto de manga, principalmente desde japones e indonesio hacia ingles, dentro del ecosistema de la herramienta de OCR y traduccion Kazeru (KZRS). El modelo base es una fusion bf16 de un fine-tune sobre la arquitectura Gemma 4 E2B, con 4.628.569.635 parametros totales.

El modelo resuelve un problema muy concreto: la traduccion automatizada de dialogos de manga con salida estructurada en JSON estricto, pensada para integrarse en pipelines de OCR. El repositorio GGUF ofrece cuantizaciones desde BF16 hasta Q2_K, lo que permite ejecutarlo en hardware de consumo. La model card reporta un 100% de JSON estricto valido en los 98 fragmentos de prueba, lo que lo hace fiable para integraciones automatizadas.

Es relevante ahora porque demuestra el patron de fine-tunes de dominio muy especificos sobre modelos pequenos (E2B) que se distribuyen en GGUF para inferencia local via llama.cpp. La licencia Apache-2.0 y el soporte multilingue (ja, en, id) lo hacen accesible para proyectos de traduccion de comics y manga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E2B-it) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | japones (ja), ingles (en), indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de texto de `google/gemma-4-E2B-it`, fusionado en bf16. Segun la model card, es una variante "text-only" del modelo base Gemma 4 E2B, orientada especificamente a la traduccion de manga dentro del ecosistema Kazeru (KZRS). No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. La model card indica explicitamente que el dataset de entrenamiento no esta publicado y que no se usaron paginas ni escaneos de manga con derechos de autor.

Como innovacion tecnica destacable, el modelo esta disenado para producir JSON estricto de forma consistente (100% en los 98 fragmentos de prueba), lo que facilita su integracion en pipelines automatizados de OCR y traduccion. La model card recomienda desactivar el modo de razonamiento (`--reasoning off`) durante la inferencia, lo que sugiere que el modelo base incorpora etiquetas think que deben omitirse para este caso de uso.

## Capacidades

- Traduccion de texto de manga desde japones e indonesio hacia ingles.
- Generacion de salida estructurada en JSON estricto, apta para consumo programatico.
- Conversacion multi-turno (tag `conversational`).
- Manejo de un formato de prompt especifico del ecosistema KZRS.
- Soporte de contexto de hasta 8192 tokens en la configuracion recomendada.
- Capacidad de razonamiento del modelo base (desactivable mediante `--reasoning off`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).
- Capacidades multilingues limitadas a ja, en e id.

## Casos de uso

- Traduccion automatizada de dialogos de manga: el modelo recibe texto extraido por OCR y devuelve JSON estricto con la traduccion, integrandose en el pipeline KZRS mediante `kzrs translate` contra un servidor llama.cpp local.
- Localizacion de comics japoneses al ingles: con contexto de 8192 tokens puede procesar paginas o fragmentos con varias viñetas y mantener coherencia entre dialogos.
- Traduccion de comics indonesios al ingles: la model card verifica explicitamente un prompt de OCR indonesio con salida JSON valida, lo que lo hace adecuado para este par de idiomas.
- Integracion en herramientas de edicion de manga: al devolver JSON estricto, la salida puede parsearse directamente para reinsertar el texto traducido en las viñetas.
- Procesamiento por lotes en local: con cuantizaciones Q4_K_M (3.18 GiB) puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta para traducir volumenes completos.
- Prototipado de pipelines de traduccion: su licencia Apache-2.0 y su despliegue via llama.cpp permiten experimentar sin coste de API en entornos de investigacion.
- Servicio de traduccion autoalojado: mediante `llama-server` con endpoint compatible con OpenAI, puede exponerse como API interna para aplicaciones de lectura de manga.

## Benchmarks y rendimiento

La model card del repositorio GGUF remite a la model card del modelo base para los resultados completos de evaluacion. Los unicos datos reportados en la informacion disponible son:

| Metrica | Resultado |
|---|---|
| Precision SKIP (estilo comic Pepper&Carrot en ingles) | 80,0% |
| JSON estricto valido | 100% en 98 fragmentos de prueba |
| chrF dialogo vs teacher (Synthetic) | ligeramente por debajo de v1 |
| chrF dialogo vs teacher (Pepper&Carrot) | ligeramente por debajo de v1 |
| chrF dialogo vs teacher (manga japones real) | mejorado respecto a v1 |
| chrF dialogo vs human GT (Synthetic) | mejorado respecto a v1 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: BF16 8,64 GiB; Q8_0 4,61 GiB; Q6_K 3,57 GiB; Q5_K_M 3,37 GiB; Q4_K_M 3,18 GiB; Q3_K_M 2,97 GiB; Q2_K 2,78 GiB.
- La cuantizacion Q4_K_M (3,18 GiB) es la recomendada por el autor y cabe en GPUs de consumo con 6-8 GB de VRAM, como RTX 3060, RTX 4060 o superiores.
- Las cuantizaciones Q2_K y Q3_K_M permiten ejecucion en GPUs con 4 GB de VRAM o incluso en CPU, con perdida de calidad en el caso de Q2_K.
- Despliegue mediante llama.cpp: `llama-server` con los flags `--jinja --reasoning off` y contexto `-c 8192`.
- Compatible con endpoints OpenAI, lo que permite integrarlo en herramientas que consuman la API de OpenAI.
- No se dispone de datos de latencia o throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| KazeGemPT-E2B-it-v2-GGUF | 4.628.569.635 | 8192 | Apache-2.0 | Traduccion manga ja/id/en |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Apache-2.0 | Modelo generalista |
| KazeGemPT-E2B-it-v2 (v1) | no disponible | no disponible | Apache-2.0 | Version previa del fine-tune |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de traduccion de manga para establecer una comparativa cuantitativa. La comparativa con la version v1 se limita a las notas cualitativas de la model card (mejora en manga japones real y en Synthetic vs human GT, ligero descenso en Synthetic y Pepper&Carrot).

## Limitaciones y advertencias

- La precision SKIP sobre el estilo de comic Pepper&Carrot en ingles es del 80,0%, lo que implica un 20% de errores en esa tarea concreta.
- El rendimiento de traduccion (chrF vs teacher) es ligeramente inferior a la version v1 en los conjuntos Synthetic y Pepper&Carrot.
- El dataset de entrenamiento no esta publicado, lo que limita la reproducibilidad y la evaluacion independiente.
- El modelo esta especializado en traduccion de manga; su uso como modelo generalista de conversacion o razonamiento no esta validado.
- Solo cubre los idiomas ja, en e id; no se garantiza un rendimiento adecuado en otros idiomas.
- Requiere desactivar el modo de razonamiento (`--reasoning off`); dejar las etiquetas think activas puede degradar la salida.
- La salida esta pensada para JSON estricto; usos que requieran texto libre pueden no ajustarse al formato esperado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en traduccion de modismos o contexto cultural japones.
- Aunque la licencia es Apache-2.0, las oraciones fuente incluyen datos de Tatoeba bajo CC-BY 2.0 FR, por lo que debe mantenerse la atribucion correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-v2-GGUF
- Modelo base del fine-tune: https://huggingface.co/kouzen-neo/KazeGemPT-E2B-it-v2
- Modelo original de Google: google/gemma-4-E2B-it
- Herramienta Kazeru (KZRS): https://kazeru.kouzen.my.id
- Tatoeba (fuente de datos, CC-BY 2.0 FR): https://tatoeba.org
- Licencia CC-BY 2.0 FR: https://creativecommons.org/licenses/by/2.0/fr/
