# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1

## Resumen

ChatR Labs Uncensored Omni LoRA v0.1 es un adaptador LoRA de rango 128 entrenado sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de difusion para generacion de imagenes desarrollado por Qwen (Alibaba). Lo publica chatrlabs, un laboratorio independiente que ofrece este adaptador como complemento del modelo base, no como sustituto: los pesos descargables son unicamente los del LoRA (671 MB en BF16), y el transformer, el text encoder, el procesador y el VAE deben descargarse por separado del repositorio original de Qwen.

El adaptador resuelve dos flujos con un solo fichero: generacion texto-a-imagen y edicion de imagenes mediante instrucciones en lenguaje natural, aceptando de una a tres imagenes de referencia en el flujo de edicion. Su caracteristica distintiva es que se presenta como "uncensored", es decir, sin el filtrado de contenido que suele aplicarse en los modelos de imagen comerciales, lo que lo hace relevante para investigadores que necesitan evaluar el comportamiento del modelo base sin restricciones de alineacion, y para desarrolladores que trabajan en dominios creativos donde los filtros estandar bloquean contenido legitimo (arte figurativo, anatomia, etc.).

El ecosistema alrededor del adaptador incluye LoRAs Turbo complementarios de 8 y 4 pasos con CFG 1.0, que reducen el coste de inferencia aproximadamente 6-7x frente a los 35 pasos con CFG 5.0 recomendados por defecto. El repositorio acumula mas de 100.000 descargas y 165 likes, con actualizaciones frecuentes entre octubre y diciembre de 2026, incluida la publicacion de una tabla comparativa (leaderboard) y de la metodologia de benchmark empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Qwen-Image-2.1; rango 128 |
| Parametros totales | No disponible (el adaptador pesa 671 MB en BF16; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 y FP32 para los LoRA; builds cuantizados del modelo fusionado en GGUF, FP8, INT8, NVFP4 y NF4 en el repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized |
| Idiomas soportados | No disponible (las instrucciones de edicion se expresan en lenguaje natural; no se especifica lista de idiomas) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (claves Diffusers/PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 que se aplica sobre el transformer del modelo de difusion Qwen-Image-2.1. No modifica la arquitectura del modelo base: se carga como adaptador PEFT junto con el pipeline `QwenImage21Pipeline` de Diffusers. El checkpoint publicado corresponde al paso 32.000 de entrenamiento (actualizacion del 15 de octubre de 2026); el autor tambien publico resultados de benchmark para los pasos 32.000 y 90.000, lo que sugiere que el entrenamiento continuo mas alla de ese punto. No se detalla en la informacion disponible el volumen de datos de entrenamiento, su composicion ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion).

La innovacion practica mas relevante es la separacion entre el LoRA principal y los LoRAs Turbo: el adaptador v0.1 funciona con 35 pasos y CFG 5.0, mientras que los Turbo LoRA de 8 y 4 pasos, usados conjuntamente con el v0.1, permiten generar con CFG 1.0 y reducen el numero de evaluaciones del modelo. El autor cifra la aceleracion en aproximadamente 6-7x para el modo de 8 pasos. El adaptador esta entrenado especificamente para Qwen-Image-2.1 y no es compatible con Qwen-Image, Qwen-Image-2512 ni Qwen-Image-Edit-2511, que tienen arquitecturas distintas.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion de aproximadamente 1 megapixel (por ejemplo, 1024x1024).
- Edicion de imagenes mediante instrucciones en lenguaje natural, aceptando de una a tres imagenes de referencia.
- Generacion de poses (etiqueta "pose-generation" en el repositorio).
- Modo "uncensored": sin el filtrado de contenido habitual en modelos de imagen comerciales.
- Generacion en pocos pasos mediante los LoRAs Turbo complementarios (8 o 4 pasos, CFG 1.0).
- Compatibilidad con el pipeline `QwenImage21Pipeline` de Diffusers y con PEFT/Accelerate.
- Builds cuantizados del modelo fusionado para despliegue en hardware con menos VRAM (GGUF, FP8, INT8, NVFP4, NF4).
- No se documentan capacidades de tool calling, agentes, vision comprensiva ni audio (es un modelo generativo de imagen, no un modelo multimodal de lenguaje).

## Casos de uso

- **Generacion de arte conceptual sin filtros**: estudios de diseno y equipos creativos pueden generar referencias visuales de tematica adulta, anatomica o violenta que los modelos comerciales rechazan por politicas de contenido; el adaptador esta pensado precisamente para ese nicho.
- **Edicion iterativa de imagenes en produccion**: con una a tres imagenes de referencia y una instruccion en lenguaje natural, el modelo permite modificar composiciones existentes (cambiar vestuario, iluminacion, fondo) sin reentrenar ni usar mascaras manuales, lo que agiliza pipelines de retoque.
- **Investigacion sobre alineacion y seguridad en modelos generativos**: el modo "uncensored" permite comparar el comportamiento del modelo base con y sin filtrado, util para estudiar sesgos, riesgos y eficacia de mecanismos de moderacion.
- **Generacion de poses para animacion y videojuegos**: la etiqueta "pose-generation" indica soporte para producir poses de personajes, aplicable a pipelines de rigging, storyboards o referencia para animadores.
- **Prototipado rapido con LoRA Turbo**: gracias a los modos de 8 y 4 pasos con CFG 1.0, se puede integrar en herramientas interactivas donde la latencia importa, generando borradores rapidos y refinando despues con los 35 pasos del LoRA principal.
- **Despliegue en hardware modesto mediante cuantizacion**: los builds GGUF, FP8, INT8, NVFP4 y NF4 del repositorio Quantized permiten ejecutar el modelo fusionado en GPUs de consumo, ampliando el acceso a equipos sin A100/H100.
- **Generacion de datasets sinteticos de imagen**: util para aumentar datasets de entrenamiento en dominios donde los datos reales son escasos o sensibles, con la salvedad de revisar la licencia qwen-research antes de usarlos comercialmente.

## Benchmarks y rendimiento

El autor publico una tabla comparativa (LEADERBOARD.md) y una descripcion del metodo (BENCHMARK_METHOD.md) el 2 de diciembre de 2026, con resultados para los pasos 32.000 y 90.000 y para los modos Turbo de 8 y 4 pasos. Sin embargo, los valores numericos concretos no se incluyen en la informacion proporcionada; solo se confirma la existencia de dichos benchmarks y la comparacion con otros modelos abiertos que realizan tanto text-to-image como edicion de imagen.

| Benchmark | Resultado |
|---|---|
| Comparativa general (leaderboard del autor) | Publicada el 2026-12-02; cifras no disponibles en la informacion proporcionada |
| Metodologia de benchmark | Publicada en BENCHMARK_METHOD.md; contenido no disponible |
| Pasos 32.000 y 90.000 | Resultados publicados el 2026-11-13; cifras no disponibles |
| Turbo 8 pasos | Resultados publicados el 2026-11-20; cifras no disponibles |
| Turbo 4 pasos | Resultados publicados el 2026-12-01; cifras no disponibles |

No se han publicado en la informacion disponible cifras de MMLU, HumanEval, GSM8K ni de benchmarks de imagen estandar (FID, CLIP score, etc.) con valores numericos.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; depende del modelo base Qwen-Image-2.1 (no cuantizado) mas el LoRA de 671 MB. El adaptador en si anade un coste minimo sobre el modelo base.
- **GPUs recomendadas**: no se especifican en la informacion proporcionada. El autor menciona PyTorch 2.11.0 con CUDA 12.8 como entorno de despliegue del Playground.
- **GPU de consumo**: los builds cuantizados (GGUF, FP8, INT8, NVFP4, NF4) del repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized estan pensados para reducir requisitos y permitir despliegue en GPUs de consumo, aunque no se detalla que modelos concretos caben.
- **Opciones de despliegue**: Diffusers con `QwenImage21Pipeline` (via principal documentada), PEFT y Accelerate; builds GGUF para llama.cpp y variantes cuantizadas para otros runtimes.
- **Latencia y throughput**: el autor cifra la aceleracion de los Turbo LoRA en aproximadamente 6-7x frente a 35 pasos con CFG 5.0 (modo de 8 pasos). No se publican latencias absolutas ni throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ChatR Labs Uncensored Omni LoRA v0.1 | LoRA sobre difusion | Rango 128, 671 MB | No aplica | qwen-research | Text-to-image y edicion con un solo adaptador; modo uncensored |
| Qwen/Qwen-Image-2.1 (base) | Difusion | No disponible | No aplica | qwen-research | Modelo base sin el adaptador; filtrado estandar de Qwen |
| Qwen-Image-Edit-2511 | Difusion (edicion) | No disponible | No aplica | No disponible | Arquitectura distinta, incompatible como base del LoRA |
| Qwen-Image / Qwen-Image-2512 | Difusion | No disponible | No aplica | No disponible | Arquitecturas anteriores, incompatibles con este adaptador |

La comparativa con otros modelos abiertos que realizan text-to-image y edicion de imagen esta publicada por el autor en LEADERBOARD.md, pero las cifras y los modelos incluidos no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- **Contenido sin filtrar**: el calificativo "uncensored" implica ausencia de filtrado de contenido; puede generar material adulto, violento o potencialmente ilegal segun jurisdiccion. Requiere moderacion propia en cualquier despliegue publico.
- **Licencia qwen-research**: la licencia esta etiquetada como "other" y vinculada a qwen-research; no se detallan en la informacion disponible las condiciones exactas para uso comercial. Es imprescindible revisar el fichero LICENSE antes de cualquier uso en produccion.
- **Dependencia estricta del modelo base**: solo funciona con Qwen/Qwen-Image-2.1; no es compatible con Qwen-Image, Qwen-Image-2512 ni Qwen-Image-Edit-2511.
- **Configuracion sensible**: con el pipeline de Diffusers, un prompt negativo vacio u omitido desactiva el true CFG aunque `true_cfg_scale` sea mayor que 1; el autor recomienda usar un espacio simple como prompt negativo.
- **Riesgo de alucinacion visual**: como todo modelo de difusion, puede producir anatomias incorrectas, texto ilegible en la imagen y detalles incoherentes con el prompt; no se documentan tasas de error.
- **Idiomas no especificados**: no se detalla que idiomas entiende para las instrucciones de edicion; el soporte multilingue no esta garantizado.
- **Version experimental**: se trata de la version v0.1, con actualizaciones frecuentes del checkpoint; la API y el comportamiento pueden cambiar entre versiones.
- **Sin datos de benchmarks en la informacion disponible**: las cifras del leaderboard del autor no se incluyen, por lo que no es posible verificar el rendimiento relativo frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de builds cuantizados: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Playground: https://thechatr.ai/playground/
- Descarga del LoRA BF16: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-lora-v0.1-bf16.safetensors
- Descarga del Turbo LoRA 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Descarga del Turbo LoRA 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-4step-fp32.safetensors
- Leaderboard: LEADERBOARD.md (en el repositorio del modelo)
- Metodologia de benchmark: BENCHMARK_METHOD.md (en el repositorio del modelo)
- Script de inferencia: inference.py (en el repositorio del modelo)
