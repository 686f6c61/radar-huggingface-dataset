# joebos/Second-1.0-2B-GGUF

## Resumen

Second-1.0-2B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) de Second-1.0-2B, un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) desarrollado por el usuario joebos y especializado en analisis y explicacion de posiciones de ajedrez. El modelo esta disenado para ejecutarse en el navegador del cliente mediante wllama (WebAssembly) y llama.cpp, lo que permite integrarlo en extensiones de navegador y paneles laterales sin enviar datos a servidores externos.

La relevancia de esta publicacion radica en su enfoque de despliegue: proporciona tanto un archivo GGUF monolitico de 1.204,9 MB para ejecucion en escritorio como tres fragmentos de menos de 500 MB pensados para cacheo en IndexedDB y descarga en streaming dentro de navegadores y extensiones de Chrome Manifest V3. El modelo base emplea una arquitectura de atencion hibrida Gated DeltaNet (segun se menciona en la model card al comentar los fallos de compilacion de shaders en WebLLM y Transformers.js), aunque no se detallan mas especificaciones arquitectonicas.

El modelo esta orientado exclusivamente a revision post-partida y estudio de ajedrez, con una politica de juego limpio que le impide operar durante partidas en vivo. Su licencia Apache 2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida Gated DeltaNet (segun referencias de la model card; no se detalla mas) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (valor usado en los ejemplos de inferencia con wllama y llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo monolitico y tres shards para navegador) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia arquitectonica explicita es la mencion a los kernels de atencion hibrida Gated DeltaNet de Qwen 3.5, que fallaron al compilar shaders en WebLLM y Transformers.js, lo que sugiere que el modelo base emplea una arquitectura de atencion hibrida similar. El modelo esta especializado en tareas de ajedrez: explicacion de movimientos, evaluacion de posiciones y generacion de texto en formato estructurado con etiquetas think para razonamiento interno.

El proceso de cuantizacion a Q4_K_M fue validado con una comprobacion de calidad post-cuantizacion sobre 100 prompts estratificados de un conjunto de evaluacion (`eval/testset-1.0.jsonl`) con decodificacion greedy (temperatura 0). La tasa de fallo duro (hard-fail rate) paso del 2,00% en bfloat16 al 4,00% en Q4_K_M (delta de +2,00 puntos porcentuales), dentro del umbral de aceptacion de 6,70%. La conformidad con la longitud objetivo fue del 99,00% (media de 61,7 palabras), la tasa de exito de formato fue del 100,00% y la voz de diario en primera persona fue del 0,00%.

## Capacidades

- Generacion de texto especializada en ajedrez: explicacion de movimientos, evaluacion de posiciones y analisis de partidas.
- Razonamiento interno mediante etiquetas think, con decodificacion greedy recomendada (temperatura 0,0) para resultados deterministas.
- Generacion de texto en formato estructurado con cumplimiento del 100% en las pruebas de formato.
- Cumplimiento de longitud objetivo (99% de los casos dentro del rango esperado, media de 61,7 palabras).
- Capacidad conversacional con plantilla de chat basada en etiquetas im_start/im_end.
- Soporte de ejecucion en navegador mediante wllama (WebAssembly) y en escritorio mediante llama.cpp.
- Politica de juego limpio: el modelo falla de forma cerrada y rechaza operar durante partidas en vivo.
- Capacidades multilingues limitadas al ingles.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o vision.

## Casos de uso

- Revision post-partida en el navegador: el modelo puede cargarse mediante wllama en una extension de Chrome o Edge y analizar posiciones de partidas ya finalizadas sin enviar datos a servidores externos, gracias a los tres shards de menos de 500 MB y el cacheo en IndexedDB.
- Extension de panel lateral de Lichess: la extension publicada en Chrome Web Store utiliza el modelo para explicar posiciones y movimientos directamente en el panel lateral, con una velocidad verificada de 14,38 tokens por segundo en un Intel Core Ultra 7.
- Estudio de ajedrez offline en escritorio: con el archivo GGUF monolitico de 1.204,9 MB y llama.cpp, el modelo puede ejecutarse localmente en un portatil para generar explicaciones de posiciones y movimientos sin conexion a internet.
- Generacion de explicaciones de movimientos en formato estructurado: la tasa de exito de formato del 100% y la conformidad de longitud del 99% lo hacen adecuado para pipelines que requieren salidas con formato predecible, como fichas de analisis o informes de partida.
- Integracion en aplicaciones web de ensenanza de ajedrez: al ejecutarse en WebAssembly, el modelo puede integrarse en plataformas educativas que necesiten explicaciones de posiciones sin coste de inferencia en servidor.
- Analisis de posiciones con razonamiento interno: el uso de etiquetas think permite obtener cadenas de razonamiento antes de la respuesta final, util para generar explicaciones pedagogicas paso a paso.
- Prototipado de asistentes de ajedrez en navegador: el ejemplo de codigo TypeScript con wllama permite a desarrolladores integrar el modelo en aplicaciones web con pocas lineas de codigo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son las pruebas en navegador con wllama y la comprobacion de calidad post-cuantizacion:

| Metrica | Valor |
|---|---|
| Tiempo hasta el primer token (wllama, Wasm, Q4_K_M) | 16.571 ms |
| Velocidad de generacion (wllama, Wasm, Q4_K_M) | 14,38 tok/s |
| Memoria / buffer | 1024 MB de heap Wasm |
| Tamano de descarga | 1.221,5 MB |
| Estado | Verificado |
| Fallback wllama 0.8B (Q4_K_M) | 28,11 tok/s, 6.647 ms hasta primer token, 507,8 MB |

| Metrica de calidad post-cuantizacion | bfloat16 | Q4_K_M |
|---|---|---|
| Tasa de fallo duro (100 prompts estratificados) | 2,00% | 4,00% |
| Tasa de fallo duro (conjunto completo de 300 items) | 4,67% | no disponible |
| Conformidad de longitud objetivo | no disponible | 99,00% (media 61,7 palabras) |
| Tasa de exito de formato | no disponible | 100,00% |
| Voz de diario en primera persona | no disponible | 0,00% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para el archivo Q4_K_M monolitico (1.204,9 MB); en navegador se reserva un heap Wasm de 1024 MB.
- GPU recomendadas: no se especifican GPU concretas; las pruebas se realizaron en CPU (Intel Core Ultra 7) con WebAssembly.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM para el archivo monolitico; en navegador funciona sobre CPU via Wasm.
- Opciones de despliegue: wllama (WebAssembly, navegador), llama.cpp (`llama-completion`), Ollama (segun la model card, el archivo monolitico es compatible), y potencialmente cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 16.571 ms hasta el primer token y 14,38 tok/s en wllama sobre Intel Core Ultra 7; el fallback de 0.8B alcanza 28,11 tok/s con 6.647 ms hasta el primer token.
- Nota: WebLLM y Transformers.js fallaron al compilar shaders con los kernels de atencion hibrida Gated DeltaNet; wllama con WebAssembly opera de forma fiable en todos los sistemas operativos sin fallos de shaders.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria. El unico punto de comparacion disponible en la model card es el fallback de 0.8B del propio autor:

| Modelo | Parametros | Contexto | Velocidad (wllama) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.0-2B-GGUF (Q4_K_M) | 1,88 mil millones | 1024 tokens | 14,38 tok/s | Apache 2.0 | Hugging Face |
| Fallback wllama 0.8B (Q4_K_M) | no disponible (0.8B) | no disponible | 28,11 tok/s | no disponible | Incluido en wllama |
| Second-1.1-2B-GGUF | no disponible | no disponible | no disponible | Apache 2.0 (segun repositorio) | Hugging Face (sucesor recomendado) |

No se conocen modelos comparables especializados en ajedrez con despliegue en navegador en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos; el modelo esta entrenado solo en ingles y especializado en ajedrez, por lo que su comportamiento fuera de dominio no esta caracterizado.
- Riesgo de alucinacion: la tasa de fallo duro es del 4,00% en Q4_K_M (frente al 2,00% en bfloat16), lo que implica que aproximadamente 1 de cada 25 respuestas puede fallar en el formato o contenido esperado; se recomienda validacion en produccion.
- Limitaciones de contexto: la longitud de contexto usada en los ejemplos es de 1024 tokens, insuficiente para partidas completas o analisis extensos.
- Limitaciones de idioma: solo soporta ingles; no hay soporte documentado de castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta sujeto a una politica de juego limpio que le impide operar durante partidas en vivo; los desarrolladores deben respetar esta restriccion.
- Caveat de produccion: el modelo ha sido superado por Second-1.1-2B-GGUF, que segun la model card presenta menores tasas de fallo duro y mejores explicaciones posicionales; se recomienda migrar a la version 1.1.
- Compatibilidad de runtime: WebLLM y Transformers.js no son viables debido a fallos de compilacion de shaders con los kernels Gated DeltaNet; solo wllama (WebAssembly) y llama.cpp estan verificados.
- El modelo esta disenado para revision post-partida, no para asistencia en vivo; su uso en partidas activas viola la politica de juego limpio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/joebos/Second-1.0-2B-GGUF
- Modelo base: https://huggingface.co/joebos/Second-1.0-2B
- Version sucesora recomendada: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Repositorio GitHub: https://github.com/kleinebossie/second
- Decision de runtime: https://github.com/kleinebossie/second/blob/main/docs/decisions/runtime.md
- Demo web (Space): https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- wllama (runtime WebAssembly): https://github.com/ngxson/wllama
