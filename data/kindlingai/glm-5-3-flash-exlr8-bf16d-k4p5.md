# kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5

## Resumen

`kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5` es una cuantizacion del modelo `zai-org/GLM-5.3-Flash-BF16` publicada por el usuario `kindlingai` en Hugging Face. Se trata de una variante cuantizada con el esquema propietario `exlr8` (compatible con `exl3`), orientada a reducir el peso en disco y en memoria de un modelo de arquitectura MoE manteniendo una capa densa en BF16 y capas de atencion/MLP cuantizadas a K4.5 (24 capas) y K6 compartidas.

El repositorio ocupa 268,1 GB y esta etiquetado con el pipeline `image-text-to-text`, lo que indica que el modelo base acepta entradas de imagen y texto. La model card describe manifiestos (`bit429`, `bit414-k4p5-12L-k6sh`, `k4-k6sh`) con huellas en disco de entre 165,41 GB y 174,83 GB, pensados para ejecutarse en hardware de 256 GB o superior (2x DGX Spark o Mac con 256+ GB de memoria unificada) mediante el runtime `tesserax` de la libreria `trellis`.

Es relevante ahora porque el autor ha consolidado las cinco variantes `exlr8` en un repositorio unificado (`kindlingai/glm-5.3-flash-exlr8-k2-k3-k4`, rama `v0.3-mul1`), y este repositorio queda como legado para enlaces existentes y clientes antiguos (`tesserax` v0.7.0). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base GLM-5.3-Flash; capa densa en BF16, capas cuantizadas K4.5 (24 capas) y K6 compartidas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 / exl3; manifiestos `bit429`, `bit414-k4p5-12L-k6sh`, `k4-k6sh`, `bit429-k4p5-24L-k6sh`; capa densa BF16 y MXFP8 en el repo unificado; KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos cuantizados propietarios gestionados por `tesserax` (libreria `trellis`); el repo unificado incluye manifiestos BF16 dense y MXFP8 dense |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-5.3-Flash-BF16`, un modelo MoE de la familia GLM-5.3 en su variante "Flash". Esta publicacion no entrena un modelo nuevo: aplica una cuantizacion post-entrenamiento con el esquema `exlr8` sobre los pesos BF16 del modelo base. La model card detalla la composicion de la cuantizacion: una parte densa mantenida en BF16, 24 capas cuantizadas a K4.5 y capas compartidas a K6, lo que da nombre al sufijo `bf16d-k4p5`.

La model card reporta metricas de divergencia KL entre la salida cuantizada y la de referencia: para el manifiesto `bit429` (pesos nuevos) se obtienen `0.04394` en `32x2048` y `0.04313` en `64x2048`, y para `bit429-k4p5-24L-k6sh` se reporta `0.04724` en `32x2048`. No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Razonamiento y generacion de codigo: inferido de la familia GLM, no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de GLM-5.3-Flash en hardware de 256 GB: el manifiesto `bit429` ocupa 174,83 GB en disco y esta pensado para 2x DGX Spark (256 GB) o un Mac con 256+ GB de memoria unificada, permitiendo ejecutar el modelo completo en local sin GPU de datacenter.
- Inferencia cuantizada con control de calidad: las metricas KL reportadas (0.043-0.047) permiten evaluar la perdida de fidelidad frente al modelo BF16 antes de adoptar la cuantizacion en produccion.
- Pipeline de vision-lenguaje: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes, VQA y conversacion multimodal, siempre que el modelo base GLM-5.3-Flash soporte esas entradas.
- Migracion de despliegues existentes: los clientes con `tesserax` v0.7.0 pueden seguir usando este repositorio con los manifiestos `bit429`, `bit414-k4p5-12L-k6sh` y `k4-k6sh` sin cambiar el flujo de trabajo.
- Evaluacion comparativa de cuantizaciones: los distintos manifiestos (`bit429` frente a `k4-k6sh`, con 174,83 GB frente a 165,41 GB) permiten medir el compromiso entre huella en disco y divergencia KL.
- Servido con KV cache en fp8: la receta de la model card usa `serve --kv-dtype fp8`, adecuada para reducir el consumo de memoria durante la generacion en contextos largos.
- Integracion en entornos de investigacion: al ser licencia MIT, el modelo cuantizado puede incorporarse en proyectos academicos y comerciales sin restricciones de licencia del autor de la cuantizacion (siempre que se respete la licencia del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de divergencia KL respecto al modelo de referencia:

| Manifiesto | Huella en disco | KL `32x2048` | KL `64x2048` | Hardware objetivo |
|---|---:|---:|---:|---|
| `bit429` (pesos nuevos) | 174,83 GB (176,80 GB) | 0,04394 | 0,04313 | 2x DGX Spark (256 GB) / Mac 256+ GB |
| `bit429-k4p5-24L-k6sh` | 174,83 GB | 0,04724 | no disponible | 2x DGX Spark / Mac 256+ GB |
| `bit414-k4p5-12L-k6sh` | 170,11 GB | no disponible | no disponible | 2x DGX Spark / Mac 256+ GB |
| `k4-k6sh` | 165,41 GB | no disponible | no disponible | 2x DGX Spark / Mac 256+ GB |

## Requisitos de hardware

- VRAM/memoria estimada: entre 165,41 GB y 174,83 GB segun el manifiesto elegido, segun las cifras de `tesserax size` de la model card.
- GPU recomendadas: 2x DGX Spark (256 GB) o Mac con 256+ GB de memoria unificada. No se indica soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no cabe en GPU de consumo individual; requiere configuraciones multi-dispositivo o memoria unificada de 256+ GB.
- Opciones de despliegue: runtime `tesserax` (libreria `trellis`), con `tesserax fetch` y `tesserax serve --kv-dtype fp8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5` (este) | no disponible | no disponible | MIT | Hugging Face, runtime `tesserax` |
| `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` (rama `v0.3-mul1`) | no disponible | no disponible | MIT (segun repo base) | Hugging Face, runtime `tesserax >= 52cb1f09` |
| `zai-org/GLM-5.3-Flash-BF16` (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de alternativas comparables en la informacion proporcionada. La comparativa se limita a la relacion entre este repositorio legado y el repositorio unificado recomendado por el autor.

## Limitaciones y advertencias

- Repositorio legado: el autor recomienda usar el repositorio unificado `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` (rama `v0.3-mul1`) para despliegues nuevos con `tesserax >= 52cb1f09`; este repositorio solo se mantiene para enlaces existentes y clientes `tesserax` v0.7.0.
- Dependencia de runtime propietario: los pesos requieren el runtime `tesserax` de la libreria `trellis`; no hay formatos GGUF, safetensors estandar ni compatibilidad declarada con vLLM, llama.cpp u Ollama.
- Perdida de fidelidad por cuantizacion: las metricas KL reportadas (0,043-0,047) indican divergencia respecto al modelo BF16; no se han publicado evaluaciones de calidad en tareas downstream.
- Requisitos de hardware muy altos: 165-175 GB de memoria, fuera del alcance de GPU de consumo.
- Datos incompletos: no se dispone de informacion sobre parametros, contexto, idiomas soportados, sesgos, riesgo de alucinacion ni restricciones de uso comercial del modelo base.
- Licencia: la cuantizacion declara MIT, pero no se especifica la licencia del modelo base `zai-org/GLM-5.3-Flash-BF16`, que podria imponer condiciones adicionales.
- Sin likes ni validacion comunitaria: el repositorio tiene 0 likes y 4.515 descargas en la fecha de consulta, sin evidencia de validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5
- Repositorio unificado recomendado: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4/tree/v0.3-mul1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Issue de referencia de `tessera`: https://github.com/kindlingai/tessera/issues/3006 (mencionado en la model card como `kindlingai/tessera#3006`)
