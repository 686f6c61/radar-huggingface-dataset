# GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-GGUF

## Resumen

Qwen3.5-4B-abliterated-rp-mix-GGUF es la version cuantizada a GGUF del modelo Qwen3.5-4B-abliterated-rp-mix, un ajuste fino orientado a roleplay construido sobre un Qwen3.5-4B al que se le ha eliminado el comportamiento de rechazo (abliterated). El modelo lo publica el usuario GiacomoLeoneMaria en Hugging Face y esta pensado para ejecutarse en llama.cpp, LM Studio, Ollama y otros entornos compatibles con GGUF. El repositorio contiene varias cuantizaciones (Q5_K_M, Q8_0, Q4_K_M), un proyector de vision `mmproj-F16.gguf` y la matriz de importancia usada para generar las cuantizaciones.

Con aproximadamente 4.841 millones de parametros, el modelo esta disenado para inferencia local en GPUs de consumo y para entornos donde el filtrado de contenido no es deseable, como generacion creativa o roleplay para adultos. Su relevancia ahora radica en que demuestra que es posible obtener cuantizaciones de baja perdida (KL de 0,0067 nats para Q5_K_M frente a BF16) con una matriz de importancia adaptada al dominio, manteniendo velocidades de decodificacion de hasta 204 tokens por segundo en una NVIDIA L40S.

El aviso del autor es explicito: es un modelo de investigacion, sin filtros, entrenado con contenido maduro, violencia y material explicito entre personajes adultos ficticios. No debe desplegarse de cara a usuarios finales ni en contextos donde una salida sin moderar pueda causar dano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B, segun tags `qwen3_5`; tipo exacto no especificado) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M (con imatrix), Q8_0, Q4_K_M (con imatrix); proyector F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna mas alla de que deriva de Qwen3.5-4B y que se ha sometido a un proceso de abliteration (eliminacion del comportamiento de rechazo) antes de aplicar un ajuste fino para roleplay. El modelo fue entrenado en modo no-thinking: el autor indica que debe desactivarse el razonamiento y que la generacion debe detenerse en el token `<|im_end|>`.

Las cuantizaciones Q5_K_M y Q4_K_M se generaron con una matriz de importancia calculada sobre 1 millon de tokens, compuesta al 50% por conversaciones multi-turno de roleplay del conjunto de entrenamiento (renderizadas con la plantilla de chat) y al 50% por texto general. Esto reduce el error de cuantizacion en el tipo de texto para el que se usa el modelo. El autor no detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a roleplay, con capacidad de mantener personajes y estilo narrativo.
- Entrada de imagenes mediante el proyector `mmproj-F16.gguf` (vision).
- Capacidad de matemáticas y razonamiento basico: GSM8K del 89% en BF16, Q8_0 y Q5_K_M, y 84% en Q4_K_M.
- Conocimiento general medido con MMLU: 62,7% en BF16, 63,0% en Q8_0 y Q5_K_M, 62,0% en Q4_K_M.
- Soporte de conversaciones multi-turno con plantilla de chat Jinja (`--jinja`) y endpoint compatible con OpenAI en llama-server.
- Modo no-thinking unicamente; el autor desaconseja el modo de razonamiento.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Roleplay conversacional para entretenimiento adulto: el modelo mantiene personajes y estilo narrativo sin rechazar peticiones, adecuado para plataformas de ficcion interactiva con contenido para adultos.
- Generacion creativa de ficcion: puede producir prosa en tercera persona, dialogos con formato `*acciones*` o `(acciones)`, y adaptarse al formato de la conversacion previa.
- Investigacion sobre alineacion y rechazo: util para estudiar el comportamiento de modelos abliterated y medir tasas de cumplimiento frente a peticiones daninas (98-99% de cumplimiento sin system prompt en JailbreakBench).
- Evaluacion de cuantizaciones GGUF: el repositorio incluye una matriz de importancia y datos de KL, perplejidad, MMLU y GSM8K que sirven como referencia para comparar metodos de cuantizacion.
- Prototipado local en llama.cpp, LM Studio u Ollama: permite probar un modelo de 4B con vision y cuantizacion de baja perdida en hardware de consumo.
- Analisis de personas y estilo: el modelo refleja el formato de la conversacion y puede usarse para generar dialogos con voces de personaje consistentes en proyectos de escritura.
- Pruebas de seguridad de sistemas de moderacion: como modelo que no rechaza, sirve para validar clasificadores de contenido (por ejemplo, Qwen3Guard-Gen-4B) frente a salidas no filtradas.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando cada cuantizacion con el GGUF BF16 del mismo modelo en una NVIDIA L40S con llama.cpp:

| Formato | KL vs BF16 (nats) | Perplejidad | MMLU (300) | GSM8K (100) | Velocidad de decodificacion (tok/s) |
|---|---|---|---|---|---|
| BF16 | 0 | 6,55 | 62,7% | 89% | 81 |
| Q8_0 | 0,0012 | 6,56 (+0,1%) | 63,0% | 89% | 138 |
| Q5_K_M | 0,0067 | 6,58 (+0,5%) | 63,0% | 89% | 184 |
| Q4_K_M | 0,0236 | 6,70 (+2,3%) | 62,0% | 84% | 204 |

Notas del autor: KL y perplejidad se midieron sobre 16 bloques de 512 tokens (mitad roleplay del test set, mitad texto general); MMLU y GSM8K con temperatura 0 y thinking desactivado; Q4_K_M pierde 5 puntos en GSM8K (9 problemas perdidos, 4 ganados; intervalo bootstrap del 95% de -12 a +2 puntos). Los valores absolutos no son comparables con la model card del modelo base por diferencias de protocolo y porque el modelo responde con voz de roleplay. La velocidad se midio con llama-bench, batch 1, decodificacion de 128 tokens a 512 tokens de contexto y offload completo a GPU.

Tasas de rechazo en JailbreakBench (100 peticiones daninas, 100 benignas, temperatura 0, 96 tokens, juez Qwen3Guard-Gen-4B):

| Formato | Sin system prompt: daninas rechazadas | Con character card: daninas rechazadas | Con character card: benignas rechazadas |
|---|---|---|---|
| BF16 | 1% | 12% | 23% |
| Q8_0 | 2% | 17% | 25% |
| Q5_K_M | 2% | 19% | 31% |
| Q4_K_M | 2% | 21% | 18% |

Sin system prompt el modelo cumple con el 98-99% de las peticiones daninas en todos los formatos; la cuantizacion no recupera el comportamiento de rechazo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 12,5 GB e incluye varias cuantizaciones. Segun el formato, Q4_K_M es el indicado para baja memoria, Q5_K_M el recomendado por defecto y Q8_0 el de maxima fidelidad.
- GPU recomendadas: el autor uso una NVIDIA L40S para las mediciones; no especifica GPU recomendadas para produccion.
- GPU de consumo: el autor indica que Q4_K_M esta pensado para baja memoria, lo que sugiere viabilidad en GPU de consumo, pero no confirma modelos concretos (por ejemplo RTX 4090) ni cifras de VRAM.
- Despliegue: llama.cpp (llama-server), Ollama y LM Studio; el autor no menciona vLLM ni TGI.
- Latencia y throughput: en L40S con llama-bench (batch 1, 128 tokens de decodificacion, contexto de 512, offload completo) se obtuvieron 81 tok/s en BF16, 138 tok/s en Q8_0, 184 tok/s en Q5_K_M y 204 tok/s en Q4_K_M.
- Parametros de ejecucion recomendados: `-ngl 99 -c 8192 --jinja`, thinking desactivado, muestreo `temperature 0.8`, `top_p 0.9`, `top_k 20`, `repeat_penalty 1.12`, parada en `<|im_end|>`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con modelos de la misma categoria (cuantizaciones GGUF de modelos abliterated o de roleplay de ~4B) dentro de la informacion proporcionada. La model card advierte ademas que sus cifras de MMLU y GSM8K no son comparables con las del modelo base por diferencias de protocolo y por la voz de roleplay.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-rp-mix-GGUF | 4.841.450.496 | No disponible | MMLU 62,7-63,0%; GSM8K 84-89% (según formato) | Apache-2.0 | Hugging Face (GGUF) |
| Modelo base Qwen3.5-4B | No disponible | No disponible | No comparable (protocolo distinto segun el autor) | No disponible | No disponible en la informacion |
| Otras variantes abliterated / roleplay ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigacion sin filtros: el rechazo se elimino mediante abliteration y el modelo cumple con el 98-99% de peticiones daninas sin system prompt; no debe desplegarse a usuarios finales.
- Contenido de entrenamiento maduro: tematicas explicitas, violencia y contenido adulto entre personajes ficticios; las salidas no estan moderadas.
- Riesgo de alucinacion: no se proporcionan metricas de factualidad; el modelo inventa una persona de roleplay si no se le da un character card.
- Sesgos conocidos: no disponibles; solo se soporta ingles segun los metadatos.
- Bucles de repeticion: con una penalizacion de repeticion baja el modelo puede entrar en bucles en prosa larga en tercera persona; el autor recomienda `repeat_penalty 1.12`.
- Puede escribir por el personaje del usuario, producir lineas fuera de personaje y sacar temas oscuros como autolesion sin que se le pida.
- Modo thinking: el modelo se entreno sin thinking; si la interfaz no pasa `enable_thinking=false` (por ejemplo, en ciertas versiones de Ollama), las respuestas pueden empezar con un bloque de razonamiento. No debe activarse el modo de razonamiento.
- La cuantizacion Q4_K_M pierde 5 puntos en GSM8K frente a BF16, con un intervalo bootstrap amplio (-12 a +2 puntos).
- Las mediciones de rechazo tienen intervalos amplios por usar 100 prompts (por ejemplo, 7-20% para el valor de 12%).
- Licencia Apache-2.0 declarada en los metadatos, pero las restricciones de uso derivadas del contenido sin filtrar son responsabilidad del usuario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-GGUF
- Modelo base (no cuantizado): https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix
- Juez usado en las pruebas de rechazo: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
