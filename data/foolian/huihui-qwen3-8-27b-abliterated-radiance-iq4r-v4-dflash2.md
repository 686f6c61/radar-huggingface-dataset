# Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2

## Resumen
Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2 es un contenedor `.rad` del modelo Qwen3.8-27B al que se le han eliminado los rechazos mediante abliteracion (huihui-ai) y que va empaquetado en el formato IQR-V4 del motor Radiance; ademas incluye el drafter DFlash2 de z-lab para decodificacion especulativa. Lo publica el usuario Foolian en Hugging Face el 18 de diciembre de 2026 con licencia Apache-2.0.

El objetivo del artefacto es doble: por un lado ofrecer una version sin refusals del modelo de 27.000 millones de parametros, y por otro permitir ejecutarla en hardware AMD RDNA4 (Radeon AI PRO R9700, gfx1201) con cuantizacion trellis IQ4R-V4 round-to-nearest y aceleracion por especulacion. El resultado es un fichero unico de 17,6 GB (16,4 GiB) que carga en unos 16 segundos y con el que se han medido del orden de 143 tok/s generando codigo y 70-80 tok/s en prosa con modo de razonamiento activado, todo sobre una sola R9700 con cache KV i8.

Su relevancia es practica mas que algorítmica: demuestra un flujo de conversion reproducible para Qwen3.8-27B en el ecosistema Radiance (no compatible con llama.cpp, vLLM ni transformers) y documenta un workaround concreto para una limitacion del conversor 2.9.0. Con solo 88 descargas y 1 like en el momento de la consulta, es un artefacto de nicho orientado a usuarios de Radiance con GPU AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (valor `max-model-len` en la configuracion de ejemplo de la model card) |
| Tipos de cuantizacion | IQ4R-V4 (trellis, round-to-nearest / RTN, sin Hessians de calibracion); `quant_method=w8a8`, `fmt=fwht128` en la receta de conversion; cache KV i8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario `.rad` de Radiance (no es GGUF ni safetensors; incluye receta `.recipe` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, que a su vez es Qwen3.8-27B (27B parametros) tras una pasada de abliteration de huihui-ai para eliminar las direcciones de rechazo. No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni uso de RLHF/DPO; todo eso queda fuera de la model card del contenedor y del propio repositorio base.

La parte tecnica documentada del contenedor es el pipeline de conversion: se aplica la receta `q38-27b-iq4r-v4-df2.recipe` de StillDeadcode (mismo layout que el IQ4R-V4 stock de Qwen3.8-27B), con el head de vocabulario ponderado (`vhead`) antes de convertir y la orden `rad-convert <src> --draft-model qwen3.8-27b-dflash2 --recipe ... --set quantization_config.quant_method=w8a8 --set quantization_config.fmt=fwht128 --gpus 0`. Al no existir Hessians de calibracion publicados, las reglas GPTQ de la receta cayeron a cuantizacion trellis round-to-nearest (RTN), lo que el autor advierte que puede degradar ligeramente la calidad respecto a un IQ4R-V4 calibrado. El drafter DFlash2 va embebido en el contenedor y se selecciona con `num-speculative-tokens: auto`.

Un detalle operativo relevante: la version 2.9.0 de `rad-convert --plan-only` rechazaba el modelo con el error "16 op(s) resolved to no kernel" en la operacion `attn_paged_gate_had_quant` (gqa=6). Como esa operacion no lee pesos, el autor la excluyo de la comprobacion durante la conversion; Radiance 2.10 ya incorpora kernels para ella.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (`reasoning_effort: medium` en los kwargs de plantilla de chat); el autor menciona etiquetas think en la configuracion.
- Generacion de codigo verificada en pruebas: implementacion del algoritmo de Manacher en O(n) comprobada contra fuerza bruta sobre 3.000 cadenas aleatorias.
- Vision: el pipeline declarado es `image-text-to-text` y el autor confirma que la entrada de imagen funciona.
- Capacidad de rechazo eliminada: la model card indica que no muestra refusals en las peticiones que si rechaza el modelo stock.
- Decodificacion especulativa nativa gracias al drafter DFlash2 incluido, sin necesidad de cargarlo por separado.
- Longitud de contexto configurable hasta 262.144 tokens.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio aparece vacio).
- Capacidad de audio: no disponible.

## Casos de uso

- Inferencia local acelerada en GPU AMD RDNA4: el artefacto esta pensado explicitamente para una Radeon AI PRO R9700 (gfx1201, 32 GB) con TP1 y cache KV i8, donde alcanza 143 tok/s en codigo y 70-80 tok/s en prosa. Es el escenario donde el formato `.rad` aporta valor porque no hay alternativa GGUF equivalente con este rendimiento en ese hardware.
- Asistente de programacion en produccion interna: el modelo genera codigo correcto en pruebas de algoritmos no triviales (Manacher O(n)) y el throughput de 143 tok/s con DFlash2 permite usarlo como autocompletado o generacion completa de funciones sin latencia perceptible, incluso con 262.144 tokens de contexto para repositorios grandes.
- Procesamiento de documentos con imagenes: al declarar `image-text-to-text`, puede usarse para extraer y razonar sobre el contenido de capturas, diagramas o paginas escaneadas, con la ventaja de un contexto largo que permite incluir multiples imagenes y texto en una misma peticion.
- Analisis de conversaciones y documentacion sin filtros de seguridad: para auditar contenido que los modelos alineados rechazan (analisis de malware explicado, textos de seguridad ofensiva, contenido perjudicial dentro de una investigacion), el modelo responde; requiere entorno aislado y filtros propios.
- Evaluacion comparativa de cuantizaciones RTN frente a calibradas: el contenedor es un punto de referencia publico para medir cuanto pierde un IQ4R-V4 sin Hessians, ya que el autor documenta el proceso completo y advierte de la merma expectativa de calidad.
- Despliegue en flota de inferencia via fichero de configuracion YAML de Radiance: la model card incluye una entrada lista (`qwen3.8-27b-abliterated`) con `tp`, `kv-cache-dtype`, `max-model-len` y `num-speculative-tokens`, lo que permite levantar el modelo en una infraestructura de flotas sin trabajo adicional de integracion.
- Segmentacion de contenido sensible en pipelines propios: al no tener refusals, puede generar casos de prueba adversarios o corpus etiquetados que otros modelos bloquean, integrándolo por detras de un filtro de salida controlado por el operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas proporcionadas son de inferencia, medidas en una R9700 (gfx1201, 32 GB), TP1, cache KV i8, sobre Radiance 2.9.0 y 2.10.1:

| Metric | Valor medido |
|---|---|
| Tiempo de carga | ~16 s |
| Throughput en generacion de codigo (con DFlash2) | ~143 tok/s |
| Throughput en prosa (modo thinking activado) | 70-80 tok/s |
| Refusals en prompts que el modelo stock rechaza | 0 |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 17,6 GB (16,4 GiB), por lo que se necesita una GPU con al menos 24 GB de VRAM; la cache KV en i8 a 262.144 tokens consume entre 1 y 2 GB adicionales en configuraciones TP1 habituales, y su valor real dependera del numero de capas, cabezas y dimension de head, no publicados aqui.
- GPU verificada: Radeon AI PRO R9700 (gfx1201, 32 GB) con TP1, tanto para la conversion como para la inferencia. El autor usa `--gpus 0` sobre una sola tarjeta.
- Cabe en consumer GPU: si, en GPUs de 24 GB o superiores; no se documentan pruebas en RTX 4090 ni en otras tarjetas, pero el motor Radiance esta enfocado en el stack de AMD.
- Despliegue: exclusivamente Radiance (`library_name: radiance`). El autor indica explicitamente que no es GGUF y que no funciona en llama.cpp, vLLM ni transformers.
- Configuracion recomendada de la model card: `tp: 1`, `kv-cache-dtype: i8`, `max-model-len: 262144`, `num-speculative-tokens: auto` y `chat-template-kwargs: {reasoning_effort: medium}`.
- Latencia y throughput: ~16 s de carga; 143 tok/s en codigo y 70-80 tok/s en prosa, segun lo reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2 | 27B | 262.144 tokens | `.rad` / Radiance | Apache-2.0 | 143 tok/s codigo, 70-80 tok/s prosa (R9700, TP1, i8 KV) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | safetensors (transformers) | Apache-2.0 | no disponible |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | Apache-2.0 | no disponible |
| StillDeadcode/qwen3.8-27b-iqr-v4 | 27B | no disponible | `.rad` / Radiance | Apache-2.0 | El autor indica que el tamano y velocidad son similares a stock |
| Qwen3.8-27B stock (IQ4R-V4) | 27B | no disponible | `.rad` / Radiance | Apache-2.0 | Similar a este contenedor segun la model card |

## Limitaciones y advertencias

- El modelo no tiene refusals: la model card advierte que seguira instrucciones daninas o ilegales y que la salida puede ser inexacta, ofensiva o peligrosa. No debe exponerse a usuarios no confiables sin filtrado propio.
- Licencia Apache-2.0 en todos los eslabones (Qwen3.8-27B, abliteration de huihui-ai, drafter DFlash2 de z-lab y el propio contenedor), pero la responsabilidad de uso recae sobre el operador.
- Cuantizacion sin calibracion: al aplicar las reglas GPTQ como round-to-nearest al no haber Hessians publicados, la calidad puede ser algo inferior a la de un IQ4R-V4 calibrado. No hay benchmarks que cuantifiquen esa perdida.
- Formato no interoperable: el `.rad` solo funciona en Radiance; no hay ruta directa a llama.cpp, vLLM ni transformers, y la inspeccion del contenedor requiere ese motor.
- Bloqueo conocido en el conversor: Radiance 2.9.0 rechazaba el modelo por `attn_paged_gate_had_quant` sin kernel para gqa=6; el autor lo esquivó durante la conversion. Hace falta Radiance 2.10 o superior para ejecutarlo correctamente.
- Alucinaciones y sesgos: no disponible (no se reporta informacion al respecto en la model card).
- Idiomas: no se declara soporte multilingue en la informacion disponible; el repositorio no lista idiomas.
- Cobertura de pruebas escasa: el autor solo documenta verificacion de codigo en un algoritmo concreto (Manacher contra fuerza bruta, 3.000 cadenas), una prueba de prosa y una de vision; no hay evaluaciones extensas ni reproducibles.
- Riesgo de seguridad por la combinacion de abliteration y ausencia de filtros: en un despliegue multi-tenant, el modelo puede generar contenido prohibido en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2
- Modelo base aliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Drafter de decodificacion especulativa: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Receta de conversion: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Codigo de la cuantizacion IQR-V4 de referencia: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
- Checksum SHA-256 del fichero `.rad`: `62a436e95a9f4f3d241a23a207e620ba93db14deaf5f999efc56f2b927610c13`
