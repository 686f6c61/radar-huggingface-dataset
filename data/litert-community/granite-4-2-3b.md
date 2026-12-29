# litert-community/granite-4.2-3b

## Resumen

`litert-community/granite-4.2-3b` es una distribucion cuantizada y empaquetada para LiteRT-LM del modelo `ibm-granite/granite-4.2-3b` de IBM, preparada por la comunidad `litert-community`. Su objetivo es ejecutar un modelo de 3.000 millones de parametros directamente en dispositivos edge (telefonos Android, iPhone, Mac, PC con GPU o CPU) sin depender de infraestructura en la nube.

El modelo resuelve el problema del despliegue on-device de un LLM de razonamiento con soporte de tool calling, ofreciendo ficheros `.litertlm` optimizados con cuantizacion int4 e int8 y variantes especificas por backend (GPU de Mac, GPU generica, CPU). Es relevante porque permite inferencia local con latencias de 15-200 tokens/s segun hardware, eliminando costes de API y problemas de privacidad en aplicaciones de razonamiento offline.

La arquitectura subyacente es la de Granite 4.2 3B (transformer denso con modo de razonamiento opcional), empaquetada en formato LiteRT-LM con tokenizer, chat template, secuencias de parada y canal de pensamiento integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.2 3B), empaquetado LiteRT-LM |
| Parametros totales | Aproximadamente 3.000 millones (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens verificados en pruebas; el modelo base soporta contexto mayor no detallado en la informacion disponible |
| Tipos de cuantizacion | int4 (ficheros int4, int4_light, int4_gpu_composite) e int8 (int8, int8_mac_gpu) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors |

Variantes de ficheros disponibles:

| Fichero | Tamano | Backend objetivo |
|---|---|---|
| `granite-4.2-3b_int4_light_v0200.litertlm` | 1,87 GB | GPU de Mac (LiteRT-LM >= 0.20.0) |
| `granite-4.2-3b_int4_gpu_composite_v0200.litertlm` | 2,20 GB | GPU de movil/PC o CPU de PC |
| `granite-4.2-3b_int4.litertlm` | 2,19 GB | CPU movil y casos generales |
| `granite-4.2-3b_int8.litertlm` | 3,76 GB | Mayor precision, CPU |
| `granite-4.2-3b_int8_mac_gpu_v0200.litertlm` | 3,67 GB | GPU de Mac |

## Arquitectura y entrenamiento

Esta distribucion es una conversion cuantizada del modelo `ibm-granite/granite-4.2-3b` de IBM. Los ficheros LiteRT-LM integran weights, tokenizer, chat template, secuencias de parada y soporte de "thought channel" (canal de razonamiento) en un unico contenedor. La variante `int4_gpu_composite` reempaqueta las operaciones para ejecutarse en GPUs moviles y de PC via LiteRT, mientras que `int4_light` reduce el tamano para GPU de Apple Silicon.

El modelo base incluye modo de razonamiento opcional (thinking mode), tool calling con llamadas devueltas en `tool_calls` cuando se desactiva `automatic_tool_calling`, y ajustes de muestreo por defecto heredados de IBM (temperature 1,0, top-p 0,95, top-k 50). No se proporciona en la model card informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto con razonamiento multi-paso mediante thinking mode.
- Tool calling / function calling con soporte nativo.
- Razonamiento matematico verificado en GSM8K (377/430 con thinking y sampling desactivados en la variante light).
- Copia fiable de numeros largos desde prompts de 2.300 a 3.600 tokens en la variante `gpu_composite` (en M4 Max y PC con RTX 5080 Laptop).
- Ejecucion en CPU y GPU de dispositivos moviles y de escritorio mediante LiteRT-LM.
- Multilingue: no disponible en la informacion proporcionada.
- Vision/audio: no disponible.

## Casos de uso

- Asistente offline en movil Android o iPhone: ejecutar el modelo con el fichero `gpu_composite` para respuestas locales sin red, con 15,6 tokens/s en Galaxy S26.
- Aplicaciones de escritorio en Mac: usar `int4_light` para inferencia a 202 tokens/s en M5 Max en tareas de generacion conversacional.
- Resolucion de problemas matematicos paso a paso: el modo thinking y el rendimiento en GSM8K lo hacen adecuado para tutores educativos on-device.
- Agentes locales con tool calling: integrar funciones del dispositivo (calendario, busqueda local) mediante `tool_calls` devueltos por el modelo.
- Extraccion y copia de datos estructurados de prompts largos (2.300-3.600 tokens) con la variante `gpu_composite`, por su fidelidad en numeros largos.
- Razonamiento privado en dispositivos sin conexion: procesamiento de documentos sensibles que no pueden salir del dispositivo.
- Prototipado en PC con CPU: el fichero `gpu_composite` o `int4` ofrece 10-16 tokens/s en Ryzen 7 5800X, suficiente para demos locales.
- Aplicaciones de CI/QA de modelos edge: el modelo sirve como referencia para medir tokens/s y precision en distintos backends.

## Benchmarks y rendimiento

| Benchmark o metrica | Resultado | Configuracion |
|---|---|---|
| GSM8K (light file, M5 Max, GPU) | 377/430 | thinking y sampling off, LiteRT-LM 0.21.0 |
| GSM8K (int8 file, CPU) | 90/100 | LiteRT-LM 0.16.1 |
| GSM8K (int4 file, CPU) | 80/100 | LiteRT-LM 0.16.1 |
| Decode (Galaxy S26, GPU, int4) | 15,6 tok/s | prefill 235 tok/s, TTFT 940 ms |
| Decode (Mac Studio M4 Max, GPU, int4) | 85,5 tok/s | prefill 1240 tok/s, TTFT 237 ms |
| Decode (Galaxy S26, CPU, int4) | 9,8 tok/s | prefill 22 tok/s, TTFT 9,28 s |
| Decode (Galaxy S26, GPU, int8) | 9,2 tok/s | prefill 241 tok/s, TTFT 960 ms |
| Decode (Mac Studio M4 Max, GPU, int8) | 70,7 tok/s | prefill 1208 tok/s, TTFT 244 ms |
| Decode (Galaxy S26, CPU, int8) | 7,0 tok/s | prefill 51 tok/s, TTFT 4,20 s |
| Decode (Apple M5 Max, GPU, light) | 202,2 tok/s | LiteRT-LM 0.21.0 |
| Decode (Apple M5 Max, GPU, int8_mac_gpu) | 108,1 tok/s | LiteRT-LM 0.21.0 |
| Decode (Ryzen 7 5800X, CPU, gpu_composite, 4 threads) | 16,4 tok/s (prompt 128) / 12,8 tok/s (prompt 3000) | LiteRT-LM 0.21.0 |
| Decode (Ryzen 7 5800X, CPU, int4) | 10,9 tok/s (prompt 128) / 10,4 tok/s (prompt 3000) | LiteRT-LM 0.21.0 |

No hay resultados publicados de MMLU, HumanEval u otros benchmarks estandar en la model card.

## Requisitos de hardware

- VRAM/RAM estimada: 2,20 GB para int4 (CPU/GPU), 1,87 GB para int4_light (solo GPU Mac), 3,76 GB para int8. En ejecucion sin `--cache no` / `cache_dir=":nocache"` el modelo puede consumir unos 15 GB en lugar de 3 GB.
- GPU verificadas: Apple M4 Max y M5 Max, Galaxy S26 (Snapdragon SM8850), iPhone 18 Pro con iOS 27.2, PC con GeForce RTX 5080 Laptop.
- CPU verificadas: Ryzen 7 5800X (4 hilos), Pixel 9 Pro (GPU con LiteRT-LM 0.21.0).
- Encaja en GPU consumer: si, incluida RTX 5080 Laptop y Apple Silicon M4/M5.
- Opciones de despliegue: LiteRT-LM (>= 0.20.0 para ficheros `v0200`, 0.16 a 0.19 para el fichero `int4` base). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: TTFT de 237-940 ms en GPUs de movil y Mac; 9,28 s en CPU de Galaxy S26 con int4; decode entre 7 y 202,2 tokens/s segun hardware y fichero.

## Comparativa con modelos similares

No disponible. La model card no compara este modelo con alternativas de la misma categoria. Como referencia interna, se comparan entre si las propias variantes: el fichero `light` es el mas rapido en Apple M5 Max (202,2 tok/s) pero solo es valido en GPU de Mac; el `gpu_composite` es mas rapido que `int4` en M4 Max, Galaxy S26 y iPhone 18 Pro; `int8` es mas preciso en GSM8K (90/100 frente a 80/100) pero requiere 3,76 GB y rinde a menor velocidad.

## Limitaciones y advertencias

- Sesgos conocidos y composicion del dataset de entrenamiento: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: esperable en un modelo de 3B; se observo que algunas respuestas correctas en GSM8K solo se localizaban en el razonamiento intermedio y no en la respuesta final (sin contarlas, la precision cae de 90 a 82 en int8 y de 80 a 55 en int4).
- Copia de numeros largos: los ficheros `int4` e `int8` pueden fallar al copiar numeros de prompts mayores de aproximadamente 2.048 tokens en configuracion GPU por defecto; el `gpu_composite` lo resuelve en M4 Max y PC con RTX 5080.
- Memoria: sin `--cache no`, el fichero `gpu_composite` consume unos 15 GB de RAM en lugar de 3 GB.
- Errores en tiempo de ejecucion: el `gpu_composite` imprime un millar de lineas `ERROR:` al arrancar (mayoritariamente `allow_blockwise was not true`) pero funciona igualmente.
- Compatibilidad: el fichero `int8_mac_gpu` solo fue probado en GPU de Apple Silicon; no se midio su precision en GSM8K. En Android, LiteRT-LM 0.18.0 y 0.18.1 no son compatibles con la GPU; usar 0.16-0.19 o >= 0.20 segun el fichero.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial.
- Idiomas: no se enumeran idiomas soportados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Fichero int4_light: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int4_light_v0200.litertlm
- Fichero int4_gpu_composite: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int4_gpu_composite_v0200.litertlm
- Fichero int4: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int4.litertlm
- Fichero int8: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int8.litertlm
- Fichero int8_mac_gpu: https://huggingface.co/litert-community/granite-4.2-3b/blob/main/granite-4.2-3b_int8_mac_gpu_v0200.litertlm
- Registro de compatibilidad edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int4/CARD.md
- Registro de compatibilidad edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int8/CARD.md
