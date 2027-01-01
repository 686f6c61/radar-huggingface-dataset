# dikiyplayerpig/dpp-gpt-V2.2-flash-lite-60m

## Resumen

dpp-gpt V2.2 flash-lite es un modelo de lenguaje de 60 millones de parámetros desarrollado por el usuario dikiyplayerpig y entrenado completamente desde cero en una única GPU RTX 4060 de 8 GB. Emplea una arquitectura de tipo Llama (LlamaForCausalLM) con 16 capas, dimensión oculta 512, 8 cabezas de atención con 4 cabezas KV (GQA) y FFN SwiGLU de 1536, con embeddings de entrada y salida compartidos y un vocabulario BPE propio de 16.384 tokens. Soporta una longitud de contexto de 8192 tokens.

El modelo se entrenó sobre 30.000 millones de tokens en ruso, inglés y francés, y se distribuye en dos variantes: una versión base preentrenada (carpeta `base/`) y una versión ajustada con SFT en precisión fp32 (raíz del repositorio). Su relevancia radica en ser un punto de control educativo de leyes de escala: pese a su tamaño reducido, su modelo base supera en bits-per-byte y en varias tareas a una versión anterior de 140M del mismo autor, y su ajuste SFT en fp32 alcanza un 17,31 % de media en la suite propia de 13 benchmarks del autor, por encima de la versión previa con GRPO (13,70 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style (LlamaForCausalLM), transformer con GQA |
| Parametros totales | 60M (embeddings de entrada/salida compartidos) |
| Parametros activos | No es MoE |
| Longitud de contexto | 8192 tokens (rope_theta = 50000, rms_norm_eps = 1e-6) |
| Tipos de cuantizacion | GGUF: f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ruso, ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 SFT en raiz, base en `base/`), GGUF, `.pth` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama: 16 capas, dimensión oculta de 512, 8 cabezas de atención con 4 cabezas KV (GQA), FFN SwiGLU de 1536 y vocabulario BPE propio de 16.384 tokens (con números de un solo dígito). El preentrenamiento se realizó desde cero sobre 30.000 millones de tokens en ruso, inglés y francés con una RTX 4060 de 8 GB, a aproximadamente 36,9k tokens/s, con tasa de aprendizaje de 0,0008 y decaimiento WSD. El ajuste posterior (SFT) se hizo con pesos maestros en fp32 sobre el dataset «2.2 SFT dataset», sin pasos de RL; según el autor, corregir un fallo de bf16 puro en el SFT elevó la media en la suite de 13 benchmarks del 12,85 % al 17,31 %, superando incluso la versión anterior con GRPO (13,70 %). El modelo base logra un bits-per-byte de validación de 0,891 (avg5) y 0,866 (avg9), frente a 0,903 y 0,877 del modelo previo de 140M.

## Capacidades

- Generacion de texto en ruso, ingles y frances con contexto de 8192 tokens.
- Aritmetica digito a digito notable para su tamano: 47,8 % en la suite SFT y 60,5 % en la base (2.200 tareas).
- Razonamiento basico y modo think opcional mediante prefijo `.` en LM Studio (etiquetas think internas).
- Llamada a herramientas: soporte basico de `<tool_call>` con 43,8 % en la suite del autor.
- Generacion de JSON estructurado: 37,9 % en la suite del autor.
- Inferencia conversacional con plantilla ChatML (con `[NOTHINK]` por defecto).
- Inferencia muy ligera en CPU gracias a cuantizacion GGUF (Q4_K_M de 42 MB).
- Version base (no ajustada) para continuacion de texto y usos de investigacion.

## Casos de uso

- Investigacion educativa de leyes de escala: replicar o analizar el entrenamiento desde cero de un transformer de 60M en una GPU de consumo para estudiar el efecto de la tasa de aprendizaje y del decaimiento WSD.
- Experimentos de cuantizacion e inferencia en el borde: desplegar la version Q4_K_M (42 MB) en dispositivos embebidos o portatiles sin GPU para benchmarks de latencia y memoria.
- Evaluacion de pipelines de tool calling y JSON en entornos restringidos: probar esquemas de function calling y salida estructurada en un modelo de bajo coste antes de escalar a modelos mayores.
- Desarrollo de prototipos conversacionales en ruso, ingles y frances: validar plantillas ChatML, formatos de prompt y estrategias de temperatura (0,1-0,3) con un modelo rapido y barato.
- Practicas de ajuste fino (SFT): partir de la version base (`base/`) para ensenar tareas especificas en un entorno con recursos limitados.
- Benchmarking de motores de inferencia: comparar rendimiento de vLLM, llama.cpp, Ollama o TGI con un modelo de 60M como referencia de coste minimo.
- Ensayo de tecnicas de decodificacion y replicacion de resultados: reproducir los resultados del autor con su prompt nativo y su suite de medicion.

## Benchmarks y rendimiento

Los datos provienen de la suite propia del autor (13 benchmarks, 2.450 preguntas RU/EN/FR x 2 pasadas + 2.200 tareas aritmeticas), que segun el propio autor favorece a dpp-gpt por usar sus formatos nativos de prompt.

| Modelo | Parametros | Avg (13) | suite (12) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 flash-lite (fp32 SFT) | 60M | 17,31 | 14,77 | 47,8 | 14,7 | 18,5 | 6,0 | 37,9 | 43,8 | 1,6 | 26,0 | 10,8 | 2,2 | 12,8 | 1,9 | 1,0 |
| 2.2 flash-lite (bf16 SFT + GRPO) | 60M | 13,70 | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| 2.2 flash-lite (bf16 SFT) | 60M | 12,85 | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

Modelo base (30.000 millones de tokens, lm-eval + BPB):

| Metrica | Valor |
|---|---|
| Bits-per-byte validacion (avg5 / avg9) | 0,891 / 0,866 |
| HellaSwag EN | 28,23 % |
| ARC-Easy | 39,06 % |
| PIQA | 57,62 % |
| BoolQ | 55,26 % |
| bench_math (2.200 tareas) | 60,5 % |

El modelo base supera segun el autor a su predecesor 2.2 flash 140M en BPB (0,891 frente a 0,903 y 0,866 frente a 0,877), HellaSwag EN (28,23 % frente a 27,50 %), ARC-Easy (39,06 % frente a 35,94 %) y aritmetica base (60,5 % frente a 57,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 240 MB (60M x 4 bytes); la cuantizacion Q4_K_M ocupa 42 MB, Q8_0 aproximadamente 60 MB y f16 aproximadamente 120 MB.
- GPU recomendadas: entrenado en una RTX 4060 de 8 GB; cualquier GPU moderna (incluso integrada) es suficiente para inferencia.
- Cabe en cualquier GPU de consumo, y tambien en CPU: la cuantizacion Q4_K_M de 42 MB permite inferencia instantanea en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (los GGUF del repositorio incluyen f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K), transformers con safetensors, vLLM y TGI (no se han publicado configuraciones especificas para estas dos ultimas).
- Latencia y throughput: no se han publicado mediciones de latencia o throughput de inferencia en la informacion disponible; el autor indica que la inferencia en CPU con Q4_K_M es instantanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpp-gpt V2.2 flash-lite | 60M | 8192 | Avg 17,31 en suite del autor; base 60,5 % en aritmetica | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| dpp-gpt V2.2 flash | 140M | no disponible | BPB 0,903/0,877; HellaSwag 27,50 %; ARC-Easy 35,94 % (datos del autor del modelo de 60M) | no disponible | Repositorio del mismo autor |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado: 1,6 % en el benchmark `know` de la suite del autor.
- Alucinaciones frecuentes, segun reconoce el propio autor.
- Rendimiento bajo en redaccion de ensayos (1,9 %), conversacion abierta (1,0 %) y Python abierto (2,2 %).
- Los benchmarks son propios del autor, con formatos nativos de prompt que favorecen a dpp-gpt; no hay evaluaciones independientes publicadas.
- Idiomas soportados limitados a ruso, ingles y frances; el castellano no esta cubierto.
- El recuento de 60M parametros no ha sido verificado de forma independiente.
- Licencia Apache 2.0: uso comercial permitido con atribucion y avisos de licencia.
- Modelo dirigido a fines educativos y de investigacion sobre leyes de escala; no es adecuado para produccion sensible por su tamano y fiabilidad.
- El modo think se activa con convenciones especificas de LM Studio (prefijo `.` en los mensajes), por lo que la integracion requiere respetar el formato ChatGPT/Base descrito por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-lite-60m
- Dataset de SFT: https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.2-sft-dataset
