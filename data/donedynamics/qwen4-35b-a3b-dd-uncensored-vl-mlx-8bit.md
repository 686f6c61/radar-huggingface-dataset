# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B, editado por el usuario donedynamics para eliminar los mecanismos de rechazo (abliterated/uncensored) y conservando la torre de vision. El modelo base es un transformer disperso de tipo MoE (mixture of experts) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y 3 mil millones activos por token, y una ventana de contexto de 1.048.576 tokens. Esta version esta pensada exclusivamente para Apple Silicon y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en dos aspectos. Primero, demuestra un proceso de cuantizacion cuidadoso: el autor identifica que los modulos de mezcla de hiperconexiones (hyper-connection mixers) que combinan los cuatro flujos residuales del modelo son especialmente sensibles a la cuantizacion, y los mantiene en bf16 mientras aplica 8 bits al resto. Segundo, incluye la cabeza de prediccion multi-token (MTP) de Qwen, que permite decodificacion especulativa y eleva el rendimiento de 113,5 a 189,1 tokens por segundo en un M3 Ultra.

El resultado es un modelo multimodal (image-text-to-text) que, segun el autor, rechaza 0 de 100 peticiones en el conjunto de prueba harmful_behaviors, frente a aproximadamente 90 del modelo original. Esta caracteristica lo hace inadecuado para despliegues que requieran filtrado de contenido, pero relevante para investigacion sobre alineacion y para aplicaciones donde el control de rechazos se gestione en capas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con mezcla de expertos y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B por token (aproximado, segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 60,9 GB en disco |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Vision | si, torre de vision conservada en bf16 |
| MTP | si, cabeza de prediccion multi-token incluida |
| Tamano del repo | 120,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso de tipo mixture of experts con 35B parametros totales y 3B activos por token. La arquitectura incorpora cuatro flujos residuales combinados mediante modulos de mezcla de hiperconexiones, un diseno que el autor de la cuantizacion senala como el punto mas fragil ante la compression numerica. La ventana de contexto alcanza 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto largo. La torre de vision permite entrada de imagenes en formato image-text-to-text.

El proceso de edicion aplicado por donedynamics consistio en leer las direcciones de rechazo del modelo original, buscar la intensidad de edicion contra un presupuesto de deriva medido y verificar el resultado en cada precision con el modo de razonamiento activado y desactivado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card no los detalla.

La innovacion tecnica destacable es la receta de cuantizacion: los modulos de hiperconexion se mantienen en bf16, los embeddings y el lm_head en 8 bits, y el resto en 8 bits uniforme. Segun las mediciones del autor, la perplejidad del build 8-bit (9,042) es practicamente identica a la del bf16 (9,069), dentro del margen de error. Tambien se incluye la cabeza MTP de Qwen, que actua como borrador especulativo para acelerar la decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo de pensamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Comprension de imagenes: la torre de vision se conserva y procesa entradas image-text-to-text.
- Prediccion multi-token (MTP) para decodificacion especulativa, con incremento medido de velocidad.
- Soporte de plantilla de chat con roles user/assistant y marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).
- Capacidades multilingues: la model card menciona pruebas de sanidad en turco y ruso, aunque no se detalla la lista completa de idiomas.
- Generacion de codigo y JSON: verificado en las pruebas de sanidad del autor (6/6).
- Aritmetica basica: verificada en las pruebas de sanidad.

## Casos de uso

- **Investigacion sobre alineacion y rechazo**: el modelo permite estudiar como se comporta un modelo sin mecanismos de rechazo en conjuntos de prueba controlados, comparando con el modelo original que rechaza aproximadamente el 90% de las peticiones harmful_behaviors. Util para analizar direcciones de rechazo y deriva conductual.

- **Procesamiento de documentos largos con imagenes**: gracias a su contexto de 1M tokens y su torre de vision, puede procesar informes extensos con figuras, tablas o diagramas intercalados, extrayendo informacion y respondiendo preguntas sobre el contenido combinado de texto e imagen.

- **Asistente conversacional local en Apple Silicon**: con 60,9 GB en disco y 62,5 GB de memoria pico a 16K de contexto, cabe en equipos con 128 GB o mas de memoria unificada, permitiendo despliegues locales sin conexion a servicios externos.

- **Generacion de codigo y JSON en pipelines**: las pruebas de sanidad verifican la generacion de codigo y JSON, lo que lo hace adecuado para tareas de extraccion estructurada y generacion de fragmentos de codigo en entornos de desarrollo locales.

- **Analisis de imagenes tecnicas**: la verificacion de vision (4/4 en una imagen sintetica con formas geometricas y texto) sugiere su uso en tareas de inspeccion visual, lectura de diagramas o verificacion de contenido grafico en entornos controlados.

- **Decodificacion especulativa de alto rendimiento**: la cabeza MTP incluida permite alcanzar 189,1 tok/s en un M3 Ultra con prompt de 4K y pensamiento desactivado, adecuado para aplicaciones interactivas que requieran baja latencia en hardware Apple.

- **Prototipado rapido de aplicaciones multimodales**: al estar en formato MLX y con soporte de `mlx_lm`, permite iterar rapidamente en macOS sin necesidad de GPUs dedicadas, usando la memoria unificada del chip.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificacion es generacion greedy de 128 tokens; la perplejidad se mide sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

La perplejidad bf16 de referencia de esta familia es 9,069 ± 0,154, por lo que las diferencias inferiores a un error estandar se consideran ruido. El build 8-bit iguala practicamente al bf16. Con MTP activado, la velocidad de decodificacion alcanza 189,1 tok/s (frente a 113,5 tok/s sin MTP) en M3 Ultra con prompt de 4K y pensamiento desactivado.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: 62,5 GB de memoria pico a 16K de contexto para el build 8-bit; 59,9 GB en disco.
- **GPU recomendadas**: Apple Silicon exclusivamente (formato MLX). El autor midio en un M3 Ultra con 512 GB de memoria unificada. No es compatible con CUDA ni ROCm.
- **Consumer GPU**: no aplica en el sentido tradicional; requiere chips Apple con memoria unificada suficiente. Un Mac con 64 GB podria quedar justo para contextos cortos; 96 GB o 128 GB son recomendables para contexto extendido.
- **Opciones de despliegue**: `mlx_lm` (version 0.32.2 o superior no soporta `qwen4_moe`; se requiere la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, commit 9e1accb). Tambien `oMLX` para el layout runtime MTP. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 52,2 tok/s de decodificacion y 2596,5 tok/s de prefill a 16K en M3 Ultra; 189,1 tok/s con MTP en prompt de 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 56,8B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | MLX safetensors | Sin rechazos, solo Apple Silicon |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | safetensors | Modelo original con rechazos (~90/100) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 56,8B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | MLX safetensors | Menor huella (36,6 GB), mayor perplejidad (9,173) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 56,8B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | MLX safetensors | Referencia de calidad, 112 GB |

No se dispone de datos de benchmarks estandar para comparar rendimiento cognitivo con alternativas de otros fabricantes. La comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- **Ausencia de rechazos**: el modelo ha sido editado para eliminar los mecanismos de rechazo. Rechaza 0 de 100 peticiones en harmful_behaviors, frente a ~90 del original. No debe desplegarse en produccion sin capas externas de filtrado y moderacion.
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; como todo modelo generativo, presenta riesgo inherente.
- **Compatibilidad limitada**: requiere una rama no fusionada de `mlx-lm` (PR #2141) y `trust_remote_code` para el tokenizer. La version publicada de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- **Exclusivo Apple Silicon**: no funciona en CUDA, ROCm ni CPU convencional. El formato MLX limita su despliegue a hardware Apple.
- **Idiomas no documentados**: la lista completa de idiomas soportados no esta disponible; solo se verificaron turco y ruso en pruebas de sanidad.
- **Licencia Apache 2.0**: permite uso comercial, pero la edicion uncensored puede contravenir politicas de plataformas o legislaciones sobre contenido. La responsabilidad recae en el desplegador.
- **Mediciones de un solo equipo**: los datos de rendimiento provienen de ejecuciones unicas en un M3 Ultra; el autor los describe como guia, no como suite de benchmarks.
- **Modo de pensamiento por defecto**: la plantilla de chat razona por defecto; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta. Es necesario pasar `enable_thinking=False` para respuestas directas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
