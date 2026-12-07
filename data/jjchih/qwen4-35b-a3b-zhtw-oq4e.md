# JJchih/Qwen4-35B-A3B-zhTW-oQ4e

## Resumen

Qwen4-35B-A3B-zhTW-oQ4e es una cuantizacion en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario JJchih y publicada bajo licencia Apache-2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) de Qwen, con capacidad nativa de procesamiento de imagen y texto y una ventana de contexto declarada de 1.048.576 tokens. Esta version concreta no incorpora ningun ajuste fino: es una compresion de pesos en 4 bits (esquema oQ4e) pensada para ejecucion local en hardware Apple Silicon mediante la libreria MLX.

El atractivo principal de esta ficha es el empaquetado: incluye, ademas de los pesos cuantizados, un conjunto de activos auxiliares para forzar salida en chino tradicional de Taiwan (directorio zhTW/), con un inventario de tokens del tokenizer nativo y una tabla de mascara Unicode. Es importante subrayar que esos activos no modifican los pesos ni se aplican de forma automatica: requieren un pipeline de inferencia compatible que los cargue de forma explicita. El autor lo documenta con claridad y advierte que el motor estandar no lee esa configuracion.

La relevancia de este modelo es acotada pero concreta: sirve como referencia de despliegue de un MoE multimodal de gran tamano en equipos de consumo con memoria unificada, y como ejemplo de cuantizacion mixta (no todos los tensores a 4 bits) con calibracion documentada. No hay benchmarks publicados ni evaluacion de la perdida de capacidad frente al modelo BF16, por lo que debe tratarse como un artefacto de despliegue experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (transformer con mezcla de expertos) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones; repo de 35,2 GB por la cuantizacion) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 1.048.576 tokens nativos; solo probado a 8K en esta version |
| Tipos de cuantizacion | oQ4e (MLX affine, grupo 64 por defecto; grupos 32 y 128 en tensores sensibles; precision mixta, no uniforme a 4 bits) |
| Idiomas soportados | no disponible (el modelo base es multilingue; esta version anade activos para chino tradicional de Taiwan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (7 fragmentos, 35.215.477.491 bytes; 3.260 tensores, 76 de ellos MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidad multimodal (pipeline image-text-to-text), es decir, procesa entradas conjuntas de imagen y texto. La model card del autor indica que conserva los pesos MTP (multi-token prediction) del modelo original, lo que habilita decodificacion especulativa cuando se empareja con un modelo borrador. La ventana de contexto nativa declarada es de 1.048.576 tokens, aunque esta version solo se ha cargado y probado con 8K.

Esta publicacion no entrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento con el cuantizador oMLX 0.8.5 (`quantize_oq_streaming`), nivel oq_level=4 con modo enhanced. La calibracion uso el dataset `oqe_code_multilingual` (128 muestras de 512 tokens, ampliado automaticamente a 1.024 muestras; cache final de 785 elementos), con refinamiento sobre 722 tensores y una reduccion reportada del 8,71% en el error Hessiano interno del cuantizador. Ese porcentaje es una metrica del proceso de cuantizacion y no implica una mejora equivalente en capacidad o benchmarks. El autor senala ademas que el cuantizador reporto una determinacion ambigua sobre el centrado de RMSNorm del checkpoint Qwen4-Exp y que se conservaron los pesos originales de ese grupo. No se documento ningun proceso de RLHF, DPO o instruccion adicional en esta version.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): en las pruebas del autor identifico correctamente la posicion de bloques de color rojo y azul en una imagen.
- Prediccion multi-token (MTP) conservada, compatible con decodificacion especulativa mediante un modelo borrador externo.
- Contexto largo nativo de hasta 1.048.576 tokens (no validado en esta cuantizacion mas alla de 8K).
- Capacidades multilingues del modelo base (sin detalle de cobertura en la informacion disponible).
- Soporte de salida en chino tradicional de Taiwan mediante activos externos (inventario de tokens y mascara Unicode), no integrados en los pesos.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX y el esquema oQ4e permiten cargar un MoE de ~57B parametros en equipos con memoria unificada, usando la libreria MLX o el motor Splash en lugar de CUDA.
- Prototipado de asistentes multimodales: el modelo acepta imagen y texto en la misma entrada, lo que sirve para experimentar con descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y diagramas.
- Evaluacion de cuantizacion: util como artefacto de referencia para medir el impacto de la precision mixta (grupos 32, 64 y 128) frente al modelo BF16 en tareas propias, dado que el autor no publica esa comparacion.
- Generacion de codigo y texto tecnico multilingue: la calibracion se hizo con un dataset de codigo multilingue, lo que orienta el esquema de cuantizacion hacia ese dominio, aunque no hay metricas que lo confirmen.
- Control de variante linguistica: el directorio zhTW/ permite a un equipo construir un pipeline que restrinja la salida a caracteres tradicionales de Taiwan mediante mascara de tokens, util para productos dirigidos a ese mercado.
- Investigacion sobre decodificacion especulativa: al conservar los tensores MTP, permite emparejar el modelo con un borrador (por ejemplo, Qwen4-35B-A3B-Dflash2) y medir aceleraciones en inferencia local.
- Procesamiento de documentos largos: la ventana nativa de 1M tokens lo hace candidato para analisis de corpus extensos, si bien esta version solo se ha probado a 8K y requiere validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realizaron pruebas de 1M de contexto, estabilidad prolongada, puntuaciones de benchmark ni comparacion de capacidad frente al modelo BF16. El unico dato numerico reportado es la reduccion del 8,71% en el error Hessiano interno del cuantizador, que no equivale a una mejora de rendimiento del modelo.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 35,2 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de ejecucion (recomendable 48 GB o mas).
- GPU: no aplica de forma nativa; el formato es MLX, orientado a Apple Silicon (series M con memoria unificada amplia). No hay soporte documentado para CUDA.
- GPU de consumo: cabe en equipos Apple con 48-64 GB o mas de memoria unificada; no es viable en GPUs de consumo con 8-16 GB de VRAM por el tamano del modelo.
- Despliegue: libreria MLX y motor Splash 1.7.7 (comando `splash serve` documentado). No es GGUF y el autor no garantiza carga en llama.cpp; no se mencionan vLLM, TGI ni Ollama.
- Modelo borrador opcional: RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, descargado por separado.
- Latencia y throughput: no disponibles. Las pruebas se hicieron con contexto de 8K y una sola peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zhTW-oQ4e | ~56,8B (MoE) | 1.048.576 nativo (probado 8K) | MLX safetensors 4-bit | Apache-2.0 | Cuantizacion con activos zh-TW; sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B (MoE) | 1.048.576 | safetensors BF16 | Apache-2.0 | Referencia de maxima calidad; requiere mucha mas memoria |
| Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Modelo borrador para decodificacion especulativa |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion de la perdida de capacidad frente al modelo BF16: no se publican KL, evaluaciones por pregunta ni porcentaje de degradacion.
- La ventana de 1M tokens es teorica en esta version: solo se probo a 8K, sin pruebas de estabilidad prolongada.
- Los activos zhTW/ no se aplican automaticamente: el motor Splash estandar no lee la mascara y un system message no sustituye al filtrado por tokens. En la prueba con imagen la salida contuvo caracteres simplificados y fue rechazada por la tabla.
- El formato es MLX safetensors, no GGUF; no hay garantia de compatibilidad con llama.cpp.
- No se documento ajuste de rechazo, instruccion ni ajuste en chino tradicional, por lo que el comportamiento de seguridad y alineacion es el del modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en esta version; deben asumirse los del modelo base, sin datos especificos.
- Uso comercial permitido por Apache-2.0, pero el despliegue en produccion exige validacion propia de calidad, latencia y filtrado linguistico.
- El cuantizador reporto una determinacion ambigua sobre el centrado de RMSNorm y se conservaron pesos originales en ese grupo; conviene verificar el comportamiento en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-zhTW-oQ4e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia Splash: https://github.com/incoai/splash
