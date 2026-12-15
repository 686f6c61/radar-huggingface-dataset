# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`hletrd/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantizacion de `openai/gpt-oss-20b` publicada por el usuario hletrd (proyecto comunitario Xylolabs) para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer MoE de OpenAI de 21B parametros totales con 3.6B activos, disenado para razonamiento, tareas agenticas y uso local, y distribuido bajo licencia Apache 2.0.

El repositorio redistribuye los pesos en dos carpetas de tiles Tensix preempaquetados: `bfp4-packed/` (expertos enrutados en bfloat4_b, atencion y LM head en bfloat8_b, resto en bf16; 13.246 GB empaquetados) y `bfp8-packed/` (atencion, expertos y LM head en bfloat8_b, resto en bf16; 22.802 GB). No es un modelo nuevo ni un fine-tune: es una conversion de formato de punto flotante en bloque (block-floating-point) para ejecutar el modelo base en hardware de Tenstorrent.

Su relevancia es acotada pero especifica: permite correr un MoE de 20B en NPUs Tensix con perdida de fidelidad medida (KL media de 0.0636 para BFP4 y 0.0488 para BFP8 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano). La carga requiere `tensix-runner` (commit `e4361257` o posterior) o desempaquetado a BF16 con `tensix-bfp-gptq`; no es compatible con el flujo estandar de `transformers` pese a aparecer listado en esa libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 21B (segun model card del modelo base) |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados + bfloat8_b en atencion y LM head), BFP8 (bfloat8_b en atencion, expertos y LM head); resto en bf16 |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con `USAGE_POLICY` heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en `safetensors`; desempaquetables a BF16 |

Datos adicionales del repositorio: tamano del repo 34.2 GB, 143 descargas, 0 likes, creado el 2026-11-11 y actualizado el 2026-12-15, pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer de mezcla de expertos con 21B parametros totales y 3.6B activos, entrenado por OpenAI y post-entrenado con cuantizacion MXFP4 de los pesos MoE. Fue entrenado sobre el formato de respuesta "harmony" de OpenAI, que debe aplicarse obligatoriamente: la model card del modelo base advierte de que el modelo no funciona correctamente sin ese formato. Incluye esfuerzo de razonamiento configurable (low, medium, high) y cadena de pensamiento completa accesible, con etiquetas think que no deben mostrarse al usuario final.

Esta publicacion concreta no entrena ni ajusta el modelo: aplica cuantizacion block-floating-point orientada a Tensix. En `bfp4-packed/`, los expertos enrutados usan bfloat4_b y la atencion y el LM head bfloat8_b; en `bfp8-packed/`, atencion, expertos y LM head usan bfloat8_b. El resto de tensores permanece en bf16. Los pesos se almacenan como tiles Tensix empaquetados y se cargan con `tensix-runner` o se desempaquetan a BF16 con `tensix-bfp-gptq`. La fidelidad frente a BF16 se mide como KL media sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano: 0.0636 (BFP4) y 0.0488 (BFP8). No hay resultados principales publicados para Blackhole (TT-QuietBox 2) en este repositorio.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high) y cadena de pensamiento completa.
- Capacidades agenticas nativas: function calling, navegacion web y ejecucion de codigo Python segun la model card del modelo base.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino completo mediante fine-tuning de parametros, segun el modelo base.
- Multilingue: no se detallan idiomas soportados; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un MoE de 21B en Wormhole o Blackhole usando `bfp4-packed/` (13.246 GB) para reducir huella de memoria frente a BF16, con una perdida de fidelidad medida de KL 0.0636.
- Evaluacion de cuantizacion en NPUs: comparar `bfp4-packed/` y `bfp8-packed/` en tareas reales para decidir el compromiso entre 13.246 GB y 22.802 GB de peso y KL 0.0636 frente a 0.0488.
- Agentes con tool calling: aprovechar el soporte nativo de function calling y salidas estructuradas del modelo base para pipelines de automatizacion, siempre aplicando el formato harmony.
- Razonamiento con presupuesto de latencia ajustable: usar el esfuerzo de razonamiento low/medium/high para equilibrar calidad y coste computacional en tareas de analisis o resolucion de problemas.
- Ejecucion de codigo asistida: integrar el modelo en flujos que generan y ejecutan Python, una capacidad documentada del modelo base.
- Investigacion en formatos block-floating-point: usar los tiles empaquetados y el desempaquetado a BF16 con `tensix-bfp-gptq` como referencia reproducible para estudiar cuantizacion bfloat4_b/bfloat8_b en aceleradores Tensix.
- Prototipado en entornos sin GPU NVIDIA: sustituir el despliegue en GPU por NPUs Tensix cuando el hardware disponible sea Wormhole o Blackhole.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las metricas de fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| `bfp4-packed/` | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16 | 13.246 | 0.0636 |
| `bfp8-packed/` | Atencion, expertos enrutados y LM head bfloat8_b; resto bf16 | 22.802 | 0.0488 |

La KL se calcula sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, como texto plano. No hay resultados principales para Blackhole (TT-QuietBox 2) en el repositorio.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, generaciones Wormhole y Blackhole (TT-QuietBox 2 mencionado en la model card).
- Huella de pesos: 13.246 GB empaquetados en BFP4 y 22.802 GB en BFP8; el repo completo ocupa 34.2 GB.
- No hay datos de VRAM para GPU: el formato de tiles Tensix no es ejecutable directamente en GPU sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- El modelo base `gpt-oss-20b` esta disenado para ejecutarse en 16 GB de memoria con cuantizacion MXFP4, segun la model card de OpenAI; esa cifra no aplica a estos tiles Tensix.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecucion directa; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gpt-oss-20b-Tensix-BFP4-Experts` | 21B totales / 3.6B activos | no disponible | Tiles Tensix BFP4/BFP8 para Wormhole y Blackhole | Apache 2.0 | Cuantizacion comunitaria; KL 0.0636 (BFP4) y 0.0488 (BFP8) |
| `openai/gpt-oss-20b` | 21B totales / 3.6B activos | no disponible | MXFP4, safetensors; ~16 GB de memoria | Apache 2.0 | Modelo base oficial; ejecutable en GPU y en `transformers` |
| `openai/gpt-oss-120b` | 117B totales / 5.1B activos | no disponible | MXFP4; cabe en una GPU de 80 GB | Apache 2.0 | Version mayor para produccion y razonamiento alto |

Los datos de contexto y benchmarks de los tres modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: hereda todas las limitaciones del modelo base `gpt-oss-20b`, incluida la obligacion de usar el formato harmony (sin el, el modelo no funciona correctamente).
- La cuantizacion introduce degradacion medible: KL 0.0636 en BFP4 y 0.0488 en BFP8 frente a BF16; BFP4 es mas agresivo y puede afectar mas a tareas sensibles.
- Solo ejecutable en hardware Tenstorrent Tensix con `tensix-runner` `e4361257`+; no hay soporte documentado para GPU, vLLM, llama.cpp ni Ollama.
- Sin resultados principales en Blackhole (TT-QuietBox 2) publicados en el repositorio.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales, segun la model card del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes al modelo base.
- Licencia Apache 2.0 con `USAGE_POLICY` adicional del modelo base; revisar `NOTICE` para los cambios introducidos por la cuantizacion.
- Proyecto comunitario no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (version grande): https://huggingface.co/openai/gpt-oss-120b
- Model card del modelo base (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Web del proyecto: https://gpt-oss.com
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
