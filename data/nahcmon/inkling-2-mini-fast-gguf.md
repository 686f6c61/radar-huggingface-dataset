# nahcmon/Inkling-2-Mini-fast-GGUF

## Resumen

Inkling-2-Mini-fast-GGUF es una cuantizacion GGUF personalizada del modelo Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Thinking Machines. Esta version concreta, publicada por el usuario nahcmon, parte de un fine-tune sin censura de AtomicChat y se ha reempaquetado junto con un motor llama.cpp modificado (inkling-fast) para que el modelo completo, el proyector de vision y una cache KV de 128k tokens quepan en una unica GPU de 12 GB.

El modelo cuenta con aproximadamente 27.000 millones de parametros totales (26.976.357.376 segun los pesos en safetensors) y una ventana de contexto de 128.000 tokens. Incorpora capacidad de vision mediante un proyector multimodal separado (mmproj) y esta disenado para servir hasta 8 peticiones concurrentes en una GPU de consumo, algo poco habitual en modelos de este tamano.

La relevancia de esta ficha reside en su enfoque de ingenieria: el autor no se limita a cuantizar, sino que aplica compensacion de error estilo GPTQ, escalas de bloque aprendidas, fusion de kernels y un formato de pesos "folded" que solo funciona con su propio fork de llama.cpp. El resultado son mejoras de velocidad muy significativas frente a llama.cpp estandar, a costa de perder portabilidad con el ecosistema convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion de sesgo de posicion relativa ("banded flash attention") y mezcla de profundidad ("depth mix"); vision mediante proyector multimodal |
| Parametros totales | 26.976.357.376 (aprox. 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Mezcla por capas: expert gate/up en IQ2_XXS..IQ2_S, expert down en IQ2_XXS..IQ3_XXS, atencion en Q5_K; KV cache en q4_0; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos "folded", requieren el motor inkling-fast-llama.cpp; no cargan en llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con innovaciones estructurales poco comunes: una "depth mix" que combina las salidas de bloques mediante un banco normalizado compartido, atencion con sesgo de posicion relativa calculado dentro del kernel (banded flash attention), activacion SiTU, convoluciones cortas con actualizacion de estado y convoluciones dinamicas de K/V. El fine-tune sin censura de AtomicChat se aplico como una LoRA de rango 1 sobre la salida de atencion, las proyecciones down de los expertos y el embedding de tokens.

El proceso de cuantizacion de esta version es el elemento diferencial. El autor aplica compensacion de error estilo GPTQ en los expertos gate/up (usando la covarianza de entrada de cada capa), escalas de bloque aprendidas con los codigos congelados para alinear la salida del bloque MoE con la referencia Q8, y una calibracion ampliada (chat + documentos) con triple tamano. La edicion sin censura se fusiono a precision completa en los pesos Q8 y solo esos tensores se recuantizaron. Ademas, las proyecciones que comparten entrada se empaquetan en un unico tensor ("folded") y se fusionan multiples kernels (SiTU, convoluciones, router MoE, mascara de atencion compartida). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128.000 tokens.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de vision: entrada de imagenes mediante el proyector mmproj Q8_0 (fotos, capturas de pantalla, pegado de imagenes).
- Modo sin censura: responde a peticiones que el modelo original rechaza (lenguaje soez, ficcion oscura y otros contenidos), sin capa de seguridad adicional.
- Servicio concurrente: hasta 8 peticiones simultaneas con cache KV compartida y prefijos de prompt compartidos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el autor menciona el uso con 8 subagentes compartiendo un system prompt de 13.100 tokens.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: el modelo completo con vision y contexto de 128k cabe en una RTX 3080 Ti, lo que permite desplegar un chatbot privado sin depender de la nube, con tiempos de primer token de 131 a 219 ms en historiales de hasta 42k tokens.
- Analisis de capturas de pantalla y documentos escaneados: el proyector de vision procesa imagenes a velocidades de 855 a 1.842 tok/s en lectura, adecuado para extraer informacion de interfaces o imagenes pegadas en un chat.
- Escritura creativa sin restricciones: al ser un fine-tune sin censura, resulta apropiado para ficcion oscura, guiones o contenido que los modelos alineados rechazan; el usuario asume la responsabilidad del uso.
- Servicio multiagente en una sola maquina: con 8 ranuras concurrentes y prefijos compartidos, se pueden ejecutar varios subagentes que reutilizan un mismo system prompt largo (13,1k tokens servidos en 7-42 ms cada uno).
- Procesamiento batch de prompts largos: la velocidad de prefill mejorada (1.632 tok/s frente a 199 tok/s en llama.cpp estandar) permite analizar documentos de decenas de miles de tokens en segundos.
- Prototipado de pipelines de IA con vision y contexto largo: util para investigadores que necesitan un modelo de ~27B con vision y 128k de contexto en hardware de consumo, aceptando la dependencia del motor modificado.
- Generacion de codigo en produccion: no disponible en la informacion proporcionada; no se documentan capacidades especificas de codigo ni tool calling.

## Benchmarks y rendimiento

Los datos publicados son de velocidad y calidad de cuantizacion, no de benchmarks academicos (MMLU, HumanEval, GSM8K no estan disponibles).

Rendimiento en RTX 3080 Ti 12 GB (Windows 11, contexto 128k, 8 ranuras, KV q4_0, vision cargada):

| Metrica | Uncensored fast | Version anterior |
|---|---:|---:|
| Lectura foto / captura / pegado (tok/s) | 855 / 1.001 / 1.842 | 843 / 973 / 1.805 |
| Decodificacion primer / seguimiento (tok/s) | 82,5 / 73,5 | 82,1 / 73,4 |

Calidad (KLD medio frente a referencia Q8, 80 x 512 tokens, KV f16):

| Modelo | Tamano | Referencia | KLD medio | Top-1 |
|---|---|---:|---:|---:|
| Uncensored fast | 9,24 GB | uncensored Q8 | 0,0376 | 93,3% |
| Version anterior | 9,24 GB | uncensored Q8 | 0,0400 | 93,0% |
| Version anterior | 9,24 GB | original Q8 | 0,0391 | 93,1% |

Primera release (contexto 64k, un solo chat):

| Metrica | Original (UD-Q4_K_M, llama.cpp estandar) | inkling-fast |
|---|---:|---:|
| Decodificacion, prompt corto | 12,2 tok/s (27,4 ajustado a mano) | 76,7 tok/s |
| Decodificacion tras prompt de 48k | 12,5 tok/s | 56,0 tok/s |
| Prefill de 48k tokens | 199 tok/s | 1.632 tok/s |
| VRAM | 10,6 GB (resto en RAM) | 11,9 GB, todo en GPU |

Concurrencia: 8 peticiones simultaneas de 256 tokens alcanzan 26,7 tok/s cada una (196,5 tok/s agregados).

## Requisitos de hardware

- VRAM estimada: 11,9 GB con contexto de 128k, 8 ranuras, KV q4_0 y vision cargada (modelo de 9,24 GB + proyector de 0,35 GB + cache KV).
- GPU recomendada por el autor: RTX 3080 Ti 12 GB (probado). Cualquier GPU con 12 GB o mas deberia ser suficiente; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (RTX 3080 Ti, RTX 3060 12 GB, RTX 4070 Ti, etc.). No se especifica comportamiento en GPUs de 8 GB.
- Opciones de despliegue: exclusivamente el motor inkling-fast-llama.cpp (fork del autor); los pesos folded no cargan en llama.cpp estandar, vLLM, TGI ni Ollama.
- Latencia: primer token de 131 ms (historial corto) a 219 ms (historial de 42k tokens), mediana.
- Throughput: 82,5 tok/s en decodificacion de un chat; 196,5 tok/s agregados con 8 peticiones concurrentes.
- Prefill: 1.632 tok/s en prompts de 48k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue |
|---|---|---:|---|---|---|
| Inkling-2-Mini-fast-GGUF | ~27B (MoE) | 128k | Si | Apache 2.0 | Solo inkling-fast-llama.cpp |
| Inkling-2-Mini (original, thinkingmachines) | ~27B (MoE) | no disponible | no disponible | no disponible | llama.cpp / otros |
| Inkling-2-Mini-Uncensored-GGUF (AtomicChat) | ~27B (MoE) | no disponible | no disponible | Apache 2.0 (segun este repo) | llama.cpp |

No se dispone de datos de benchmarks academicos ni de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que no es posible una comparativa de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sin capa de seguridad: el modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del contenido generado.
- Portabilidad nula: los pesos estan "folded" y requieren el fork inkling-fast-llama.cpp; no funcionan en llama.cpp estandar, vLLM, TGI ni Ollama.
- Calidad de cuantizacion: KLD medio de 0,0376 frente a la referencia Q8 y top-1 del 93,3%, lo que implica cierta degradacion respecto al modelo a precision completa.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a los modelos de lenguaje; la cuantizacion agresiva de los expertos (IQ2) puede incrementarlo.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Tool calling y agentes: no se documentan capacidades de function calling ni razonamiento multi-paso estructurado.
- Sesgos: no documentados; el fine-tune sin censura puede amplificar sesgos presentes en los datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base original (thinkingmachines/Inkling-2-Mini) no se detalla en la informacion disponible y deberia verificarse.
- Hardware: disenado para 12 GB de VRAM; no se documenta comportamiento en GPUs menores ni en entornos multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-fast-GGUF
- Modelo base sin censura: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor inkling-fast-llama.cpp: https://github.com/nahcmon/inkling-fast-llama.cpp
