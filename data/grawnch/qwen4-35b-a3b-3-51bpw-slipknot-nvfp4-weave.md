# Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave es una cuantizacion multimodal de Qwen/Qwen4-35B-A3B (56,82 B parametros totales, arquitectura MoE con ruteo disperso) publicada por el usuario Grawnch. El modelo mantiene la torre de vision y la cabeza lm_head en formato SWZ8 y combina una "espina dorsal" densa en NVFP4 (formato E2M1 con escalas de bloque FP8) para las proyecciones GDN, QSA y de expertos compartidos, junto con un esquema QTIP-V3 Dual-Slab de 3,51 bits por peso para los expertos ruteados del MoE.

Su relevancia inmediata es que permite ejecutar un modelo MoE de ~56 B parametros en GPU consumidoras de 8, 12 y 16 GB mediante el runtime wv_runtime (v2.0.1 o superior), con decodificacion especulativa DFlash2 incluida y una compuerta "Learned Cinch Gate" de 160 KB que reduce el trafico de memoria de los expertos cuando la VRAM es limitada. El pipeline declarado es image-text-to-text (entrada de imagen y texto) y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con proyecciones densas GDN y QSA, torre de vision y cabeza lm_head; formato de pesos propietario "weave" (WV-v8.2) |
| Parametros totales | 56,82 B (segun la model card del autor, heredado de Qwen/Qwen4-35B-A3B) |
| Parametros activos | no disponible (el nombre del repositorio indica A3B, es decir ~3 B activos; la model card no lo confirma) |
| Longitud de contexto | 32.768 tokens en los perfiles de referencia del runtime (--max-seq 32768); el modelo base no se documenta en la ficha |
| Tipos de cuantizacion | Mixta: NVFP4 (E2M1 + escalas de bloque FP8) en proyecciones densas GDN/QSA y expertos compartidos; QTIP-V3 Dual-Slab 3,51 bpw (1,51 + 2,00) en expertos ruteados; SWZ8 en lm_head y torre de vision; drafter DFlash2 SWZ4; compuerta Cinch de 160 KB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario "weave" (WV-v8.2), cargable solo con wv_runtime >= v2.0.1; tamano del repo 29,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con proyecciones densas GDN, atencion QSA, expertos compartidos y expertos ruteados, mas una torre de vision para entrada image-text-to-text. La cuantizacion de Grawnch no reentrena el modelo base: lo reempaqueta. Las proyecciones densas (GDN, QSA y expertos compartidos) pasan a NVFP4 con escalas de bloque FP8, lo que reduce el peso de la espina dorsal en unos 652 MiB y habilita GEMV nativo BF16xFP4 con dos instrucciones PRMT en Blackwell (sm120). Los expertos ruteados se codifican con QTIP-V3 Dual-Slab a 3,51 bpw sin escalas adicionales (0 B de escala), y la cabeza de salida y la torre de vision se mantienen en SWZ8 para preservar fidelidad.

Encima del modelo se anaden tres componentes propios: un drafter DFlash2 SWZ4 empaquetado para decodificacion especulativa, una tabla look-up ple_amax_lut4 con mmap de copia cero y una compuerta Learned Cinch Gate de 160 KB (40 capas) que decide que expertos de Slab-B se materializan en GPU. La propia model card reporta un umbral tau ajustable que controla la tasa de Slab-B (100 %, 78,1 %, 29,0 % o 0 %) frente a la divergencia KL, permitiendo intercambiar calidad por VRAM. No se aportan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO; esa informacion corresponde al modelo base y no se detalla en esta ficha.

## Capacidades

- Generacion de texto conversacional, con soporte de entrada multimodal imagen-texto a texto segun el pipeline declarado.
- Inferencia MoE con hasta ~3 B parametros activos, lo que reduce el coste computacional por token.
- Decodificacion especulativa integrada mediante el drafter DFlash2 SWZ4 (aceptacion media informada de 2,797 a 2,851 tokens por ronda en perfiles con Slab-B activo).
- Modo de calidad elastico: la tasa de expertos ruteados activos se puede ajustar con tau o con la compuerta aprendida (delta_b de +0,25 a +1,00) para operar entre 3,51 bpw completos y el solo Slab A de 1,51 bpw.
- Ejecucion con presupuesto de VRAM configurable (--vram-budget-gb 8, 12, 16 o 24), con offload turbo opcional.
- Capacidades de vision y multimodalidad declaradas por el pipeline image-text-to-text y por los tags del repositorio, aunque no se detallan tareas concretas.
- No se documentan en la ficha tool calling, function calling, agentes, modo de razonamiento extendido, audio ni idiomas concretos.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 16 GB: el perfil cap16 alcanza 182,2 tok/s con 15,88 GiB de pico, lo que permite servir un MoE de 56 B parametros en hardware de consumidor sin perder el modo multimodal.
- Servicio en tarjetas de 8 GB para prototipado o entornos de borde: el perfil cap8 reporta 102,6 tok/s con 7,79 GiB y puede llegar a 126,5 tok/s con --turbo-offload; adecuado para demos y entornos donde el coste de GPU es la restriccion principal.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL por dominio (ALL-10, Core-4, OOD-6) y la curva tau/KLD permiten medir el impacto real de reducir bits antes de comprometerse con un despliegue.
- Analisis de documentos con imagen y texto: el pipeline image-text-to-text permite presentar capturas, diagramas o paginas escaneadas junto con instrucciones textuales, siempre que se verifique la calidad de la torre de vision en SWZ8.
- Investigacion sobre tecnicas de compresion: el esquema QTIP-V3 Dual-Slab, la compuerta Cinch aprendida y el GEMV BF16xFP4 son artefactos reproducibles para estudiar el equilibrio entre bits por peso y fidelidad en modelos MoE.
- Generacion de codigo y analisis tecnico en entornos de memoria limitada: con 32K de contexto y decodificacion especulativa activada, el perfil cap24 entrega 372,5 tok/s con 21,71 GiB, util para procesar repositorios y ficheros de configuracion largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de divergencia KL respecto al modelo original y curvas de velocidad/VRAM, que se reproducen a continuacion por ser los unicos datos numericos verificables.

| Modo de operacion | Tasa Slab-B | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | p95 ALL-10 |
|---|---:|---:|---:|---:|---:|
| 3,51 bpw completo (tau = 0,0) | 100,0 % | 0,10313 | 0,09758 | 0,11146 | 0,4260 |
| Cinch ligero (tau = 0,3827) | 78,1 % | 0,11538 | 0,10832 | 0,12598 | 0,4794 |
| Cinch estatico (tau = 0,7383) | 29,0 % | 0,18274 | 0,16609 | 0,20770 | 0,7783 |
| Cinch Gate aprendido (delta_b = +0,25) | 29,2 % | 0,17499 | 0,1610 | 0,19527 | 0,7361 |
| Cinch Gate aprendido (delta_b = +1,00) | 49,9 % | 0,13875 | 0,12939 | 0,15278 | 0,5838 |
| Solo Slab A (1,51 bpw, tau = 1,01) | 0,0 % | 0,37055 | 0,33430 | 0,42494 | 1,5627 |

| Perfil (RTX PRO 6000 Blackwell, --max-seq 32768) | VRAM pico | Decode (media 5 dominios) | Prefill 4K | ms/ronda | Aceptacion media |
|---|---:|---:|---:|---:|---:|
| full_default (DFlash2) | 34,74 GiB | 374,7 tok/s | 23.341 tok/s | 7,42 | 2,797 |
| full_nospec (M=1 sin especulacion) | 33,36 GiB | 267,4 tok/s | 23.418 tok/s | 3,74 | 1,000 |
| cap24 | 21,71 GiB | 372,5 tok/s | 20.603 tok/s | 7,46 | 2,797 |
| cap16 | 15,88 GiB | 182,2 tok/s | 7.030 tok/s | 15,80 | 2,851 |
| cap12 | 12,05 GiB | 138,6 tok/s | 4.987 tok/s | 20,79 | 2,851 |
| cap8 | 7,79 GiB | 102,6 tok/s | 1.118 tok/s | 9,75 | 1,000 |

## Requisitos de hardware

- VRAM estimada en inferencia: desde 7,79 GiB (perfil cap8) y 12,05 GiB (cap12) hasta 21,71 GiB (cap24) y 33,36-34,74 GiB con el modelo completo cargado en GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell es la plataforma de medida de referencia y la que habilita el GEMV BF16xFP4 nativo con sm120. El modelo tambien declara soporte CUDA generico, aunque las cifras de rendimiento publicadas son de Blackwell.
- Cabe en GPU de consumidor: si, con 8 GB, 12 GB y 16 GB mediante el parametro --vram-budget-gb; con 24 GB o mas el perfil por defecto rinde a plena velocidad sin recortes apreciables.
- Opciones de despliegue: unicamente el runtime propio wv_runtime >= v2.0.1 a traves del comando wv-serve, con los flags --vram-budget-gb, --slipknot-elastic y --turbo-offload. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 374,7 tok/s en el perfil completo y 372,5 tok/s en cap24 (7,42-7,46 ms por ronda); 182,2 tok/s en cap16; 138,6 tok/s en cap12; 102,6 tok/s en cap8. El prefill de 4K va de 23.418 tok/s (sin recorte) a 1.118 tok/s en cap8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Observaciones |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave | 56,82 B totales (activos no documentados) | 32.768 tokens en la configuracion de referencia | NVFP4 + QTIP-V3 Dual-Slab 3,51 bpw, runtime propietario | Apache-2.0 | ALL-10 KLD 0,10313; orientado a GPU de 8-16 GB |
| Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave | 56,82 B totales | no disponible | SWZ8 en toda la espina dorsal, runtime propietario | Apache-2.0 | ALL-10 KLD 0,07146; recomendado por el autor con 24 GB o mas |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,82 B totales | no disponible en la informacion proporcionada | Pesos originales del modelo base | Apache-2.0 | Referencia de fidelidad; requisitos de VRAM muy superiores al no estar cuantizado |
| Otros modelos MoE de ~30-60 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni composicion del corpus de entrenamiento; cualquier evaluacion de sesgo debe hacerse sobre el modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion y de perdida de calidad por cuantizacion: la divergencia KL frente al modelo original sube de 0,10313 a 0,18274 en modo Cinch estatico y a 0,37055 si solo se usa el Slab A. Los modos de bajo bits por peso degradan calidad de forma medible.
- Dependencia total de un runtime propietario: el formato "weave" WV-v8.2 solo se carga con wv_runtime >= v2.0.1; no hay interoperabilidad declarada con vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en infraestructura estandar.
- Las cifras de rendimiento estan medidas en una RTX PRO 6000 Blackwell con --max-seq 32768; en GPU consumer o en arquitecturas CUDA anteriores el rendimiento y las rutas optimizadas (GEMV BF16xFP4, sm120) pueden no estar disponibles.
- La longitud de contexto de 32.768 tokens aparece como parametro del runtime y no como especificacion del modelo base; conviene verificar si el contexto real es mayor o si por encima de ese valor la calidad se degrada.
- El repositorio tiene 0 descargas y 0 likes y se creo el mismo dia de la consulta: no existe validacion comunitaria independiente de las cifras reportadas.
- Aunque la licencia es Apache-2.0, conviene revisar tambien las condiciones del modelo base y del runtime binario antes de uso comercial, ya que la ficha solo declara la licencia en la metadata de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SWZ8 recomendada para 24 GB o mas: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-Weave
- Dependencias del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
