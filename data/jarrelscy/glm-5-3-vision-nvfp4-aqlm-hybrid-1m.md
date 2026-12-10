# jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m

## Resumen

GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m es una cuantizacion mixta del checkpoint RadixArk/GLM-5.3-NVFP4, publicada por el usuario jarrelscy. Se trata de una variante de contexto extendido (1M tokens) de su propio hibrido anterior, en la que se reajusta la receta de cuantizacion por experto para liberar VRAM suficiente y poder servir la ventana completa en 4x B200 con tensor parallelism 4, MTP y DCP4. El modelo conserva la torre de vision de GLM-5.2V injertada sobre el backbone de texto GLM-5.3.

La innovacion principal es una receta de dos niveles por experto: un conjunto "hot" (5750 de 19.200 expertos, 30%) conserva los pesos NVFP4 del donante (4,5 bpw efectivos) y el resto ("cold") se recuantiza a 2 bpw mediante AQLM con codebook 1x16 y grupo 8, seguido de un ajuste PV (codebooks y escalas entrenados por descenso de gradiente contra la salida del profesor). La seleccion de expertos hot se hace con una puntuacion multimodal (0,75 texto REAP + 0,25 saliencia de tokens de vision) para no degradar el enrutamiento de imagenes.

El checkpoint ocupa 272,7 GiB y declara 210.042.476.626 parametros en safetensors. Es relevante para quienes necesitan desplegar un MoE multimodal de gran tamano con contexto de un millon de tokens en hardware de 4 GPU, aceptando una perdida de calidad medible pero acotada (1-4% de perplejidad en dominio tecnico/codigo, hasta 25,8% en wikitext-2). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (GlmMoeDsa) con torre de vision MoonViT + proyector PatchMerger; capa MTP (multitoken prediction) en la capa 78 |
| Parametros totales | 210.042.476.626 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (configuracion de servicio; 950K en el despliegue de referencia sobre RTX PRO 6000) |
| Tipos de cuantizacion | Hibrida por experto: NVFP4 (4,5 bpw efectivos) en expertos hot; AQLM 2 bpw (1x16 codebook, grupo 8) en expertos cold; pesos no-expertos en NVFP4/BF16 del donante; MTP en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (vision_tower.safetensors, mm_projector.safetensors y pesos del backbone) |
| Tamano del checkpoint | 272,7 GiB (repo de 552,8 GB) |
| Expertos totales | 19.200 (5750 hot, 30%; suelo 8 / techo 176 por capa) |
| Metodo de cuantizacion | nvfp4_aqlm_hybrid (campo hyb_kind por capa) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE disperso de la familia GLM-5.3 (denominacion GlmMoeDsa en el wrapper de servicio), con 19.200 expertos distribuidos en capas y una capa MTP en la posicion 78 para decodificacion especulativa. Sobre el se injerta la torre de vision GLM-5.2V (MoonViT) y el proyector PatchMerger, tomados byte a byte de baseten/GLM-5.2-Vision-NVFP4, junto con el procesador estilo Kimi-K2.5. El encoder de vision se entreno contra la torre de texto 5.2 congelada; la deriva 5.2 a 5.3 es pequena (coseno de fila de embedding medio 0,992).

La cuantizacion no es un entrenamiento desde cero, sino una compresion calibrada. Los expertos hot se eligen por capa con una puntuacion compuesta: REAP de texto (suma de gate por norma de salida del experto, ponderada por el error de cuantizacion a 2 bits) sobre un conjunto de calibracion de 15M tokens, mezclada al 75/25 con saliencia de tokens de vision extraida de 1200 muestras imagen+caption (imagen medica, imagenes naturales, OCR/documentos y capturas de pantalla). Los expertos cold se recodifican con AQLM usando inicializacion k-means y re-codificacion CD consciente de activaciones contra el profesor donante (Hessiano diagonal sobre la mezcla 75/25 texto/vision), y despues se ajustan por descenso de gradiente los codebooks y escalas minimizando el MSE de salida MoE en frio, con codes congelados y split de validacion retenido. La capa MTP se recuantiza integra de BF16 a NVFP4 (rel-frob aproximado 0,095).

## Capacidades

- Generacion de texto y razonamiento de proposito general sobre un backbone MoE de 210B parametros.
- Comprension de imagenes: la torre MoonViT mas el proyector permiten entrada multimodal con tokens de imagen insertados en la posicion del token de imagen.
- OCR y lectura de documentos: el ajuste multimodal mejora la perplejidad de caption en OCR un 6,5% frente a la variante calibrada solo con texto.
- Interpretacion de capturas de pantalla: mejora del 2,3% en perplejidad de caption, quedando por debajo del donante NVFP4 original.
- Generacion de codigo y tareas agenticas de terminal: 90,7% de exito en Terminal-Bench 2.1 excluyendo timeouts.
- Soporte de contexto largo: ventana de hasta 1M tokens en la configuracion de referencia.
- Decodificacion especulativa mediante capa MTP, con tasa de aceptacion pendiente de validar segun la model card.
- Tool calling y function calling: no disponible como capacidad declarada explicitamente; el uso agentico se evidencia en los resultados de Terminal-Bench con el agente terminus-2.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas transversales sobre arquitectura, dependencias y deuda tecnica sin trocear el repositorio.
- Agentes de terminal y automatizacion de DevOps: el modelo resuelve tareas de construccion, extraccion y depuracion en entornos tipo Harbor con el agente terminus-2, adecuado para pipelines de validacion automatizada.
- Procesamiento de documentacion tecnica y OCR a escala: la mezcla multimodal mantiene la perplejidad de OCR en 2,60 frente a 2,50 del donante, suficiente para digitalizar documentos y extraer campos estructurados.
- Revision de capturas de pantalla en control de calidad de interfaces: la perplejidad en screenshots (8,52) es incluso mejor que la del donante NVFP4 (8,63), lo que lo hace util para describir y verificar estados de UI.
- Asistencia sobre imagenes medicas con contexto largo: la perplejidad en imagen medica se mantiene en niveles de ruido frente al donante (13,01 frente a 12,89), apto para tareas de captioning y triaje preliminar, no para diagnostico.
- Servicio de chat con historial muy extenso: la ventana de 1M tokens permite conservar conversaciones y documentos de referencia completos sin resumen intermedio, con un coste de VRAM de 12,11 GiB por GPU solo en KV cache en la configuracion de 4x B200.
- Generacion de codigo en produccion con contexto de monorepo: el rendimiento en github post-2026-06 se degrada solo un 1,4% frente al donante, por lo que es viable para autocompletado y refactorizacion sobre codebases grandes.

## Benchmarks y rendimiento

Perplejidad con teacher forcing, ventanas no solapadas de 2048 tokens, dequantizado en bf16 sobre A100:

| Conjunto | Donante BF16-dequant | v2.1 (calibracion solo texto) | Este modelo (v3, mezcla multimodal) |
|---|---|---|---|
| heldout | 2,9002 | 2,9482 | 2,9615 (+2,1%) |
| heldout-xl | 2,6047 | 2,6964 | 2,7140 (+4,2%) |
| wikitext-2 | 3,0150 | 3,8132 | 3,7915 (+25,8%) |
| github (post-2026-06) | 2,7469 | 2,7668 | 2,7859 (+1,4%) |

Perplejidad de caption multimodal (1200 muestras de calibracion incluidas):

| Dominio | Donante | v2.1 | Este modelo (v3) |
|---|---|---|---|
| Imagen medica | 12,89 | 12,99 | 13,01 |
| Imagenes naturales | 11,40 | 11,45 | 11,52 |
| OCR/documentos | 2,50 | 2,79 | 2,60 |
| Capturas de pantalla | 8,63 | 8,72 | 8,52 |

Terminal-Bench 2.1: 78 de 86 tareas completadas con exito excluyendo timeouts (90,7%; 89 tareas totales: 78 pass, 8 fail, 3 timeouts). Servido con Harbor 0.21.0, agente terminus-2, muestreo por defecto, vLLM en TP4 sobre 4x RTX PRO 6000. Fallos: build-pov-ray, extract-elf, gcode-to-text, mteb-leaderboard, protein-assembly, qemu-startup, raman-fitting, video-processing. Timeouts: extract-moves-from-video, filter-js-from-html, make-doom-for-mips.

## Requisitos de hardware

- Checkpoint de 272,7 GiB, unos 68 GiB por GPU en TP4, mas 12,11 GiB por GPU de KV cache para la configuracion de 1M tokens (util 0,97, MTP activo, DCP4).
- Configuracion de referencia para 1M de contexto: 4x B200. El ahorro de 3,7 GiB por GPU respecto a la variante anterior es precisamente lo que permite cubrir el KV cache.
- Configuracion validada para Terminal-Bench: 4x RTX PRO 6000 (SM120) en TP4 + DCP4 + MTP con ventana de 950K, aproximadamente 84 tok/s en decodificacion de codigo a un solo stream.
- No cabe en GPU de consumo individual; requiere al menos 4 aceleradores de gama profesional o数据中心.
- Despliegue: build de sglang o vLLM con el metodo de cuantizacion nvfp4_aqlm_hybrid y el wrapper glm5v. La imagen de referencia se construye desde Dockerfile.glm52-sm120 del repositorio jarrelscy/vllm-glm52-sm120.
- Comprobaciones de dequant: expertos hot bit-exactos frente al donante NVFP4; codigos cold bit-exactos frente a la salida PV (SC-2 max|d| = 0).
- Latencia y throughput solo documentados para el caso de 4x RTX PRO 6000 (unos 84 tok/s); para B200 no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad relativa |
|---|---|---|---|---|---|
| GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m (este) | 210B | 1M | Hibrida NVFP4/AQLM 2 bpw | MIT | Referencia de la comparativa |
| jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid (v2.1) | 210B | menor (checkpoint 14,8 GiB mayor) | Hibrida NVFP4/AQLM con set hot mayor | MIT | Mejor en texto (+0,5-1,7% en dominio), peor en OCR y screenshots |
| RadixArk/GLM-5.3-NVFP4 (donante) | 210B | no disponible | NVFP4 | no disponible | Mejor perplejidad global (referencia), mayor huella de VRAM |
| baseten/GLM-5.2-Vision-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Torre de vision byte-identica; calidad VQA/OCR fina frente a 5.2V no medida |

## Limitaciones y advertencias

- Perdida de calidad medible: +2,1% en heldout, +4,2% en heldout-xl y +25,8% en wikitext-2 frente al donante NVFP4. El sesgo hacia texto tecnico y de codigo del conjunto de calibracion penaliza el texto generalista.
- La calidad fina de VQA y OCR frente a GLM-5.2V no se ha medido con benchmarks; solo hay una prueba con A100 sobre preferencia de caption y perplejidades.
- La capa MTP se recuantizo de BF16 a NVFP4 con escalas de entrada sintetizadas a partir de la ratio L77 a L78; la tasa de aceptacion de la decodificacion especulativa debe validarse en servicio.
- Los scripts de tiering con mezcla de vision y de ajuste PV no se recuperaron; el README de code/ documenta que falta material de reproduccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de un modelo de 210B en tareas de recuperacion factual.
- Idiomas soportados no declarados; no hay evaluacion multilingue.
- El contexto de 1M depende de una configuracion de hardware muy concreta (4x B200 con util 0,97); reducir GPU o precision obliga a recortar la ventana.
- La licencia MIT permite uso comercial, pero el modelo base RadixArk/GLM-5.3-NVFP4 no declara licencia en la informacion disponible, por lo que conviene verificar la cadena de derechos antes de explotacion comercial.
- El checkpoint ocupa 272,7 GiB y el repo 552,8 GB; el almacenamiento y la transferencia son costosos.
- Solo 22 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m
- Variante anterior (hibrido sin contexto 1M): https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid
- Modelo base: https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Torre de vision de origen: https://huggingface.co/baseten/GLM-5.2-Vision-NVFP4
- Benchmarks Terminal-Bench 2.1: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m/tree/main/benchmarks/tb2.1
- Codigo de construccion y plan de ejecucion: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m/tree/main/code
- Fork de vLLM para SM120: https://github.com/jarrelscy/vllm-glm52-sm120
- Guia de servicio GLM-5.3: https://github.com/jarrelscy/vllm-glm52-sm120/blob/main/docs/GLM53_HYBRID_SERVING.md
