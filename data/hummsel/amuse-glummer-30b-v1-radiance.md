# hummsel/amuse-glummer-30b-v1-radiance

## Resumen
Amuse Glummer 30B v1 Radiance es un paquete de cuantizacion publicado por el usuario hummsel que empaqueta el finetune TheDrummer/Amuse-Glimmer-30B-v1 (a su vez derivado de meta-models/Muse-Glimmer-1.5-30B) en dos contenedores autocontenidos del formato RAD2, propios del runtime Radiance. El modelo esta orientado a roleplay y conversacion multimodal image-text-to-text, e incorpora torre de vision y un drafter especulativo DFlash2 de 5 capas con tamano de bloque 16.

La relevancia practica del repositorio no reside en una arquitectura nueva, sino en ofrecer dos niveles de cuantizacion (IQ4R-V4 e IQ8R) listos para servir con el runtime Radiance, con contexto declarado de 1.048.576 tokens y un vocabulario de 202.048 tokens. El contenedor IQ4R ocupa 21,90 GiB de pesos y, segun medicion local del autor, cabe en una GPU de 24 GB con contexto BF16 de 65k y `max-num-seqs: 2`; el IQ8R ocupa 34,03 GiB y el ejemplo de despliegue usa dos tarjetas con `tp: 2`.

El repositorio no publica licencia propia ni idiomas soportados, y no incluye evaluaciones de calidad: los unicos datos numericos de rendimiento son mediciones locales de throughput (token/s) sobre un prompt de roleplay de aproximadamente 10k de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` / `MuseGlimmerForConditionalGeneration` (52 capas de texto, 50 capas de vision) |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens declarados en entrenamiento; configuracion medida a 65k BF16 |
| Tipos de cuantizacion | IQ4R-V4 (trunk y drafter) e IQ8R (trunk IQ8R, cabeza de salida int8, cabeza de borrador U2 DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el finetune Amuse; Apache 2.0 para la base Muse y el asistente DFlash2; Apache 2.0 para Radiance |
| Formato de pesos | RAD2 (little-endian), contenedores `.rad` autocontenidos; no compatible directamente con llama.cpp ni vLLM |

Datos adicionales del contenedor:

| Parametro | Valor |
|---|---|
| Vocabulario | 202.048 tokens |
| Drafter | DFlash2, 5 capas, block size 16 |
| Vision | Incluida en ambos contenedores |
| Tamano IQ4R | 23.517.970.432 bytes (21,90 GiB) |
| Tamano IQ8R | 36.547.170.304 bytes (34,03 GiB) |
| Tamano total del repo | 60,1 GB |
| Libreria | `radiance` |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `museglimmer` (`MuseGlimmerForConditionalGeneration`), con 52 capas de texto y 50 capas de vision, un vocabulario de 202.048 tokens y una longitud de contexto declarada en entrenamiento de 1.048.576 tokens. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO, ni en la informacion del repositorio ni en la model card.

La innovacion tecnica destacable de este empaquetado es la decodificacion especulativa integrada: ambos contenedores incluyen un drafter DFlash2 de 5 capas con block size 16, activable mediante `num-speculative-tokens: auto` en la configuracion de Radiance (o desactivable con `0`). Las reglas exactas de cuantizacion se distribuyen como ficheros `.recipe` (IQ4R-V4 e IQ8R) y pueden inspeccionarse con `rad-info --recipe <file.rad>`. El contenedor IQ8R incorpora ademas cabeza de salida en int8 y cabeza de borrador U2 DFlash2.

## Capacidades
- Generacion de texto y conversacion multimodal image-text-to-text (entrada de imagen y video, con control de `mm-max-patches`).
- Roleplay y dialogo de personaje, segun la orientacion declarada en los tags del repositorio.
- Razonamiento multi-turno con ventanas de contexto muy largas (hasta 1.048.576 tokens declarados).
- Decodificacion especulativa con drafter DFlash2 integrado para reducir latencia.
- Soporte de vision con torre de 50 capas incluida en ambos contenedores; opcion de mantener la torre de vision en RAM del host (`vision-tower-placement: ram`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Roleplay y personajes conversacionales: el modelo esta etiquetado explicitamente para roleplay y su contexto declarado de mas de un millon de tokens permite mantener fichas de personaje, historial extenso y ambientacion sin truncar; el ejemplo de rendimiento del autor usa precisamente un prompt de roleplay de unos 10k de contexto.
- Asistentes multimodales de escritorio: con la torre de vision incluida y el contenedor IQ4R de 21,90 GiB, se puede desplegar en una GPU de 24 GB para tareas de descripcion de imagenes y dialogo sobre capturas, manteniendo la torre en RAM si se necesita liberar VRAM.
- Servicio de chat de contexto largo en produccion: el contexto declarado de 1.048.576 tokens y la decodificacion especulativa DFlash2 lo hacen adecuado para resumir o consultar documentos extensos en una sola pasada, siempre que se use el runtime Radiance.
- Despliegue en dos GPU con IQ8R: el contenedor IQ8R (34,03 GiB de pesos antes de cache KV) con `tp: 2` sirve para escenarios donde prima la fidelidad de cuantizacion sobre el coste de hardware, con throughput medido de 71,39 token/s en dos tarjetas.
- Evaluacion comparativa de cuantizaciones: al distribuir IQ4R e IQ8R con el mismo drafter y recetas inspeccionables, el repositorio sirve para medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Integracion en pipelines de investigacion sobre decodificacion especulativa: los ficheros `.recipe` y la configuracion de `num-speculative-tokens` permiten comparar ejecucion con y sin drafter DFlash2 sobre el mismo checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor solo aporta mediciones locales de throughput, no de calidad, sobre un prompt de roleplay de aproximadamente 10k de contexto, con media de 10 ejecuciones:

| Configuracion | Token/s medios |
|---|---:|
| GPU 0, IQ4R | 45,43 |
| GPUs 0+1, IQ4R | 76,16 |
| GPUs 0+1, IQ8R | 71,39 |

## Requisitos de hardware
- VRAM para IQ4R: 21,90 GiB de pesos mas cache KV; medicion local con vision desactivada: 21,4 GB de VRAM a contexto BF16 de 65k y `max-num-seqs: 2`, lo que cabe en una GPU de 24 GB en esa configuracion.
- VRAM para IQ8R: 34,03 GiB de pesos antes de cache KV; el ejemplo de despliegue usa dos tarjetas con `tp: 2`.
- GPU recomendadas: no se especifican modelos concretos; por tamano, IQ4R encaja en tarjetas de 24 GB (por ejemplo, clase RTX 4090 o A10G) y IQ8R requiere configuracion multi-GPU o offload explicito.
- Opciones de despliegue: exclusivamente Radiance con soporte `museglimmer`, kernels IQR-V4/IQ8R y kernels de vision; se indica explicitamente que los contenedores no estan pensados para llama.cpp ni vLLM. Opciones de configuracion: `server.radiance-home`, `models.amuse.model`, `num-speculative-tokens`, `mm-max-patches` y `vision-tower-placement`.
- Latencia y throughput: 45,43 token/s con una GPU en IQ4R, 76,16 token/s con dos GPU en IQ4R y 71,39 token/s con dos GPU en IQ8R, medidos con decodificacion especulativa DFlash2 sobre prompt de roleplay de unos 10k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hummsel/amuse-glummer-30b-v1-radiance (este) | 30B | 1.048.576 declarados | RAD2, solo Radiance | no disponible para el finetune; Apache 2.0 base y Radiance | Hugging Face, 0 descargas, 0 likes |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | no disponible | pesos originales del finetune | no disponible (el README pide contacto para uso comercial) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | pesos base | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | asistente / drafter | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Licencia del finetune Amuse no disponible: el README original pide contacto para uso comercial y este repositorio no relicencia el finetune; solo la base Muse, el asistente DFlash2 y Radiance son Apache 2.0.
- Dependencia fuerte del runtime: los contenedores RAD2 no son compatibles directamente con llama.cpp ni vLLM; requieren una build de Radiance con soporte `museglimmer`, kernels IQR-V4/IQ8R y kernels de vision.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Sin evaluaciones de calidad publicadas: solo hay mediciones de throughput; el riesgo de alucinacion y los sesgos no estan caracterizados en la informacion disponible.
- Contexto declarado de 1.048.576 tokens en entrenamiento, pero la medicion local se hizo a 65k BF16; el comportamiento mas alla de esa ventana no esta verificado en el repositorio.
- Configuracion de vision con trampas: no se debe combinar `mm-max-patches: 0` con `vision-tower-placement: ram`; los ejemplos de configuracion son solo texto (`mm-max-patches: 0`).
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- El contenedor IQ8R necesita dos GPU en la configuracion de ejemplo o offload/placement explicito; no cabe en una tarjeta de 24 GB.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hummsel/amuse-glummer-30b-v1-radiance
- Modelo base del finetune: https://huggingface.co/TheDrummer/Amuse-Glimmer-30B-v1
- Modelo base Muse: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
