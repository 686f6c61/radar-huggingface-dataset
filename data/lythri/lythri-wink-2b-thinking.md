# Lythri/Lythri-Wink-2B-Thinking

## Resumen

Lythri-Wink-2B-Thinking es un modelo de lenguaje de la familia Lythri 2.0, desarrollado por Lythri, orientado a conversacion en dispositivo y apoyo emocional. Cuenta con 2.522.816.159 parametros totales, de los cuales 1,48B son activos, lo que indica una arquitectura de mezcla de expertos (MoE) de tamano compacto. Deriva mediante ajuste fino del modelo base Lythri/Lythri-Wink-2B-pt y anade un paso breve de razonamiento antes de cada respuesta.

Su relevancia radica en combinar un perfil de despliegue ligero (el repositorio ocupa 5,1 GB en safetensors) con soporte explicito de comprension emocional, conversaciones multiturno y personalizacion mediante prompt de sistema. Se distribuye bajo licencia Apache 2.0 y con arquitectura declarada como "gemma4" en los metadatos del Hub, lo que facilita su integracion en pipelines de transformers y en entornos compatibles con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), etiquetada como "gemma4" en los metadatos del Hub |
| Parametros totales | 2.522.816.159 (2,52B) |
| Parametros activos | 1,48B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se usa bfloat16 en el ejemplo oficial) |
| Idiomas soportados | No disponible (la model card indica que el idioma se puede fijar mediante mensaje de sistema) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 2,52B de parametros totales y 1,48B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la top-k de enrutamiento ni el mecanismo de atencion concreto. Procede de un ajuste fino sobre Lythri/Lythri-Wink-2B-pt y anade una fase de razonamiento previo a la respuesta: el modelo emite un bloque interno de pensamiento antes del texto visible, delimitado por etiquetas think y un canal de salida, tal y como se refleja en el codigo de ejemplo (la respuesta se extrae tras el token de cierre de canal).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card si documenta que el modelo admite prompt de sistema para definir personalidad, tono e idioma, y que en conversaciones multiturno utiliza los turnos previos tanto del usuario como del asistente, recomendando conservar unicamente las respuestas visibles en el historial.

## Capacidades

- Generacion de texto conversacional con soporte multiturno, usando turnos previos del usuario y del asistente.
- Razonamiento breve previo a la respuesta (modo thinking) para considerar el estado emocional del usuario y el tono adecuado.
- Comprension emocional y apoyo emocional, orientada a conversaciones de acompanamiento.
- Escritura creativa, segun las etiquetas del modelo.
- Personalizacion mediante prompt de sistema (personalidad, tono e idioma).
- Procesamiento de entrada de tipo imagen-texto a texto segun la etiqueta "image-text-to-text"; no se detallan modalidades concretas.
- Capacidades generales de conocimiento, razonamiento y matematicas limitadas, segun los benchmarks disponibles.
- No se documenta soporte de tool calling ni de function calling.

## Casos de uso

- Asistente de apoyo emocional en dispositivo: el modelo puede mantener conversaciones multiturno en las que interpreta el estado emocional del usuario y ajusta el tono, con un coste de inferencia reducido gracias a los 1,48B de parametros activos, adecuado para ejecucion local en hardware de consumo.
- Aplicaciones de acompanamiento y bienestar en movil: el uso de prompt de sistema permite fijar la personalidad y el idioma del asistente, lo que simplifica la configuracion de diferentes perfiles de acompanante por parte del desarrollador.
- Chatbot de atencion cercana en portal de cliente: el modelo puede gestionar conversaciones de varias vueltas conservando el historial visible; su tamano compacto permite desplegarlo en servidores modestos sin GPU de gran capacidad.
- Generacion de texto creativo asistido: las etiquetas de escritura creativa y el modo de razonamiento breve permiten usarlo para redactar borradores con un tono controlado mediante el prompt de sistema.
- Prototipado rapido y evaluacion academica de modelos MoE pequenos: su licencia Apache 2.0 y el formato safetensors con loaders de transformers hacen viable integrarlo en cuadernos y pipelines de investigacion sobre modelos conversacionales compactos.
- Integracion en entornos compatibles con endpoints: el modelo esta marcado como "endpoints_compatible", por lo que puede servir mediante la infraestructura de inferencia del Hub para pruebas y demos.
- Filtrado por razonamiento previo: el bloque de pensamiento interno puede aprovecharse para revisar la respuesta antes de mostrarla, aunque los benchmarks muestran una capacidad matematica y de codigo muy limitada.

## Benchmarks y rendimiento

La model card publica una comparativa con Lythri-Wink-2B, tomando para la columna Thinking el mejor resultado de las configuraciones probadas. Los ajustes de evaluacion difieren entre modelos.

| Benchmark | Lythri-Wink-2B | Lythri-Wink-2B-Thinking |
|---|---|---|
| MMLU | 39,32 | 38,75 |
| ARC-C | 41,13 | 41,72 |
| HellaSwag | 58,65 | 57,79 |
| SocialIQA | 45,24 | 37,67 |
| GPQA Diamond | 23,23 | 28,79 |
| GSM8K | 13,04 | 14,94 |
| HumanEval | 7,93 | 8,54 |
| IFEval | 23,48 | 22,74 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; con 2,52B de parametros totales en bfloat16 el peso ocuparia aproximadamente 5 GB, mas los estados de la cache KV, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; el modelo esta etiquetado como "on-device", lo que sugiere intencion de ejecucion local, pero no se especifican GPU compatibles.
- Opciones de despliegue: transformers con AutoModelForCausalLM y dtype bfloat16; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion de generacion recomendada por el autor: temperature 0,8, top_p 0,95, top_k 64, max_new_tokens 1024, repetition_penalty 1,05 y muestreo activado. El ejemplo advierte de que hay que aumentar max_new_tokens si el bloque de pensamiento se corta antes de cerrarse.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lythri-Wink-2B-Thinking | 2,52B (1,48B activos) | No disponible | Apache 2.0 | Hugging Face |
| Lythri-Wink-2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria y tamano en el material proporcionado. La unica referencia interna es Lythri-Wink-2B, que obtiene mejores resultados en MMLU, HellaSwag, SocialIQA e IFEval, mientras que Thinking mejora en ARC-C, GPQA Diamond, GSM8K y HumanEval.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alulcinacion: el modelo obtiene un 8,54 en HumanEval y un 14,94 en GSM8K, lo que indica una capacidad muy limitada para codigo y matematicas y un riesgo alto de respuestas incorrectas en tareas factuales o de calculo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas soportados tampoco; el idioma debe fijarse manualmente mediante prompt de sistema.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, segun la informacion disponible.
- Caveat de produccion: la respuesta incluye un bloque de pensamiento interno que debe filtrarse antes de mostrarla; el codigo de ejemplo extrae el texto tras el cierre de canal, y hay que dimensionar max_new_tokens para evitar cortes. En multiturno solo deben conservarse las respuestas visibles.
- El modelo esta orientado a apoyo emocional y conversacion; no dispone de mecanismos documentados de tool calling ni de agentes.
- Los benchmarks se han evaluado con configuraciones distintas entre los dos modelos comparados, por lo que la comparacion no es estrictamente homogenea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe tecnico (Zenodo): https://zenodo.org/records/23179312
- Banner del modelo: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
