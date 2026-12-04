# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF

## Resumen

orcarouter-Inkling-2-Mini-abliterated-GGUF es una cuantizacion GGUF del modelo orcarouter/Inkling-2-Mini-abliterated, una variante "abliterated" (sin los mecanismos de rechazo alineados) del modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario johnlockejrr y esta pensado especificamente para ejecutarse en AMD Loom sobre hardware Strix Halo (gfx1151), no para llama.cpp generico.

El checkpoint contiene 26.070.390.272 parametros (unos 26,07 mil millones) en una arquitectura de mezcla de expertos (MoE) identificada internamente como `inkling2_loop`, con 734 tensores y un unico fichero GGUF de aproximadamente 16,4 GiB en formato UD-Q4_K_XL. La cuantizacion es mixta: atencion, embeddings y salida en Q8_0, expertos de las capas 0 a 19 en NVFP4 con escalas F32, expertos de las capas 20 a 23 en Q8_0, y normas, routers y controladores de bucle en F32/BF16.

Su relevancia es doble: por un lado, ofrece una version sin censura de un modelo MoE de ~26B en un tamano que cabe en equipos de gama alta; por otro, documenta un pipeline de conversion muy especifico (BF16 HF, convert a GGUF, cuantizacion con mapa de tipos estilo Unsloth y renombrado de tensores de bucle) que no es compatible con la mayoria de builds de llama.cpp. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles de atencion/MLP (`inkling2_loop`) |
| Parametros totales | 26.070.390.272 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (mixta: Q8_0, NVFP4, F32, BF16) |
| Idiomas soportados | ingles (segun etiqueta `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Inkling-2-Mini-abliterated-UD-Q4_K_XL.gguf`, ~16,4 GiB, 734 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con un esquema de bucles denominado `inkling2_loop`, que repite bloques de atencion y MLP mediante controladores dedicados (`loop_attn_*`, `loop_mlp_*`, `loop_res_query`). El modelo original procede de thinkingmachines/Inkling-2-Mini y fue posteriormente sometido a un proceso de abliteracion (eliminacion de la direccion de rechazo) por orcarouter, dando lugar a la variante sin censura que aqui se cuantiza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. El proceso de cuantizacion documentado en la model card es: partida desde pesos BF16 en Hugging Face, conversion a GGUF con la herramienta `convert_hf_to_gguf` de Strix, cuantizacion con `llama-quantize` aplicando un `--tensor-type-file` al estilo de Unsloth, y finalmente alineacion de nombres y escalas para el IR de Loom. La innovacion tecnica mas destacable es el propio esquema de cuantizacion mixta NVFP4 para los expertos de las capas bajas, que reduce el peso a ~16,4 GiB manteniendo atencion y salida en Q8_0.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Inkling-2-Mini, si bien no se detallan en la model card.
- Soporte de decodificacion especulativa mediante drafters externos (DFlash / DSpark), usando el drafter `dspark-Inkling-2-Mini-Q8_0.gguf` del repo unsloth/Inkling-2-Mini-GGUF.
- Modo sin censura (abliterated/uncensored): no aplica rechazos alineados por defecto.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: el checkpoint esta disenado para `loom-serve` sobre `gfx1151`, de modo que un equipo con APU Strix Halo puede servir un MoE de ~26B en ~16,4 GiB de pesos sin GPU discreta.
- Investigacion sobre alineacion y abliteracion: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo en tareas de evaluacion controlada, comparandolo con el modelo base original.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o narrativa donde los rechazos del modelo alineado resultan limitantes.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y el pipeline de text-generation lo hacen apto para chatbots de un solo turno o multi-turno (la longitud de contexto no esta documentada).
- Aceleracion con decodificacion especulativa: combinado con el drafter DSpark de unsloth, se puede montar un pipeline de inferencia de baja latencia sobre Loom.
- Experimentacion con cuantizacion NVFP4: sirve como referencia practica de como mezclar NVFP4 en expertos MoE con Q8_0 en atencion para reducir huella de memoria en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: ~16,4 GiB para el fichero GGUF UD-Q4_K_XL; se recomienda al menos 18-20 GiB de memoria unificada o VRAM para margen de trabajo.
- Hardware objetivo: AMD Strix Halo (gfx1151) con memoria unificada; es el unico entorno explicitamente soportado segun la model card.
- GPU discretas: no se documenta soporte para A100, H100 ni RTX 4090; la mayoria de builds de llama.cpp no cargan la arquitectura `inkling2_loop`.
- Opciones de despliegue: `loom-serve` (paquete Loom, version 0.3.x recomendada) con `--pool_backing=fixed`; se desaconseja `--parameter_mode=preload` en 0.3.x y se recomienda evitar `direct` si aparecen errores de alineacion DMA de 512 bytes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orcarouter-Inkling-2-Mini-abliterated-GGUF | ~26,07B (MoE) | no disponible | Apache 2.0 | GGUF (UD-Q4_K_XL) | Solo AMD Loom / Strix Halo |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF | Referencia de mapa de tipos y drafter DSpark |
| orcarouter/Inkling-2-Mini-abliterated | ~26,07B (MoE) | no disponible | Apache 2.0 | safetensors (BF16) | Version HF sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base upstream |

## Limitaciones y advertencias

- Compatibilidad muy restringida: la arquitectura `inkling2_loop` no la cargan las builds estandar de llama.cpp ni lemonade; requiere Loom o un fork especifico.
- Modelo abliterated/uncensored: no aplica rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no apto para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El proceso de cuantizacion NVFP4 con escalas F32 puede introducir perdida de calidad respecto al BF16 original; no se publican metricas de degradacion.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la model card del modelo base abliterated para notas de seguridad y responsabilidad.
- El autor mantiene mas de 100 modelos gratuitos y acepta donaciones; no hay garantia de soporte ni mantenimiento a largo plazo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de mapa de tipos y drafter: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Paquete Loom companion: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom
- Referencia loom-fun: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
