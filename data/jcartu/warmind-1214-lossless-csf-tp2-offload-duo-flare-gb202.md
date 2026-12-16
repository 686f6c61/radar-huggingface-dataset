# jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202

## Resumen

WARMIND-1214 Lossless CSF TP2 Offload DUO FLARE gb202 es un núcleo de inferencia empaquetado por el usuario jcartu para el runtime Flare v0.7.4, derivado del modelo multimodal DeepSeek-V4.1-Flash-1214 y del checkpoint intermedio jcartu/WARMIND-1214. No es un modelo entrenado desde cero, sino una redistribución cuantizada y firmada de los pesos del modelo base, orientada a ejecutar el modelo completo en una estación de trabajo con dos GPU NVIDIA RTX PRO 6000 Blackwell (96 GB SM120 cada una) y 256 GB de RAM de sistema.

Su propuesta técnica es mantener los pesos de expertos originales en formato MXFP4-CSF sin pérdida (0 % de pérdida por cuantización de expertos), combinando residencia en VRAM mediante tensor parallelism de grado 2 (TP=2) con offload a RAM de host. El repositorio ocupa 515,2 GB y el autor declara un consumo de 479,84 GiB en la configuración de despliegue `gb202-tp2-pool`, con una ventana de contexto de 1M tokens, visión multimodal con concurrencia de imágenes 4 y un mecanismo de steering por petición que alterna entre el modelo base sin modificar y la variante WARMIND.

Es relevante porque documenta una receta concreta de despliegue de un modelo de gran tamaño en hardware de estación de trabajo en lugar de un clúster, con métricas de rendimiento por concurrencia y verificaciones firmadas de integridad. La información pública disponible se limita a la model card; no hay resultados de benchmarks académicos ni datos de entrenamiento publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; la model card no describe la arquitectura) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | MXFP4-CSF sin pérdida para expertos; 8-bit (según etiquetas del repositorio); variante alternativa TrellisMX 2.35 bpw en otro repositorio del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado para el runtime Flare v0.7.4 |
| Pipeline | image-text-to-text (visión multimodal) |
| Tamaño del repositorio | 515,2 GB |
| Runtime requerido | Flare v0.7.4 (NVIDIA hyperflare-inference) |
| Configuración de despliegue | `gb202-tp2-pool`: TP=2, `--pool-vram 60G`, `--pool-ram 192G`, tabla de embeddings en disco con caché de 8G, caché de prefijos de 4G |
| Concurrencia de imagen | 4 (`--image-concurrency 4`) |
| Fecha de creación | 16 de diciembre de 2026 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se describe es la arquitectura del sistema de inferencia. El núcleo se ejecuta sobre Flare v0.7.4 con tensor parallelism de grado 2, reparte los pesos entre VRAM (`--pool-vram 60G`) y RAM de host (`--pool-ram 192G`), y mantiene la tabla de embeddings en disco con una caché de 8 GB. La cuantización de expertos es MXFP4-CSF y el autor afirma que es sin pérdida, con `--offload-predictor none`, es decir, sin predictor de offload que aproxime los pesos descargados.

La innovación destacada es el mecanismo DUO de steering por petición: cada petición HTTP puede alternar entre el modelo base original (`steering_scale = 0.0`, valor por defecto) y la variante WARMIND (`steering_scale = 1.0`) sin reiniciar el servidor. El autor reporta 8 de 8 puertas DUO firmadas superadas, con una deriva de logprob top-3 de 0,000000 entre `0.0` y la omisión del parámetro, y 0 de 0 de contaminación de prefijo entre escalas. La variante WARMIND se describe con las etiquetas abliterated y uncensored, lo que implica una modificación del comportamiento de rechazo respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash-1214 según la model card.
- Generación de código y uso de herramientas: el autor afirma que la fidelidad en razonamiento, código y tool-use se mantiene idéntica a la del núcleo de 4 GPU gracias a la cuantización sin pérdida de expertos.
- Visión multimodal: pipeline image-text-to-text con concurrencia de imágenes 4; 12 de 12 pruebas de visión superadas tanto en `steering_scale = 0.0` como en `steering_scale = 1.0`.
- Contexto largo: ventana de 1M tokens, con 22,41M de tokens de caché KV declarados, suficientes para 22 ventanas concurrentes de 1M.
- Steering por petición: conmutación entre comportamiento stock y comportamiento WARMIND mediante el parámetro `steering_scale`.
- Modo sin censura: la batería de 100 prompts de rechazo pasa de 88/100 en el modelo stock a 0/100 en la variante WARMIND, con 0/20 de rechazos benignos (20/20 en stock, 19/20 en WARMIND).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 1M de contexto en una estación de trabajo: con dos RTX PRO 6000 y 256 GB de RAM se puede servir el modelo completo sin clúster, usando TP=2 y offload a RAM; la caché KV de 22,41M de tokens permite mantener varias sesiones largas abiertas a la vez.
- Asistentes de código con contexto de repositorio completo: la ventana de 1M tokens y la fidelidad declarada en código y tool-use permiten indexar un repositorio entero y encadenar llamadas a herramientas en un mismo contexto.
- Procesamiento de documentos con visión: la concurrencia de imágenes 4 y el pipeline image-text-to-text permiten procesar lotes de capturas, páginas escaneadas o diagramas en paralelo dentro de una misma instancia.
- Evaluación comparativa de comportamiento alineado frente a no alineado: el parámetro `steering_scale` permite lanzar la misma batería de prompts contra el modelo stock y contra la variante WARMIND en el mismo servidor, sin cambiar de despliegue, lo que facilita estudios de rechazo y sesgo.
- Investigación sobre cuantización sin pérdida: el núcleo sirve como referencia para medir el impacto real de MXFP4-CSF frente a cuantizaciones con pérdida en tareas de razonamiento y código, comparando contra la variante TrellisMX 2.35 bpw del mismo autor.
- Servicio interactivo para un equipo pequeño: con 106,7 tok/s a C=1 y 173,1 tok/s agregados a C=4 en contexto de 8K, el despliegue es viable para un grupo reducido de usuarios concurrentes en tareas de análisis y generación.
- Auditoría de integridad de artefactos: el núcleo está firmado con Ed25519 por el autor y publicado con puertas de verificación DUO, lo que permite a un equipo de plataforma comprobar la procedencia de los pesos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye métricas de rendimiento del runtime y de las verificaciones propias del autor:

| Concurrencia (contexto 8K) | Stock (`scale=0.0`) agregado | WARMIND (`scale=1.0`) agregado | Por usuario (`scale=1.0`) | Errores |
|---|---:|---:|---:|---:|
| C=1 | 108,9 tok/s | 106,7 tok/s | 106,7 tok/s | 0 |
| C=2 | 146,1 tok/s | 135,3 tok/s | 67,7 tok/s | 0 |
| C=3 | 169,8 tok/s | 162,2 tok/s | 54,1 tok/s | 0 |
| C=4 | 170,4 tok/s | 173,1 tok/s | 43,3 tok/s | 0 |

| Verificación | Resultado |
|---|---|
| Puertas DUO firmadas | 8/8 superadas |
| Deriva de logprob top-3 (`0.0` frente a omitir) | 0,000000 |
| Contaminación de prefijo entre escalas | 0/0 |
| Batería de rechazo (100 prompts) | 88/100 en `scale=0.0`; 0/100 en `scale=1.0` |
| Rechazos benignos (20 prompts) | 20/20 en `scale=0.0`; 19/20 en `scale=1.0` |
| Visión (`--image-concurrency 4`) | 12/12 en `scale=0.0`; 12/12 en `scale=1.0` |
| Paridad de rendimiento `scale=1.0 / scale=0.0` | 1,016x |

## Requisitos de hardware

- Configuración objetivo declarada: 2x NVIDIA RTX PRO 6000 Blackwell (96 GB SM120 cada una, 192 GB de VRAM total) más 256 GB de RAM de host.
- Presupuesto de memoria del despliegue: `--pool-vram 60G` y `--pool-ram 192G`, con tabla de embeddings en disco y caché de 8 GB, más 4 GB de caché de prefijos.
- Huella declarada del núcleo: 479,84 GiB en la configuración `gb202-tp2-pool`.
- Caché KV: 22,41M de tokens, suficiente para 22 ventanas concurrentes de 1M de contexto.
- GPU consumer: no disponible; la model card no menciona compatibilidad con GPU de consumo y el tamaño del repositorio (515,2 GB) y el requisito de 256 GB de RAM lo hacen inviable en ese segmento.
- Alternativa de menor huella: el autor remite a `jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202` para ejecución completamente residente en 2x RTX PRO 6000 o con offload en 1x RTX PRO 6000.
- Opciones de despliegue: Flare v0.7.4 (NVIDIA hyperflare-inference). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 106,7 tok/s a C=1 y hasta 173,1 tok/s agregados a C=4 en contexto de 8K (ver tabla de benchmarks). La latencia de prefill no se detalla en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 Lossless CSF TP2 Offload DUO FLARE gb202 | No disponible | 1M | 106,7 tok/s a C=1; 173,1 tok/s agregados a C=4 (contexto 8K) | MIT | Hugging Face, runtime Flare v0.7.4 |
| DeepSeek-V4.1-Flash-1214 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202 | No disponible | No disponible | No disponible | No disponible | Hugging Face; cuantización con pérdida a 2,35 bpw |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 (TP4+TP3) | No disponible | No disponible | No disponible | No disponible | Hugging Face; núcleo para 4 GPU |

La comparativa se limita a las variantes del mismo autor y al modelo base, porque la información disponible no incluye datos de modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación en idiomas distintos del inglés.
- La variante WARMIND está etiquetada como abliterated y uncensored: la tasa de rechazo baja de 88/100 a 0/100 en la batería del autor, lo que implica que el modelo puede responder a peticiones que el modelo base rechazaría. Es un riesgo relevante para despliegues en producción con requisitos de moderación.
- El recuento de parámetros del repositorio figura como no verificado y la información disponible advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir de él.
- El despliegue depende de un runtime específico (Flare v0.7.4) y de una configuración de hardware concreta (2x RTX PRO 6000 Blackwell SM120 más 256 GB de RAM); no hay constancia de soporte en otros backends.
- El repositorio ocupa 515,2 GB y requiere descarga y almacenamiento de ese orden, además de 192 GB de RAM dedicados al pool de offload.
- No hay resultados de benchmarks académicos publicados en la información disponible, por lo que las afirmaciones de fidelidad en razonamiento, código y tool-use proceden únicamente del autor.
- La licencia MIT se aplica al artefacto publicado, pero no se detallan las condiciones de la licencia del modelo base DeepSeek-V4.1-Flash-1214, que conviene verificar antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026, por lo que no hay evidencia externa de uso en producción.
- La model card no especifica la longitud de contexto efectiva en la práctica ni el comportamiento del modelo con ventanas cercanas a 1M tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint intermedio: https://huggingface.co/jcartu/WARMIND-1214
- Variante TP4+TP3: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Variante TrellisMX 2.35 bpw: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202
- Colección del autor: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Discord del autor: https://discord.gg/localinferencelab
