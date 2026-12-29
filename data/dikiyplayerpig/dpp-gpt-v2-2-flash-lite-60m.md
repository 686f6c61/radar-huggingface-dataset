# dikiyplayerpig/dpp-gpt-V2.2-flash-lite-60m

## Resumen

dpp-gpt V2.2 flash-lite 60M es un modelo de lenguaje multilingue de 60 millones de parametros desarrollado por dikiyplayerpig y entrenado completamente desde cero en una unica GPU RTX 4060 de 8 GB sobre 30.000 millones de tokens en ruso, ingles y frances. Su arquitectura sigue el diseno de Llama (`LlamaForCausalLM`) con embeddings de entrada y salida atados, y una longitud de contexto de 8192 tokens.

El modelo destaca por ser un checkpoint de caracter educativo orientado a estudiar leyes de escalado: con un 60M muy pequeno consigue un rendimiento notable en aritmetica por digitos, JSON basico y llamadas a herramientas, y sus resultados de validacion (avg5 BPB de 0,891) superan a los de su version mayor de 140M. Tras corregir un error de precision en el SFT (pasando de pesos maestros `bf16` a `fp32`), el promedio de su bateria interna de 13 benchmarks subio de 12,85 a 17,31, superando incluso a una version previa entrenada con GRPO.

Su relevancia actual radica en que demuestra que es posible entrenar modelos funcionales desde cero con hardware domestico, y en que ofrece una huella minima (el GGUF Q4_K_M ocupa apenas 42 MB), lo que facilita la experimentacion en local y el despliegue en entornos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (`LlamaForCausalLM`), 16 capas, hidden 512, 8 cabezas, 4 KV (GQA), FFN SwiGLU 1536 |
| Parametros totales | 60M (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-6`) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (en `base/` solo F16 y Q8_0) |
| Idiomas soportados | Ruso, ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y `.pth` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa de estilo Llama con normalizacion RMSPre, atencion con GQA (8 cabezas de consulta y 4 de clave/valor) y FFN con activacion SwiGLU de dimension 1536. El vocabulario es propio, con 16.384 tokens generados mediante BPE y con los digitos individuales como tokens separados, lo que explica su relativo buen rendimiento en aritmetica digit a digit. El preentrenamiento se realizo desde cero sobre 30.000 millones de tokens en ruso, ingles y frances, en una unica RTX 4060 a aproximadamente 36,9 mil tokens por segundo, con una tasa de aprendizaje de 0,0008 y decaimiento WSD desde el primer paso.

El postentrenamiento consiste en un SFT con pesos maestros en `fp32` y sin refuerzo por retroalimentacion (sin RL). La correccion del error de precision en bf16 fue clave: el SFT puro sin RL paso de un 12,85 a un 17,31 en la bateria interna de 13 benchmarks, superando la version anterior que combinaba SFT en bf16 con GRPO (13,70). El repositorio incluye tanto el modelo final con SFT (en la raiz) como el modelo base de 30B tokens (en la carpeta `base/`).

## Capacidades

- Generacion de texto multilingue en ruso, ingles y frances.
- Aritmetica digit a digit relativamente solida para su tamano (47,8% en la version SFT y 60,5% en la base sobre 2200 tareas).
- Generacion de JSON basico (37,9% en su bateria interna).
- Llamada a herramientas con etiquetas `<tool_call>` (43,8%).
- Modo de razonamiento opcional con etiquetas think: en LM Studio se activa prefijando el mensaje con un punto sin espacio; por defecto funciona con `[NOTHINK]`.
- Formato de chat ChatML.
- Generacion de codigo Python basico (limitada: 10,8% en pysmall y 2,2% en pyopen).

## Casos de uso

- Prototipado educativo de leyes de escalado: sirve como punto de partida para reproducir el entrenamiento desde cero en una GPU domestica y analizar el impacto de la tasa de aprendizaje y el decaimiento WSD.
- Inferencia local ultra ligera: con el GGUF Q4_K_M de 42 MB puede ejecutarse en cualquier equipo, incluso en Raspberry Pi o moviles, para tareas de generacion basica sin conectividad.
- Pruebas de pipelines de tool calling: su soporte basico de etiquetas `<tool_call>` (43,8%) permite validar el enrutamiento de funciones en entornos de desarrollo antes de integrar modelos mayores.
- Generacion de JSON estructurado para pruebas: con un 37,9% en su suite de JSON puede usarse para verificar parsers y validadores en entornos controlados de baja criticidad.
- Ejercicios de aritmetica por digitos: su capacidad de calculo digit a digit (aproximadamente 48-60%) lo hace util como asistente educativo para demostrar tecnicas de tokenizacion numerica.
- Investigacion sobre correccion de precision en SFT: el caso documentado de bf16 frente a fp32 en los pesos maestros sirve como referencia practica para estudios de estabilidad numerica en el postentrenamiento.
- Demos interactivas en navegador o entornos web: por su tamano reducido, el GGUF puede cargarse en clientes de inferencia en el navegador (por ejemplo, mediante llama.cpp con WebAssembly) para prototipos de chat.

## Benchmarks y rendimiento

Bateria interna del autor de 13 benchmarks (2450 preguntas en ruso, ingles y frances en dos pasadas, mas 2200 tareas aritmeticas). El propio autor advierte de que la bateria utiliza sus formatos nativos de prompt y favorece a dpp-gpt.

| Modelo | Parametros | Avg (13) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 flash-lite (SFT fp32) | 60M | 17,31 | 47,8 | 14,7 | 18,5 | 6,0 | 37,9 | 43,8 | 1,6 | 26,0 | 10,8 | 2,2 | 12,8 | 1,9 | 1,0 |
| 2.2 flash-lite (SFT bf16 + GRPO) | 60M | 13,70 | — | — | — | — | — | — | — | — | — | — | — | — | — |
| 2.2 flash-lite (SFT bf16) | 60M | 12,85 | — | — | — | — | — | — | — | — | — | — | — | — | — |

Metricas del modelo base de 30B tokens (evidencia con lm-eval y BPB):

| Metrica | Valor |
|---|---:|
| avg5 BPB | 0,891 |
| avg9 BPB | 0,866 |
| HellaSwag EN | 28,23% |
| ARC-Easy | 39,06% |
| PIQA | 57,62% |
| BoolQ | 55,26% |
| bench_math (2200 tareas) | 60,5% |

Comparacion frente al modelo mayor de la misma familia (2.2 flash 140M, datos del autor):

| Metrica | flash-lite 60M | flash 140M |
|---|---:|---:|
| avg5 BPB | 0,891 | 0,903 |
| avg9 BPB | 0,866 | 0,877 |
| HellaSwag EN | 28,23% | 27,50% |
| ARC-Easy | 39,06% | 35,94% |
| Aritmetica base | 60,5% | 57,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en Q4_K_M (42 MB de pesos) y alrededor de 0,13-0,2 GB en cuantizaciones de 8 bits; en fp16 los pesos rondan los 120 MB.
- GPU recomendadas: cualquiera, incluida una RTX 4060, GTX 1650 o incluso sin GPU (CPU). Para entrenamiento, el autor empleo una unica RTX 4060 de 8 GB.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (a traves de GGUF) y vLLM o TGI para el formato safetensors.
- Latencia y throughput estimados: no disponibles para inferencia (el autor solo aporta 36,9k tokens por segundo durante el entrenamiento en RTX 4060).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| dpp-gpt V2.2 flash-lite 60M | 60M | 8192 | Avg 17,31 en bateria interna; HellaSwag base 28,23% | Apache 2.0 | Hugging Face |
| dpp-gpt V2.2 flash 140M | 140M | No disponible | Avg5 BPB 0,903, inferiores al 60M en las metricas citadas | No disponible | Misma familia del autor |
| Modelos 60M similares de tipo Llama | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con otros modelos publicos de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado (1,6% en la prueba `know`), con alucinaciones frecuentes.
- Redaccion de ensayos, chat abierto y generacion de codigo Python de calidad muy baja (chat 1,0%, essay 1,9%, poem 12,8%).
- Cobertura idiomatica restringida a ruso, ingles y frances; no hay soporte declarado para castellano.
- Los benchmarks los ha disenado el propio autor con formatos de prompt nativos que favorecen al modelo, por lo que no son comparables directamente con resultados externos de lm-eval o similares.
- El modelo esta pensado como checkpoint educativo y de estudio de leyes de escalado; no es adecuado para produccion en tareas que requieran fiabilidad.
- El aviso de licencia Apache 2.0 permite uso comercial, pero el autor recomienda encarecidamente no usar el modelo en escenarios criticos dado su nivel de error.
- Requiere atencion al formato de prompt: ChatML con `[NOTHINK]` por defecto; omitir el formato degrada la calidad.
- Los GGUFs de la carpeta `base/` solo admiten continuacion de texto sin plantilla de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-lite-60m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
