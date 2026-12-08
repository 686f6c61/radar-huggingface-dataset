# johnlockejrr/Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt

## Resumen

Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt es un empaquetado de un solo fichero del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales con 3B activos) preparado especificamente para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell (sm_120). Lo publica el usuario johnlockejrr partiendo del checkpoint oficial Qwen/Qwen4-35B-A3B tras la actualizacion de pesos MTP del 7 de diciembre de 2026, y le aplica dos LoRA: el Multilingual Fix v3.1 de LPFchan sobre la cabeza de salida y el LoRA de tronco denso de Swiftfly 2.0.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en una sola tarjeta Blackwell, con un fichero autocontenido que incluye pesos, tokenizador, protocolo de chat, torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de Swiftfly. El resultado es un paquete orientado a inferencia local con decodificacion especulativa verificada, contexto de hasta 1.048.576 tokens y soporte de imagen y video.

Es relevante porque combina tres piezas que normalmente requieren ensamblaje manual: cuantizacion heterogenea (expertos NVFP4, proyecciones densas int8, cabeza int8, hiperconexiones FP8), correccion multilingue horneada en la cabeza de salida y decodificacion especulativa con dos drafters alternativos. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa y linear-attention), torre de vision y drafter MTP; empaquetado para Basalt |
| Parametros totales | 35B (aproximado por el nombre del modelo; no se detalla en la model card) |
| Parametros activos | 3B (aproximado por el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8, tabla n-gram IQ4_NL, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 idiomas declarados; el fix multilingue cubre 60+ idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero unico `.basalt` (34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de atencion completa y linear-attention, torre de vision para entrada image-text-to-text y un drafter MTP (multi-token prediction) para decodificacion especulativa. Sobre ese checkpoint, este empaquetado aplica dos adaptadores en secuencia: primero el Multilingual Fix v3.1 de LPFchan, un LoRA de rango 37 con alpha 37 y escala 1.0 que solo toca `lm_head.weight` y que se entreno sin entrenamiento adicional sobre el modelo (training-free), disenado para amortiguar fugas de chino simplificado, mezcla de alfabetos y apariciones injustificadas de palabras en ingles en mas de 60 idiomas. Despues se fusiona el LoRA de tronco denso de Swiftfly 2.0, de rango 16, alpha 32 y escala 1.0, sobre 310 modulos de atencion, linear-attention y proyecciones de shared-expert, sin tocar `lm_head`.

La innovacion tecnica principal esta en el empaquetado y en la decodificacion especulativa. El fichero incluye dos drafters: el MTP oficial actualizado por Alibaba el 7 de diciembre de 2026 y el DFlash 2 de Swiftfly (unos 754 MB en BF16, adaptado de RadixArk/Qwen4-35B-A3B-Dflash2 sobre trazas de razonamiento de Swiftfly). DFlash 2 es el drafter por defecto en una sola tarjeta y genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Los tokens redactados se verifican, de modo que la salida codiciosa es identica bit a bit con o sin drafting. La cuantizacion se realizo con la receta Qwen4 de Basalt en cuatro pasos, sin cargar adaptadores PEFT en tiempo de ejecucion: ambos LoRA estan horneados en el fichero.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`), igual que en el Qwen4 original.
- Procesamiento de imagen y video: imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto, ampliable a 262.144 con `--video-max-tokens`.
- Capacidades multilingues reforzadas: 18 idiomas declarados y correccion de fugas de guion y de palabras en ingles sobre 60+ idiomas gracias al Multilingual Fix v3.1.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredados del modelo base.
- Decodificacion especulativa con dos drafters intercambiables (DFlash 2 y MTP) y verificacion de tokens.
- Servicio concurrente de hasta 64 peticiones simultaneas mediante el motor Basalt.
- API compatible con OpenAI y Anthropic a traves de Basalt.
- Soporte de contexto largo de hasta 1.048.576 tokens con cache KV en int8 opcional (`--kv int8`).
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Asistente multimodal local sobre documentos escaneados: el modelo acepta imagenes de hasta 16.384 tokens fusionados y puede extraer y razonar sobre texto de capturas, formularios o diagramas sin salir de la maquina.
- Analisis de video en entornos con requisitos de privacidad: con hasta 262.144 tokens de video configurables, se puede resumir o indexar contenido audiovisual en local sobre una unica GPU Blackwell.
- Atencion al cliente multilingue: el fix v3.1 reduce fugas de chino y de ingles en idiomas como ruso, ucraniano, griego o arabe, lo que lo hace adecuado para conversaciones multi-turno en 60+ idiomas con contexto largo.
- Razonamiento con esfuerzo ajustable en pipelines de agentes: los niveles `low` a `xhigh` permiten equilibrar coste y profundidad segun la etapa del flujo, y el contexto de hasta 1M tokens admite historiales extensos.
- Despliegue en estaciones de trabajo con una sola tarjeta de 16 GB: Basalt mantiene en RAM del sistema los expertos que no caben en VRAM, lo que permite ejecutar un MoE de 35B en hardware de gama consumer alta.
- Servicio de inferencia compatible con OpenAI y Anthropic: al exponer ambas APIs, se puede sustituir un backend en la nube por este modelo local sin reescribir clientes existentes, con hasta 64 peticiones concurrentes.
- Generacion de codigo asistida en local: aunque no se documenta tool calling, el modelo hereda las capacidades de codigo del Qwen4 base y puede integrarse en editores o pipelines internos que requieran confidencialidad del codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el autor del adaptador realizo ejecuciones emparejadas, pero los numeros no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM: el fichero completo ocupa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB caben todos los expertos. En tarjetas de 16 GB, los expertos que no caben se mantienen en RAM del sistema.
- GPU: exclusivamente NVIDIA Blackwell (sm_120). No hay soporte declarado para arquitecturas anteriores.
- Cabe en GPU consumer Blackwell de 16 GB con volcado parcial de expertos a RAM; en 32 GB se ejecuta integramente en VRAM.
- Motor de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash 2 (bloques de 8, 7 tokens nuevos por pasada) y el soporte de hasta 64 peticiones concurrentes apuntan a mejoras de throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | `.basalt`, motor Basalt | Multilingual Fix v3.1 + Swiftfly 2.0, dos drafters, solo Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la informacion | No disponible en la informacion | safetensors (BF16) | Sin correccion multilingue ni LoRA de Swiftfly; MTP sin actualizar en versiones previas al 7 de diciembre de 2026 |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 35B totales, 3B activos | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Incluye el LoRA de tronco denso y el drafter DFlash 2, pero no el Multilingual Fix |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador (rango 37) | No aplica | No disponible en la informacion | PEFT | Solo corrige la cabeza de salida; requiere fusion con el modelo base |

## Limitaciones y advertencias

- Dependencia exclusiva de GPUs NVIDIA Blackwell (sm_120) y del motor Basalt 0.7.0 o superior; no es portable a otros motores ni a GPUs anteriores sin conversion adicional.
- El modelo base y los adaptadores no publican resultados de benchmarks en la informacion disponible, por lo que el rendimiento real no esta verificado de forma independiente.
- El Multilingual Fix se entreno sin datos supervisados (training-free) y actua solo sobre la cabeza de salida; puede atenuar pero no elimina por completo las fugas de idioma o los cambios de guion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad.
- El contexto maximo de 1.048.576 tokens es una capacidad del motor, pero el rendimiento en ventanas extremas no esta medido en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los adaptadores de terceros antes de un despliegue en produccion.
- El paquete no carga adaptadores PEFT en tiempo de ejecucion: los LoRA estan fusionados de forma irreversible en los pesos, lo que impide desactivarlos o sustituirlos sin reempaquetar.
- El fichero es un unico binario de 34,4 GB con hash SHA-256 publicado; la integridad debe verificarse antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt
- Modelo base: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo sobre el Multilingual Fix: https://lost.plus/qwen4-lora?lang=en
