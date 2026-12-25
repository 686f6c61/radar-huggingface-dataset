# mradermacher/Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo juliannode/Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly, publicada por mradermacher. El modelo base deriva de Qwen2.5-0.5B-Instruct y ha sido ajustado mediante RL-Swarm con GRPO (Group Relative Policy Optimization) usando la libreria TRL, en el contexto del ecosistema Gensyn. El identificador "peaceful exotic butterfly" corresponde a una personalidad o agente concreto del enjambre de entrenamiento.

Con 494.032.768 parametros (aproximadamente 0,5 mil millones), el modelo esta disenado para ejecucion en hardware muy modesto, incluyendo CPU y GPUs de consumo. Esta cuantizacion facilita el despliegue local con llama.cpp, Ollama u otros runtimes compatibles con GGUF, con ficheros que van desde 0,4 GB (Q2_K, Q3_K_S) hasta 1,1 GB (f16). Es relevante para desarrolladores que quieran experimentar con modelos ajustados por RL en entornos con recursos limitados o integrar agentes pequenos en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Tamano del repo | 5,4 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre ese checkpoint se aplico un ajuste con RL-Swarm y GRPO (Group Relative Policy Optimization) mediante TRL, segun las etiquetas de la model card. GRPO es una variante de policy optimization que estima ventajas relativas dentro de grupos de respuestas generadas, eliminando la necesidad de un modelo critico separado y reduciendo el coste de memoria del entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio procedimiento de RL-Swarm. Las cuantizaciones publicadas son estaticas (quantize_version 2, output_tensor_quantised 1); existe una version separada con cuantizaciones ponderadas/imatrix en el repositorio -i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste instruct de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, reforzados potencialmente por el ajuste GRPO.
- Capacidad de mantener conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Soporte multilingue limitado al ingles segun la etiqueta language: en.

## Casos de uso

- Prototipado local de agentes conversacionales: el modelo cabe en 0,4-0,6 GB en cuantizaciones Q4/Q5, lo que permite ejecutar un chatbot en un portatil sin GPU dedicada mediante llama.cpp u Ollama.
- Experimentacion con RL-Swarm y GRPO: util como referencia para reproducir o comparar el efecto del ajuste por refuerzo sobre un modelo base pequeno antes de escalar a tamanos mayores.
- Evaluacion de personalidades de agente: el identificador "peaceful exotic butterfly" sugiere un agente con comportamiento especifico; puede usarse para estudiar como el RL modifica el estilo de respuesta frente al Qwen2.5-0.5B-Instruct original.
- Clasificacion y etiquetado de texto en ingles: con 0,5B parametros y baja latencia, es adecuado para tareas de extraccion o categorizacion en lotes sobre CPU.
- Generacion de texto en entornos embebidos o edge: el fichero Q4_K_M de 0,5 GB permite integrar generacion de texto en dispositivos con poca memoria.
- Investigacion academica sobre alineacion: comparar respuestas del modelo ajustado con GRPO frente al checkpoint instruct base para medir cambios en helpfulness y estilo.
- Educacion y demos: modelo ligero para ensenar tecnicas de cuantizacion GGUF y despliegue con transformers/llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 1,5 GB segun cuantizacion (Q2_K ~0,4 GB, Q4_K_M ~0,5 GB, Q8_0 ~0,6 GB, f16 ~1,1 GB), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 0,5B parametros se espera generacion en tiempo real en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-GGUF (este) | 494M | no disponible | no disponible | GGUF | Ajustado con GRPO/RL-Swarm |
| Qwen2.5-0.5B-Instruct (original) | ~494M | 32K (segun documentacion de Qwen2.5, no verificada aqui) | Apache 2.0 (segun Qwen, no verificada en esta ficha) | safetensors, GGUF | Modelo instruct base sin ajuste RL-Swarm |
| Qwen2.5-0.5B-Instruct-GGUF (mradermacher) | ~494M | no disponible | no disponible | GGUF | Cuantizacion del modelo instruct original |
| SmolLM2-360M-Instruct | 360M | no disponible | no disponible | safetensors, GGUF | Alternativa de tamano similar para edge |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de mayor tamano; alto riesgo de alucinacion.
- Entrenado y etiquetado solo en ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La licencia no esta indicada en la informacion disponible; debe verificarse en el repositorio del modelo base antes de cualquier uso comercial.
- El ajuste RL-Swarm con GRPO puede introducir sesgos o comportamientos especificos de la personalidad "peaceful exotic butterfly" que no estan documentados.
- No se documenta la longitud de contexto soportada en esta ficha; debe consultarse el modelo base Qwen2.5-0.5B-Instruct.
- Las cuantizaciones Q2_K y Q3_K_S son de baja calidad; para produccion se recomienda Q4_K_M o superior.
- No hay benchmarks publicados que permitan validar el efecto del ajuste GRPO frente al modelo instruct original.
- Repositorio con 128 descargas y 0 likes: comunidad muy reducida, sin validacion externa significativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-GGUF
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-i1-GGUF
- Modelo base: https://huggingface.co/juliannode/Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-0.5B-Instruct-Gensyn-Swarm-peaceful_exotic_butterfly-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH: https://www.nethype.de/
