# abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF

## Resumen

Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF es la distribucion en formato GGUF del modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, publicado por Abacus.AI. Parte de meta-llama/Llama-3.3-70B-Instruct y le incorpora una DIAL (Dynamic Inference-Time Activation Levels) fusionada en los pesos: un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin fine-tune, sin adaptador y sin system prompt.

El objetivo es reducir la tasa de alucinacion en tareas de fidelidad a la fuente. Segun la model card, la tasa HHEM medica el conjunto publico de Vectara baja de un 2,49% a un 0,50% tras fusionar la DIAL. El repositorio GGUF facilita su ejecucion en llama.cpp, Ollama y LM Studio mediante cuantizaciones que van desde IQ4_XS (37,90 GB) hasta Q8_0 (74,98 GB).

Es relevante ahora porque ofrece un mecanismo de ajuste de comportamiento en tiempo de inferencia sin reentrenar, orientado a reducir alucinaciones con un sobrecoste de pesos nulo (la DIAL se fusiona) y compatible con el ecosistema llama.cpp. El modelo es solo texto y conserva la licencia llama3.3 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama-3.3-70B-Instruct, con DIAL fusionada en los pesos |
| Parametros totales | 70.553.706.560 (70,55 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto usado en las mediciones de memoria; soporte mas alla no disponible) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF), con importance matrix incluida |
| Idiomas soportados | no disponible |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de 70,55 mil millones de parametros, heredada de meta-llama/Llama-3.3-70B-Instruct. Sobre esa base Abacus.AI fusiona una DIAL: un fichero de niveles de activacion que modifica el comportamiento del modelo en tiempo de inferencia sin adaptador ni system prompt. La quantizacion GGUF se construyo con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, aplicando una importance matrix (imatrix.gguf) para la cuantizacion con matrices de importancia.

Los detalles de datos de entrenamiento del modelo base y de la construccion de la DIAL no se especifican en la informacion disponible; se remite a la model card del repositorio principal para el detalle y las advertencias. Las cifras de la model card se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF. Los ficheros publicados se validaron en llama-server con peticiones de chat y de tool calling. Cada cuantizacion se distribuye con su tamano y su Memoria GPU estimada a 32K de contexto.

## Capacidades

- Generacion de texto conversacional en ingles (el modelo es solo texto).
- Razonamiento y codigo implicitos en Llama-3.3-70B-Instruct; las capacidades especificas de la DIAL se orientan a fidelidad y reduccion de alucinacion.
- Soporte de tool calling / function calling: la model card indica que los ficheros se probaron con una tool call.
- Cuantizacion con importance matrix para reducir perdida de calidad en la conversión a GGUF.
- Compatible con llama.cpp, Ollama y LM Studio; usa `--jinja` para plantillas de chat.
- Decodificacion greedy recomendada para reproducir los numeros de la model card (`--temp 0`).
- Capacidad de vision, audio o thinking mode: no disponible.

## Casos de uso

- **Respuestas con grounding en documentacion**: integrar el GGUF en un pipeline RAG donde el modelo redacta respuestas atribuidas a los fragmentos recuperados; la DIAL reduce la tasa de alucinacion segun HHEM, por que es adecuado: el objetivo explicito de la DIAL es la fidelidad.
- **Servidores de inferencia on-premise**: desplegar en llama-server con `--jinja -c 32768 --temp 0` para atencion al cliente o asistentes internos; el GGUF con Q4_K_M requiere ~51 GB de GPU, por que es adecuado: evita dependencia de APIs y permite control de datos.
- **Agentes con tool calling**: usar el modelo como planificador que invoca funciones mediante la plantilla de chat; los ficheros se validaron con tool calls en llama-server, por que es adecuado: el soporte de tools y el contexto de 32K permiten mantener estado de la tarea.
- **Generacion y revision de codigo en CI/CD**: tareas de revision, generacion de tests o documentacion; el modelo es de proposito general de 70B, por que es adecuado: rendimiento competitivo dentro de Llama-3.3-70B-Instruct.
- **Aplicaciones de escritorio con LM Studio/Ollama**: distribuir el modelo cuantizado a estaciones de trabajo con GPU de 48-80 GB para prototipado local, por que es adecuado: soporte directo `ollama run hf.co/...`.
- **Evaluacion de fidelidad en produccion**: comparar respuestas del modelo con y sin DIAL sobre conjuntos como el de Vectara, por que es adecuado: la model card expone la metodologia y las cifras de referencia.

## Benchmarks y rendimiento

| Metrica | Smaug-Llama-3.3-70B-Instruct-Faithful | Notas |
|---|---|---|
| HHEM hallucination rate (Vectara public set) | 2,49% → 0,50% | Model card; medido sobre pesos bf16 del repositorio principal |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Las cifras de la model card se midieron sobre pesos bf16, no sobre estas cuantizaciones GGUF.

## Requisitos de hardware

- Memoria GPU estimada (un slot, contexto de 32.768 tokens, todas las capas en GPU, sin proyector): IQ4_XS 46,8 GiB; Q4_K_M 51,0 GiB; Q5_K_M 57,8 GiB; Q6_K 65,1 GiB; Q8_0 80,8 GiB.
- GPU recomendadas: A100/H100 80 GB para Q8_0, Q6_K o Q5_K_M; RTX 6000 Ada / A6000 48 GB o A100 40 GB para Q4_K_M o IQ4_XS (con margen ajustado).
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPU de 32 GB; requiere al menos ~48 GB para las cuantizaciones mas bajas y contexto 32K.
- Despliegue: llama.cpp (`llama-server -hf ... --jinja`), Ollama y LM Studio. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; la model card no publica mediciones.
- Ejecucion sin GPU: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF | 70,55 B | 32.768 (contexto de las mediciones) | HHEM 0,50% | llama3.3 | GGUF cuantizados |
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful | 70,55 B | no disponible | HHEM 0,50% (bf16) | llama3.3 | pesos bf16 en HF |
| meta-llama/Llama-3.3-70B-Instruct | 70,55 B | no disponible en la informacion | no disponible | llama3.3 | repositorio gateado |

El resto de alternativas de la misma categoria (p. ej. otros 70B cuantizados) no estan cubiertas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: no admite entrada de imagenes ni audio.
- Las cifras de HHEM (2,49% → 0,50%) se midieron sobre pesos bf16 del repositorio principal, no sobre los ficheros GGUF; las cuantizaciones pueden comportarse ligeramente distinto.
- No se proporcionan datos de sesgos, idiomas soportados ni contexto maximo oficial; consultar la model card del repositorio principal.
- Licencia llama3.3 con sus propios terminos y avisos (`LICENSE`, `NOTICE`); revisar las restricciones de uso comercial antes de desplegar.
- No se distribuye GGUF del `meta-llama/Llama-3.3-70B-Instruct` sin modificar porque su repositorio esta gateado.
- La decodificacion greedy (`--temp 0`) es la configuracion usada para los numeros publicados; otras temperaturas cambian el comportamiento fidelidad.
- No hay mediciones de latencia, throughput ni calidad en otras tareas que las publicadas por la model card.

## Enlaces

- https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF
- https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful (modelo base, bf16 y fine print completo)
- https://abacus.ai
