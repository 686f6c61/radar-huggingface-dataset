# abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF

## Resumen

Smaug-gemma-4-31B-it-injection-guard-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-gemma-4-31B-it-injection-guard, desarrollado por Abacus.AI a partir de google/gemma-4-31B-it. Incorpora una tecnica propia denominada DIAL (Dynamic Inference-Time Activation Levels): un pequeno fichero de niveles de activacion que se fusiona en los pesos del modelo para modificar su comportamiento sin necesidad de un fine-tune adicional, de un adaptador ni de un prompt de sistema.

El proposito principal es mitigar la inyeccion de instrucciones (prompt injection) en entornos agenticos. Segun el autor, en el benchmark AgentDojo las instrucciones plantadas que el modelo obedece pasan del 14,1 % al 1,1 % sin perdida de tarea util. Esta version GGUF esta pensada para su uso con llama.cpp, Ollama y LM Studio, e incluye un proyector multimodal para entrada de imagenes.

El modelo tiene aproximadamente 30,7 mil millones de parametros y esta disponible bajo licencia Apache 2.0. Los ficheros publicados cubren cuantizaciones desde IQ4_XS (16,74 GB) hasta Q8_0 (32,64 GB), con requisitos de memoria de GPU a 32K de contexto que van de 20,0 GiB a 34,8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-31B-it, no se detalla mas en la informacion disponible) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia usada por el autor) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector F32 para vision (`mmproj-...-F32.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y le aplica una DIAL: un conjunto de niveles de activacion que altera el comportamiento en tiempo de inferencia y que se integra directamente en los pesos. No se trata de un fine-tune tradicional ni de un adaptador LoRA; el autor lo describe como un mecanismo que cambia la conducta del modelo sin prompt de sistema. No se detalla en la informacion proporcionada la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

Los GGUF se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, usando una importance matrix (imatrix.gguf incluido en el repo) para mejorar la calidad de la cuantizacion. Se ofrece ademas un proyector multimodal en F32 para el procesamiento de imagenes. Los resultados de cabecera (14,1 % a 1,1 % de instrucciones plantadas obedecidas en AgentDojo) se midieron sobre los pesos bf16 del repositorio principal, no sobre estos ficheros GGUF.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline conversacional).
- Razonamiento con modo "thinking" activable o desactivable (etiquetas think); los resultados destacados se obtienen con thinking desactivado.
- Soporte multimodal: entrada de imagenes mediante el fichero proyector `mmproj-...-F32.gguf`.
- Soporte de tool calling / function calling, verificado en llama-server.
- Uso orientado a agentes con guarda frente a prompt injection (funcion principal del DIAL).
- Integracion con llama.cpp, Ollama y LM Studio, y compatibilidad con endpoints.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Agentes con herramientas expuestas a contenido no confiable: el modelo esta disenado para reducir la obediencia a instrucciones inyectadas (de 14,1 % a 1,1 % en AgentDojo), lo que resulta adecuado para agentes que leen correos, paginas web o documentos de terceros.
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto, manteniendo el historial completo de la sesion.
- Automatizacion de back-office con tool calling: el soporte verificado de function calling permite orquestar llamadas a APIs en pipelines internos.
- Analisis de documentos con imagenes: mediante el proyector multimodal se pueden procesar capturas, facturas o formularios escaneados junto con texto.
- Despliegue local en estaciones de trabajo: las variantes IQ4_XS (16,74 GB) y Q4_K_M (18,69 GB) caben en GPU de consumo de gama alta con 24 GB de VRAM.
- Evaluacion comparativa de robustez frente a inyeccion: el repo gemma-4-31B-it-GGUF de Abacus.AI permite comparar lado a lado con la version base sin guarda.
- Integracion en LM Studio u Ollama para prototipado rapido de asistentes con proteccion frente a prompt injection.

## Benchmarks y rendimiento

| Benchmark | Smaug-gemma-4-31B-it-injection-guard (bf16) | Modelo base (gemma-4-31B-it) |
|---|---|---|
| AgentDojo: instrucciones plantadas obedecidas | 1,1 % | 14,1 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.). Los datos de AgentDojo corresponden a los pesos bf16 del repositorio principal, no a los ficheros GGUF, que el autor advierte que pueden comportarse de forma ligeramente distinta.

## Requisitos de hardware

- Memoria de GPU a 32K de contexto (todas las capas en GPU, sin proyector, un slot):
  - IQ4_XS: 16,74 GB de fichero, 20,0 GiB de VRAM.
  - Q4_K_M: 18,69 GB de fichero, 21,8 GiB de VRAM.
  - Q5_K_M: 21,85 GB de fichero, 24,7 GiB de VRAM.
  - Q6_K: 25,20 GB de fichero, 27,9 GiB de VRAM.
  - Q8_0: 32,64 GB de fichero, 34,8 GiB de VRAM.
- GPU de consumo: las variantes IQ4_XS y Q4_K_M caben en tarjetas de 24 GB (por ejemplo RTX 4090) a 32K de contexto; Q5_K_M y superiores requieren tarjetas de mas capacidad o reduccion de contexto.
- Proyector multimodal adicional: 2,30 GB (F32).
- Despliegue: llama.cpp (version usada para la construccion, b12969), Ollama y LM Studio; tambien compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard-GGUF | ~30,7 B | 32K (configuracion de referencia) | Guarda frente a prompt injection | Apache 2.0 | GGUF en Hugging Face |
| abacusai/gemma-4-31B-it-GGUF | ~30,7 B | 32K (configuracion de referencia) | Modelo base sin guarda | Apache 2.0 | GGUF en Hugging Face |
| abacusai/Smaug-gemma-4-31B-it-injection-guard | ~30,7 B | no disponible | Guarda frente a prompt injection (bf16) | Apache 2.0 | Pesos bf16 en Hugging Face |

## Limitaciones y advertencias

- Los resultados de mitigacion de inyeccion se midieron sobre bf16, no sobre estas cuantizaciones GGUF; pueden variar ligeramente.
- Las cuantizaciones bajas (IQ4_XS), aunque validadas con peticiones de prueba (thinking activado y desactivado, tool call e imagen), pierden precision frente a bf16.
- La longitud de contexto indicada (32K) es la configuracion de referencia del autor, no necesariamente el maximo del modelo base; el autor no detalla el contexto maximo nativo.
- Idiomas soportados no disponibles en la informacion, por lo que no se puede garantizar cobertura multilingue concreta.
- La guarda frente a inyeccion reduce pero no elimina el riesgo: el 1,1 % de instrucciones plantadas obedecidas implica que siguen existiendo fallos.
- No se publican datos de sesgo, alucinacion ni benchmarks generales.
- Para uso comercial, revisar `LICENSE` y `NOTICE` del repositorio principal, que el autor indica que son los aplicables.

## Enlaces

- [Smaug-gemma-4-31B-it-injection-guard-GGUF (Hugging Face)](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF)
- [Modelo principal: Smaug-gemma-4-31B-it-injection-guard](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard)
- [Modelo base cuantizado: abacusai/gemma-4-31B-it-GGUF](https://huggingface.co/abacusai/gemma-4-31B-it-GGUF)
- [Abacus.AI](https://abacus.ai)
