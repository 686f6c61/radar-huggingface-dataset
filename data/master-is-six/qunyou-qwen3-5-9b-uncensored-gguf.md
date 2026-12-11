# master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF

## Resumen

QunYou-Qwen3.5-9B-Uncensored-GGUF es una distribucion en formato GGUF de un ajuste fino multimodal (texto e imagen) derivado de la familia Qwen3.5, publicado por el usuario master-is-six. El modelo se presenta como un "personaje" de comunidad china de internet: un tono coloquial, sarcastico y sin censura, orientado a roleplay y a la critica de ilustraciones de estilo anime. Se distribuye principalmente como cuantizacion Q4_K_M mas un proyector visual F16 en formato GGUF para su uso con llama.cpp, LM Studio o KoboldCpp.

El punto de partida declarado es master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, un supuesto modelo base multimodal de 9B. Sin embargo, los datos reales del repositorio en safetensors indican 456.010.480 parametros (unos 0,46B) y un tamano de repo de 0,9 GB, cifras incompatibles con la denominacion "9B" que aparece en el nombre. Esta discrepancia debe tenerse en cuenta antes de cualquier evaluacion: la designacion comercial no coincide con los metadatos tecnicos publicados.

La relevancia del modelo es limitada y muy de nicho: se trata de un experimento de post-entrenamiento con tecnicas declaradas como Muon-NSP-LoRA, SIMS-NSP y Entropy-Gated SimPO, con enfasis en preservar capacidades de codigo y matematicas mientras se impone una personalidad concreta. La ficha siguiente recoge lo que el autor afirma y lo que los metadatos permiten verificar, marcando como "no disponible" todo lo que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) derivado de Qwen3.5; detalles de capas y atencion no disponibles |
| Parametros totales | 456.010.480 segun safetensors del repo (la denominacion comercial indica 9B; discrepancia no resuelta) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el script de llama-server del autor) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; mmproj en F16 |
| Idiomas soportados | chino (zh) e ingles (en); el castellano no figura como idioma soportado |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M + mmproj-F16); el modelo base se distribuye aparte |
| Tamano de los archivos | 5,29 GiB (Q4_K_M) + 875,6 MiB (mmproj-F16) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El autor describe una arquitectura multimodal nativa heredada de Qwen3.5-9B, con una torre visual cuyos parametros se congelan durante el ajuste (333 parametros congelados, segun la model card). El post-entrenamiento se articula en dos etapas: una primera con "Muon-NSP-LoRA", que proyecta las actualizaciones en un subespacio ortogonal de 176 capas (energy=0.92, max_rank=64, LoRA r=16 / alpha=32) para limitar la modificacion de capacidades base; y una segunda con "SIMS-NSP" y "Entropy-Gated SimPO", orientada a preferencias sobre pares texto-imagen reales con longitud equilibrada (ratio 1,03x). Estas denominaciones son propias del autor y no corresponden a metodos estandar publicados y verificables.

No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF convencional. El autor menciona "dos rondas de auditoria ciega por terceros" y pruebas en llama-server, pero no aporta los protocolos ni los resultados completos. La innovacion declarada principal es la separacion entre "personalidad" y "capacidad cognitiva": el ajuste se restringe a subespacios no nucleares para preservar el rendimiento en codigo y matematicas, algo que la model card ilustra con un ejemplo de coma flotante IEEE 754.

## Capacidades

- Generacion de texto conversacional con una personalidad marcada (tono coloquial, sarcastico y sin censura), pensada para roleplay y comunidad.
- Comprension de imagenes mediante el proyector mmproj-F16: descripcion de detalles concretos de la imagen (ropa, color de pelo, accesorios, fondo).
- Razonamiento tecnico basico: la model card muestra respuestas correctas sobre precision de coma flotante IEEE 754 y comportamiento de tipos en Python.
- Respuestas en chino e ingles; no se declara soporte de castellano.
- Modo "thinking" desactivable; el autor recomienda desactivarlo en produccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidad de rechazo de "alucinacion de imagen": con una linea de system prompt opcional, el modelo responde "图呢?" (donde esta la imagen) cuando no se adjunta ninguna.

## Casos de uso

- Roleplay y personificacion en comunidades de chat: el modelo esta disenado para mantener un personaje concreto de forma consistente, sin system prompt, lo que lo hace adecuado para bots de comunidad con tono definido.
- Critica y descripcion de ilustraciones: con el proyector visual puede comentar detalles concretos de una imagen (vestuario, accesorios, composicion) sin recurrir a plantillas genericas.
- Experimentacion con tecnicas de post-entrenamiento: util para investigadores interesados en las tecnicas declaradas (Muon-NSP-LoRA, SimPO con compuerta de entropia) como caso de estudio reproducible.
- Pruebas de alineacion y seguridad: sirve como ejemplo de modelo "uncensored" para estudiar comportamientos no filtrados y disenar contramedidas o evaluaciones de robustez.
- Despliegue local en equipos modestos: con Q4_K_M y 8 GB de VRAM o 16 GB de RAM, permite probar inferencia multimodal en hardware de consumo.
- Investigacion de sesgos y estilo: permite analizar como un ajuste de personalidad afecta al registro linguistico y a la percepcion de marca en un asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos cualitativos de conversacion y una afirmacion de "0,0% de ruptura de identidad Qwen/AI, 0,0% de formulas de atencion al cliente y 0,0% de vulgaridad escatologica" en una prueba ciega de 20 preguntas no documentada. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales estandar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB en Q4_K_M con el proyector F16 (5,29 GiB + 875,6 MiB), mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante; en datacenter, A100 o H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, con 8 GB de VRAM segun el autor; con 16 GB de RAM en CPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, KoboldCpp. No se menciona soporte de vLLM ni TGI para este formato.
- Parametros recomendados por el autor: `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-c 32768`, `--cache-reuse 256`, `--reasoning-budget 0`, temperatura 0,65, top-p 0,88, min-p 0,05, repeat penalty 1,08.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| QunYou-Qwen3.5-9B-Uncensored-GGUF | 456M segun safetensors (denominado 9B) | 32768 | Si (mmproj F16) | Apache-2.0 | Ajuste de personalidad sin censura, solo zh/en |
| Qwen2.5-VL-7B-Instruct | 7B | 32768 (ampliable) | Si | Apache-2.0 | Modelo multimodal generalista de referencia, con soporte multilingue |
| Llama 3.2 11B Vision Instruct | 11B | 128000 | Si | Llama 3.2 Community License | Multimodal con contexto muy largo, uso comercial con restricciones |
| LLaVA-OneVision 7B | 7B | 32768 | Si | Apache-2.0 | Enfoque de investigacion, buen rendimiento en benchmarks visuales |

La comparacion es aproximada: el modelo de esta ficha no publica benchmarks y sus parametros reales no coinciden con la categoria "9B". Frente a los alternativas citadas, la diferencia principal es la personalidad forzada y la ausencia de censura, no el rendimiento tecnico.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el nombre indica 9B pero los safetensors del repo declaran 456M; conviene verificar antes de asumir capacidades de un modelo de 9B.
- Contenido para adultos y sin censura: la model card advierte explicitamente de contenido NSFW, lenguaje soez y opiniones fuertes; no es apto para uso general ni para menores.
- Riesgo de alucinacion: el autor reconoce el problema de "imagenes de aire" (describir imagenes no adjuntas) y propone un system prompt para mitigarlo; sin el, el riesgo persiste.
- Idiomas limitados: solo chino e ingles; el castellano no esta soportado y el rendimiento en el seria impredecible.
- Licencia Apache-2.0 en el repo, pero el modelo base y los datos de entrenamiento no se detallan; el uso comercial requiere revision legal independiente.
- Tecnicas de entrenamiento no estandar ni verificables de forma independiente; los resultados cualitativos de la model card no constituyen evidencia de rendimiento.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados.
- Fecha de creacion futura (2026-12-11) y cero descargas: repositorio sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
