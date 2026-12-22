# CairnLab/motif-code-2b-rlvr

## Resumen

Motif-Code-2B-RLVR es un adaptador LoRA (PEFT) publicado por CairnLab, entrenado sobre el modelo base Qwen3.5-2B de Qwen mediante aprendizaje por refuerzo con recompensa verificable (RLVR). Es el ganador de una ablación de tres brazos con presupuesto igualado descrita en el informe técnico CAIRN-TR-2026-02 de Cairn Artificial Intelligence, en la que se compararon GRPO vanilla, la combinación Dr.GRPO + DAPO con máscara de bifurcación de alta entropía 80/20, y SAPO + Tree-GRPO sobre tareas de código en Python.

El adaptador corresponde al brazo 2 (Dr.GRPO + DAPO + 80/20), que logró un Pass@1 del 50,0 % en el conjunto de evaluación retenido, igualando al modelo base pero con un 33 % menos de tokens generados, mayor eficiencia por token y cero casos de "hacking" de recompensa o colapso por bucles. Es un artefacto de investigación de ablación, no un asistente de código de propósito general: el propio autor advierte que el entrenamiento con solo 12 prompts fáciles y medios degradó el rendimiento en tareas algorítmicas difíciles no vistas.

Su relevancia reside en la publicación honesta de resultados negativos y positivos de RLVR a pequeña escala (25 pasos, G=4, entrenado en 2×T4 de Kaggle), lo que lo hace útil como referencia reproducible para investigadores que estudian métodos de post-entrenamiento con presupuesto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 0,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un transformer de 2 mil millones de parametros. El entrenamiento emplea RLVR (reinforcement learning with verifiable rewards) con un harness anti-trampa basado en fuzzing para verificar las soluciones de código y evitar que el modelo explote la funcion de recompensa. El metodo ganador combina Dr.GRPO (variante de GRPO que corrige sesgos de normalizacion por longitud), DAPO (algoritmo de optimizacion de politica con clipping asimetrico y muestreo dinamico) y una mascara de bifurcacion de alta entropia 80/20 durante la fase 1.

El entrenamiento se limito a 25 pasos con grupo de muestreo G=4, ejecutado en hardware de Kaggle (2× NVIDIA T4), lo que lo convierte en un experimento de presupuesto minimo. Se entreno sobre 12 prompts de dificultad facil y media, con conformado de longitud en la fase temprana. Esta restriccion del conjunto de entrenamiento es la causa documentada de la degradacion en tareas dificiles no vistas (del 33,3 % del modelo base al 16,7 %).

## Capacidades

- Generacion de codigo Python con verificacion mediante harness anti-trampa (fuzzing).
- Generacion de texto conversacional heredada del modelo base Qwen3.5-2B.
- Solucion de tareas de programacion de dificultad facil y media (83,3 % y 50,0 % de Pass@1 en el conjunto de evaluacion).
- Respuestas concisas: 155,8 tokens de media por respuesta frente a 233,5 del modelo base.
- Codigo generado con tiempo de ejecucion 3,7 veces mas rapido que el del modelo base (0,87 ms frente a 3,24 ms de media).
- No hay informacion sobre soporte de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Investigacion en RLVR: sirve como punto de comparacion reproducible para estudiar Dr.GRPO + DAPO frente a GRPO vanilla y SAPO + Tree-GRPO con presupuesto igualado.
- Estudio de hacking de recompensa: el harness anti-cheat publicado permite analizar por que este brazo logra 0,0 % de hacking frente al 5,6 % de GRPO vanilla y el 11,1 % de SAPO + Tree-GRPO.
- Ablaciones de eficiencia por token: con 3,21 Pass@1 por cada 1.000 tokens (frente a 2,14 del base), es util para experimentos de decodificacion eficiente.
- Generacion de codigo Python sencillo: para tareas de dificultad facil y media resuelve correctamente el 83,3 % y 50,0 % de los casos respectivamente.
- Entrenamiento con recursos limitados: demuestra que un pipeline RLVR completo puede ejecutarse en 2×T4 (16 GB de VRAM cada una), util como plantilla para laboratorios con hardware modesto.
- Docencia y divulgacion: el informe tecnico y el post-mortem companion (CAIRN-TR-2026-03B) documentan tanto aciertos como fallos, ideal como material de estudio sobre limitaciones del post-entrenamiento con datos estrechos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de evaluacion retenido (18 tareas, seed=2027, 25 pasos, G=4, Kaggle 2×T4):

| Variante | Pass@1 (18 tareas) | Facil | Medio | Dificil (no visto) | Gap anti-cheat | Hack% | Loop% | Tokens medios | Pass/1k tokens | Runtime | Entropia media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 2: Dr.GRPO + DAPO + 80/20 (este adaptador) | 50,0 % | 83,3 % | 50,0 % | 16,7 % | 6,5 % | 0,0 % | 0,0 % | 155,8 | 3,21 | 0,87 ms | 0,192 |
| Base Qwen/Qwen3.5-2B | 50,0 % | 66,7 % | 50,0 % | 33,3 % | 8,3 % | 0,0 % | 0,0 % | 233,5 | 2,14 | 3,24 ms | 0,321 |
| Arm 1: GRPO vanilla | 44,4 % | 66,7 % | 33,3 % | 33,3 % | 16,7 % | 5,6 % | 5,6 % | 328,1 | 1,35 | 176,7 ms | 0,457 |
| Arm 3: SAPO + Tree-GRPO | 38,9 % | 66,7 % | 33,3 % | 16,7 % | 15,7 % | 11,1 % | 0,0 % | 169,9 | 2,29 | 197,1 ms | 0,220 |

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el requisito dominante es cargar el modelo base Qwen3.5-2B, que en FP16 requiere unos 4-5 GB de VRAM.
- El entrenamiento completo del pipeline RLVR se ejecuto en 2× NVIDIA T4 (16 GB cada una) en Kaggle, por lo que la inferencia cabe holgadamente en hardware consumer.
- Compatible con GPUs consumer como RTX 3060, RTX 4060 o superiores para inferencia del modelo base con el adaptador.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el LoRA encima; no es un modelo fusionado.
- Despliegue posible mediante la libreria PEFT de Hugging Face con transformers; no hay informacion sobre soporte verificado en vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- El codigo generado por el modelo se ejecuta de media en 0,87 ms en el harness de evaluacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Pass@1 (eval. propia) | Tokens medios |
|---|---|---|---|---:|---:|
| Motif-Code-2B-RLVR (este) | Adaptador LoRA RLVR sobre Qwen3.5-2B | 2B (base) | Apache-2.0 | 50,0 % | 155,8 |
| Base Qwen/Qwen3.5-2B | Modelo base | 2B | Apache-2.0 | 50,0 % | 233,5 |
| CairnLab/motif-rust-3b | Modelo companion (Rust, post-mortem) | 3B | no disponible | no disponible | no disponible |

Nota: la comparacion se limita a los modelos evaluados en la misma ablacion del autor; no hay comparacion directa con otros modelos de codigo de tamano similar (StarCoder2, CodeQwen, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Es explicitamente un artefacto de investigacion de ablacion, no un asistente de codigo de produccion.
- El entrenamiento con solo 12 prompts faciles y medios degrada el rendimiento en tareas algoritmicas dificiles no vistas: del 33,3 % del base al 16,7 %.
- El gap anti-cheat del 6,5 % indica que una parte de las soluciones pasa la verificacion sin ser correctas de forma robusta.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo se documenta el idioma ingles; no hay datos de rendimiento multilingue ni para otros lenguajes de programacion ademas de Python.
- La licencia Apache-2.0 del adaptador y del modelo base permite uso comercial, pero el comportamiento del modelo en dominios fuera del conjunto de entrenamiento no esta garantizado.
- Requiere el modelo base Qwen3.5-2B para funcionar; el repo solo contiene el adaptador.
- Descargas muy bajas (23) y sin likes: falta de validacion comunitaria; los resultados provienen unicamente del propio autor.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/CairnLab/motif-code-2b-rlvr
- Codigo y harness anti-cheat (Apache-2.0): https://github.com/Cairn-Artificial-intelligence/cairn-posttrain
- Informe tecnico completo (REPORT.md): https://github.com/Cairn-Artificial-intelligence/cairn-posttrain/blob/main/REPORT.md
- Post-mortem companion (CAIRN-TR-2026-03B): https://huggingface.co/CairnLab/motif-rust-3b/blob/main/POSTMORTEM_PAPER.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Web de Cairn Artificial Intelligence: https://cairnlab.cv
