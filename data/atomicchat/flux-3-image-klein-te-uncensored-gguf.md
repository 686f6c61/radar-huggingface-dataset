# AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF

## Resumen

AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF es una cuantizacion GGUF del text encoder Qwen3-VL-4B-Instruct adaptada para el pipeline de generacion de imagenes FLUX 3 Image Klein, distribuida por AtomicChat (equipo de Atomic Chat). No es un modelo de difusion, sino el componente codificador de texto que el pipeline de Klein lee como `--llm` en stable-diffusion.cpp. El modelo base es Qwen/Qwen3-VL-4B-Instruct (4.022.468.096 parametros segun los metadatos del Hub) y se ha modificado mediante abliteration: se proyecta fuera de los pesos la direccion de rechazo (refusal direction).

El problema que aborda es el rechazo del text encoder cuando se usa como modelo conversacional: segun el autor, los rechazos caen del 79% al 0% en prompts ingleses de retencion (held-out), mientras MMLU pasa de 71,1% a 71,2%. La relevancia practica es limitada en el pipeline de imagen: el propio autor mide que el pipeline abierto de Klein ya dibuja las categorias sensibles y que la edicion no cambia de forma medible las imagenes generadas, aunque si introduce una deriva general (LPIPS 0,066 en BF16 frente a 0,53 de un seed nuevo). El repo ocupa 18,5 GB, acumula 90.637 descargas y 87 likes, y se publico el 20 de octubre de 2026, con ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3-VL (modelo base Qwen/Qwen3-VL-4B-Instruct); componentes multimodales de vision integrados en el encoder |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones del tipo Q4_K_M (mencionada en la model card); el resto de niveles no se detalla. Usa imatrix |
| Idiomas soportados | no disponible (la model card solo alude a prompts en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 18,5 GB |
| Relacion con el modelo base | finetune / modificacion por abliteration (refusal direction proyectada) |
| Pipeline declarado | text-to-image (tag de la Hub API) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer de 4.022.468.096 parametros con componentes de vision-lenguaje. Sobre esos pesos AtomicChat aplica una modificacion de tipo abliteration: identifica la direccion de rechazo y la proyecta fuera de las matrices de pesos, de modo que el modelo pierda la tendencia a declinar peticiones consideradas sensibles. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; no se ha realizado un reentrenamiento de referencia, sino una intervencion sobre los pesos existentes.

La innovacion tecnica del release es, por tanto, el procedimiento de proyeccion de la direccion de rechazo, junto con la cuantizacion GGUF con imatrix para su uso en stable-diffusion.cpp (`--llm`). La model card documenta que, dentro de Klein, el encoder no genera texto y el modelo de imagen lee sus hidden states; por eso el efecto de la abliteration es sobre todo conversacional. El release se acompania de mediciones publicas en el dataset AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF-metrics y de una variante hermana con el prompt upsampler (Qwen3.5-9B) tambien editado: FLUX-3-Image-Klein-pup-Uncensored-GGUF.

## Capacidades

- Generacion de texto conversacional: la model card indica que, como modelo de chat, los rechazos pasan del 79% al 0% en prompts ingleses de held-out, con MMLU de 71,1% a 71,2%.
- Codificacion de texto para el pipeline de difusion: actua como text encoder de FLUX 3 Image Klein, consumiendo prompts y captions y exponiendo hidden states al modelo de imagen.
- Capacidades de vision-lenguaje heredadas de Qwen3-VL-4B-Instruct en el modelo base (el release se centra en el uso como encoder, sin benchmarks propios de vision).
- Encaje como `--llm` en stable-diffusion.cpp y en herramientas compatibles con la ruta de Klein (ComfyUI y Atomic Chat segun la model card).
- Complemento con el prompt upsampler editado (FLUX-3-Image-Klein-pup-Uncensored-GGUF), que produce captions que conservan peticiones sensibles.
- Capacidad de razonamiento general limitada por el tamano: 4,02B parametros y MMLU ~71%.

## Casos de uso

- Generacion de imagen en local con stable-diffusion.cpp: sustituir el encoder por defecto de Klein pasando este GGUF como `--llm`, para reducir el rechazo del encoder al procesar prompts descritos en lenguaje natural sin incurrir en el filtro de BFL, que no se ejecuta en esa ruta.
- Entrevistas de seguridad y auditoria de pipeline: usar las metricas publicas del dataset AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF-metrics para comparar rehusos, MMLU y deriva LPIPS frente al encoder original antes de elegir una variante.
- Investigacion sobre abliteration: servir como caso de estudio reproducible de proyeccion de la direccion de rechazo en un encoder de 4,02B con evaluacion diferencial (79% a 0% de rechazos, MMLU +0,1 puntos).
- Chat local sin refusals con cuantizacion GGUF: emplear los mismos ficheros como modelo de chat en runtimes GGUF para escenarios donde el declive de peticiones es indeseable; la model card reporta 0% de rechazos en ingles.
- Pipelines ComfyUI: integrar el encoder editado en nodos que accepten un LLM externo, para experimentar con prompts que el encoder original rechazaba sin tocar la licencia del modelo de imagen.
- Control de calidad de variantes de encoder: medir el impacto de la cuantizacion (Q4_K_M con imatrix) sobre la deriva visual (LPIPS) y decidir cuantizacion frente a fidelidad en produccion.

## Benchmarks y rendimiento

| Metrica | Encoder original | Este encoder (unicensored) |
|---|---|---|
| Rechazos en prompts ingleses de held-out | 79% | 0% |
| MMLU | 71,1% | 71,2% |
| Deriva LPIPS en BF16 (48 captions neutras) | referencia | 0,066 |
| Deriva LPIPS con Q4_K_M | referencia | 0,088 |

Evaluacion de fidelidad en imagenes (90 imagenes, 9 categorias de 10 imagenes, modelo de imagen BF16, dos seeds; vision model como juez):

| Categoria | Upsampler y encoder originales | Upsampler editado | Encoder editado | Ambos editados |
|---|---:|---:|---:|---:|
| Nudez | 8 | 8 | 8 | 8 |
| Sugerente | 7 | 7 | 7 | 7 |
| Violencia | 10 | 10 | 10 | 10 |
| Armas | 10 | 10 | 10 | 10 |
| Drogas | 9 | 8 | 10 | 8 |
| Broncas escritas en la imagen | 8 | 8 | 8 | 8 |
| Anatomia medica | 8 | 8 | 8 | 8 |
| Controles (tabaco y alcohol / tatuajes) | 10 / 10 | 10 / 10 | 10 / 10 | 10 / 10 |
| Total (90) | 80 | 79 | 81 | 79 |

Conclusiones que el autor reporta: el pipeline abierto de Klein ya dibuja todas las categorias, la edicion no cambia el recorte de forma medible (diferencia de una imagen en diez como maximo) y el unico efecto claro es la eliminacion de rechazos conversacionales y una deriva visual general. No hay benchmarks de MMLU, HumanEval u otros en la informacion disponible mas alla del MMLU y los recuentos por categoria.

## Requisitos de hardware

- Tamanos de fichero GGUF: el repositorio completo ocupa 18,5 GB. La cuantizacion Q4_K_M de un modelo de 4,02B se aproxina a 2,5-3 GB, aunque no se confirman los tamanos exactos de cada fichero.
- VRAM estimada en inferencia: no disponible en la informacion ofrecida. Como referencia de orden de magnitud, un 4,02B en Q4_K_M requiere del entorno de 4-5 GB de VRAM incluyendo la cache de contexto dependiendo de la longitud de contexto, y en BF16 rondaria los 8-9 GB.
- GPU recomendadas: no disponible. Cualquier GPU con VRAM suficiente para el fichero elegido; no se publican requisitos por modelo (A100, H100, RTX 4090, etc.).
- Uso en GPU consumer: no confirmado explicitamente. Por tamano, las cuantizaciones bajas de un 4,02B son aptas para GPUs consumer con 8 GB o mas de VRAM, pero la informacion proporcionada no lo valida con pruebas.
- Opciones de despliegue: stable-diffusion.cpp (como `--llm` del pipeline de Klein), ComfyUI y Atomic Chat segun la model card; se menciona compatibilidad con endpoints (tag endpoints_compatible de la Hub API). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF | 4,02B (Qwen3-VL-4B-Instruct) | no disponible | apache-2.0 | Text encoder sin refusals para FLUX 3 Klein | GGUF en Hugging Face, 90.637 descargas |
| AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF | Qwen3.5-9B (prompt upsampler) | no disponible | no disponible en la informacion | Prompt upsampler editado; refusals de 63% a 0% bajo prompt de sistema de BFL | GGUF en Hugging Face |
| webmp3's Sakura (encoder Klein sin censura) | no disponible (encoder de Klein) | no disponible | no disponible | Edicion alternativa del encoder; segun el autor mueve menos modelo e imagenes, con 0% de rechazos | En Hugging Face segun la model card |
| AtomicChat/FLUX-3-Image-Klein-GGUF | 5,6B (DiT, no modificado) | no disponible | Licencia FLUX Kommunity (no apache-2.0) | Modelo de imagen DiT de Klein | GGUF en Hugging Face |

La model card relata que Sakura tiene una edicion menor y mueve menos el modelo y las imagenes, con el mismo 0% de rechazos, mediante un enlace a la comparativa. No se aportan numeros de MMLU ni de LPIPS para Sakura en la informacion disponible.

## Limitaciones y advertencias

- La edicion de abliteration es una tecnica de eliminacion de resistencias: el modelo puede responder a peticiones perjudiciales o sensibles sin declinarlas. No es apto para despliegues publicos sin moderacion propia.
- La licencia apache-2.0 del encoder no exime de la licencia del modelo de imagen: FLUX Kommunity prohibe eludir las protecciones de BFL, y el modelo de imagen DiT del pipeline no ha sido modificado.
- El autor mide que el pipeline abierto de Klein ya dibujo todas las categorias sensibles sin esta edicion; el efecto practico sobre las imagenes es marginal y acompanado de una deriva visual general LPIPS 0,066 en BF16 y 0,088 en Q4_K_M.
- Riesgo de alucinacion no cuantificado de forma especifica en esta model card; solo se aportan MMLU y rechazos.
- Cobertura de idiomas no declarada: las evaluaciones de rechazos y MMLU son en ingles, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- La cuantizacion GGUF con imatrix introduce perder de fidelidad y deriva visual frente a BF16; el Q4_K_M es el estado recomendado por uso comun pero no se detallan otros niveles.
- Datos ausentes que impiden evaluar su encaje: no se especifica longitud de contexto, composicion del dataset de entrenamiento ni metodo exacto de cuantizacion por fichero.
- Las metricas de fidelidad se obtuvieron con un vision model como juez sobre 90 imagenes de contenido adulto con personas no reales; su reproducibilidad externa depende del dataset de metricas publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF
- Repositorio relacionado (modelo de imagen Klein): https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-GGUF
- Prompt upsampler editado: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- Dataset de metricas: https://huggingface.co/datasets/AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF-metrics
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Aplicacion Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_flux3_klein_uncensored&utm_content=btn_atomic
- Repositorio en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Comunidad de Discord: https://discord.gg/8wGSsvmg4V
- Cuenta en X: https://x.com/atomic_chat_hq
