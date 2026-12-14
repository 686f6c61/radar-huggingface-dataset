# mradermacher/NeuralKybalion-7B-slerp-GGUF

## Resumen

NeuralKybalion-7B-slerp-GGUF es la version cuantizada en formato GGUF del modelo Kukedlc/NeuralKybalion-7B-slerp, un merge de modelos de 7.000 millones de parametros creado con la tecnica SLERP (spherical linear interpolation) mediante mergekit y lazymergekit. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF para llama.cpp y derivados, que distribuye el modelo en multiples niveles de compresion desde Q2_K hasta f16.

El modelo fusiona dos bases: NousResearch/Hermes-2-Pro-Mistral-7B, un fine-tune de Mistral-7B orientado a instrucciones, function calling y formato ChatML, y liminerity/M7-7b. Al tratarse de un merge SLERP, hereda la arquitectura transformer decoder-only de Mistral-7B con sus 7.241.732.096 parametros y no incorpora entrenamiento adicional propio, sino que combina los pesos de ambos progenitores.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 7B en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con un rango de tamanos que va de 2,8 GB (Q2_K) a 14,6 GB (f16). El modelo esta etiquetado unicamente para ingles y no declara licencia explicita en los metadatos, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Mistral-7B, fusion SLERP con mergekit/lazymergekit) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos base Mistral-7B suelen operar con 32.768 tokens, pero no se confirma aqui) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; no se ofrecen quants ponderados ni imatrix) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo SLERP entre NousResearch/Hermes-2-Pro-Mistral-7B y liminerity/M7-7b, generado con mergekit y lazymergekit. SLERP interpola esfericamente los tensores de ambos modelos padre, lo que produce un modelo resultante que combina caracteristicas de ambos sin un paso de entrenamiento adicional sobre datos nuevos. Por tanto, no hay informacion sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO propias de este merge; esas caracteristicas, si existen, proceden de los modelos base.

La arquitectura subyacente es la de Mistral-7B: transformer decoder-only con atencion de ventana deslizante (sliding window attention) y RoPE. Hermes-2-Pro-Mistral-7B aporta el ajuste a instrucciones y el soporte de function calling con formato ChatML, mientras que M7-7b contribuye con su propio fine-tune. El resultado es un modelo de chat que conserva la eficiencia de inferencia de la familia Mistral-7B y es compatible con el ecosistema GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones, heredado del ajuste de Hermes-2-Pro.
- Soporte de function calling y tool calling, segun las capacidades del modelo base Hermes-2-Pro-Mistral-7B (formato de llamadas a herramientas propio de NousResearch).
- Formato de prompt ChatML, compatible con plantillas de Hermes.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: al ser un modelo de 7B cuantizado a Q4_K_M (4,5 GB), puede ejecutarse en un portatil con GPU de 8 GB o incluso en CPU, gestionando dialogos multi-turno con un consumo de memoria contenido.
- Prototipado de agentes con tool calling: el linaje Hermes-2-Pro permite definir funciones y que el modelo emita llamadas estructuradas, util para construir agentes que consulten APIs o bases de datos en entornos de desarrollo.
- Generacion de codigo asistida en local: integrable en editores o pipelines mediante llama.cpp u Ollama, sin dependencia de servicios en la nube, adecuado para entornos con requisitos de privacidad.
- Experimentacion con tecnicas de merge: sirve como caso de estudio para investigadores que quieran evaluar como se comporta un SLERP de Hermes-2-Pro con M7-7b frente a los padres por separado.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecucion en Raspberry Pi 5 con 8 GB o en moviles de gama alta mediante llama.cpp, para tareas de generacion de texto acotadas.
- Chatbot de soporte interno sin conexion: al no requerir red, encaja en entornos air-gapped donde se necesita un asistente de texto en ingles con baja latencia y sin fuga de datos.
- Evaluacion comparativa de cuantizaciones: el amplio rango de quants (de Q2_K a f16) permite medir la degradacion de perplejidad y calidad en funcion del nivel de compresion para un merge concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto):
  - Q2_K: ~3,5 GB
  - Q3_K_M: ~4,5 GB
  - Q4_K_M: ~5,5 GB
  - Q5_K_M: ~6,5 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9 GB
  - f16: ~15,5 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para los quants altos; A100 o H100 no son necesarias para un 7B y solo tendrian sentido para servir muchas peticiones en paralelo.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q3_K_M o Q4_K_S) hasta una RTX 4090 (f16 sin problema).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores habria que usar los pesos originales en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del quant.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralKybalion-7B-slerp-GGUF | 7,24 B | no disponible | no disponible | GGUF | Merge SLERP de Hermes-2-Pro y M7-7b, solo ingles |
| NousResearch/Hermes-2-Pro-Mistral-7B | 7,24 B | 32.768 (segun model card del original) | Apache 2.0 (segun el original) | safetensors, GGUF | Modelo padre, function calling nativo, multilingue parcial |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Base de referencia de la familia, sin function calling nativo |
| liminerity/M7-7b | 7,24 B | no disponible | no disponible | safetensors | Segundo modelo padre del merge |

## Limitaciones y advertencias

- La licencia no esta declarada en los metadatos del repositorio; antes de un uso comercial hay que verificar la licencia del modelo base Kukedlc/NeuralKybalion-7B-slerp y de sus progenitores (Hermes-2-Pro-Mistral-7B es Apache 2.0, pero el merge puede arrastrar condiciones adicionales).
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Al ser un merge SLERP sin entrenamiento posterior, puede heredar inconsistencias de los padres y un riesgo de alucinacion similar o superior al de un fine-tune convencional.
- No se ofrecen quants ponderados ni imatrix, lo que limita la calidad en los niveles bajos (Q2_K, Q3_K_M) frente a alternativas con imatrix.
- La longitud de contexto efectiva no esta documentada para este merge; conviene validarla empiricamente antes de usarlo en tareas de contexto largo.
- El modelo tiene muy poca traccion (87 descargas, 1 like en el momento de la consulta), por lo que carece de validacion comunitaria extensa.
- No hay benchmarks publicados, asi que cualquier comparacion de calidad con otros 7B es especulativa.
- El repositorio ocupa 63,9 GB porque incluye todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NeuralKybalion-7B-slerp-GGUF
- Modelo base (merge original): https://huggingface.co/Kukedlc/NeuralKybalion-7B-slerp
- Modelo padre 1: https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B
- Modelo padre 2: https://huggingface.co/liminerity/M7-7b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NeuralKybalion-7B-slerp-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de quant: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
