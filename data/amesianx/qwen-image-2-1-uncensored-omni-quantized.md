# amesianx/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

`amesianx/Qwen-Image-2.1-Uncensored-Omni-Quantized` es un paquete de pesos cuantizados derivado de `Qwen/Qwen-Image-2.1`, un modelo de difusion texto-a-imagen con capacidad de edicion de imagenes. La publicacion corresponde a una cuenta de terceros (amesianx) que redistribuye el trabajo de ChatR Labs: un adaptador LoRA de rango 128 ("Omni") fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado. El repositorio contiene unicamente los pesos del transformer cuantizados; el codificador de texto, el procesador y el VAE no se incluyen y deben tomarse del repositorio base.

El interes practico esta en el empaquetado: ofrece multiples formatos y niveles de cuantizacion (GGUF desde BF16 hasta Q4_0, FP8, INT8 ConvRot, NVFP4 para ComfyUI; FP8 con torchao, NF4 e INT8 con bitsandbytes para Diffusers) con el objetivo de reducir requisitos de VRAM frente al BF16 completo. La version v0.2 se centra, segun la model card, en mejorar la anatomia y la adherencia a palabras clave del prompt.

Es relevante ahora porque existe un ecosistema activo de cuantizacion y LoRAs "turbo" (4 y 8 pasos, CFG 1.0) que aceleran la inferencia, y porque el autor ha publicado codigo de evaluacion y un estandar de benchmark. El modelo es una variante "uncensored" (abatimiento de rechazo y filtros de contenido), lo que condiciona su uso a investigacion y requiere evaluacion propia de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen; pesos del transformer con LoRA fusionado) |
| Parametros totales | no disponible (el recuento publicado no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 a Q4_0), FP8, INT8 ConvRot, NVFP4 (ComfyUI); FP8 torchao, NF4, INT8 bitsandbytes (Diffusers) |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (licencia "other") |
| Formato de pesos | safetensors y GGUF |

Datos adicionales del repositorio: tamano total de 187.0 GB, pipeline `text-to-image`, libreria `diffusers`, modelo base `Qwen/Qwen-Image-2.1`, creado el 2026-12-31.

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna del modelo base en la informacion proporcionada. La model card describe que este repositorio parte de un adaptador LoRA de rango 128 ("Omni") fusionado sobre `Qwen/Qwen-Image-2.1` a fuerza de LoRA 1.0, y que el resultado se cuantiza despues. Se indican dos generaciones: v0.1 en la raiz del repositorio y Omni v0.2 en la subcarpeta `omni_v0.2`, esta ultima con 13 builds fusionados y cuantizados, orientada a una anatomia mas natural y a un seguimiento mas fiel de las palabras clave del prompt.

No consta el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se detalla una mejora de inferencia: LoRAs "turbo" de 8 y 4 pasos con CFG 1.0, que segun el autor son aproximadamente 6-7 veces mas rapidos que la configuracion estandar de 35 pasos con CFG 5.0. Tambien se publican resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, y una evaluacion propia que cubre General SFW, GEdit-Bench (edicion) y puntuaciones de identidad.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes (image-editing), con flujos especificos de ComfyUI para 35 pasos y para los modos turbo.
- Ejecucion en 8 o 4 pasos mediante LoRA turbo adicional y CFG 1.0.
- Compatibilidad con ComfyUI (workflows incluidos) y con la libreria Diffusers.
- Variante con filtros de contenido atenuados ("uncensored"), orientada a investigacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, razonamiento, vision o audio: no disponible (es un modelo de difusion, no un LLM).

## Casos de uso

- Prototipado rapido de imagenes en local: las builds GGUF Q4_0 y FP8 reducen la huella de memoria frente al BF16, lo que permite probar el modelo en equipos con VRAM limitada usando ComfyUI.
- Iteracion creativa con edicion de imagenes: los flujos de image-editing permiten modificar una imagen existente manteniendo la identidad del sujeto, con una puntuacion de identidad evaluada por el autor.
- Generacion de alta velocidad en produccion interna: con el LoRA turbo de 8 pasos y CFG 1.0 se obtiene una aceleracion estimada de 6-7x frente a 35 pasos, adecuada para previsualizaciones y variantes masivas.
- Investigacion sobre cuantizacion: el repositorio agrupa FP8, INT8, NVFP4, NF4 y varios niveles GGUF del mismo modelo, lo que permite comparar perdida de calidad frente a ahorro de memoria con la misma semilla y prompt.
- Evaluacion reproducible de modelos de edicion: el codigo abierto en `github.com/chatrlabs/omni-eval` y el estandar publicado permiten ejecutar los mismos jueces sobre prompts propios y contrastar con otros modelos abiertos.
- Redaccion y expansion de prompts con modelos auxiliares: el autor recomienda acompanar el modelo con sus builds GGUF de LLM (Qwen4-35B-A3B, Muse-Glimmer-1.5-30B) para generar o ampliar prompts antes de la difusion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona la existencia de resultados para los pasos de entrenamiento 32.000 y 90.000, una tabla de comparacion con otros modelos abiertos de texto-a-imagen y edicion (`LEADERBOARD.md`), una descripcion del metodo (`BENCHMARK_METHOD.md`) y un estandar reproducible, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra concreta. El repositorio ocupa 187.0 GB, pero ese tamano agrega todas las builds (varios formatos y niveles de cuantizacion), por lo que no representa la memoria de inferencia de una sola.
- La cuantizacion a Q4_0, FP8, NVFP4 y NF4 esta pensada para reducir la VRAM necesaria, pero no se publican cifras de consumo por build.
- GPU recomendadas: no disponibles. No se indica soporte ni rendimiento en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible. El autor solo menciona, para los LLM auxiliares, requisitos de 24 GB de VRAM o 16 GB con offload; no aplica a este modelo de difusion.
- Opciones de despliegue: ComfyUI (workflows incluidos, con builds GGUF, FP8, INT8 ConvRot y NVFP4) y Diffusers (FP8 con torchao, NF4 e INT8 con bitsandbytes, ademas de una carpeta BF16).
- Latencia y throughput: el unico dato relativo es que 8 pasos con CFG 1.0 son aproximadamente 6-7 veces mas rapidos que 35 pasos con CFG 5.0. No hay tiempos absolutos ni imagenes por segundo.
- Nota importante: los pesos del transformer son parciales; hay que descargar el codificador de texto, el procesador y el VAE desde `Qwen/Qwen-Image-2.1`, lo que suma memoria y disco adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amesianx/Qwen-Image-2.1-Uncensored-Omni-Quantized | no disponible | no disponible | sin cifras publicadas | qwen-research | Hugging Face (repo de terceros) |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 (adaptador) | no disponible (LoRA rango 128) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de parametros, contexto ni resultados cuantitativos de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica. Las diferencias verificables son de formato y empaquetado: este repositorio entrega pesos fusionados y cuantizados, mientras que el repositorio de LoRA entrega el adaptador sin fusionar.

## Limitaciones y advertencias

- Licencia `qwen-research` (etiquetada como "other"): conviene revisar los terminos antes de cualquier uso comercial; el modelo base es de Qwen y la licencia de investigacion suele restringir el uso comercial.
- Repositorio de terceros: el publicador es amesianx, no ChatR Labs ni Qwen. Los enlaces de la model card apuntan a repositorios de `chatrlabs`, lo que sugiere una redistribucion; verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- Modelo "uncensored": el abatimiento de rechazo elimina filtros de contenido, con el consiguiente riesgo de generar material inapropiado, ilegal o danino. Es imprescindible anadir filtrado y moderacion propios en cualquier despliegue.
- Pesos incompletos: no incluye codificador de texto, procesador ni VAE. Un uso erroneo de esos componentes con los pesos cuantizados puede degradar la calidad o provocar fallos.
- Cuantizacion: las builds de baja precision (Q4_0, NF4, INT8) introducen perdida de calidad no cuantificada en la informacion disponible; no hay tablas publicadas que comparen fidelidad por nivel.
- Sesgos: no hay informacion sobre sesgos demograficos, culturales o esteticos; los modelos texto-a-imagen suelen reproducir sesgos del dataset de entrenamiento.
- Alucinacion visual y anatomia: el propio autor reconoce que la v0.2 se centra en "anatomia mas natural", lo que implica que versiones anteriores presentaban artefactos anatomicos. No hay metricas de tasa de fallo.
- Idiomas: no se especifican idiomas soportados para el prompt; el rendimiento fuera del ingles o del chino no esta documentado.
- Sin cifras de rendimiento: no hay benchmarks numericos disponibles, por lo que no se puede validar la afirmacion de calidad frente a otros modelos.
- Repositorio recien creado (2026-12-31) con 0 descargas y 0 likes: sin evidencia de comunidad ni de validacion independiente.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amesianx/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de ChatR Labs (mismo modelo, subcarpeta v0.2): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio del adaptador LoRA: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- LoRA turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Playground: https://thechatr.ai/playground
- Sitio del patrocinador: https://thechatr.ai
- LLM auxiliar Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- LLM auxiliar Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
