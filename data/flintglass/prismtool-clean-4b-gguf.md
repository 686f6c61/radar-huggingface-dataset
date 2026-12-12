# flintglass/PrismTool-Clean-4B-GGUF

## Resumen

PrismTool-Clean-4B-GGUF es la distribucion en formato GGUF del modelo PrismTool-Clean-4B, desarrollado por Flintglass Labs. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) afinado especificamente para function calling, uso de herramientas (tool use) y abstención controlada (abstention), es decir, la capacidad de no emitir una llamada a herramienta cuando la peticion no lo requiere. El modelo base es Qwen/Qwen3.5-4B, sobre el que se ha realizado un ajuste fino supervisado con el corpus propio flintglass/PrismTool-Clean-Corpus.

La relevancia de esta ficha radica en dos aspectos. Primero, el autor publica una evaluacion comparativa sobre 500 ejemplos de test en cuatro dominios sinteticos disjuntos, con decodificacion greedy identica para base y modelo afinado, lo que permite medir la ganancia real del ajuste. Segundo, la licencia Apache-2.0 y el entrenamiento declarado sobre un corpus 100% Apache-2.0 (sin datos de Salesforce xLAM) lo hacen atractivo para integraciones comerciales sin fricciones de licencia.

El repositorio GGUF incluye tres cuantizaciones verificadas con llama.cpp: Q4_K_M (2,6 GB), Q5_K_M (2,9 GB) y Q8_0 (4,2 GB). El modelo esta pensado para despliegues de agentes y pipelines de tool calling en entornos con recursos limitados, donde un modelo de 4B cuantizado a 4 bits puede ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,6 GB), Q5_K_M (2,9 GB), Q8_0 (4,2 GB); pesos BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parametros. Sobre esa base, Flintglass Labs aplico un ajuste fino supervisado (SFT) utilizando exclusivamente el corpus flintglass/PrismTool-Clean-Corpus, declarado como 100% Apache-2.0 y sin datos de Salesforce xLAM. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al SFT, ni el numero exacto de tokens de entrenamiento.

El checkpoint seleccionado fue la epoca 1, elegida estrictamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%). La evaluacion final se realizo sobre un conjunto de test de 500 ejemplos en cuatro dominios sinteticos disjuntos, con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False) tanto para el modelo base como para el modelo afinado. Esta metodologia de evaluacion controlada es el principal aval tecnico publicado del modelo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: emision de llamadas a herramientas en formato JSON estructurado.
- Abstención controlada: el modelo decide no invocar una herramienta cuando la peticion no lo justifica, capacidad medida de forma explicita en la evaluacion.
- Salida en JSON valido: el 100,00% de las respuestas del modelo afinado fueron JSON valido en el test publicado.
- Soporte de agentes: disenado para flujos de agente con llamadas a herramientas encadenadas.
- Modo sin thinking: la evaluacion se realizo con enable_thinking=False, lo que indica soporte de etiquetas think en el modelo base y la posibilidad de desactivarlas para respuestas mas cortas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni matematicas avanzadas en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar y con que argumentos en JSON, integrandose en frameworks de agentes que consumen llamadas estructuradas. Su tasa de JSON valido del 100,00% en test reduce errores de parseo en produccion.
- Asistentes de atencion al cliente con backend de APIs: el modelo traduce la intencion del usuario en llamadas a funciones (consultar pedido, abrir ticket, cambiar direccion) y se abstiene cuando la peticion es conversacional y no requiere herramienta, gracias a su exactitud de abstencion del 98,90%.
- Enrutamiento de peticiones en pipelines internos: clasificar consultas y derivarlas a la herramienta o servicio correcto mediante function calling, con la ventaja de ejecutarse en GPU de consumo por su tamano de 4B.
- Prototipado rapido de integraciones de tool calling: al estar disponible en GGUF para llama.cpp, permite validar un flujo de agente en local con Q4_K_M (2,6 GB) antes de escalar a un modelo mayor.
- Despliegue en el borde (edge) o en portatiles: la cuantizacion Q4_K_M de 2,6 GB cabe en GPUs de consumo con 6-8 GB de VRAM, habilitando asistentes con herramientas en entornos sin infraestructura de servidor.
- Evaluacion comparativa de tecnicas de ajuste fino: el modelo y su corpus sirven como referencia reproducible para investigar SFT en tareas de function calling y abstencion, dado que el autor publica la metodologia y los resultados del base frente al afinado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo BF16 fusionado (antes de la cuantizacion), n = 500, decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 84,60% | 95,30% | 65,75% | 98,20% | 90,6 |
| PrismTool-Clean-4B | 99,20% | 99,37% | 98,90% | 100,00% | 72,6 |
| Delta vs base | +14,60 pts | +4,07 pts | +33,15 pts | +1,80 pts | -18,0 (-20%) |

Referencias externas no afinadas sobre el mismo test (n = 500, via OpenRouter API):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (generacion) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (verificacion) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: los benchmarks son sinteticos y generados por el propio autor; Gemma-4-31B-IT genero el corpus y GPT-OSS-120B lo verifico de forma ciega, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 2,6 GB de pesos mas overhead de contexto; Q5_K_M unos 2,9 GB; Q8_0 unos 4,2 GB. En la practica, entre 4 y 6 GB de VRAM cubren Q4_K_M con contexto moderado.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M. Para Q8_0 se recomiendan 8 GB o mas. En servidor, A100 o H100 no son necesarias por el tamano del modelo, pero pueden usarse para alto throughput.
- GPU de consumo: si, cabe en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares. Tambien puede ejecutarse en CPU via llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El autor confirma compatibilidad con endpoints (tag endpoints_compatible) y prueba de humo con llama-cli para Q4_K_M.
- Latencia y throughput: no se publican cifras de latencia ni tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall exact (test autor) | Licencia | Formato |
|---|---|---:|---:|---|---|
| PrismTool-Clean-4B | 4,2B | no disponible | 99,20% | Apache-2.0 | GGUF / BF16 |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 84,60% | no disponible en esta ficha | safetensors |
| Qwen3.6-35B-A3B | 35B (MoE, ~3B activos) | no disponible | 93,60% | no disponible en esta ficha | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible en esta ficha | no disponible |

La comparativa se limita a los datos publicados por el autor. PrismTool-Clean-4B obtiene la mayor exactitud global en ese test pese a ser el modelo de menor tamano de la tabla, aunque conviene senalar que el test es sintetico y generado por el propio autor, por lo que la comparacion con modelos externos debe tomarse con cautela.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad fuera del dominio de tool calling; el modelo esta afinado para una tarea estrecha y su comportamiento en generacion abierta no esta caracterizado.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Evaluacion sintetica: los benchmarks provienen de un corpus generado y verificado por modelos (Gemma-4-31B-IT y GPT-OSS-120B), no por humanos, y el test consta de cuatro dominios sinteticos disjuntos. La generalizacion a dominios reales no esta validada.
- Riesgo de sobreajuste a la tarea: la exactitud de validacion del 100,00% en la epoca 1 sugiere un ajuste muy especifico al formato del corpus; puede degradarse fuera de ese formato.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, no incluida en esta ficha.
- Madurez del repositorio: 0 descargas y 1 like en el momento de la consulta; el proyecto es muy reciente (creado el 2026-12-12) y carece de validacion independiente de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismTool-Clean-4B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismTool-Clean-4B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
