# dikiyplayerpig/dpp-gpt-V2.2-flash-140m

## Resumen
dpp-gpt V2.2 flash (140M) es un modelo de lenguaje multilingue en ruso, ingles y frances desarrollado por dikiyplayerpig y entrenado integramente desde cero en una unica RTX 4060 de 8 GB. Resuelve el problema de disponer de un modelo pequeno con capacidades concretas de aritmetica digito a digito, generacion de JSON y llamadas a herramientas, util en entornos con recursos muy limitados. Es relevante porque demuestra que con recetas de post-entrenamiento bien ajustadas (SFT con pesos maestros fp32, GRPO on-policy y SFT Replay) un modelo de 140M puede superar en su propia bateria de evaluacion a modelos del doble de tamano como el 260M 2.2 Pro o a Falcon-H1-Tiny. La arquitectura es estilo Llama (LlamaForCausalLM) con 21 capas, hidden 640, 10 cabezas y 5 cabezas KV (GQA), y una longitud de contexto de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (LlamaForCausalLM), decoder-only, GQA, SwiGLU |
| Parametros totales | 140M (119M unicos; embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (rope_theta = 50000, rms_norm_eps = 1e-6) |
| Tipos de cuantizacion | GGUF f16 y Q8_0; safetensors; .pth |
| Idiomas soportados | Ruso, ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (f16, Q8_0), .pth |
| Capas / hidden / cabezas / KV heads | 21 / 640 / 10 / 5 |
| FFN (SwiGLU) | 1792 |
| Vocabulario | 32.768 (BPE propio, numeros de un digito) |
| Tamano del repo | 2.4 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama estandar con 21 capas, dimension oculta de 640, 10 cabezas de atencion y 5 cabezas KV (GQA), FFN SwiGLU de 1792 y vocabulario BPE propio de 32.768 tokens con numeros de un digito. El pre-entrenamiento consumio 34B tokens a aproximadamente 21k tokens por segundo en una RTX 4060, sobre Python limpio (Stack-Edu) y mezclas de FineWeb-Edu / FineWeb2-HQ. La extension de contexto hasta 8192 se hizo en una fase posterior con decaimiento WSD hasta LR 3e-6, tras subir el LR de pre-entrenamiento de 0.0001 a 0.0005, lo que redujo el avg5 BPB de validacion de 1.16 a 0.903 y elevo la aritmetica base de 42.7% a 57.5%.

El post-entrenamiento combino SFT con pesos maestros fp32 y autocast bf16 (dataset de 60M) seguido de 480 pasos de GRPO v4 on-policy con SFT Replay. El autor documenta experimentos comparativos con DPO off-policy y on-policy: el DPO off-policy con sum_logp sufrio colapso de longitud (respuestas de 1 a 5 tokens), mientras que el GRPO v4 con SFT Replay fue la mejor receta (24.57% en la suite propia de 13 benchmarks frente a 22.02% de SFT puro). El repo incluye tanto el modelo final de chat+RL en la raiz como el modelo base pre-entrenado en el subdirectorio base/.

## Capacidades
- Generacion de texto en ruso, ingles y frances.
- Aritmetica digito a digito (52.9% en 2200 tareas propias).
- Generacion de JSON a partir de una descripcion (65.6%).
- Tool calling en formato <tool_call> (57.8%).
- Generacion de funciones Python sencillas (25.5%).
- Dialogo basico y poemas breves en RU/EN/FR.
- Modo de razonamiento opcional mediante etiquetas think, activable con [THINK] o enable_thinking=True, por defecto [NOTHINK].
- Sin soporte de vision, audio ni agentes multi-paso documentado.

## Casos de uso
- Servicios de calculo aritmetico y conversion de unidades en local: su buena puntuacion en aritmetica digito a digito (52.9% en 2200 tareas) lo hace adecuado para calculadoras embebidas que corren en CPU o en GPU de gama baja.
- Generacion estructurada de JSON: con 65.6% en la tarea json, puede utilizarse para convertir descripciones en lenguaje natural a objetos JSON dentro de pipelines internos con validacion posterior.
- Automatizacion de llamadas a herramientas: el 57.8% en tools y el formato <tool_call> entrenado permiten integrarlo como componente de enrutado de工具的 simples en un asistente.
- Prototipado y Educacion: por su tamano de 140M y licencia Apache 2.0, sirve para ensenar conceptos de pre-entrenamiento, SFT y GRPO en cursos y talleres con una sola GPU de consumo.
- Generacion de funciones Python basicas: util como asistente de autocompletado local en IDE para funciones cortas, con revision humana obligada.
- Experimentacion en recuperacion de contexto: con 8192 tokens de ventana puede usarse como modelo de referencia en pruebas de compresion y evaluacion de prompts multilingues.
- Despliegue en dispositivos y edge: su tamano permite inferencia en Raspberry Pi o portatiles sin GPU usando GGUF Q8_0, para tareas de generacion muy acotadas.

## Benchmarks y rendimiento
La bateria de 13 benchmarks es propia del autor (2450 preguntas RU/EN/FR x 2 pasadas + 2200 tareas aritmeticas) y usa formatos de prompt nativos que favorecen a dpp-gpt.

| Modelo | Parametros | Avg (13) | suite (12) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 flash (GRPO v4) | 140M | 24.57 | 22.21 | 52.9 | 20.1 | 25.2 | 13.0 | 65.6 | 57.8 | 3.3 | 23.9 | 25.5 | 3.8 | 21.6 | 5.4 | 1.2 |
| Falcon-H1-Tiny | 100M | 24.40 | 25.18 | 15.0 | 19.7 | 52.0 | 35.3 | 69.4 | 0.0 | 13.1 | 25.8 | 45.6 | 9.6 | 6.7 | 17.7 | 7.1 |
| 2.2 Pro (260M, 9xGRPO) | 260M | 24.22 | 21.96 | 51.3 | 30.5 | 25.2 | 12.3 | 53.3 | 59.7 | 3.5 | 24.8 | 22.3 | 4.4 | 19.2 | 6.9 | 1.6 |
| 2.2 flash-lite (fp32 SFT) | 60M | 17.31 | 14.77 | 47.8 | 14.7 | 18.5 | 6.0 | 37.9 | 43.8 | 1.6 | 26.0 | 10.8 | 2.2 | 12.8 | 1.9 | 1.0 |

Benchmarks 0-shot en ingles (lm-eval / independientes), base 34B:
- HellaSwag 27.50%, ARC-Easy 35.94%, PIQA 58.22%, BoolQ 56.57%, bench_math 57.6%.
- avg5 BPB = 0.903, avg9 = 0.877.

Tras GRPO v4:
- IFEval THINK: 12.75% / 24.58% -> 14.97% / 25.06% (prompt strict / inst strict).
- MBPP: 1.17% -> 2.33%.

## Requisitos de hardware
- El autor entreno el modelo en una unica RTX 4060 de 8 GB; la inferencia en f16 o Q8_0 cabe con holgura en 8 GB de VRAM.
- En cuantizacion Q8_0 los pesos rondan aproximadamente el tamano del repo sin el base (el total del repo, incluyendo base, es de 2.4 GB); la VRAM necesaria para inferencia sera inferior a 4 GB.
- Cabe en cualquier GPU de consumo (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) y en CPU via llama.cpp.
- Opciones de despliegue: transformers, llama.cpp con GGUF f16/Q8_0, LM Studio (soporte de activacion de thinking escribiendo un punto antes del mensaje), Ollama mediante conversion a partir del GGUF.
- Latencia y throughput: no se han publicado cifras de latencia; el autor menciona entrenamiento a ~21k tok/s en una RTX 4060, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg suite propia | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| dpp-gpt V2.2 flash | 140M | 8192 | 24.57 | Apache 2.0 | HF (safetensors, GGUF) |
| Falcon-H1-Tiny | 100M | no disponible | 24.40 | no disponible | HF |
| dpp-gpt V2.2 Pro (260M) | 260M | no disponible | 24.22 | Apache 2.0 | HF |
| dpp-gpt V2.2 flash-lite | 60M | no disponible | 17.31 | Apache 2.0 | HF |

Las cifras de la comparativa provienen de la bateria propia del autor, por lo que deben interpretarse como orientativas y no directamente comparables con benchmarks estandarizados.

## Limitaciones y advertencias
- Conocimiento factual muy debil (3.3% en know) y alucinacion frecuente en hechos; no usar como fuente de datos.
- Ensayos largos (5.4% en essay) y chat abierto (1.2%) practicamente inservibles.
- Las llamadas a herramientas solo funcionan en el formato <tool_call> entrenado; formatos alternativos fallaran.
- Solo soporta ruso, ingles y frances; no hay cobertura documentada de espanol.
- Riesgo de sesgos heredados de FineWeb-Edu y Stack-Edu; no se documenta mitigacion.
- La licencia Apache 2.0 permite uso comercial, pero no se ha publicado ninguna evaluacion de seguridad ni de alineacion.
- El modelo es muy pequeno (140M), por lo que la calidad general en tareas abiertas es baja incluso con la receta de GRPO.
- El repo incluye el modelo base en base/; no confundir el modelo base con el modelo de chat.

## Enlaces
- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-140m
- No se han encontrado otros enlaces (paper, blog, repo) en la informacion proporcionada.
