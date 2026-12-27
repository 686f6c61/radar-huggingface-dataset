# DrMoriarty0/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es un repositorio de cuantizaciones GGUF del modelo base `ornith-ai/Ornith-1.5-35B-A3B`, publicado por el usuario DrMoriarty0 el 23 de diciembre de 2026. El modelo base sigue una arquitectura de mezcla de expertos (MoE, segun la nomenclatura A3B del identificador) con 35.505.251.456 parametros totales, lo que lo situa en la franja de 35B con parametros activos reducidos. El repositorio ofrece 16 variantes cuantizadas (tiers 1 a 15 mas una variante ternaria) generadas con la herramienta mapex2 y `llama-quantize`.

El interes practico del repositorio es la escalera de cuantizacion: permite elegir el compromiso entre tamano en disco y degradacion de calidad, medida con divergencia KL frente a los logits de referencia del modelo BF16. El Tier 1 ocupa 35,943 GiB con KLD de 0,0160, mientras que el Tier 15 baja a 8,498 GiB con KLD de 0,8358; la variante ternaria ocupa 8,493 GiB con KLD de 0,670706. Ademas se publican puntuaciones de un banco de pruebas de tool calling (tool-eval-bench v3.3.0) para cada cuantizacion.

Con 12.787 descargas y licencia MIT, el repositorio esta pensado para despliegue local con llama.cpp en hardware que va desde estaciones de trabajo con GPU de gran memoria hasta equipos consumer con 8-10 GB de VRAM en las variantes mas agresivas. La informacion disponible no detalla el entrenamiento, los idiomas ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el identificador A3B del modelo base; detalles no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en 15 niveles mAPEX2 (per-tensor mix) y una variante ternaria; tamano desde 35,943 GiB (Tier 1) hasta 8,493 GiB (Ternary) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repositorio) |

## Arquitectura y entrenamiento

El modelo base `ornith-ai/Ornith-1.5-35B-A3B` emplea una arquitectura de mezcla de expertos, inferida del sufijo A3B y del recuento de 35.505.251.456 parametros totales. La model card del repositorio de cuantizaciones no describe la arquitectura interna, el numero de expertos, los datos de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO. Tampoco se documenta la longitud de contexto ni el soporte multilingue.

La innovacion tecnica documentada reside en el proceso de cuantizacion: las 15 escalas mAPEX2 se generaron con `batch_quantize.py` el 22 de diciembre de 2026 mediante un paquete mapex2 y `llama-quantize --tensor-type-file`, aplicando una mezcla por tensor sobre una escala de 15 pasos. La degradacion se midio con `llama-perplexity --kl-divergence` contra `base_logits.kld` sobre el dataset `combined_all_micro-light.txt`. El grafico Size-KLD usa como eje X el tamano sin las capas MTP/NextN (estimacion de VRAM), mientras que las tablas muestran el tamano real del archivo. Como referencia, la model card menciona tambien cuantizaciones estandar generadas con una llamada directa a `llama-quantize` sin receta mapex2, aunque no las tabula.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Tool calling y function calling: evaluado con tool-eval-bench v3.3.0 sobre el conjunto completo de 69 escenarios.
- Modo de razonamiento: las pruebas de tool calling se ejecutaron con thinking habilitado; la model card menciona etiquetas think.
- Capacidades de razonamiento multi-paso implicitas en los escenarios de tool calling evaluados.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` del Hub.

## Casos de uso

- Despliegue local de un asistente conversacional en estacion de trabajo: las variantes Tier 1 a Tier 4 (24,693-35,943 GiB) conservan KLD entre 0,0160 y 0,0232 y permiten ejecutar el modelo completo en GPU con 48-80 GB de VRAM mediante llama.cpp.
- Agentes con tool calling en produccion: el modelo obtiene entre 79 y 90 puntos sobre 100 en tool-eval-bench v3.3.0 en todas las cuantizaciones, lo que lo hace adecuado para pipelines de agentes que invocan APIs y funciones externas.
- Servicio de function calling en equipos consumer: las variantes Tier 12 a Tier 15 (8,498-10,069 GiB) caben en GPU de 12-16 GB y mantienen puntuaciones de 79-83 en tool calling, utiles para prototipos y entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: la escalera de 16 variantes con KLD y puntuacion de tool calling permite seleccionar el punto de operacion optimo para un presupuesto de memoria concreto sin reentrenar ni recalibrar.
- Integracion en servidores de inferencia compatibles con GGUF: el formato permite servir el modelo con llama.cpp o backends compatibles y la etiqueta `endpoints_compatible` facilita su exposicion como endpoint.
- Experimentacion con cuantizacion ternaria: la variante Ternary (8,493 GiB, KLD 0,670706, puntuacion 85) ofrece un punto de comparacion para investigar cuantizacion extrema en arquitecturas MoE.
- Uso en entornos macOS arm64: el banco de pruebas se ejecuto con llama.cpp b14266-b81460e30 en macOS arm64, por lo que el repositorio esta verificado en esa plataforma.

## Benchmarks y rendimiento

Resultados de tool-eval-bench v3.3.0 (Final Score sobre 100), llama.cpp b14266-b81460e30, macOS arm64, temperatura 0.0, thinking habilitado, conjunto completo de 69 escenarios:

| Cuantizacion | Tamano (GiB) | KLD | Puntuacion tool-eval |
|---|---:|---:|---:|
| Tier 1 | 35,943 | 0,0160 ± 0,0003 | 88 |
| Tier 2 | 32,068 | 0,0165 ± 0,0003 | 88 |
| Tier 3 | 28,677 | 0,0176 ± 0,0003 | 90 |
| Tier 4 | 24,693 | 0,0232 ± 0,0003 | 89 |
| Tier 5 | 22,193 | 0,0300 ± 0,0004 | 86 |
| Tier 6 | 19,776 | 0,0422 ± 0,0005 | 88 |
| Tier 7 | 17,685 | 0,0753 ± 0,0007 | 87 |
| Tier 8 | 15,573 | 0,1142 ± 0,0010 | 88 |
| Tier 9 | 13,792 | 0,1934 ± 0,0015 | 88 |
| Tier 10 | 11,818 | 0,2902 ± 0,0020 | 89 |
| Tier 11 | 10,943 | 0,3592 ± 0,0025 | 89 |
| Tier 12 | 10,069 | 0,4982 ± 0,0031 | 83 |
| Tier 13 | 9,197 | 0,6748 ± 0,0038 | 81 |
| Tier 14 | 8,697 | 0,7958 ± 0,0044 | 83 |
| Tier 15 | 8,498 | 0,8358 ± 0,0045 | 79 |
| Ternary | 8,493 | 0,670706 ± 0,003823 | 85 |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,5 GiB (Ternary, Tier 15) y 35,9 GiB (Tier 1), segun el tamano del archivo GGUF; el grafico Size-KLD usa el tamano sin capas MTP/NextN como estimacion de VRAM, por lo que la cifra real puede ser ligeramente inferior.
- GPU recomendadas para las variantes grandes (Tier 1-4): A100 80 GB, H100 80 GB o configuraciones multimodelo con 48 GB o mas.
- GPU consumer: las variantes Tier 12-15 y Ternary (8,5-10,1 GiB) caben en RTX 4090 (24 GB) con holgura y en GPUs de 12-16 GB; las variantes Tier 8-11 (10,9-15,6 GiB) caben en RTX 4090 y en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (verificado en b14266-b81460e30), y cualquier backend compatible con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (este repo, GGUF) | 35,5B totales (activos no disponibles) | no disponible | tool-eval-bench 79-90/100 segun cuantizacion | MIT | GGUF en Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion de modelos alternativos en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; las puntuaciones publicadas solo cubren tool calling.
- La cuantizacion degrada la calidad de forma medible: el KLD pasa de 0,0160 (Tier 1) a 0,8358 (Tier 15), y la puntuacion de tool calling baja de 90 (Tier 3) a 79 (Tier 15).
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- La licencia MIT del repositorio de cuantizaciones no aclara las condiciones del modelo base `ornith-ai/Ornith-1.5-35B-A3B`; conviene verificar la licencia del modelo original antes de uso comercial.
- El repositorio pesa 298,7 GB por incluir las 16 variantes; descargar solo la variante necesaria.
- La model card esta redactada en ruso y contiene rutas locales del autor; parte de la documentacion tecnica del proceso de cuantizacion no es portable.
- No se han publicado resultados en benchmarks de conocimiento general, matematicas o codigo, por lo que el rendimiento fuera de tool calling es desconocido.

## Enlaces

- [Repositorio Hugging Face: DrMoriarty0/Ornith-1.5-35B-A3B-GGUF](https://huggingface.co/DrMoriarty0/Ornith-1.5-35B-A3B-GGUF)
- Modelo base: `ornith-ai/Ornith-1.5-35B-A3B` (referenciado en los metadatos; no se proporciona URL directa)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
