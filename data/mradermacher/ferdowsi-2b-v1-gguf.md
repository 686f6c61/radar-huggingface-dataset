# mradermacher/ferdowsi-2b-v1-GGUF

## Resumen

Ferdowsi-2b-v1-GGUF es la version cuantizada en formato GGUF del modelo Ferdowsi-2b-v1, publicado originalmente por ClueyLabs y convertido a GGUF por el usuario mradermacher. El repositorio contiene unicamente los pesos cuantizados para su uso en motores de inferencia compatibles con GGUF (llama.cpp, Ollama, LM Studio, entre otros), no el modelo original en safetensors.

El modelo base tiene aproximadamente 1.942 millones de parametros (cerca de 2B), lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local en hardware de consumo. La model card del repositorio es minima: solo indica que se trata de cuantizaciones estaticas del modelo de ClueyLabs y enumera los tipos de cuantizacion generados, sin documentar arquitectura, datos de entrenamiento, idiomas ni licencia.

Su relevancia practica radica en que permite desplegar un modelo conversacional de ~2B en equipos con poca VRAM o incluso en CPU, usando cuantizaciones de 2 a 8 bits. No obstante, la ausencia de documentacion tecnica y de resultados de evaluacion publicados limita seriamente su evaluacion rigurosa antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ClueyLabs/ferdowsi-2b-v1) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Ferdowsi-2b-v1 en la documentacion proporcionada. El nombre y el tamano (~2B parametros) sugieren un transformer decoder-only de la familia de modelos conversacionales pequenos, pero no hay confirmacion en la model card. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: el repositorio contiene cuantizaciones estaticas generadas con una version 2 del pipeline de cuantizacion (quantize_version: 2, output_tensor_quantised: 1), a partir de los pesos convertidos desde el formato Hugging Face (convert_type: hf). Se ofrecen doce variantes de precision, desde x-f16 hasta Q2_K, lo que permite ajustar el equilibrio entre calidad y huella de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno (el tag "conversational" aparece en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Prototipado local de asistentes conversacionales: con ~1,94B parametros y cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en portatiles con GPU integrada o CPU para validar flujos de chat antes de migrar a modelos mayores.
- Despliegue en entornos con VRAM limitada: las variantes Q2_K y Q3_K permiten cargar el modelo en GPUs de 4 GB o menos, util para demos y pruebas de concepto en hardware de consumo.
- Inferencia en el borde (edge) o en dispositivos sin GPU dedicada: el formato GGUF con llama.cpp permite ejecucion en CPU con requisitos minimos, adecuado para aplicaciones offline.
- Generacion de texto en pipelines de bajo coste: para tareas simples de resumen, clasificacion o reescritura donde no se requiere un modelo grande y se prioriza latencia y coste.
- Integracion en herramientas de escritorio compatibles con GGUF (LM Studio, Ollama, Jan): permite ofrecer una experiencia de chat local sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes, lo que facilita medir el impacto de la precision en la calidad de salida antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - x-f16: ~3,9 GB
  - Q8_0: ~2,1 GB
  - Q6_K: ~1,6 GB
  - Q5_K_M: ~1,4 GB
  - Q4_K_M: ~1,2 GB
  - Q3_K_M: ~1,0 GB
  - Q2_K: ~0,8 GB
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) para cuantizaciones Q4_K_M o inferiores; A100/H100 no son necesarias y estarian sobredimensionadas para un modelo de ~2B.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; con Q2_K/Q3_K incluso en GPUs de 2-4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles (dependen del hardware y de la cuantizacion; no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ferdowsi-2b-v1-GGUF | ~1,94B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de ClueyLabs/ferdowsi-2b-v1; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct (GGUF) | ~1,5B | 32K | Apache 2.0 | GGUF | Referencia consolidada en la categoria ~2B con benchmarks publicados |
| Llama-3.2-1B-Instruct (GGUF) | ~1,2B | 128K | Llama 3.2 Community | GGUF | Modelo pequeno de Meta con amplia documentacion y soporte de herramientas |
| Gemma-2-2B-it (GGUF) | ~2,6B | 8K | Gemma Terms | GGUF | Alternativa de Google en el mismo rango de tamano |

La comparativa es orientativa: no hay datos de rendimiento del modelo Ferdowsi que permitan situarlo frente a estas alternativas. La principal desventaja frente a ellas es la falta de documentacion de licencia, idiomas y evaluaciones.

## Limitaciones y advertencias

- La model card no documenta la licencia del modelo base ni del repositorio GGUF: no se puede asumir uso comercial sin verificar los terminos en ClueyLabs/ferdowsi-2b-v1.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados; el riesgo de sesgo y de comportamiento deficiente en idiomas distintos del de entrenamiento es desconocido.
- Riesgo de alucinacion no evaluado: no existen benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta definido: es un artefacto sin validacion comunitaria visible.
- El tamano del repo (19,7 GB) se debe a la suma de todas las cuantizaciones; al descargar conviene seleccionar solo el archivo de la variante deseada.
- Para produccion se recomienda validar el modelo base en ClueyLabs/ferdowsi-2b-v1 y, si es posible, ejecutar evaluaciones propias antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-2b-v1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
