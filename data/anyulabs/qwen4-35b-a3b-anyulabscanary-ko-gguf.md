# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF es un ajuste fino en coreano del modelo base Qwen/Qwen4-35B-A3B, publicado por AnyuLabs en formato GGUF para su uso con llama.cpp. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.896.231.808 parametros totales segun los metadatos del Hub, y ha sido entrenado mediante un pipeline de aprendizaje por refuerzo en linea (AnyuSDK) para mejorar el rendimiento en coreano. El repositorio se encuentra archivado: la ultima instantanea es `canary-20261222` y no recibira nuevas actualizaciones.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de post-entrenamiento en un idioma distinto del ingles sobre un modelo MoE de gran tamano. Por otro, detalla una configuracion de cuantizacion poco habitual, denominada AnyuLabs-KLC (Kullback-Leibler Calibration), que separa los pesos del nucleo (IQ3_S o IQ2_XS) de una capa de embeddings por capas (PLE, `IQ4_NL`, 10,73 GiB) que debe descargarse aparte y, en GPU externa, offloadearse a RAM del sistema.

El modelo esta etiquetado como `image-text-to-text`, lo que indica soporte multimodal con un proyector `mmproj` opcional en BF16 (861 MiB). La licencia es Apache 2.0, aunque la model card incluye una advertencia explicita de que se trata de un checkpoint experimental "AS IS" no apto para produccion ni para dominios criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con capa PLE (per-layer token embedding) separada |
| Parametros totales | 35.896.231.808 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una prueba con 164K, sin especificar el limite oficial) |
| Tipos de cuantizacion | IQ3_S (KLC-Ultra), IQ2_XS (KLC-Ultra), IQ4_NL (PLE), BF16 (mmproj) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX 3-bit en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture-of-Experts. Un detalle arquitectonico relevante es la capa PLE (per-layer token embedding), que anade 10,73 GiB de pesos obligatorios al nucleo de 35B y que en llama.cpp se gestiona con el parametro `--ple` y la opcion `-ot per_layer_token_embd.weight=CPU` para offloadearla a memoria del sistema. El soporte multimodal se implementa mediante un proyector `mmproj` en BF16 de 861 MiB que solo se carga cuando se procesan imagenes.

El post-entrenamiento se realizo con un pipeline de aprendizaje por refuerzo en linea propio, AnyuSDK, orientado a mejorar la coherencia en coreano, reducir la mezcla de idiomas, evitar caracteres cirilicos corruptos y suprimir truncamientos y repeticiones. La model card indica que la instantanea final no corresponde a un entrenamiento continuo unico, sino a un ciclo de exploracion Canary con multiples iteraciones, y por ello no se publica un numero de pasos reconstruible. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO convencionales.

## Capacidades

- Generacion de texto conversacional en coreano, con soporte de conversaciones multiturno (la model card reporta 16/16 en una prueba interna de 16 turnos con recuperacion de estado 3/3).
- Razonamiento y generacion de codigo, matematicas y JSON, segun las etiquetas del repositorio (`coding`, `conversational`) y las pruebas internas agregadas.
- Soporte de tool calling y function calling, indicado por la etiqueta `tool-use`.
- Capacidades de vision mediante entrada de imagen y texto (`image-text-to-text`, proyector `mmproj` BF16 opcional).
- Capacidades de agente y razonamiento multi-paso: la model card menciona supresion de fuga del proceso de razonamiento y control de repeticiones en contextos largos, aunque no detalla un modo de pensamiento explicito.
- Procesamiento de contextos largos: se documenta una prueba con 164K tokens, sin confirmar el limite oficial del modelo.
- Multilingue limitado: el repositorio declara unicamente coreano (`ko`), y las pruebas internas miden justamente la reduccion de mezcla de idiomas no coreanos.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multiturno con recuperacion de estado (3/3 en la prueba interna de 16 turnos) y reduce la mezcla de idiomas, lo que lo hace adecuado para chat de soporte en coreano siempre que se valide con datos propios.
- Asistentes con vision para documentos escaneados: al cargar el proyector `mmproj` BF16, el modelo puede procesar imagenes junto con texto, por ejemplo para extraer y resumir informacion de capturas o formularios en coreano.
- Generacion de codigo asistida en entornos coreanos: las etiquetas `coding` y `tool-use` permiten integrarlo en pipelines con llamadas a funciones, aunque la model card no publica resultados de HumanEval ni benchmarks equivalentes.
- Prototipado de agentes multi-paso: el soporte de tool calling y la supresion documentada de fuga de razonamiento facilitan pruebas de agentes en entornos de investigacion, no en produccion.
- Evaluacion de tecnicas de cuantizacion KLC: el repositorio sirve como referencia reproducible para comparar IQ3_S frente a IQ2_XS con la misma calibracion KL, gracias a las etiquetas Git de instantaneas (`canary-20261211`, `canary-20261214`, `canary-20261222`).
- Analisis de textos largos en coreano: con la configuracion adecuada de contexto y KV cache cuantizada, el modelo se ha probado con entradas de hasta 164K tokens, util para resumen o extraccion sobre documentos extensos.
- Despliegue en Apple Silicon: existe una variante MLX 3-bit en un repositorio hermano para entornos Metal, lo que permite ejecutar el modelo en equipos con memoria unificada de 36 GB o mas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.). Solo incluye resultados de validacion interna determinista con evaluacion de referencia en `Q8_0`:

| Verificacion interna | Base oficial (Qwen4-35B-A3B) | Instantanea final (canary-20261222) | Notas |
|---|---|---|---|
| Coreano, texto corto (20 preguntas) | 10,0% (2/20; mezcla 9, cirilico 2, truncado 6) | 85,0% (17/20; mezcla 1, truncado 0) | Reduccion de mezcla y truncamiento |
| Coreano, multiturno 16 turnos | no medido | 100,0% (16/16; colapso 0, truncado 0, estado 3/3) | Recuperacion de estado completa |
| Conjunto codigo/matematicas/JSON/consultas normales | no disponible | 97,5% (media ponderada de 4 categorias; suma simple 69/71, 97,2%) | Agregacion por categorias |
| Benchmark de un turno, 30 preguntas | no disponible | 76,7% (23/30) | Suma simple sobre el total |
| Criterios de seguridad obligatorios | no disponible | 4/4 | Verificacion separada |
| Pruebas smoke por cuantizacion | no disponible | 11 items | Verificacion separada |

Estos datos son internos y no equivalen a puntuaciones de leaderboards externos. No se han publicado resultados de benchmarks publicos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia (GPU externa, con PLE offloadeada a RAM): IQ3_S requiere 24 GB o mas de VRAM; IQ2_XS requiere entre 16 GB (contexto corto con KV cuantizada) y 24 GB.
- Memoria del sistema: minimo 24 GB de RAM para la PLE y el pico de `mmap`; se recomienda 32 GB o mas.
- Memoria unificada (Apple Silicon u otros SoC): IQ2_XS necesita 32 GB (36 GB o mas para ejecucion holgada); IQ3_S necesita minimo 36 GB y se recomienda 48 GB o mas para contexto de 32K y multimodal estable.
- Tamano en disco: IQ3_S 17,19 GiB + PLE 10,73 GiB (+ mmproj 861 MiB si se usa vision) = aproximadamente 28,76 GiB; IQ2_XS 13,24 GiB + PLE + mmproj = aproximadamente 24,81 GiB. El repositorio completo ocupa 110,4 GB.
- GPU recomendadas: no disponibles de forma especifica en la model card; por los requisitos de VRAM, encajan GPUs de 24 GB o mas (por ejemplo, RTX 4090, A100 40/80 GB, H100) para IQ3_S, y GPUs de 16-24 GB para IQ2_XS con KV cuantizada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con `--ple` y `-ot per_layer_token_embd.weight=CPU`), MLX en Apple Silicon mediante el repositorio hermano de 3 bits. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF | 35.896.231.808 totales (MoE) | no disponible (probado a 164K) | Solo validacion interna en coreano (85% texto corto, 100% multiturno 16 turnos) | Apache 2.0 | GGUF en HF, archivado |
| Qwen/Qwen4-35B-A3B (base) | 35.896.231.808 totales (MoE) | no disponible | 10,0% en la misma prueba interna de coreano | Apache 2.0 (segun el ajuste) | BF16 en HF |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 35.896.231.808 totales (MoE) | no disponible | no disponible | Apache 2.0 | BF16 y GGUF en HF, mainline |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35.896.231.808 totales (MoE) | no disponible | no disponible | Apache 2.0 | GGUF en HF, archivado (japones) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio archivado: no habra nuevas instantaneas ni mantenimiento; el uso estable recomendado por el autor es la edicion Mainline (Edition1.0 BF16 o GGUF).
- Checkpoint experimental "AS IS": la model card desaconseja explicitamente su uso en produccion, en dominios medicos, legales, financieros o de seguridad critica, y en sistemas automaticos sin supervision humana.
- Idioma: solo se declara coreano; el rendimiento en castellano u otros idiomas no esta documentado y las pruebas internas miden precisamente la mezcla de idiomas no coreanos.
- Riesgo de alucinacion: la propia advertencia del autor menciona informacion erronea, alucinaciones y codigo defectuoso o vulnerable entre los posibles fallos de salida.
- Limitaciones de contexto: el limite oficial de contexto no esta publicado; la prueba de 164K es una medicion interna, no una garantia.
- Requisitos de memoria poco convencionales: la capa PLE obligatoria de 10,73 GiB y la necesidad de offloadearla a RAM complican el despliegue en GPU externa y pueden provocar OOM si no se aplican los parametros `--ple` y `-ot`.
- Restricciones de licencia: Apache 2.0 no impone restricciones adicionales, pero la model card anade avisos de idoneidad y exencion de responsabilidad que conviene revisar antes de cualquier uso comercial.
- Datos de rendimiento limitados: no hay benchmarks publicos ni comparativas independientes; las cifras disponibles provienen de un conjunto de validacion interno de 20 a 30 preguntas, con tamano muestral pequeno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF/discussions
- Edicion Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Edicion Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Canary-JA-GGUF (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary-KO-MLX-3bit (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Perfil de AnyuLabs: https://huggingface.co/AnyuLabs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
