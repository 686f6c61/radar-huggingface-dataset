# litert-community/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B-LiteRT es la conversion a LiteRT-LM de LFM3-1.7B, un modelo de lenguaje de solo texto desarrollado por Liquid AI y empaquetado por la comunidad litert-community para su ejecucion en dispositivo (moviles, portatiles y GPUs integradas). El modelo original tiene 1,73B parametros distribuidos en 24 capas con una arquitectura hibrida que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

El repositorio ofrece seis variantes `.litertlm` para CPU y GPU con cuantizacion int8 por canal o mixta int4/int8, con cache KV de 2.048 o 4.096 tokens, ademas de paquetes AOT precompilados para NPU de Google Tensor G6 y Qualcomm SM8850. Los ficheros mas pequenos ocupan 0,99 GB (int4 con composites de GPU) y 1,44 GB (mixto int4), lo que hace viable su despliegue en telefonos y equipos de consumo.

Es relevante ahora porque permite ejecutar un modelo de 1,7B con soporte de modo de razonamiento (etiquetas think) y llamadas a herramientas en formato XML directamente en hardware de consumo, sin depender de la nube. El modelo base esta pensado para agentes locales y aplicaciones especializadas, no para programacion agentica ni razonamiento multi-paso complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (13 convoluciones cortas con compuerta, 5 de atencion de ventana deslizante, 6 de atencion global) |
| Parametros totales | 1,73B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cache KV de 2.048 o 4.096 tokens segun fichero; vocabulario de 128.000 tokens |
| Tipos de cuantizacion | Int8 por canal; mixto int4 (bloques de 32 pesos en proyecciones gate/up del MLP) + int8; int4 en todos los pesos completamente conectados |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base tambien esta en GGUF, MLX, ONNX, FP8 y NVFP4 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido de 24 capas: 13 capas usan convoluciones cortas con compuerta, 5 usan atencion de ventana deslizante y 6 usan atencion global. Esta combinacion reduce el coste computacional de la atencion manteniendo el acceso a contexto global, algo especialmente util en inferencia en dispositivo. El vocabulario es de 128.000 tokens y el modelo cubre 16 idiomas.

Por defecto, el modelo genera un bloque de razonamiento delimitado por etiquetas think antes de responder, y escribe las llamadas a herramientas en formato XML. La model card del autor no recomienda su uso para programacion agentica ni para razonamiento multi-paso complejo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los ficheros `.litertlm` incluyen las firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` original byte a byte, la plantilla de chat de la conversion, un canal de pensamiento con etiquetas think y un muestreador top-k 50 con temperatura 0,1. Ninguno de los ficheros declara tipo de activacion, por lo que en GPU LiteRT-LM los ejecuta con activaciones fp16.

## Capacidades

- Generacion de texto conversacional en 16 idiomas.
- Modo de razonamiento mediante etiquetas think antes de la respuesta.
- Llamada a herramientas y funciones en formato XML.
- Uso como modelo para agentes locales y aplicaciones especializadas.
- Ejecucion en dispositivo en CPU, GPU (incluida WebGPU sobre Metal) y NPU precompiladas (Tensor G6 y SM8850).
- Firmas de prefill adaptadas a distintos tamanos de entrada (de 1 a 1.024 tokens).
- No soporta vision, audio ni otras modalidades segun la informacion disponible.

## Casos de uso

- Asistentes conversacionales en telefonos: un bot de chat local en iOS o Android puede gestionar conversaciones multi-turno con el fichero `int4_gpu_ekv2048` (0,99 GB) gracias a la cache KV de 2.048 tokens y a la delegacion completa en GPU verificada en Mac y telefonos Android.
- Automatizacion de tareas en movil con llamadas a herramientas: el formato XML de tool calling permite conectar el modelo a funciones nativas del dispositivo (calendario, contactos, APIs del sistema) sin salir del terminal.
- Asistentes de escritorio en equipos de consumo: el fichero mixto int4 (1,44 GB) puede ejecutarse en un Mac con Apple M4 Max mediante WebGPU sobre Metal, ofreciendo privacidad al no requerir la nube.
- Traduccion y procesamiento multilingue en el borde: con 16 idiomas soportados, puede emplearse para traduccion o resumen de textos en aplicaciones sin conexion.
- Clasificacion y resumen de documentos con contexto medio: la variante de cache de 4.096 tokens permite procesar notas y articulos mas largos en entornos de poca memoria.
- Generacion asistida en herramientas de productividad: con el modo think activado, puede preparar respuestas razonadas en asistentes de correo o formularios dentro de una app de escritorio.
- Aplicaciones integradas en NPU para Android de gama alta: usando los paquetes AOT para Tensor G6 o Snapdragon SM8850, puede ofrecerse inferencia de baja latencia en dispositivos de proxima generacion.

## Benchmarks y rendimiento

La unica metrica de rendimiento disponible en la informacion proporcionada es el throughput de decodificacion en GPU de un Galaxy S26 con el fichero mixto int4: 32,42 tokens por segundo tras un prefill de 1.024 tokens (media de dos ejecuciones, 2026-10-29).

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 0,99 GB (int4 GPU) y 1,80 GB (int8) segun la variante; la cache KV de 4.096 tokens requiere algo mas de memoria que la de 2.048.
- GPUs recomendadas: Apple M4 Max (PyPI, WebGPU sobre Metal), Snapdragon Galaxy S26, Pixel 11 Pro (con `litert_lm_advanced_main` v0.21.0) y iPhone 18 Pro (framework iOS de la release). Las GPUs de tensores de servidor no son el objetivo declarado.
- Cabe en GPU de consumo: si, en GPUs integradas y moviles de ultima generacion; verificado ademas en hardware de Apple M4 Max.
- Opciones de despliegue: LiteRT-LM 0.21.0 (CPU/GPU con composites) y LiteRT-LM 0.18.1 (ficheros CPU/GPU originales), litert-torch (commit f61d0b7) y litert-lm-builder 0.18.1 para la conversion, y los paquetes AOT precompilados para NPU de Tensor G6 y SM8850.
- Latencia y throughput: 32,42 tokens/s en GPU de Galaxy S26 (fichero mixto int4, prefill de 1.024 tokens). No hay mas cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-LiteRT (este) | 1,73B | Cache KV de 2.048 o 4.096 tokens | lfm1.0 | LiteRT-LM en HF |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73B | No disponible en la informacion | lfm1.0 | Open weights en HF (GGUF, MLX, ONNX, FP8, NVFP4) |
| Otros modelos comparables de ~1,7B | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparados con modelos de la misma categoria.

## Limitaciones y advertencias

- El autor del modelo base no recomienda su uso para programacion agentica ni para razonamiento multi-paso complejo.
- La longitud de contexto efectiva en inferencia esta limitada por la cache KV (2.048 o 4.096 tokens), muy por debajo del vocabulario de 128.000 tokens del modelo.
- La cuantizacion int4 e int8 puede degradar la calidad frente a los pesos originales; la variante int4 usa un ajuste de cuantizacion sobre texto en los 16 idiomas del modelo, por lo que su comportamiento fuera de esos datos es incierto.
- Riesgo de alucinacion no cuantificado en la informacion disponible, pero inherente a modelos de este tamano.
- La licencia lfm1.0 es "other": es necesario revisar el fichero LICENSE para conocer las restricciones de uso comercial.
- Los ficheros GPU requieren LiteRT-LM 0.21.0; los ficheros CPU originales se generaron para 0.18.1, lo que introduce dependencias de version.
- La conversion no declara tipo de activacion, por lo que en GPU se ejecuta con fp16 y el rendimiento y la precision dependen de la implementacion del proveedor.
- No se dispone de informacion sobre sesgos demograficos o linguisticos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
- Ficheros principales: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LFM3-1.7B_int4_gpu_ekv2048.litertlm y https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LFM3-1.7B_mixed_int4_ekv2048.litertlm
