# jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF

## Resumen

MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF es una coleccion de seis cuantizaciones GGUF dinamicas por tensor del modelo openbmb/MiniCPM5-15B-A2.5B, publicadas por el usuario jackjusko el 28 de diciembre de 2026. El modelo base es un Mixture-of-Experts disperso (MoE) de 15.002.556.640 parametros totales y aproximadamente 2,5B activos, con 28 capas, vocabulario de 130.560 tokens y una ventana de contexto de hasta 524.288 tokens.

La diferencia de esta release frente a cuantizaciones comunitarias convencionales es que no aplica un preset uniforme (Q4_K_M, Q5_K_M, etc.), sino que asigna una precision distinta a cada tensor mediante un pipeline privado de investigacion, con una matriz de importancia (imatrix) calibrada para cargas de trabajo "English agentic" (texto general en ingles, matematicas, codigo y uso de herramientas). El autor publica las recetas exactas por tensor en los directorios recipes/ y results/, asi como las diez particiones de evaluacion usadas para medir KL con el objetivo de que la evaluacion sea reproducible.

La relevancia practica es doble: por un lado, permite ejecutar un MoE de 15B (con solo 2,5B activos por token) en GPU de consumo con llama.cpp; por otro, ofrece trazabilidad documental del proceso de cuantizacion (datos de evaluacion, manifiestos y atribucion) y licencia Apache 2.0 heredada del modelo original, lo que facilita su uso comercial. Las etiquetas Q* son aproximaciones al preset estandar de llama.cpp mas cercano segun el bits-per-weight (BPW) real de cada fichero, no presets uniformes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, 28 capas, tipo transformer (según model card del cuantizador) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B (aproximadamente) |
| Longitud de contexto | Hasta 524.288 tokens |
| Tipos de cuantizacion | Sixetes dinámicos por tensor: Q2_K (5,128 GB), Q3_K_M (6,300 GB), Q4_K_M (9,033 GB), Q5_K_M (11,044 GB), Q6_K (12,157 GB), Q8_0 (16,809 GB); etiquetas estimadas por BPW |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Vocabulario | 130.560 tokens |
| Tamano total del repositorio | 60,5 GB |
| Descargas / likes (a fecha de la ficha) | 3.689 descargas, 4 likes |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts disperso con 15B parametros totales y 2,5B activos por token, distribuidos en 28 capas. La model card del cuantizador no detalla el numero de expertos por capa ni la configuracion de dimensiones, por lo que esos datos figuran como no disponibles en esta fuente. El vocabulario de 130.560 tokens y la ventana maxima de 524.288 tokens son coherentes con un diseno orientado a cargas agenticas y contextos largos.

Esta release concreta no es un fine-tune, sino una cuantizacion directa de los pesos BF16 originales de OpenBMB, segun declara el autor (hash SHA-256 del BF16 de referencia: 46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018). El pipeline de cuantizacion combina estadisticas de pesos y activaciones (incluyendo proyecciones de expertos ruteados y compartidos de las capas MoE), mediciones de la respuesta de cada tensor a los distintos tipos de cuantizacion GGUF, realimentacion de calidad medida por KL de siguiente token en un conjunto held-out de diez particiones y busqueda por tensor de tipos compatibles con la forma, con varias rondas de refinamiento. Los detalles de ponderacion de cada senal permanecen privados; las recetas finales por tensor, las particiones de evaluacion y el manifiesto estan publicados en el repositorio.

Los datos de entrenamiento del modelo base corresponden a los conjuntos listados en los metadatos: openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609. El numero de tokens de entrenamiento, la composicion porcentual y los detalles de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y tareas de matematicas y codigo, inferidos de la presencia de conjuntos de datos especificos (UltraData-Math, UltraData-Code) y de la imatrix calibrada con prompts de matematicas y codigo.
- Soporte esperado de uso de herramientas (tool calling / function calling), dado el conjunto UltraData-SFT-Agent y la calibracion agentica; no se aportan ejemplos concretos en la informacion disponible.
- Flujos multi-paso agenticos segun la orientacion declarada de la calibracion ("English agentic workload"); sin detalles de implementacion publicados.
- Contexto largo de hasta 524.288 tokens.
- Generacion conversacional (tag conversational en el Hub).
- Capacides multimodales (vision/audio): no disponibles en esta release, que es solo de texto (tag text-generation, idiomas en y zh).
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: con hasta 524.288 tokens de contexto, el modelo puede mantener hilos de conversacion largos con historial extenso e intercalar consultas a sistemas internos si se expone el formato de herramientas del modelo base.
- Asistentes de codigo en local: la cuantizacion Q5_K_M (11,0 GB) o Q6_K (12,1 GB) permite ejecutar el modelo en una GPU de consumo de 16 GB o 24 GB y asistir en tareas de codigo con un BPW cercano al del modelo original, con calibracion especifica para codigo.
- Pipelines agénticos con tool calling: la imatrix calibrada con prompts de uso de herramientas favorece el comportamiento en escenarios de invocacion de funciones y razonamiento multi-paso, ejecutables sobre llama.cpp en entornos sin acceso a APIs externas.
- Procesamiento de documentos largos en trabajos internos: la ventana de 524.288 tokens permite resumir o consultar documentacion tecnica extensa sin segmentacion agresiva, siempre que el presupuesto de memoria cache KV lo permita.
- Despliegue en hardware restringido con Q2_K o Q3_K_M: los ficheros de 5,1 GB y 6,3 GB hacen viable la inferencia en portatiles o GPUs de 8 GB, aceptando una perdida de calidad mayor; utiles para prototipos y pruebas fuera de linea.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye las diez particiones de evaluacion y el manifiesto en eval/, lo que permite reproducir la medicion KL y comparar frente a otras cuantizaciones comunitarias del mismo modelo base.
- Generacion de texto multilingue (ingles/chino) en produccion con Restricciones Apache 2.0: uso comercial permitido sin obligaciones copyleft mas alla de atribucion y avisos de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica reportada es la divergencia KL (KLD) de siguiente token en las diez particiones de evaluacion held-out del propio autor, presentada en una grafica comparativa (comparison.png) frente a cuantizaciones comunitarias de Maternion (WikiText-2, contexto 512), Bitlamas (WikiText-2, contexto 2.048) y AtomicChat (neutral, contexto 2.048), y frente a los presets estandar de llama.cpp Q3_K_M, Q4_K_M y Q5_K_M sin imatrix medidos en el mismo conjunto de evaluacion. El autor advierte expresamente que las series publicas usan corpus, contextos e implementaciones distintos, por lo que la grafica no constituye una clasificacion homogenea.

| Metrica | Resultado JuskoDynamic | Resultado comparativas | Observaciones |
|---|---|---|---|
| KLD siguiente token (10 particiones held-out) | Valores en comparison.png; valores numericos no transcritos en el texto disponible | Maternion, Bitlamas, AtomicChat y presets llama.cpp sin imatrix | Distintos corpus y contextos en las series publicas |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV):
  - Q2_K: 5,128 GB
  - Q3_K_M: 6,300 GB
  - Q4_K_M: 9,033 GB
  - Q5_K_M: 11,044 GB
  - Q6_K: 12,157 GB
  - Q8_0: 16,809 GB
- Cabe en GPU de consumo: Q2_K y Q3_K_M en GPUs de 8 GB (por ejemplo RTX 4060/3070) con margen limitado para el cache KV; Q4_K_M en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070); Q5_K_M y Q6_K en GPUs de 16-24 GB (RTX 4080, RTX 4090); Q8_0 en 24 GB (RTX 4090) o en GPU de datacenter.
- Con 524.288 tokens de contexto, el cache KV escala de forma proporcional al contexto, por lo que los contextos maximos exigen memoria adicional muy superior a los valores de pesos anteriores.
- GPU recomendadas en entorno profesional: A100, H100 o H200 para contextos largos y despliegue concurrente; RTX 4090 para uso individual.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, cualquier servidor compatible con GGUF via llama.cpp (por ejemplo, llama-server); vLLM y TGI dependen de soporte GGUF del hardware y no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Al tratarse de un MoE con 2,5B parametros activos, el coste computacional por token es inferior al de un transformer denso de 15B, lo que favorece el rendimiento en CPU y en GPUs con poco ancho de banda; no hay medidas publicadas en esta release.

## Comparativa con modelos similares

No disponibles modelos comparables del mismo autor o tamanos exactos en la informacion proporcionada; se compara con cuantizaciones del mismo modelo base y con el BF16 original.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JuskoDynamic MiniCPM5-15B-A2.5B (esta release) | 15B totales / 2,5B activos | 524.288 | GGUF dinamico por tensor (6 ficheros) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B activos | 524.288 | BF16 safetensors (no detallado en esta informacion) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (BF16 GGUF) | 15B / 2,5B activos | 524.288 | GGUF BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones comunitarias (Maternion, Bitlamas, AtomicChat) | 15B / 2,5B activos | 512-2.048 en evaluacion | GGUF | Apache 2.0 (heredada) | Hugging Face |

La comparativa de KLD entre estas variantes aparece en comparison.png, con la advertencia del autor de que no es una comparacion en el mismo harness.

## Limitaciones y advertencias

- Calibracion asimetrica: la imatrix esta orientada a cargas de trabajo en ingles de tipo agentico (texto, matematicas, codigo, uso de herramientas). El comportamiento en otros dominios (por ejemplo, prosa en chino extensa) puede degradarse mas que con una imatrix generalista.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, tasas de alucinacion ni benchmarks de verdad; como todo LLM sin datos verificados, debe validarse en el dominio de uso.
- Idiomas: la model card solo declara ingles y chino; no hay evidencia de rendimiento en castellano.
- La calidad de las cuantizaciones Q2_K y Q3_K_M es inferior a la de Q5_K_M o superiores; el propio autor recomienda Q5_K_M como punto dulce. Para tareas sensibles se deberia preferir Q6_K o Q8_0.
- Restricciones de licencia: Apache 2.0 permitida para uso comercial con atribucion y avisos; sin embargo, el uso debe cumplir tambien la licencia del modelo base (tambien Apache 2.0 segun la informacion disponible).
- Evaluacion no homogenea: la comparativa KLD frente a otras cuantizaciones usa corpus, contextos y harness distintos, por lo que las cifras no son directamente comparables.
- Metodologia privada: la ponderacion interna de las senales de la imatrix y del pipeline de cuantizacion no se ha publicado, lo que limita la auditabilidad completa del proceso, aunque las recetas finales y los datos de evaluacion si estan en el repositorio.
- El contexto maximo de 524.288 tokens no es gratuito en memoria: el cache KV puede exceder ampliamente la VRAM de GPUs de consumo.
- Este lanzamiento es una cuantizacion del modelo base, no un fine-tune: no aporta capacidades nuevas y hereda todas las limitaciones de openbmb/MiniCPM5-15B-A2.5B.
- No se han documentado capacidades multimodales, de audio ni modo de razonamiento explicito con etiquetas think; no deben asumirse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jackjusko/MiniCPM5-15B-A2.5B-JuskoDynamic-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF BF16 de referencia: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Recetas de cuantizacion por tensor: directorio recipes/ del repositorio
- Resultados de cuantizacion: directorio results/ del repositorio
- Datos de evaluacion y manifiesto: directorio eval/ (eval/README.md, eval/manifest.json, eval/ATTRIBUTION.md, eval/slices/*.txt)
- Grafica comparativa KLD: comparison.png en el repositorio
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers, blogs, demos y repositorios adicionales: no disponibles en la informacion proporcionada.
