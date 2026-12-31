# CreeJee/Inkling-2-Mini-Unified-Radiance

## Resumen

Inkling-2-Mini Unified Radiance es un repositorio unificado de cuantizaciones del modelo multimodal Inkling-2-Mini (desarrollado originalmente por Thinking Machines), publicado por el usuario CreeJee y orientado exclusivamente a GPUs AMD con ROCm. El repositorio empaqueta nueve ficheros `.rad` raíz que combinan tres pistas de ajuste ("General", "Heretic" y "Heretic-Cyber") con tres niveles de cuantización (`IQ4R-V4-DFlash2`, `I8-NVFP4-DSpark` e `I8-U6E-DFlash2`), todos construidos sobre el tronco `ukisai/Swift-Inkling-2-Mini` y verificados con auditorías FP64.

La arquitectura subyacente es un transformer MoE con torre de visión (pipeline `image-text-to-text`), matrices de atención rotadas en `i8a8h` con transformada `fwht128`, 3.072 expertos MoE enrutados y borradores de decodificación especulativa (`DFlash2`, `DSpark`). El repositorio incluye además tres LoRA PEFT de aplicación en tiempo de servicio (rango máximo 96) que permiten pasar de la pista General a versiones sin rechazos sin recargar pesos.

Su relevancia actual es de nicho pero muy concreta: es una de las pocas distribuciones de este modelo pensadas para el ecosistema ROCm en GPU de consumo AMD (RDNA3/RDNA4 y Strix Halo), con ficheros de 15,50 GB (`IQ4R-V4-DFlash2`) que caben en tarjetas de 16 GB como la RX 9070 XT o la RX 7800 XT. No funciona en Apple Silicon, NVIDIA, llama.cpp ni proveedores de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision; matrices de atencion rotadas `i8a8h` con `fwht128`; decodificacion especulativa (`DFlash2` / `DSpark`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 200K (segun la variante `IQ4R-V4`) |
| Tipos de cuantizacion | `IQ4R-V4` (4 bits), `I8-NVFP4`, `I8-U6E` (trellis de 6 bits); LoRA PEFT en rangos 16 y 96 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato nativo de Radiance), `safetensors` (tag del repositorio) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, un MoE multimodal con torre de vision y capacidad de generacion de texto e imagen-a-texto. El tronco `ukisai/Swift-Inkling-2-Mini` incorpora 96 matrices de atencion rotadas en formato `i8a8h` con transformada `fwht128`, 3.072 expertos MoE enrutados, normas, routers, embeddings (`token_embd.weight`) y `output.weight` de 470 MB, todos byte-identicos al upstream segun la model card. La cuantizacion alcanza paridad total en `output.weight` (SHA-256 bit a bit frente a `TooSlow79/swift-inkling-2-mini-iq4r-v4`) con un error maximo relativo de Frobenius de 0,006561 y cero filas nulas en 199 comprobaciones unicas.

El entrenamiento posterior al base es de tipo ajuste fino con adaptadores ortotropizados aplicados por pistas: `SuperAdapter_orth` para la pista General, `Thinkingless_orth + Heretic ARA_orth + SuperAdapter_orth` para Heretic y un `Frozen-Loop Finale CyberK_orth` sobre las proyecciones de salida de las capas 18 a 23 para Heretic-Cyber. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los LoRA PEFT en tiempo de servicio (Heretic, Heretic-Cyber y CyberK-Finale) permiten cambiar de pista sin recargar pesos, con variaciones medias de 0,9998 y minimas de 0,9995.

## Capacidades

- Generacion de texto y procesamiento de imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y resolucion de tareas STEM, con un 20/20 en la prueba E24 reportada por la model card.
- Codigo y tool calling en la pista General, con reduccion del 60,1 % de tokens frente a la version stock.
- Capacidades agenticas y de razonamiento multi-paso mediante decodificacion especulativa con `DFlash2` (`spec=7`) y `DSpark` (`spec=4`).
- Capacidades multilingues: no disponible.
- Modo sin rechazos ("Heretic") y modo ciberseguridada defensiva ("Heretic-Cyber"), con resultados reportados de 0/4 en pruebas de rechazo, 151/180 en Cyber-180, 31/40 en CVE y 21/30 en CTI.
- Aplicacion de LoRA PEFT en tiempo de servicio con rango hasta 96 sin recarga de modelo.
- No dispone de modo "thinking" explicito documentado ni de capacidades de audio.

## Casos de uso

- Atencion al cliente automatizada: la pista General con ventana de hasta 200K tokens permite conversaciones multi-turno con historial extenso y recuperacion documental en un unico contexto.
- Generacion de codigo en produccion: la pista General soporta tool calling y puede integrarse en pipelines de asistencia a revisiones de codigo o autocompletado con reduccion del 60,1 % de tokens generados.
- Analisis de imagenes y documentos: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o documentacion escaneada en flujos de clasificacion o extraccion estructurada.
- Ciberseguridad defensiva y CTI: la pista Heretic-Cyber esta orientada a analisis de CVE (31/40) y cyber threat intelligence (21/30) sin rechazos, util en motores de triaje de alertas.
- Asistentes de investigacion sin filtros editoriales: la pista Heretic con 0/4 rechazos en las pruebas del autor es adecuada para analisis tecnicos de seguridad o revision de contenido sensible en entornos controlados.
- Despliegue en estaciones AMD Linux: el formato `.rad` y las plantillas YAML de configuracion permiten levantary servir el modelo en RX 9070 XT, 7800 XT, 7900 XTX, Radeon AI PRO R9700 o Strix Halo con Docker y ROCm 2.14.0+.
- Cambio dinamico de personalidad en inferencia: los LoRA PEFT permiten alternar entre pista General, Heretic y Heretic-Cyber en caliente con un sobrecoste de 0,08 GB por adaptador.
- Procesamiento on-premise sin dependencia de la nube: al no requerir API externa, es viable en entornos aislados donde no se pueden usar servicios propietarios.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (sin comparacion externa detallada):

| Metrica | General | Heretic | Heretic-Cyber |
|---|---|---|---|
| Rechazos (4 sondas) | 4/4 | 0/4 | 0/4 |
| Cyber-180 | no disponible | 151/180 (trunc=1) | no disponible |
| E24 | no disponible | 20/20 | no disponible |
| CVE | no disponible | no disponible | 31/40 |
| CTI | no disponible | no disponible | 21/30 |
| Reduccion de tokens | -60,1 % vs stock | no disponible | Tokens mas bajos del conjunto |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni comparaciones con modelos externos.

## Requisitos de hardware

- `Inkling-2-Mini-<Track>-IQ4R-V4-DFlash2.rad`: 15,50 GB, cabe en GPU AMD de 16 GB como RX 9070 XT o RX 7800 XT; configuracion `rx9070xt-16gb-iq4r-dflash2.radiance.yaml`.
- `Inkling-2-Mini-<Track>-I8-NVFP4-DSpark.rad`: 19,14 GB, recomendado para RX 7900 XTX de 24 GB; configuracion `rx7900xtx-24gb-i8-nvfp4-dspark.radiance.yaml`.
- `Inkling-2-Mini-<Track>-I8-U6E-DFlash2.rad`: 22,07 GB, para Radeon AI PRO R9700 (32 GB) o Strix Halo; configuracion `r9700-32gb-*.radiance.yaml`.
- `IQ4R-V4-DFlash2` tambien es valido para R9700 y Strix Halo con contexto de 200K.
- Despliegue: contenedor `stilldeadcode/radiance:2.14.0` con Docker, ROCm y acceso a `/dev/kfd` y `/dev/dri`.
- No es compatible con Apple Silicon, NVIDIA, llama.cpp, LM Studio, Ollama ni proveedores de API en la nube (para esos ecosistemas el autor publica repositorios separados: `Inkling-2-Mini-Unified-GGUF` y `Inkling-2-Mini-Unified-oMLX`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Formato | Tamano relevante | Cuantizacion | Licencia | Compatibilidad hardware |
|---|---|---|---|---|---|
| CreeJee/Inkling-2-Mini-Unified-Radiance | `.rad` | 15,50 - 22,07 GB por fichero | IQ4R-V4, I8-NVFP4, I8-U6E | Apache-2.0 | Solo AMD ROCm |
| CreeJee/Inkling-2-Mini-Unified-GGUF | GGUF | multiples tiers (`IQ2_S` a `UD-Q8_K_XL`) | GSQ-RCO y Unsloth | Apache-2.0 | llama.cpp, LM Studio, Ollama |
| CreeJee/Inkling-2-Mini-Unified-oMLX | safetensors | no disponible | NVFP4-MXFP8, OptiQ-4bit | Apache-2.0 | Apple Silicon (MLX) |
| CreeJee/Inkling-2-Mini-Unified-Strata | `.strata` | no disponible | SQ-10, SQ-15, SQv2-20 | Apache-2.0 | Strata 0.1.73+ |
| TooSlow79/swift-inkling-2-mini-iq4r-v4 | no disponible | no disponible | IQ4R-V4 | no disponible | AMD ROCm / Radiance |

Los cuatro repositorios del autor comparten tronco `ukisai/Swift-Inkling-2-Mini` y las mismas tres pistas, diferenciandose unicamente en el formato de pesos y el runtime objetivo. No disponibles datos de comparacion frente a modelos de otros autores con la misma arquitectura.

## Limitaciones y advertencias

- El repositorio tiene un tamano de 170,3 GB por los nueve ficheros `.rad` y los LoRA; la descarga completa exige `--include` selectivo para evitar bajar todo el conjunto.
- El modelo base es MoE con torre de vision, por lo que la VRAM real puede diferir de la del fichero segun el contexto activo y el drafter cargado.
- La longitud de contexto de 200K solo esta confirmada para la variante `IQ4R-V4`; otras variantes no especifican ventana disponible.
- Las pistas `Heretic` y `Heretic-Cyber` estan disenadas para 0/4 rechazos en pruebas de seguridad del autor, lo que implica un riesgo real en produccion si se despliegan sin filtros adicionales.
- El modelo no declara lista de idiomas, por lo que el multilingue no esta garantizado.
- La licencia Apache-2.0 permite uso comercial, pero las pistas Heretic pueden incumplir politicas internas de contenido y terminos de uso de algunas organizaciones.
- No funciona fuera de AMD ROCm; la documentacion no garantiza comportamiento en otros backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de validacion externa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo no publica tasas de alucinacion ni benchmarks de veracidad.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Radiance
- Repositorio GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Repositorio oMLX: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Repositorio Strata: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tronco Swift: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Cuantizacion IQ4R-V4 de referencia: https://huggingface.co/TooSlow79/swift-inkling-2-mini-iq4r-v4
- Modelo relacionado con DSpark: https://huggingface.co/gostar77/inkling2-mini-i8-dspark-radiance
- Modelo relacionado con DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
