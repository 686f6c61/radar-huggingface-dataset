# litert-community/LFM2.5-1.2B-JP

## Resumen

LFM2.5-1.2B-JP es la variante de chat optimizada para japones del modelo insigne de Liquid AI, una arquitectura hibrida convolucional-atencional de 1.200 millones de parametros disenada para ejecucion completamente en dispositivo (on-device). Este repositorio concreto, publicado por la comunidad litert-community, no contiene los pesos originales en PyTorch sino su conversion al formato LiteRT-LM (`.litertlm`), el runtime de inferencia en dispositivo de Google (antes TensorFlow Lite), lo que permite ejecutar el modelo en telefonos Android, Raspberry Pi y portatiles sin conexion de red.

El modelo resuelve el problema de desplegar conversacion natural en japones en hardware de gama baja con latencia aceptable: en una Raspberry Pi 5 con CPU de 4 hilos y cuantizacion int8 alcanza 41,3 tok/s de decodificacion en un Galaxy S26 y 7,0 tok/s en la Pi, con un TTFT de 450 ms en el telefono. La ventana de contexto del KV cache esta limitada a 4096 tokens en este empaquetado, y el modelo soporta plantilla de chat completa con tool calling.

Su relevancia actual radica en que demuestra que un modelo de 1.2B puede ofrecer calidad conversacional en japones con licencia abierta (LFM Open License v1.0) y ejecucion local verificada en multiples plataformas, incluyendo backend GPU mediante WebGPU en macOS con LiteRT-LM 0.20.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucional-atencional (familia LFM2.5, "hybrid conv-attention") |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (maximo del KV cache en este empaquetado) |
| Tipos de cuantizacion | int8 dinamico (lineales + embedding, convoluciones en float); int4 blockwise-32 + OCTAV en lineales, embedding int8, convoluciones float |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en PyTorch/bf16 esta en LiquidAI/LFM2.5-1.2B-JP |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2.5 de Liquid AI, que combina capas convolucionales con capas de atencion en una arquitectura hibrida optimizada para eficiencia en dispositivo. Esta variante JP es un ajuste especifico para conversacion natural en japones, partiendo del modelo LiquidAI/LFM2.5-1.2B-JP. Los detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset y las etapas de RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de este repositorio es la conversion y cuantizacion para LiteRT-LM mediante `litert-torch` (antes `ai-edge-torch`). La receta int8 aplica cuantizacion dinamica a las capas lineales y al embedding manteniendo las convoluciones en float, lo que preserva la fidelidad numerica: en GSM8K, la version int8 alcanza 65% frente al 63% de la referencia bf16, diferencia dentro del ruido estadistico. La receta int4 emplea cuantizacion blockwise de tamano 32 con OCTAV en las lineales, lo que reduce el tamano a 736 MB a costa de bajar a 55% en GSM8K. Se incluyen exports especificos para GPU (`_gpu` y `_v0200`) con composites de GPU para los canales de estado de ShortConv en formato channels-last.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Razonamiento matematico basico (GSM8K con chain-of-thought de 0-shot).
- Tool calling / function calling: la plantilla de chat incluida en el archivo lo soporta explicitamente.
- Extraccion de informacion estructurada (por ejemplo, extraccion de fechas de una frase, verificado en la model card).
- Ejecucion completamente offline en dispositivo, sin dependencia de red.
- Compatibilidad con el formato de content-parts de LiteRT-LM 0.18 ademas del formato de string clasico en la plantilla de chat.
- Backend CPU en todas las plataformas y backend GPU (WebGPU en macOS) con LiteRT-LM 0.20.0 para los archivos `_v0200`, `_int4_gpu` e `_int8_gpu`.
- Integracion con AI Edge Gallery para pruebas en telefono mediante importacion directa.

## Casos de uso

- Asistente conversacional japones en telefono Android: el modelo se ejecuta en la CPU del dispositivo con la cuantizacion int8, ofreciendo 41,3 tok/s de decodificacion y 450 ms de TTFT en un Galaxy S26, adecuado para chat sin conexion y sin enviar datos a la nube.
- Extraccion de entidades en local: tareas como extraer fechas, nombres o importes de texto japones pueden ejecutarse en un portatil con backend GPU WebGPU, manteniendo los datos sensibles en el dispositivo.
- Automatizacion en Raspberry Pi 5: con 7,0 tok/s en int8 y 4 hilos, sirve para tareas de generacion por lotes no interactivas, como clasificacion o resumen de textos cortos en un dispositivo de bajo consumo.
- Prototipado de agentes con tool calling: la plantilla de chat soporta function calling, lo que permite construir agentes que invoquen APIs locales o funciones del sistema operativo en un entorno controlado.
- Educacion y aprendizaje de japones: generacion de respuestas y explicaciones en japones natural en dispositivos sin conectividad, util en aulas o entornos con red restringida.
- Filtrado y moderacion de contenido en japones: el modelo puede clasificar o reescribir textos cortos dentro de la ventana de 4096 tokens, ejecutandose en el propio servidor perimetral sin coste de API.
- Demos y pruebas de concepto de IA en dispositivo: la integracion con AI Edge Gallery permite evaluar la calidad del modelo en un telefono real antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

| Metrica | bf16 (referencia) | int8 | int4 |
|---|---|---|---|
| GSM8K (ingles, greedy, 0-shot CoT, max-tokens 1024, n=100) | 63% | 65% | 55% |
| Tamano del archivo | no disponible | 1,24 GB | 736 MB |

| Plataforma | Runtime | Backend | Decodificacion | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU, int8 | 41,3 tok/s | 485 tok/s | 450 ms |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU, int4 | no ejecuta (`engine_create_failed`) | no disponible | no disponible |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 | CPU, 4 hilos, int8 | 7,0 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 | CPU, 4 hilos, int4 | 9,2 tok/s | 54 tok/s | 4,83 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible. El dato de GSM8K se reporta como medida de fidelidad de cuantizacion, no como metrica principal del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int4 ocupa 736 MB y el int8 1,24 GB; en CPU basta con memoria del sistema equivalente al tamano del archivo mas el KV cache de 4096 tokens.
- GPU recomendadas: no se especifican GPU de datacenter; el modelo esta pensado para GPU integradas y moviles. En macOS, el backend GPU de LiteRT-LM 0.20.0 funciona sobre WebGPU (verificado en Mac M4 Max).
- Cabe en GPU de consumo: si, en el sentido de que el modelo esta disenado para GPU moviles e integradas; no se han publicado pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm`, version 0.20.0 o superior recomendada para GPU; requiere Python 3.10 o superior), AI Edge Gallery en Android, y el runtime LiteRT (`com.google.ai.edge.litert:litert`) para integracion en aplicaciones Android.
- Latencia y throughput: ver tabla de benchmarks. En iOS es necesario fijar `maxNumTokens` a 1024; un valor distinto rompe la creacion del motor.
- Almacenamiento: el repositorio completo ocupa 26,2 GB por incluir todas las variantes; solo es necesario descargar el archivo concreto que se vaya a usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| litert-community/LFM2.5-1.2B-JP (este) | 1,2B | 4096 | `.litertlm` (int4/int8) | LFM Open License v1.0 | On-device, japones, LiteRT-LM |
| litert-community/LFM2.5-1.2B-Instruct | 1,2B | no disponible | `.litertlm` | LFM Open License v1.0 | On-device, instrucciones generales, LiteRT-LM |
| LiquidAI/LFM2.5-1.2B-JP | 1,2B | no disponible | PyTorch (bf16) | LFM Open License v1.0 | Modelo base japones, sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens en el KV cache de este empaquetado, insuficiente para documentos largos o conversaciones muy extensas.
- En iOS es obligatorio fijar `maxNumTokens` a 1024; un valor distinto provoca fallo en la creacion del motor.
- En GPU, los archivos `_v0200` requieren LiteRT-LM 0.20.0; con 0.19.2 generan texto corrupto sin error y con codigo de salida 0, lo que puede pasar desapercibido en produccion.
- El backend GPU fallo en Galaxy S26 con LiteRT-LM 0.16.0 (`engine_create_failed`); el soporte GPU en Android no esta verificado.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` y reutilizarlas sin comprobar el tamano, provocando errores como `too large for file size` o un bus error (codigo 138 en macOS); hay que borrar el archivo y repetir la descarga.
- La cuantizacion int4 reduce GSM8K de 65% a 55%, una perdida de 10 puntos frente a int8.
- El modelo esta optimizado para japones e ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- No se han publicado evaluaciones de sesgos, alucinacion o robustez en la informacion disponible.
- El modelo es un ajuste conversacional de 1.2B; su capacidad de razonamiento complejo y codigo es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Variante Instruct de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de compatibilidad en dispositivo (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int4/CARD.md
- Registro de compatibilidad en dispositivo (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
