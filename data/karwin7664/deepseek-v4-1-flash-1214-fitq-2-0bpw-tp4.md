# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 es un checkpoint cuantizado del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664. La cuantizacion emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, cuantizacion en trellis), con un presupuesto efectivo de 2,00 bits por peso (bpw) y un tamano de 198,66 GB. El objetivo declarado es hacer portable el modelo en un nodo de 4 GPU de 64 GiB (256 GiB en total), manteniendo una ventana de contexto de 128k y KV cache en bf16.

El modelo conserva la modalidad image-text-to-text del modelo base, por lo que acepta entradas de imagen y texto y genera texto. El formato `.fitq` es neutral respecto al hardware: el mismo fichero se ejecuta en CUDA sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y en Apple Metal sin reconversion especifica. La verificacion de integridad (`fitq verify`) consta como superada, con SHA-256 `fb4038a3c145d9d5267ab1a2...`.

Es relevante porque demuestra una via de despliegue de un modelo V4.1-Flash en hardware de 256 GiB totales mediante cuantizacion trellis de 2 bpw, aunque el repositorio no es autocontenido: excluye las tablas Engram n-gram del host (unos 203 GB) y exige descargar los shards 47 y 48 del repositorio original o usar un pack Engram cuantizado a 4,0 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; incluye capas Engram con tablas n-gram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo de calidad declarado) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 2,00 bpw; pack Engram opcional a 4,0 bpw; KV cache en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), 198,66 GB; repo de 198,7 GB |
| Presupuesto de VRAM | 4 x 64 GiB (256 GiB totales) |
| Biblioteca | fitq |
| Pipeline | image-text-to-text |
| Verificacion | `fitq verify PASS`, SHA-256 `fb4038a3c145d9d5267ab1a2...` |
| Fecha de publicacion | 2026-12-15 20:23:00 UTC |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura del modelo base en la informacion proporcionada: no se indica si es un transformer denso o MoE, ni el numero de capas o cabezas. Lo unico documentado es que el modelo base es multimodal (image-text-to-text) e incorpora capas Engram con tablas de lookup n-gram en `layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`, de aproximadamente 203 GB en precision FP8.

El proceso de conversion es el unico paso de entrenamiento documentado: cuantizacion trellis FITQ 1.0 a 2,00 bpw con presupuesto de 4 x 64 GiB, contexto de 128k, KV en bf16 y perfil `--quality fast`. La calibracion y captura de activaciones se realizaron con las tablas Engram originales del modelo base, de forma que la conversion se declara sin perdida en ese paso. La conversion se ejecuto en la EPYC2 FITQ Model Factory con el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` (Apache-2.0). No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Ventana de contexto de 128k tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidad multimodal de entrada (imagen + texto); no se detalla si hay soporte de audio o video.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 128k tokens de contexto, lo que permite introducir contratos, informes o expedientes completos junto con capturas y diagramas, y obtener resumenes o extraccion estructurada en una sola pasada.
- Atencion al cliente automatizada con soporte visual: al aceptar imagenes, puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla o fotos de productos, manteniendo el historial dentro de la ventana de 128k.
- Revision de documentacion tecnica con diagramas: util para equipos que necesitan resumir o responder preguntas sobre manuales con figuras, planos o esquemas de arquitectura.
- Procesamiento por lotes en un nodo de 4 GPU de 64 GiB: el checkpoint esta dimensionado para ese presupuesto de VRAM, lo que facilita desplegar un servicio de inferencia multimodal en infraestructura de 256 GiB sin recurrir a precision FP8 completa.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de 2,00 bpw frente al modelo base FP8, con la ventaja de que el formato `.fitq` es determinista y verificable mediante SHA-256.
- Portabilidad entre plataformas: el mismo fichero puede ejecutarse en CUDA sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y en Apple Metal, lo que permite mover el despliegue entre un servidor Ampere, uno Hopper y un equipo con GPU Apple sin reconversion.
- Integracion en pipelines de investigacion: al ser un derivado cuantizado con licencia MIT, puede incorporarse a experimentos academicos que necesiten un modelo multimodal de contexto largo con requisitos de memoria acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad proporcionado es la similitud coseno del pack Engram opcional a 4,0 bpw (`cos=0.99752` frente a FP8), que no corresponde al checkpoint de 2,00 bpw ni constituye un benchmark de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 x 64 GiB (256 GiB totales) segun el presupuesto declarado, con KV cache en bf16 y contexto de 128k.
- GPU recomendadas: configuracion de 4 GPU de 64 GiB; el formato declara compatibilidad con CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, lo que cubre Volta (V100), Ampere (A100, RTX 30), Ada (RTX 40), Hopper (H100) y Blackwell (RTX 50).
- Cabe en GPU de consumo: no en una unica GPU de consumo; requiere 4 GPU de 64 GiB, por lo que no es viable en RTX 4090 (24 GiB) ni en RTX 5090 (32 GiB) de forma individual.
- Almacenamiento adicional: unos 203 GB para las tablas Engram del host si se usa la opcion B (shards 47 y 48 del modelo base en FP8), o 99,84 GB para el pack Engram FITQ 4,0 bpw de la opcion A, que reduce el total a unos 298,5 GB.
- Opciones de despliegue: runtime FITQ (biblioteca `fitq`) sobre CUDA o Apple Metal; el ensamblado del pack Engram se realiza con `wjsghk7664/fitq-engram-assembler` sin GPU ni PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 | no disponible | 128k | FITQ 1.0, 198,66 GB | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors FP8, ~203 GB solo en tablas Engram | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw | no disponible | no disponible | FITQ 1.0, 99,84 GB (pack Engram) | MIT | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables mas alla de lo indicado. No se han identificado alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es autocontenido: excluye las tablas Engram n-gram del host (`layers.1.engram.embed.weight`, `layers.14.engram.embed.weight`, unos 203 GB). Sin los shards 47 y 48 del modelo base o sin el pack Engram FITQ 4,0 bpw, el modelo no puede ejecutarse.
- La cuantizacion a 2,00 bpw es agresiva; no se publican metricas de degradacion de calidad frente al modelo base, por lo que el impacto en tareas reales es desconocido.
- El perfil de calidad declarado es `--quality fast`, lo que sugiere un compromiso de velocidad frente a precision.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion por terceros.
- La licencia MIT se hereda del modelo base; conviene verificar los terminos completos en el fichero `LICENSE` antes de un uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones por idioma.
- El formato `.fitq` depende de un runtime especifico (`fitq`), con soporte no documentado en los motores de inferencia habituales (vLLM, llama.cpp, TGI, Ollama).
- La informacion de arquitectura, parametros e idiomas no esta disponible, lo que dificulta estimar el rendimiento antes de desplegar.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Engram FITQ 4,0 bpw: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw
- Ensamblador Engram: https://github.com/wjsghk7664/fitq-engram-assembler
- Fork FITQ Volta: https://github.com/wjsghk7664/fitq-Volta
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Resultado de busqueda web (no relacionado con el modelo): https://www.zhihu.com/question/2078625121644845032
