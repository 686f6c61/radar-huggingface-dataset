# mradermacher/Tema_Q-X10-Thinking-i1-GGUF

## Resumen

Tema_Q-X10-Thinking-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo temaq-org/Tema_Q-X10-Thinking, publicada por mradermacher. El modelo original es un transformer de tipo instruccional, etiquetado como "agent" y "multilingual", con un modo de razonamiento implícito en su denominación ("Thinking") y con orientación explícita a contenido sin filtros ("uncensored", "non-censored", "unfiltered"). Los metadatos del Hub indican 31.577.940.288 parámetros totales (aproximadamente 31,6 mil millones), lo que sitúa al modelo en la categoría de 30B.

La relevancia de esta publicación es práctica: permite ejecutar localmente un modelo de ~31,6B en hardware de consumo o en servidores modestos mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF, con opciones desde 18 GB (cuantizaciones IQ1/IQ2) hasta 33,6 GB (Q6_K). El repositorio ocupa 459,6 GB porque agrupa más de veinte variantes de cuantización; el usuario solo necesita descargar la variante elegida.

No obstante, la información pública disponible es escasa: la model card del cuantizador se limita a listar las variantes GGUF, enlaces y notas de calidad, sin datos sobre arquitectura interna, contexto, idiomas oficiales, licencia ni benchmarks. Todo dato no presente en la fuente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo exacto, número de capas y atención: no disponible) |
| Parametros totales | 31.577.940.288 (~31,6B) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más archivo imatrix) |
| Idiomas soportados | ja, en, zh (según model card); no se detalla cobertura más amplia |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base original se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo base como transformer, instruction-tuned, agent, multilingual, uncensored y non-censored, con librería transformers. No se especifica si es denso o MoE, aunque el recuento de pesos completos (~31,6B) sugiere un modelo denso de la clase 30B; no hay confirmación pública. Tampoco se documentan el número de capas, dimensiones ocultas, mecanismo de atención, contexto nativo ni innovaciones técnicas como decodificación especulativa o atención lineal.

En cuanto al entrenamiento, la fuente no aporta datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni proceso de alineación. Las etiquetas "uncensored" y "unfiltered" sugieren que el ajuste instruccional evitó filtros de contenido, pero no se describe la metodología. El sufijo "Thinking" del nombre sugiere un modo de razonamiento, probablemente con etiquetas think en los prompts del modelo base; sin embargo, la model card del cuantizador no lo confirma ni documenta su uso. Las cuantizaciones i1 emplean imatrix generado por mradermacher (con apoyo de @nicoboss) y la conversión se realizó desde pesos Hugging Face (convert_type: hf, quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generación de texto conversacional e instruccional (tags: instruction-tuned, conversational).
- Razonamiento de múltiples pasos y uso como agente, según las etiquetas agent y transformer; la etiqueta agent suele implicar soporte de tool calling o function calling, aunque no está confirmado en la fuente.
- Multilingüe: la model card declara ja, en y zh; no hay evidencia de otros idiomas.
- Respuestas sin filtros de contenido ("uncensored", "unfiltered"): orientado a casos donde no se desea censura en el filtrado, con las advertencias correspondientes.
- Modo de razonamiento inferido por el nombre del modelo base ("Thinking"); el uso exacto de etiquetas think no está documentado en la ficha del cuantizador.
- Compatible con endpoints/API (tag endpoints_compatible).
- No se documentan capacidades de visión, audio o entrenamiento multimodal.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M (24,6 GB) o IQ4_XS (18,1 GB), el modelo puede ejecutarse en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) o en configuraciones híbridas CPU+GPU mediante llama.cpp u Ollama, lo que permite prototipar sin infraestructura en la nube.
- Investigación sobre modelos sin filtros: el modelo se posiciona como "uncensored", por lo que es útil para estudiar el comportamiento de LLM con menos restricciones de rechazo, o para evaluaciones de resiliencia (red-teaming) con fines de investigación.
- Asistente conversacional en ja/en/zh: para equipos que necesitan un único modelo multilingüe que cubra japonés, inglés y chino, la cuantización permite desplegar una única variante GGUF con llama.cpp o servidores compatibles GGUF.
- Agentes y tool calling (si se confirma soporte): integración en pipelines de automatización multi-paso en entornos controlados, aprovechando la etiqueta agent y el modo de razonamiento del modelo base; no está documentado el formato exacto de herramientas, por lo que requiere pruebas previas.
- Análisis de calidad de cuantizaciones: el repositorio incluye veintitrés variantes más el archivo imatrix, lo que permite a investigadores comparar la degradación de perplejidad entre IQ2/IQ3 y Q4/Q5/Q6 (mradermacher enlaza gráficos comparativos de ikawrakow y notas de Artefact2).
- Fine-tuning o adaptación posterior: puesto que el modelo base (temaq-org/Tema_Q-X10-Thinking) está en formato transformers con safetensors, los equipos pueden hacer LoRA/fine-tuning sobre el original y luego cuantizar a GGUF con el imatrix publicado.
- Evaluación de requisitos de memoria para modelos ~30B: los tamaños del repositorio (18,0 GB para IQ1–IQ3 hasta 33,6 GB para Q6_K) sirven como referencia concreta para planificar despliegues en GPUs de 24-48 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el archivo de pesos más el margen de KV cache y activaciones):
  - i1-IQ1_S / IQ1_M / IQ2_XXS–IQ2_M / Q2_K / IQ3_XXS–IQ3_XS / Q3_K_S / IQ4_XS / Q4_0 / Q2_K_S / IQ3_M: aproximadamente 18,0–18,2 GB de archivo; inferencia completa en GPU requiere ~20-22 GB de VRAM, con penalización de calidad significativa (etiquetas "for the desperate", "lower quality", "very low quality").
  - i1-Q3_K_M: 19,9 GB; i1-Q4_1: 20,0 GB; i1-Q3_K_L: 20,8 GB.
  - i1-Q4_K_S: 22,0 GB ("optimal size/speed/quality"); i1-Q4_K_M: 24,6 GB ("fast, recommended").
  - i1-Q5_K_S: 23,9 GB; i1-Q5_K_M: 26,1 GB.
  - i1-Q6_K: 33,6 GB ("practically like static Q6_K").
- GPU recomendadas: para Q4_K_M en GPU única se necesita un mínimo de ~26-28 GB efectivos, lo que exige A6000/A40 (48 GB), L40S, A100 (40/80 GB) o H100; en RTX 4090 (24 GB) encajarían IQ4_XS (18,1 GB) o Q4_K_S (22,0 GB) con margen limitado para contexto. Con dos RTX 3090/4090 (24 GB cada una) se puede repartir el modelo por capas en llama.cpp y ejecutar Q4_K_M/Q5_K_M con contexto largo.
- ¿Cabe en GPU consumer? Sí, en GPUs de 24 GB con cuantizaciones IQ2–IQ4; también en configuraciones con GPU de 16 GB usando offload parcial a CPU y RAM del sistema, a costa de latencia.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama (importando el archivo), LM Studio, text-generation-webui, koboldcpp, y servidores GGUF compatibles con la OpenAI API (tag endpoints_compatible). vLLM y TGI con GGUF tienen soporte experimental y rendimiento inferior al de safetensors; para producción en esos frameworks conviene el modelo base original.
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia estructural, un modelo denso de ~31,6B en Q4_K_M ocupa 24,6 GB y en una RTX 4090 con offload parcial la generación rápida es limitada; en A100 80 GB o H100 la experiencia es fluida para un solo stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| Tema_Q-X10-Thinking-i1-GGUF | ~31,6B | no disponible | no disponible | Sí (este repo, i1/imatrix) | Multilingüe ja/en/zh, uncensored, etiqueta agent |
| temaq-org/Tema_Q-X10-Thinking (base) | ~31,6B | no disponible | no disponible | No (safetensors/transformers) | Modelo original sin cuantizar |
| mradermacher/Tema_Q-X10-Thinking-GGUF | ~31,6B | no disponible | no disponible | Sí (cuantizaciones estáticas) | Versión estática del mismo modelo, sin imatrix |
| Alternativas de la misma clase (~30B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de ~30B con características equivalentes en la búsqueda realizada; la comparativa se limita al mismo modelo base y a su versión estática.

## Limitaciones y advertencias

- Ausencia de licencia declarada: sin licencia explícita no se puede asumir uso comercial; es necesario contactar al autor del modelo base (temaq-org) antes de desplegar en producción.
- Datos críticos no disponibles: contexto máximo, metodología de entrenamiento, datos de alineación, benchmarks, y arquitectura exacta (denso vs. MoE) no están documentados. Cualquier afirmación sobre calidad debe validarse empíricamente.
- Riesgo de alucinación: como cualquier LLM de 30B sin benchmarks publicados, no hay garantía de fiabilidad; requiere evaluación propia.
- Modelo "uncensored/unfiltered": puede generar contenido sensible, ofensivo o inseguro sin rechazos; no es adecuado para aplicaciones orientadas al público general sin una capa de moderación adicional.
- Cuantizaciones extremas (IQ1, IQ2, Q2_K, IQ3_XXS): el propio autor las marca como "for the desperate", "mostly desperate", "lower quality" o "very low quality"; no se recomiendan para producción.
- Idiomas limitados a ja, en y zh según la model card; el rendimiento en castellano no está verificado y probablemente sea inferior.
- El repositorio pesa 459,6 GB en total: descargar el repo completo es inviable en la mayoría de entornos; hay que seleccionar un único archivo GGUF.
- Sin documentación de tool calling/agent: aunque el tag "agent" aparece, no se especifica formato de herramientas, por lo que la integración requiere pruebas previas.
- Posible uso de etiquetas think en la salida: el modelo se llama "Thinking" y conviene verificar empíricamente si emite razonamiento en etiquetas think antes de integrarlo en un pipeline que no las espere.
- Contexto desconocido: no se puede planificar un caso de uso que dependa de una ventana larga sin medirla previamente.
- Sin garantías de reproducibilidad: el proceso de cuantización imatrix es de terceros y no se publican métricas de perplejidad del propio repo.

## Enlaces

- Repositorio GGUF i1 (este modelo): https://huggingface.co/mradermacher/Tema_Q-X10-Thinking-i1-GGUF
- Modelo base original: https://huggingface.co/temaq-org/Tema_Q-X10-Thinking
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Tema_Q-X10-Thinking-GGUF
- Vista general y lista de descargas de mradermacher: https://hf.tst.eu/model#Tema_Q-X10-Thinking-i1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher (nethype GmbH): https://www.nethype.de/
