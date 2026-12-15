# mradermacher/Gemma-4-31b-Persona-Voice-GGUF

## Resumen

mradermacher/Gemma-4-31b-Persona-Voice-GGUF es una coleccion de cuantizaciones GGUF del modelo ego-ai/Gemma-4-31B-Persona-Voice, un modelo de 30.697 millones de parametros orientado a interacciones de voz speech-to-speech, agentes de voz y conversaciones telefonicas. La ficha corresponde al repositorio de cuantizaciones publicado por mradermacher, no al modelo original: incluye versiones desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), ademas de dos ficheros mmproj (Q8_0 y f16) para el componente multimodal.

El modelo base esta etiquetado como Gemma 4 y combina capacidades de voz con un flujo conversacional orientado a agentes, con menciones explicitas a LiveKit y a llamadas telefonicas en las etiquetas. La licencia declarada es Apache 2.0 y el unico idioma soportado indicado es el ingles. El repositorio acumula 6.249 descargas y un total de 213,9 GB de tamano, lo que refleja el conjunto completo de ficheros GGUF disponibles.

Su relevancia actual radica en que permite ejecutar localmente un modelo de voz de ~31B con cuantizacion agresiva (Q4_K_M en 18,8 GB) en hardware de consumo de gama alta o en una unica GPU de datacenter, algo util para despliegues de agentes de voz con requisitos de privacidad o baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gemma4; no se detalla en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 213,9 GB (todos los ficheros) |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La informacion proporcionada unicamente identifica el modelo como perteneciente a la familia Gemma 4 y lo etiqueta con terminos como voice, speech-to-speech, voice-agent, phone-call, conversational, humanlike y livekit, lo que sugiere un entrenamiento orientado a conversacion de voz en tiempo real y a agentes telefonicos.

El repositorio de mradermacher es una cuantizacion estatica del modelo base, generada con convert_type hf y output_tensor_quantised. Se ofrecen tambien cuantizaciones con imatrix/weighted en un repositorio separado (Gemma-4-31b-Persona-Voice-i1-GGUF). No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Capacidades de voz speech-to-speech, segun las etiquetas del modelo.
- Orientado a agentes de voz y conversaciones telefonicas (phone-call, voice-agent).
- Integracion con LiveKit, segun la etiqueta livekit.
- Componente multimodal: los ficheros mmproj (Q8_0 y f16) indican soporte de entrada multimodal, aunque no se detalla que modalidades concretas.
- Compatibilidad declarada con transformers, vllm y endpoints_compatible.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo esta etiquetado como voice-agent y conversational, por lo que puede gestionar conversaciones habladas multi-turno en ingles; su cuantizacion Q4_K_M (18,8 GB) permite desplegarlo en una GPU de gama alta con latencia reducida.
- Centralitas telefonicas automatizadas: las etiquetas phone-call y livekit apuntan a su uso en flujos de llamada integrados con LiveKit para enrutamiento, toma de datos o soporte telefonico.
- Asistentes de voz locales con privacidad: al ejecutarse en formato GGUF con llama.cpp u Ollama, permite procesar audio y conversacion sin enviar datos a la nube.
- Prototipado de interfaces conversacionales humanlike: la etiqueta humanlike sugiere un entrenamiento orientado a naturalidad conversacional, adecuado para demos y pruebas de experiencia de usuario.
- Integracion en pipelines de agentes con vLLM: el tag vllm y endpoints_compatible permiten servirlo como endpoint compatible con APIs de chat para orquestar agentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, util para medir el compromiso calidad/tamano en un modelo de ~31B antes de fijar una version de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - mmproj: 0,9 GB (Q8_0) o 1,3 GB (f16)
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, Q4_K_M (~18,8 GB) encaja en GPUs de 24 GB como RTX 4090 o A10G; Q8_0 (~32,7 GB) requiere 40-48 GB (A100 40GB, L40S, A6000) o repartir entre varias GPUs.
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y margen muy ajustado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y transformers para el modelo base en safetensors; endpoints_compatible para servir como API.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo base, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31b-Persona-Voice (GGUF) | ~30,7B | no disponible | Apache 2.0 | GGUF | Enfoque voz/agente, solo ingles |
| Gemma-4-31B-Persona-Voice (base) | ~30,7B | no disponible | Apache 2.0 | safetensors | Modelo original de ego-ai |
| Gemma-4-31b-Persona-Voice-i1-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF (imatrix) | Mismo modelo con cuantizacion ponderada |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar conversaciones largas o documentos extensos.
- Arquitectura y entrenamiento no documentados: no hay datos sobre tokens de entrenamiento, dataset ni alineacion, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de voz en tiempo real el riesgo de respuestas incorrectas es relevante y debe mitigarse con validacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base ego-ai/Gemma-4-31B-Persona-Voice por si anade restricciones adicionales.
- Repositorio de cuantizacion: el autor es mradermacher, no el desarrollador original; los ficheros GGUF son derivados y su calidad depende del proceso de cuantizacion.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como lower quality y recomienda Q4_K_S y Q4_K_M como fast, recommended.
- El componente multimodal requiere cargar el fichero mmproj correspondiente; sin el, las capacidades multimodales no estaran disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-31b-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-31b-Persona-Voice-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-31b-Persona-Voice-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
