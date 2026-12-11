# mradermacher/Patent-Instruct-LLaMA-Pro-GGUF

## Resumen

Patent-Instruct-LLaMA-Pro-GGUF es la version cuantizada en formato GGUF del modelo arcee-ai/Patent-Instruct-LLaMA-Pro, un merge de modelos realizado con mergekit que combina arcee-ai/Patent-Instruct-7b y TencentARC/LLaMA-Pro-8B-Instruct. El resultado es un modelo conversacional de aproximadamente 8.357 millones de parametros orientado a tareas de dominio juridico y de patentes, aunque hereda las capacidades generales de sus componentes. Las cuantizaciones las publica mradermacher, un conocido creador de quants de la comunidad, no el autor original del modelo.

El modelo resuelve el problema de desplegar un modelo especializado en redaccion y analisis de patentes en hardware de consumo, ofreciendo desde cuantizaciones de 3,2 GB (Q2_K) hasta versiones f16 de 16,8 GB. Al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners ligeros, lo que facilita su uso local sin necesidad de GPU de datacenter.

La relevancia actual radica en su nicho: combina el ajuste instructivo de Arcee AI para patentes con la arquitectura LLaMA-Pro de TencentARC, pensada para extender el contexto de LLaMA mediante bloques adicionales. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para despachos de propiedad industrial y herramientas de analisis documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de LLaMA (merge con mergekit) |
| Parametros totales | 8.357.482.496 (~8,36 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo es un merge estatico generado con mergekit a partir de dos modelos base: arcee-ai/Patent-Instruct-7b y TencentARC/LLaMA-Pro-8B-Instruct. LLaMA-Pro es una arquitectura que anade bloques transformer adicionales a un LLaMA base para extender la longitud de contexto efectiva; al fusionarlo con el ajuste instructivo de Arcee AI especializado en patentes, se busca conservar tanto la ventana extendida como el comportamiento conversacional y de dominio juridico.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, ni si hubo fases de RLHF o DPO en la informacion proporcionada. Al tratarse de un merge, no hay un entrenamiento adicional: los pesos resultan de la combinacion ponderada de los tensores de los modelos origen. Las cuantizaciones publicadas por mradermacher son estaticas (quantize_version 2, output_tensor_quantised 1) y no incluyen variantes con imatrix, segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste instructivo de Arcee AI.
- Redaccion y analisis de documentos de patentes: descripciones, reivindicaciones y resumenes, dado el ajuste especifico del modelo base.
- Razonamiento instructivo general y respuesta a preguntas sobre documentacion tecnica.
- Soporte de conversaciones multi-turno con formato chat (pipeline conversational).
- Capacidad de contexto potencialmente extendida por la componente LLaMA-Pro (longitud exacta no disponible).
- No se documenta soporte de tool calling, function calling, agentes o vision en la informacion proporcionada.
- Multilingue limitado al ingles segun la model card.

## Casos de uso

- Redaccion asistida de borradores de patentes: el modelo puede generar descripciones tecnicas y reivindicaciones a partir de notas del inventor, aprovechando su ajuste en dominio de patentes y su naturaleza instructiva.
- Analisis de reivindicaciones y deteccion de ambiguedades: util para revisar borradores antes de presentacion, comparando el lenguaje con practicas habituales de redaccion de patentes.
- Resumen de documentacion tecnica y scientifica: sintesis de papers y fichas tecnicas en ingles para equipos de I+D, apoyandose en la ventana de contexto potencialmente extendida.
- Despliegue local en estaciones de trabajo de despachos de propiedad industrial: las cuantizaciones Q4_K_M (5,2 GB) o Q5_K_M (6,0 GB) caben en GPU de consumo y permiten confidencialidad de documentos sensibles.
- Chatbot interno de consulta sobre normativa y procedimientos: al ser instructivo y conversacional, puede integrarse en un asistente interno que responda preguntas sobre tramitacion y plazos.
- Prototipado rapido en entornos con Ollama o llama.cpp: ideal para validar ideas de producto sobre analisis de patentes antes de invertir en modelos mayores o APIs comerciales.
- Generacion de resumentes de patentes para bases de datos internas: procesado por lotes de documentos en ingles con cuantizaciones Q4 o Q5 para equilibrar coste y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto): Q2_K ~4 GB; Q4_K_M ~6-7 GB; Q5_K_M ~7-8 GB; Q6_K ~8-9 GB; Q8_0 ~10-11 GB; f16 ~17-18 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; RTX 4090 24 GB para f16 con contexto amplio; A100/H100 solo si se necesita servir a muchos usuarios concurrentes.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q2_K hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runner compatible con GGUF. Para safetensors originales, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de ~8 B en Q4_K_M sobre una RTX 4090 suele superar las decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Patent-Instruct-LLaMA-Pro (este) | 8,36 B | No disponible | Apache 2.0 | GGUF, safetensors | Merge especializado en patentes |
| arcee-ai/Patent-Instruct-7b | ~7 B | No disponible | Ver model card original | safetensors | Componente del merge, ajuste en patentes |
| TencentARC/LLaMA-Pro-8B-Instruct | ~8 B | Extendida (LLaMA-Pro) | Ver model card original | safetensors | Componente del merge, contexto extendido |
| Meta-Llama-3-8B-Instruct | 8 B | 8.192 tokens | Llama 3 Community License | safetensors, GGUF | Referencia generalista de mismo tamano |

La comparativa con Llama 3 8B Instruct es orientativa: este modelo parte de una generacion anterior de LLaMA y su ventaja esta en el ajuste de dominio, no en rendimiento general. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Alucinacion: como todo modelo generativo, puede inventar referencias normativas, numeros de patente o plazos; requiere revision humana en contextos juridicos.
- Es un merge sin entrenamiento adicional: la calidad depende de la compatibilidad de los tensores fusionados y puede presentar degradaciones frente a los modelos originales.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- Longitud de contexto no verificada: aunque LLaMA-Pro esta disenada para contexto extendido, no se confirma en la model card del merge.
- Cuantizaciones estaticas sin imatrix: las versiones Q2 y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base originales por si imponen condiciones adicionales.
- El repo ocupa 73,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Patent-Instruct-LLaMA-Pro-GGUF
- Modelo base del merge: https://huggingface.co/arcee-ai/Patent-Instruct-LLaMA-Pro
- Componente 1: https://huggingface.co/arcee-ai/Patent-Instruct-7b
- Componente 2: https://huggingface.co/TencentARC/LLaMA-Pro-8B-Instruct
- Pagina de descargas del autor de quants: https://hf.tst.eu/model#Patent-Instruct-LLaMA-Pro-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
