# nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF

## Resumen

Inkling-2-Mini Uncensored fast GGUF es una cuantizacion personalizada del modelo Inkling-2-Mini de Thinking Machines, en su variante "uncensored" afinada por AtomicChat. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con capacidad de vision, y esta version ha sido reempaquetada y recuantizada por el usuario nahcmon para que quepa integra (pesos, proyector de vision y cache KV de 128k tokens) en una sola GPU de 12 GB, algo que el archivo original de 15,5 GB no permite.

La innovacion principal no esta en los pesos sino en el motor de inferencia: los tensores estan "plegados" (folded) para un fork especifico de llama.cpp denominado inkling-fast, que fusiona proyecciones, kernels de atencion con sesgo de posicion relativa y operaciones de mezcla de profundidad. Segun el autor, esto multiplica por mas de seis la velocidad de decodificacion respecto a llama.cpp estandar con el mismo hardware, y permite servir hasta 8 peticiones concurrentes sobre una unica cache KV compartida.

El modelo cuenta con 26.976.357.376 parametros totales segun los safetensors del modelo base, contexto de 128k tokens, soporte de entrada de imagenes mediante un proyector multimodal separado y licencia Apache 2.0. La variante uncensored elimina la capa de rechazo del modelo original, por lo que su uso responsable recae enteramente en quien lo despliega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision; pesos plegados para el motor inkling-fast |
| Parametros totales | 26.976.357.376 (26,98 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128k) |
| Tipos de cuantizacion | Mezcla por capas: expert gate/up en IQ2_XXS..IQ2_S, expert down en IQ2_XXS..IQ3_XXS, atencion en Q5_K; cache KV en q4_0; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork nahcmon/inkling-fast-llama.cpp; no carga en llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capacidad multimodal de vision, desarrollado por Thinking Machines. La variante uncensored de AtomicChat introduce un ajuste de rango 1 (LoRA rank-1) aplicado sobre la salida de atencion, las proyecciones down de los expertos y el embedding de tokens, que relaja los rechazos del modelo original. El autor de esta cuantizacion fusiono ese ajuste en los pesos Q8 a precision completa y recuantizo unicamente esos tensores, dejando intactos los expertos gate/up.

El proceso de cuantizacion incorpora varias tecnicas medibles: compensacion de error estilo GPTQ en los expertos gate/up usando la covarianza de entrada de cada capa (KLD de 0,0491 a 0,0428 al mismo tamano), escalas de bloque aprendidas por capa con codigos congelados (KLD de 0,0428 a 0,0391) y asignacion de bits guiada por sensibilidad medida por capa. El resultado es un archivo de 9,24 GB con un KLD medio de 0,0376 frente a la referencia Q8 uncensored y un acierto top-1 del 93,3%. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128k tokens.
- Razonamiento y respuesta a instrucciones (modelo de tipo conversacional).
- Entrada de imagenes mediante el proyector multimodal `mmproj-Inkling-2-Mini-Q8_0.gguf` (0,35 GB).
- Procesamiento de capturas de pantalla y pegado de contenido visual, segun las pruebas del autor.
- Servicio concurrente de hasta 8 peticiones simultaneas sobre una cache KV compartida.
- Reutilizacion de prefijos de prompt compartidos (util en arquitecturas de subagentes).
- Modo uncensored: responde a peticiones que el modelo original rechaza (lenguaje soez, ficcion oscura y otros).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: el modelo completo, incluido el proyector de vision y una cache KV de 128k, cabe en una RTX 3080 Ti de 12 GB, lo que permite desplegar un asistente privado sin depender de la nube.
- Analisis de capturas de pantalla y documentos escaneados: con el proyector de vision cargado, el modelo procesa imagenes a velocidades de 855-1001 tok/s en lectura, adecuado para tareas de extraccion o descripcion de contenido visual.
- Servicio multiusuario ligero: con 8 slots concurrentes y una cache KV compartida, puede atender a un pequeno equipo (8 subagentes o usuarios) con un rendimiento agregado medido de 196,5 tok/s.
- Chat de seguimiento en sesiones largas: la latencia al primer token de un mensaje de seguimiento se situa entre 131 ms (historial corto) y 219 ms (historial de 42k tokens), lo que lo hace viable para interfaces interactivas con historial extenso.
- Generacion de ficcion sin restricciones de contenido: la variante uncensored esta pensada para escritura creativa con tematicas que el modelo original rechazaria, siempre bajo responsabilidad del operador.
- Prototipado e investigacion sobre cuantizacion extrema: el repositorio documenta tecnicas de GPTQ, escalas aprendidas y plegado de tensores, util como referencia para quienes investigan compresion de modelos MoE.
- Despliegue en entornos con hardware limitado: al evitar el offload de expertos a CPU, se elimina la dependencia de RAM del sistema y se reduce la latencia en inferencia por token.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 3080 Ti de 12 GB con Windows 11, contexto de 128k, 8 slots, cache KV q4_0 y vision cargada:

| Metrica | Uncensored fast | Release anterior |
|---|---:|---:|
| Lectura foto / captura / pegado (tok/s) | 855 / 1001 / 1842 | 843 / 973 / 1805 |
| Decodificacion primer turno (tok/s) | 82,5 | 82,1 |
| Decodificacion seguimiento ~9k tokens (tok/s) | 73,5 | 73,4 |

Calidad (KLD medio frente a logits Q8 de referencia, 80 x 512 tokens, KV f16):

| Modelo | Tamano | Referencia | KLD medio | Top-1 |
|---|---:|---|---:|---:|
| Uncensored fast | 9,24 GB | uncensored Q8 | 0,0376 | 93,3% |
| Release anterior | 9,24 GB | uncensored Q8 | 0,0400 | 93,0% |
| Release anterior | 9,24 GB | original Q8 | 0,0391 | 93,1% |

Comparativa del primer release (64k, un solo chat) frente a llama.cpp estandar:

| Metrica | Original UD-Q4_K_M | inkling-fast |
|---|---:|---:|
| Decodificacion, prompt corto | 12,2 tok/s (27,4 ajustado a mano) | 76,7 tok/s |
| Decodificacion tras prompt de 48k | 12,5 tok/s | 56,0 tok/s |
| Prefill de prompt de 48k | 199 tok/s | 1632 tok/s |
| VRAM | 10,6 GB (resto en RAM) | 11,9 GB, todo en GPU |

Concurrencia: 8 peticiones simultaneas de 256 tokens alcanzan 26,7 tok/s cada una y 196,5 tok/s agregados.

## Requisitos de hardware

- VRAM estimada: 11,9 GB con contexto de 128k, 8 slots, cache KV q4_0 y vision cargada; el archivo de pesos son 9,24 GB y el proyector de vision 0,35 GB.
- GPU recomendadas: RTX 3080 Ti 12 GB (medida por el autor); cualquier GPU con al menos 12 GB de VRAM, como RTX 4080, RTX 4070 Ti Super, RTX 3090 o superiores.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente el fork nahcmon/inkling-fast-llama.cpp; no carga en llama.cpp estandar, y por tanto tampoco en Ollama, vLLM o TGI sin adaptacion.
- Latencia: primer token de seguimiento entre 131 ms y 219 ms segun longitud del historial; decodificacion de 73-82 tok/s en un solo chat.
- Throughput: 196,5 tok/s agregados con 8 peticiones concurrentes; prefill de 1632 tok/s para un prompt de 48k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored fast | 26,98 mil M | 128k | Apache 2.0 | Solo inkling-fast-llama.cpp | 9,24 GB, vision, 8 slots en 12 GB |
| Inkling-2-Mini (original) | 26,98 mil M | no disponible | no disponible | llama.cpp y otros | Modelo base con capa de seguridad |
| Inkling-2-Mini Uncensored (AtomicChat) | 26,98 mil M | no disponible | Apache 2.0 | llama.cpp | Fine-tune uncensored sin optimizacion de motor |
| unsloth/Inkling-2-Mini-GGUF | 26,98 mil M | no disponible | no disponible | llama.cpp | Cuantizaciones UD estandar, sin plegado |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es uncensored y carece de capa de seguridad adicional: responde a peticiones de lenguaje soez, ficcion oscura y otros contenidos que el original rechaza; la responsabilidad de uso y de las salidas recae en el operador.
- Los pesos estan plegados para un motor propietario (inkling-fast-llama.cpp) y no cargan en llama.cpp estandar, lo que limita la portabilidad y obliga a mantener un fork concreto.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (o de los idiomas del entrenamiento original) es desconocido.
- La cuantizacion mixta IQ2/IQ3 en los expertos introduce una perdida de calidad medible (KLD 0,0376 frente a Q8); tareas de alta precision pueden requerir la referencia Q8 completa, que no cabe en 12 GB.
- La licencia Apache 2.0 permite uso comercial, pero el fine-tune uncensored puede generar contenido que infrinja normativas locales o las politicas de la plataforma donde se despliegue.
- Los datos de rendimiento proceden de una unica configuracion (RTX 3080 Ti, Windows 11) y pueden no extrapolarse a otros sistemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF
- Motor de inferencia: https://github.com/nahcmon/inkling-fast-llama.cpp
- Modelo base uncensored: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
