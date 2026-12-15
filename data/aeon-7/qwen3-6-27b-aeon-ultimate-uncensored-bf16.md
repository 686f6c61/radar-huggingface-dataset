# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 es un fine-tune del modelo Qwen/Qwen3.6-27B publicado por el usuario AEON-7 en Hugging Face. Se trata de una variante "abliterated" (eliminación de mecanismos de rechazo mediante ortogonalización de pesos), orientada a usos sin filtros de contenido y con soporte para razonamiento, tool calling y visión. El modelo se distribuye en precisión BF16 y está pensado para despliegues de producción con vLLM sobre GPUs Ampere, Hopper y Blackwell.

La arquitectura subyacente es híbrida: combina atención lineal (gated deltanet / GDN) con atención clásica y componentes tipo Mamba, según las etiquetas del repositorio. El autor ha restaurado la cabeza MTP (multi-token prediction) del modelo base para habilitar decodificación especulativa en vLLM, y ofrece recetas de despliegue con DFlash y cuantización NVFP4 en modelos hermanos. El modelo base es multimodal (image-text-to-text), aunque el pipeline declarado en el repositorio es text-generation.

La ficha corresponde a una versión histórica: el propio autor indica que ha sido superada por una release posterior (Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED), por lo que esta variante se mantiene principalmente para descargas existentes y referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (gated deltanet/GDN) y componentes tipo Mamba; multimodal (image-text-to-text) |
| Parametros totales | 27B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en la receta de despliegue del autor) |
| Tipos de cuantizacion | BF16 (este repositorio); el autor publica variantes NVFP4 y FP8 en repositorios hermanos |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B y aplica una técnica de "abliteration" (eliminación de rechazos) mediante ortogonalización de los pesos que escriben en el residual stream, sin reentrenamiento posterior. La cabeza MTP (15 tensores, ~0,85 GB) se restauró sin modificar desde el modelo base, lo que permite usar decodificación especulativa con `--speculative-config` en vLLM (método `qwen3_5_mtp` o `dflash`). Según el autor, la ablación no degrada la distribución top-K de la que depende MTP: en DGX Spark se midió una longitud media aceptada de 3,3/3 y ~78% de aceptación de borradores.

La arquitectura híbrida combina capas de atención lineal con atención clásica y componentes tipo Mamba, lo que reduce el coste de atención en contextos largos. El repositorio incluye etiquetas que mencionan `fernflower-ssm-repair` y `hybrid-attention`, aunque la model card no detalla el proceso de entrenamiento ni la composición del dataset. No se indica si hubo RLHF o DPO en el fine-tune. El modelo base es multimodal, pero la model card se centra en el uso de generación de texto y tool calling.

## Capacidades

- Generación de texto conversacional y de instrucciones (chat/instruct).
- Razonamiento con modo "thinking" (etiquetas think) y parser de razonamiento `qwen3` en vLLM.
- Generación de código y tareas de programación (etiqueta `coding`).
- Tool calling y function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Capacidades multimodales de visión (image-text-to-text) heredadas del modelo base.
- Soporte multilingüe (inglés, chino y otros).
- Decodificación especulativa mediante MTP y DFlash para acelerar la inferencia.
- Compatibilidad con API compatible con OpenAI a través de vLLM.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana.
- Generación de código en producción: con tool calling y parser `qwen3_coder`, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, siempre que se acepte el riesgo de contenido sin filtrar.
- Agentes autónomos multi-paso: las etiquetas `agentic` y el soporte de function calling permiten orquestar herramientas externas en flujos de razonamiento encadenado.
- Análisis de documentos largos: la ventana de 131k tokens y la atención lineal híbrida facilitan el procesamiento de contratos, informes o bases de código extensas.
- Investigación sobre alineación y seguridad: al ser una variante "uncensored", es útil para estudiar comportamientos de modelos sin rechazo y comparar con el base.
- Despliegue en DGX Spark / Blackwell: el autor proporciona recetas con vLLM, DFlash y cuantización NVFP4 para entornos de memoria unificada.
- Fine-tuning posterior: al distribuirse en BF16 y con licencia Apache 2.0, sirve como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta métricas operativas de decodificación especulativa: longitud media aceptada de 3,3/3, ~90% de aceptación en P0 y ~78% de aceptación media de borradores en DGX Spark. No se incluyen resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (27B × 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 55,6 GB.
- GPU recomendadas: A100 (sm_80), H100 (sm_90) y Blackwell (sm_121a); el autor menciona DGX Spark / GB10 con memoria unificada.
- En consumer GPU: no cabe en BF16 en GPUs de 24 GB; requeriría cuantización (el autor publica variantes NVFP4/FP8 en repositorios hermanos).
- Opciones de despliegue: vLLM (contenedor `ghcr.io/aeon-7/aeon-vllm-ultimate:latest`), con soporte de chunked prefill, prefix caching, `--mamba-cache-dtype float32` y decodificación especulativa DFlash o MTP. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas de tokens/s; solo las métricas de aceptación de decodificación especulativa mencionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B | 131.072 tokens | Apache 2.0 | Variante abliterated del base, con MTP restaurado |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | Apache 2.0 | Modelo original con filtros de seguridad |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | no disponible | Release posterior recomendada por el autor, con cuantización NVFP4+FP8 |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" para eliminar rechazos; puede generar contenido sensible, ilegal o peligroso sin filtros, lo que supone un riesgo relevante en producción.
- Riesgo de alucinación inherente a los modelos de 27B; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- La model card indica que esta versión está superada por una release posterior (Qwen3.8), por lo que no recibirá mejoras.
- El recuento de parámetros no está verificado y el tamaño real de pesos debe inferirse del repositorio (55,6 GB en BF16).
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataformas o normativas locales.
- El modelo base es multimodal, pero la model card no detalla el soporte de visión en esta variante; conviene validarlo antes de usarlo en tareas de imagen.
- En memoria unificada (GB10), el autor advierte de que `--gpu-memory-utilization` por encima de ~0,8 provoca page thrashing.
- No se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Repositorio de despliegue: https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
- Contenedor vLLM: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Release posterior recomendada: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Recetas operador Qwen3.8: https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- Discusión sobre MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16/discussions/6
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
