# gizai/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es una cuantizacion comunitaria (publicada por el usuario de Hugging Face `gizai`) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo conversacional de tipo Mixture-of-Experts (MoE) orientado a generacion de texto. El repositorio pesa 356,9 GB y se distribuye en formato safetensors con layout propio del motor Vok, con cuantizacion mixta: expertos en 2 bits, tensores seleccionados en FP4 y cabeza de salida en FP8, segun los tags y la model card.

La propuesta es reducir el peso del modelo lo suficiente para ejecutarlo en una unica GPU de 32 GB apoyandose en RAM del sistema (perfil tiered, con 249 GiB de RAM medidos por el autor del runtime). Es relevante ahora porque habilita inferencia local de un MoE de gran tamano en hardware consumer de gama alta (RTX 5090) con una API compatible con OpenAI, Anthropic y MCP.

No debe confundirse el repo `gizai/DeepSeek-V4.1-Flash-1214-GizStack` con el repo de referencia `vok-sh/DeepSeek-V4.1-Flash-1214-Vok` citado en la model card: comparten modelo base y enfoque de cuantizacion, pero son publicaciones distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun tags (`moe`); arquitectura interna detallada no disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; ejemplos de la model card usan `--context 16384` |
| Tipos de cuantizacion | Mixta: expertos enrutados en 2 bits (384 expertos por capa), tensores de backbone en FP4, cabeza de salida en FP8; tag `8-bit` |
| Idiomas soportados | Ingles (`en`), chino (`zh`) y multilingue (segun tags y model card); lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout Vok), repo de 356,9 GB (~332,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE conversacional con 384 expertos enrutados por capa segun la model card asociada a la variante Vok. Esta publicacion conserva todos los expertos, cuantizados mayoritariamente en 2 bits, y aplica FP4 a determinados tensores del backbone y FP8 a la cabeza de salida. Los pesos se empaquetan en dos safetensors principales (150,1 GB + 202,8 GB) mas 4,0 GB opcionales de pesos de drafter para decodificacion especulativa.

No hay informacion en la documentacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion. Si se indica que la variante de referencia omite el codificador de vision, por lo que el modelo es solo texto, y que el drafter es opcional y debe desactivarse (`--drafts 0`) en modo tiered porque degrada el rendimiento al forzar mas lecturas de expertos desde RAM.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: el autor del runtime publica velocidades especificas para prosa y codigo.
- Inferencia local con desalojo de VRAM (`/v1/sleep` y `/v1/wake` en Linux CUDA) y servicio concurrente (hasta 32 solapamientos en el ejemplo de la documentacion).
- Compatibilidad con las APIs OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic (`/v1/messages`, con `vok connect claude`).
- Soporte de MCP (`/mcp`) para integrar herramientas y agentes.
- Multilingue limitado a ingles, chino y otros idiomas no listados.
- No procesa imagenes: el codificador de vision se omite en esta variante.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de chat local en estacion de trabajo: con una RTX 5090 y 249 GiB de RAM se sirve una sesion interactiva a ~51 tokens/s en prosa segun VokBench, lo que permite uso personal sin coste por token.
- Servicio batch concurrente: con `--slots 32` y contexto de 16.384 tokens el runtime admite hasta 32 peticiones simultaneas, adecuado para procesar lotes de resumenes o clasificaciones en un equipo de desarrollo.
- Integracion en agentes con herramientas: el endpoint MCP y la compatibilidad con OpenAI y Anthropic permiten conectarlo a flujos tipo Claude Code o clientes compatibles que invocan funciones externas.
- Sustitucion local de API en pipelines de generacion de codigo: el rendimiento en codigo (53,5 tokens/s en RTX 5090) lo hace viable para autocompletado asistido y explicacion de fragmentos en un IDE.
- Procesamiento de documentos en ingles y chino: ventana configurable de 16.384 tokens y capacidad multilingue para extraccion y resumen de documentacion tecnica bilingue.
- Entorno de investigacion con presupuesto de API cero: util para experimentos de prompting y evaluacion de agentes donde no se requiere entrenamiento ni ajuste fino, solo inferencia.
- Despliegue en estacion con ahorro de memoria: las rutas de liberacion de VRAM (`/v1/sleep`, `/v1/wake`) permiten alternar el modelo con otras cargas graficas en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia publicados por el autor del runtime:

| GPU | Una conversacion, prosa | Una conversacion, codigo | Medido |
|---|---:|---:|---|
| RTX 5090 | 51,1 tokens/s | 53,5 tokens/s | 2026-12-14 |

Nota: corresponden al repo de referencia `vok-sh/DeepSeek-V4.1-Flash-1214-Vok`, no directamente a esta publicacion `gizai`.

## Requisitos de hardware

- VRAM: configuracion verificada por el autor con 1 GPU de 32 GB (RTX 5090) apoyada en RAM del sistema; no se ha medido el suelo minimo de RAM (se probo con 249 GiB).
- Repo de 356,9 GB: requiere almacenamiento NVMe rapido recomendado por la documentacion.
- GPU soportadas por el runtime: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo medidas; RTX 3090, 4070 Ti SUPER y 4080 en uso diario; A100, H200, B200 y MI300X sin probar.
- No cabe en una GPU consumer de gama media-baja (8-16 GB) sin depender casi por completo de RAM del sistema; el perfil tiered asume al menos una GPU de 32 GB.
- Despliegue: motor `vok >= 0.4.6` (minimo compatible 0.3.6), con `vok serve`; no es cargable directamente en `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: ~51 tokens/s en RTX 5090 con una conversacion; la decodificacion especulativa debe desactivarse en modo tiered.

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos de la misma categoria en la informacion proporcionada. Como referencia interna, se comparan ambas publicaciones del mismo modelo base:

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizai/DeepSeek-V4.1-Flash-1214-GizStack | no disponible | no disponible (ejemplos a 16.384) | Mixta, 2 bits y FP4 | MIT | HF, layout Vok, 356,9 GB |
| vok-sh/DeepSeek-V4.1-Flash-1214-Vok | no disponible | no disponible (ejemplos a 16.384) | 2 bits en expertos, FP4, FP8 | MIT | HF, layout Vok, 356,9 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Original (sin cuantizar) | no disponible | HF, safetensors estandar |

## Limitaciones y advertencias

- Solo texto: la variante omite el codificador de vision; cualquier tarea de imagen o video no es aplicable.
- Incompatibilidad con herramientas habituales: no se carga en `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; depende de `vok`.
- Cuantizacion agresiva en todos los expertos (2 bits): es esperable perdida de calidad frente al modelo base; pueden aparecer errores en matematicas y codigo, aunque no se publican datos de degradacion.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no hay informacion sobre tasas de alucinacion medidas.
- Cobertura de idiomas no documentada: solo se declaran ingles, chino y multilingue; el soporte de castellano no esta verificado.
- Requisitos de memoria poco habituales (249 GiB de RAM medidos) y almacenamiento de 357 GB, lo que excluye la mayoria de estaciones de trabajo.
- Licencia MIT en los pesos y Apache-2.0 en el runtime Vok; sin restricciones de uso comercial conocidas, pero conviene verificar los terminos del modelo base.
- El recuento de parametros del repo no esta verificado por Hugging Face, por lo que no se deben inferir tamanos ni requisitos de VRAM a partir de el.
- El rendimiento medido corresponde al repo `vok-sh`; no hay mediciones publicas propias de la version `gizai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo de referencia Vok: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok
- Motor Vok: https://github.com/vok-sh/vok
- Documentacion de formatos: https://vok.sh/docs/platform/llm-formats
- VokBench: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Paquetes y sumas SHA-256: https://vok.sh/packages
- Releases: https://github.com/vok-sh/vok/releases/latest
