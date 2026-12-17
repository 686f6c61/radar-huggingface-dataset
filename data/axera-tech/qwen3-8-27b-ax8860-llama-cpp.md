# AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp

## Resumen

Qwen3.8-27B-AX8860-llama.cpp es una cuantizacion en formato MXFP4 GGUF del modelo Qwen3.8-27B de Qwen, preparada por AXERA-TECH para ejecutarse sobre la NPU del chip Axera AX8860 mediante llama.cpp con el backend ggml-axera. El paquete incluye los pesos cuantizados (14,8 GB), el codificador visual en bf16 (931 MB), binarios estaticos para la placa, kernels de NPU y scripts de ejecucion y benchmark. El modelo base tiene 27.320.697.856 parametros y soporta entradas de texto e imagen con una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo multimodal de 27B en hardware de borde (edge) con NPU dedicada, alcanzando 13,8 tokens/s en decodificacion simple, hasta 35,1 tokens/s con decodificacion especulativa MTP y 70,9 tokens/s agregados con 8 vias concurrentes. Ademas, expone un servidor compatible con la API de OpenAI, lo que facilita la integracion en pipelines existentes sin cambiar el cliente.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio esta etiquetado con los idiomas chino e ingles, aunque la metadata del Hub no detalla la lista completa de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con decodificacion especulativa MTP opcional; backend llama.cpp / ggml-axera sobre NPU AX8860 |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (256k); por defecto 16.384 en servidor, 65.536 con `NP > 1` repartido por via |
| Tipos de cuantizacion | MXFP4 para pesos (GGUF); KV cache en FP8 (E4M3); codificador visual en BF16 |
| Idiomas soportados | zh, en (segun tags de la model card); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3.8-27b-mxfp4.gguf`, 14,8 GB; `mmproj-qwen3.8-27b-bf16.gguf`, 931 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que acepta texto e imagen como entrada y genera texto. La variante publicada por AXERA-TECH no modifica la arquitectura: cuantiza los pesos a MXFP4 en formato GGUF y proporciona los kernels de NPU necesarios para ejecutar las operaciones de atencion y proyeccion sobre los 4 nucleos del AX8860. El codificador visual se mantiene en BF16 (931 MB) para preservar la calidad de la representacion de imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable de este paquete es la decodificacion especulativa MTP (Multi-Token Prediction) opcional, que acelera la generacion entre 1,46x y 2,52x segun el tipo de contenido, con tasas de aceptacion de hasta 0,785 en codigo. Tambien se emplea KV cache en FP8 (E4M3) y checkpoints rodantes (`-ctxcp 4`) para que el uso de memoria no crezca linealmente con la longitud del contexto.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256k tokens.
- Entrada de imagen (image-text-to-text) mediante el codificador visual en BF16.
- Razonamiento y resolucion de problemas matematicos (el benchmark interno incluye escenarios de matematicas con aceleracion MTP de 2,32x).
- Generacion de codigo, con tasa de aceptacion MTP de 0,785 y aceleracion de 2,52x.
- Traduccion chino-ingles (escenario de traduccion con aceleracion de 2,09x).
- Generacion de tablas Markdown y textos largos en chino e ingles.
- Servidor compatible con la API de OpenAI, con soporte de multiples vias concurrentes (`-np 1..8`).
- Soporte de mensajes `system` en mitad de la conversacion, compatible con clientes de agentes como Codex.
- Modo de pensamiento (thinking) desactivable; por defecto el servidor lo tiene apagado (`--reasoning off`).
- Decodificacion especulativa MTP opcional (solo con `NP=1`).
- Soporte de tool calling / function calling implicitamente cubierto por la compatibilidad OpenAI, aunque no se detalla en la model card.

## Casos de uso

- Atencion al cliente automatizada en el borde: el modelo gestiona conversaciones multi-turno con hasta 256k tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar. Su despliegue en NPU AX8860 lo hace adecuado para entornos sin conexion a la nube.
- Generacion de codigo en pipelines de CI/CD: con 2,52x de aceleracion MTP en codigo y aceptacion de 0,785, el modelo puede generar parches, tests o documentacion tecnica en un servidor local compatible con OpenAI, integrándose con herramientas que ya hablan ese protocolo.
- Procesamiento de documentacion con imagenes: la entrada multimodal permite extraer texto de capturas, diagramas o formularios y generar resumenes estructurados en Markdown, con la ventaja de no requerir servicios externos.
- Traduccion tecnica chino-ingles en produccion: el escenario de traduccion alcanza 28,6 tokens/s con MTP y 2,09x de aceleracion, adecuado para localizacion de documentacion o subtitulado en tiempo casi real.
- Asistentes de agentes locales: el soporte de mensajes `system` intermedios y la compatibilidad con clientes como Codex permiten ejecutar agentes multi-paso que invocan herramientas y mantienen estado en el propio dispositivo.
- Servicio multi-usuario en el borde: con `-np 8` el modelo atiende 8 vias concurrentes con 8,9 tokens/s por usuario y 70,9 tokens/s agregados, util para pequenas oficinas o laboratorios que comparten un unico AX8860.
- Analisis de imagenes en entornos industriales: la combinacion de vision y texto permite describir escenas, inspeccionar componentes o generar informes a partir de fotografias capturadas por camaras locales.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a inferencia sobre AX8860 con llama.cpp, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

Rendimiento medido (tokens/s, hasta 256 tokens generados, decodificacion voraz salvo indicacion):

| Escenario | Sin MTP | Con MTP | Aceleracion | Aceptacion |
|---|---:|---:|---:|---:|
| Codigo | 13,9 | 35,1 | 2,52x | 0,785 |
| Traduccion zh-en | 13,7 | 28,6 | 2,09x | 0,596 |
| Tabla Markdown | 13,8 | 31,0 | 2,25x | 0,687 |
| Matematicas | 13,8 | 32,0 | 2,32x | 0,709 |
| Ensayo en chino | 13,7 | 20,6 | 1,51x | 0,342 |
| Relato en ingles | 13,7 | 20,4 | 1,49x | 0,338 |
| Codigo con muestreo | 13,7 | 29,0 | 2,12x | 0,618 |
| Ensayo con muestreo | 13,7 | 20,0 | 1,46x | 0,322 |

Concurrencia (`-np 8`, voraz, 128 tokens por via):

| Concurrencia | Por usuario (tok/s) | Agregado (tok/s) | Paso (ms) |
|---|---:|---:|---:|
| N = 1 | 11,2 | 11,2 | 89 |
| N = 2 | 10,9 | 21,8 | 92 |
| N = 4 | 10,1 | 40,4 | 99 |
| N = 8 | 8,9 | 70,9 | 113 |

Prefill y contexto: 1.262 tokens/s en prefill de 3.908 tokens (3,10 s); decodificacion de 13,6 tokens/s con `-c 8192` y `-c 16384`.

## Requisitos de hardware

- Hardware obligatorio: NPU Axera AX8860 con SDK V0.5.1 o superior. El runtime ocupa los 4 nucleos de NPU de forma exclusiva.
- VRAM / memoria: los pesos MXFP4 ocupan 14,8 GB y el codificador visual 931 MB; el prompt cache usa por defecto 4 GB de memoria del host (`NP=1`), configurable a disco con `CACHE_DIR`. El KV cache en FP8 con checkpoints rodantes evita crecimiento lineal con el contexto.
- GPU recomendadas: no aplica; el despliegue esta disenado para NPU AX8860, no para GPU NVIDIA o AMD. No se documenta compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible (el paquete es especifico de la NPU AX8860).
- Opciones de despliegue: llama.cpp con backend ggml-axera (binarios estaticos incluidos en `bin/`), servidor compatible con OpenAI (`sh run.sh -s 8080`), modo chat (`sh run.sh -c`), inferencia de texto o imagen (`sh run.sh -i bus.jpg "..."`), y `llama-bench` con `-b 4096 -ub 4096`.
- Latencia y throughput: 89-113 ms por paso segun concurrencia; 13,8 tokens/s en decodificacion simple, hasta 35,1 tokens/s con MTP, 70,9 tokens/s agregados con 8 vias; 1.262 tokens/s en prefill.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de la misma categoria (27B multimodal cuantizado para NPU) en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.8-27B es la alternativa sin cuantizar, pero no se han facilitado sus metricas de rendimiento ni su huella de memoria para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-AX8860-llama.cpp | 27,3B (MXFP4) | 262.144 | Apache 2.0 | GGUF para NPU AX8860 |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache 2.0 | pesos originales en Hugging Face |
| Alternativas de 27B multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo funciona en NPU AX8860 con SDK V0.5.1 o superior; no es portable a GPU ni a CPU sin recompilar kernels.
- El servidor desactiva el modo de pensamiento por defecto (`--reasoning off`); para tareas que requieran razonamiento explicito hay que activarlo.
- El presence penalty por defecto es 0 en lugar del 1,5 recomendado por la model card del base, porque 1,5 hace que el modelo evite repetir texto del prompt (nombres de archivo, numeros, codigo) y perjudica a agentes y tool calling. Se puede restaurar con `PRESENCE_PENALTY=1.5`.
- MTP solo esta disponible con `NP=1`; con `NP > 1` se desactiva y el prompt cache se apaga.
- Con `NP > 1` el contexto por defecto es 65.536 repartido entre vias, lo que reduce la ventana efectiva por usuario.
- En algunos entornos se observa un error intermitente `ret = -3` en peticiones consecutivas; la model card indica que basta reintentar.
- Los scripts descargados de Hugging Face no tienen permisos de ejecucion; deben invocarse con `sh`.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 27B cuantizado a MXFP4, la perdida de precision frente al base no esta medida.
- Sesgos conocidos: no documentados en la model card.
- Idiomas: solo se declaran zh y en; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B por si impone terminos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
