# keptn/hy4-flash-iqr-v4

## Resumen

Hy4-flash EXL3 para radiance es una cuantizacion de precision mixta del modelo multimodal Tencent Hy4-flash, publicada por el usuario keptn. Se distribuye en cuatro ficheros EXL3-V3 (entre 120,89 y 146,84 GiB) pensados para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo base es un transformer con arquitectura MoE de 41 capas enrutadas y 512 expertos por capa, con torre de vision y video en BF16 y una ventana de contexto de 262.144 tokens.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar un modelo de gran tamano en hardware de consumo profesional AMD (dos o cuatro Radeon AI PRO R9700 de 32 GB) mediante cuantizacion trellis EXL3-V3 de 2,0 a 6,0 bits por peso, decodificacion especulativa DFly2 y colocacion selectiva de expertos en VRAM. No es un modelo nuevo, sino un artefacto de despliegue optimizado para ROCm y RDNA4.

El autor documenta con detalle la perdida de calidad frente a la referencia BF16 (KL medio de 0,00589 a 0,02393 segun fichero) y el rendimiento en tokens por segundo en configuraciones de 2 y 4 tarjetas, lo que facilita la eleccion de fichero segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 41 capas enrutadas y 512 expertos por capa; torre de vision y video BF16; tablas Engram en E4M3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis, codebook `mad`, precision mixta de 2,0 a 6,0 bpw por capa; tronco compartido en `u5` trellis / `i8` atencion y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia `other` con nombre propio, ver LICENSE) |
| Formato de pesos | `.rad` (EXL3-V3), cuatro variantes: m300, m350, m410, m450; fichero auxiliar `expert-profile.json` |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4-flash emplea una arquitectura de mezcla de expertos con 41 capas enrutadas y 512 expertos por capa, segun los datos de la model card de la cuantizacion. La version publicada por keptn no reentrena el modelo: aplica cuantizacion trellis EXL3-V3 sobre los pesos del MoE, mantiene el tronco compartido en `u5` trellis con atencion y expertos compartidos en `i8`, conserva las tablas Engram nativas en E4M3 y deja la torre de vision y video en BF16. El resultado son cuatro ficheros con distinto presupuesto de bits por experto (3,00, 3,50, 4,10 y 4,50 bpw medios) que permiten ajustar el equilibrio calidad/memoria.

La innovacion tecnica destacable no esta en el entrenamiento sino en el despliegue: decodificacion especulativa DFly2 con drafter IQ8R y N-gram prompt lookup, 5 tokens de borrador, `draft-coupling: on` y `draft-window: adaptive`; colocacion selectiva de expertos en VRAM mediante `expert-profile.json` y `expert-pin-top`; y un pool de host RAM configurable (`host-pool-mib`) para los expertos que no caben en GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y desactivable (etiquetas think).
- Procesamiento de imagen y video (hasta 3 fotogramas probados) mediante la torre de vision y video en BF16, con el procesador de vision Hy4 pendiente de integracion upstream.
- Tool calling y function calling, verificado en las pruebas del autor con el rol de sistema y llamadas a herramientas.
- Razonamiento multi-paso y uso como agente, con plantilla de chat propia (`examples/hy4-chat-template.jinja`).
- Contexto largo: prueba de aguja en pajar a 27k tokens superada y ventana declarada de 262.144 tokens.
- Decodificacion especulativa integrada (DFly2 + N-gram lookup) para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia tecnica con documentos largos: la ventana de 262.144 tokens permite cargar manuales, historiales de incidencia y bases de conocimiento completas en una sola sesion sin trocear el contexto.
- Analisis de imagenes en flujos de inspeccion: la torre de vision BF16 admite entrada image-text-to-text, util para clasificar capturas, extraer texto de imagenes o describir diagramas en pipelines automatizados.
- Procesamiento de video corto: con soporte de hasta 3 fotogramas por entrada, sirve para resumir clips breves o detectar cambios entre fotogramas en tareas de monitorizacion.
- Agentes con tool calling: el modelo invoca funciones externas y mantiene el rol de sistema, lo que permite integrarlo en orquestadores de agentes que consultan APIs, bases de datos o servicios internos.
- Generacion de codigo asistida en estaciones de trabajo AMD: al ejecutarse sobre Radeon AI PRO R9700 con ROCm, encaja en equipos de desarrollo que ya usan GPUs AMD y necesitan un asistente local sin depender de la nube.
- Despliegue on-premise con requisitos de privacidad: al correr integramente en hardware local con radiance, los datos no salen de la infraestructura, lo que resulta adecuado para entornos sanitarios, legales o financieros.
- Inferencia por lotes con varias secuencias: la configuracion documentada soporta `max-num-seqs: 16` y 4 flujos concurrentes con ~352 tok/s agregados en 4 tarjetas, util para tareas de extraccion o clasificacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad frente a la referencia BF16 y de velocidad:

| Fichero | bpw experto | Tamano | KL medio | Mediana | p99 | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| m300 | 3,00 | 120,89 GiB | 0,02393 | 0,000757 | 0,3309 | 95,60% | 1,0071 |
| m350 | 3,50 | 129,54 GiB | 0,01278 | 0,000390 | 0,1783 | 96,67% | 1,0050 |
| m410 | 4,10 | 139,88 GiB | 0,00730 | 0,000223 | 0,1011 | 97,55% | 1,0020 |
| m450 | 4,50 | 146,84 GiB | 0,00589 | 0,000175 | 0,0804 | 97,86% | 1,0020 |
| iqr-v4-u3 (referencia previa) | 3,39 | 128,61 GiB | 0,01777 | 0,000491 | 0,2608 | 96,37% | 1,0049 |

Mediciones de velocidad en Radeon AI PRO R9700 a 300 W, radiance 2.4.1 con DFly2 profundidad 5, thinking desactivado:

| Metrica | 2 tarjetas (m350) | 4 tarjetas (m410) |
|---|---:|---:|
| Decodificacion, un flujo | ~108 tok/s | ~212 tok/s |
| Prefill a 32k tokens | ~3.170 tok/s | ~4.660 tok/s |
| 4 flujos, total | ~127 tok/s | ~352 tok/s |

## Requisitos de hardware

- VRAM: minimo 2 tarjetas de 32 GB para los ficheros m300 y m350; 4 tarjetas de 32 GB para m410 y m450 en modo `all_vram`.
- GPUs probadas: 2x y 4x Radeon AI PRO R9700 (RDNA4) a 300 W. No se documenta compatibilidad con otras GPUs AMD ni con NVIDIA.
- Cabe en GPU de consumo profesional AMD de 32 GB; no se indica soporte para GPUs de consumo de 16 o 24 GB.
- Sistema operativo y stack: ROCm con el motor radiance 2.4.1 y el plugin `radiance-exl3-oot` (`exl3-2.4.1-r3` o superior).
- Opciones de despliegue: exclusivamente radiance; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- RAM de host: configurable con `host-pool-mib` (22.500 MiB en TP2 con m350, 18.000 con m300, 32.000 con m410, 38.000 con m450); con poca RAM se puede usar `ngram-placement: disk`.
- Latencia y throughput: ~108 tok/s en decodificacion de un flujo con 2 tarjetas y ~212 tok/s con 4; prefill de ~3.170 y ~4.660 tok/s a 32k tokens respectivamente.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion interna es con la cuantizacion previa del mismo autor:

| Modelo | bpw | Tamano | KL medio | Top-1 | Licencia |
|---|---:|---:|---:|---:|---|
| hy4-flash-exl3-v3-m350 | 3,50 | 129,54 GiB | 0,01278 | 96,67% | tencent-hy-license |
| hy4-flash-iqr-v4-u3 | 3,39 | 128,61 GiB | 0,01777 | 96,37% | tencent-hy-license |

El fichero m350 mejora el KL medio un 28% respecto al baseline IQR previo con un tamano practicamente identico.

## Limitaciones y advertencias

- La licencia tencent-hy-license es de tipo `other`; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- En configuracion de 2 tarjetas es obligatorio pasar `expert-profile.json`; sin el, `expert-pin-top` fija 0 expertos y la decodificacion se ralentiza por desbordamiento a PCIe.
- Hay que definir `RADIANCE_HY4_ENGRAM_EPS=f32` para coincidir con la referencia FP32/BF16 de Hugging Face.
- Con radiance 2.4.1 sin modificar, el procesamiento de imagen y video requiere `mm-max-patches: 0` y la plantilla de chat propia; el soporte multimodal completo depende de que upstream integre el procesador de vision Hy4 y Jinja `str.format()`.
- La velocidad varia mucho segun la carga y la tasa de aceptacion del borrador especulativo; las cifras son orientativas.
- El modelo solo se ha probado en GPUs AMD RDNA4; no hay datos de funcionamiento en otras arquitecturas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base.
- El repositorio ocupa 1.016 GB, lo que exige planificacion de almacenamiento y ancho de banda de descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/hy4-flash-exl3
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-exl3-oot: https://codeberg.org/keptn42/radiance-exl3-oot/releases
