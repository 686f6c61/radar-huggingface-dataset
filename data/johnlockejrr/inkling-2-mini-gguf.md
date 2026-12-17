# johnlockejrr/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una cuantizacion GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario johnlockejrr. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de vision, disenado para tareas de image-text-to-text, y esta orientado a su ejecucion en hardware AMD Loom (Strix Halo). El repositorio contiene pesos alineados con el runtime Loom, no una version generica de llama.cpp.

El paquete incluye tres artefactos principales: un checkpoint de texto MoE en cuantizacion UD-Q4_K_XL de aproximadamente 16,4 GiB, un drafter DFlash en Q8_0 de unos 384 MiB para decodificacion especulativa, y un proyector de vision compartido en F16 de unos 610 MiB. Los metadatos del Hub indican 26.070.390.272 parametros totales en los pesos completos del modelo base, y el repositorio ocupa 18,7 GB.

Su relevancia radica en que ofrece una via funcional para ejecutar la vision de Inkling-2-Mini en Loom, ya que, segun el autor, la ruta de injerto de vision del checkpoint oficial no estaba lista para produccion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidad de vision (image-text-to-text) |
| Parametros totales | 26.070.390.272 (pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (texto MoE), Q8_0 (drafter DFlash), F16 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con un modulo de vision acoplado mediante un proyector multimodal, segun los tags del repositorio (moe, vision, image-text-to-text). El paquete GGUF separa el checkpoint de texto MoE, el proyector de vision en F16 y un drafter DFlash en Q8_0 que habilita decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el proceso de reconstruccion: el autor convirtio el checkpoint oficial con convert_hf_to_gguf.py de Strix, aplico un layout UD compatible con las expectativas de Loom y alineo nombres y disposicion de tensores para que la plantilla de vision de Inkling funcione correctamente. El repositorio incluye tambien un config.json copiado del upstream para compatibilidad de metadatos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el proyector de vision F16.
- Razonamiento multimodal basico a partir de la arquitectura MoE del modelo base.
- Decodificacion especulativa mediante el drafter DFlash incluido en el repositorio.
- Ejecucion en el runtime Loom sobre AMD Strix Halo (amdgpu).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, codigo, matematicas ni otros idiomas distintos del ingles.

## Casos de uso

- Descripcion de imagenes en local sobre Strix Halo: el modelo puede recibir una imagen y una pregunta en ingles y generar una descripcion textual, aprovechando el proyector de vision F16 y el checkpoint de texto MoE en Q4_K_XL.
- Asistentes conversacionales multimodales en dispositivos AMD: al ejecutarse con loom-serve sobre amdgpu, permite integrar un chatbot que acepte imagenes y texto sin depender de la nube.
- Prototipado de pipelines image-text-to-text: util para desarrolladores que quieran validar flujos de vision-lenguaje en hardware consumer AMD antes de escalar a modelos mayores.
- Evaluacion de cuantizaciones MoE: el paquete sirve como referencia de una cuantizacion UD-Q4_K_XL alineada con Loom, util para comparar calidad y velocidad frente a otras cuantizaciones.
- Aceleracion mediante decodificacion especulativa: el drafter DFlash Q8_0 permite reducir la latencia en generacion autoregresiva, adecuado para aplicaciones interactivas.
- Investigacion sobre injertos de vision en GGUF: el repositorio documenta una ruta de reconstruccion reproducible desde el checkpoint oficial, util para quienes estudien la portabilidad de modelos multimodales a runtimes alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,4 GiB para el checkpoint de texto Q4_K_XL, unos 384 MiB para el drafter DFlash y unos 610 MiB para el proyector de vision; en total, en torno a 17,4 GiB de pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: el autor indica explicitamente AMD Strix Halo (amdgpu) como plataforma objetivo; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en equipos con al menos 24 GB de memoria unificada o VRAM, como Strix Halo; en GPUs consumer con 16 GB o menos no cabria con esta cuantizacion.
- Opciones de despliegue: runtime Loom (hrx-loom >= 0.3.0) mediante loom-fetch y loom-serve con --device=amdgpu:// y --pool_backing=fixed; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GGUF (esta ficha) | 26,07 B totales | no disponible | Apache 2.0 | GGUF (Q4_K_XL, Q8_0, F16) | Hugging Face, runtime Loom |
| thinkingmachines/Inkling-2-Mini | 26,07 B totales | no disponible | no disponible | safetensors (upstream) | Hugging Face |
| Unsloth Inkling GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face (mencionado por el autor) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que la calidad real de la cuantizacion Q4_K_XL frente al modelo base no esta cuantificada.
- El repositorio esta disenado especificamente para el runtime Loom sobre AMD Strix Halo; su uso en otras plataformas o runtimes no esta garantizado.
- El autor advierte de que la ruta de injerto de vision del checkpoint oficial no estaba lista para produccion, lo que implica que este paquete es una reconstruccion no oficial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no evaluado en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (thinkingmachines) y conviene verificar las condiciones del upstream.
- El config.json se copia del upstream solo para compatibilidad de metadatos; no describe la configuracion real del paquete GGUF.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/johnlockejrr/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Loom companion: https://huggingface.co/johnlockejrr/Inkling-2-Mini-vision-loom
- Apoyo al autor: https://ko-fi.com/johnlockejrr
