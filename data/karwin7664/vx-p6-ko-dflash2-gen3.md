# karwin7664/vx-p6-ko-dflash2-gen3

## Resumen

vx-p6-ko-dflash2-gen3 es un drafter de decodificación especulativa por bloques paralelos, no un modelo generativo autónomo. Lo desarrolla el usuario karwin7664 dentro del ecosistema VoltaXceed y está pensado para acelerar la inferencia de Qwen3.8-Flash-Next (y de su variante sin censura de orcarouter) sobre GPUs Volta como la V100. Su función es predecir hasta 16 tokens futuros de golpe en una sola pasada de denoising paralelo, que el modelo objetivo verifica después de forma exacta.

Técnicamente es un modelo DFlash2 de 5 capas con atención de ventana deslizante, 603 millones de parámetros en BF16 y un vocabulario compacto de 65.536 tokens orientado a coreano, inglés y código. Lee los estados ocultos de cinco capas intermedias del modelo objetivo (L5, L15, L25, L35 y L45), lo que le permite alinearse con la representación interna del modelo grande sin necesidad de reentrenarlo.

Su relevancia es práctica: en pruebas del autor sobre 4+1 V100 con NVLink, la combinación de MTP más este drafter alcanza 318,64 tok/s en el modelo base (2,78× frente a no usar MTP) y 315,47 tok/s en la variante sin censura (2,74×), con cero discrepancias frente a la verificación del objetivo. Es, por tanto, una pieza de infraestructura de aceleración, no un sustituto del modelo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas de atención de ventana deslizante, 32Q / 8KV cabezas, head_dim 128, hidden_size 2560, intermediate_size 7680) |
| Parámetros totales | 603.065.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; bloque de borrador de 16 tokens) |
| Tipos de cuantización | pesos en BF16; VoltaXceed los cuantiza a Q8_0 en tiempo de carga |
| Idiomas soportados | coreano (ko), inglés (en); vocabulario compacto con cobertura de código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), más vocab64k_ko_en.txt y config.json |
| block_size | 16 |
| target_layer_ids | [5, 15, 25, 35, 45] |
| Modelo base | Qwen/Qwen3.8-Flash-Next y orcarouter/Qwen3.8-Flash-Next-Uncensored |
| Tamaño del repositorio | 1,2 GB |
| Descargas | 516 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 de cinco capas con atención de ventana deslizante, dimensión oculta de 2560 y dimensión intermedia de 7680, con 32 cabezas de consulta y 8 de clave/valor (head_dim 128). En lugar de generar tokens de uno en uno como el MTP de una capa (mtp.vxd), lee los estados ocultos de cinco capas intermedias del modelo objetivo y predice simultáneamente hasta 16 tokens futuros en una sola pasada de denoising paralelo. Sobre una V100 con cuantización Q8_0 en tiempo de ejecución y el vocabulario vocab64k_ko_en.txt, el autor reporta unos 1,4 ms por bloque de borrador.

El entrenamiento emplea una pérdida Soft-KL, según la model card, y el vocabulario del cabezal de borrador es un subconjunto compacto de 65.536 tokens que cubre coreano, inglés y código. La innovación destacable es la hibridación con MTP: MTP cubre los pasos ultracortos (d = 1..2) y, cuando coincide con DFlash2, VoltaXceed transfiere el control al bloque paralelo de 16 tokens. Además, el streaming de early-tap de la capa 45 solapa la ingesta de contexto de DFlash2 con las capas 46–47 del objetivo, con un adelanto de unos 0,99 ms y una tasa de acierto del 100 %. La verificación exacta contra el modelo objetivo garantiza cero discrepancias. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Predicción especulativa de hasta 16 tokens por bloque en una sola pasada paralela.
- Aceleración de la generación de texto sobre Qwen3.8-Flash-Next en coreano, inglés, código y salida estructurada.
- Integración híbrida con MTP de una capa para cadenas cortas y con transferencia automática al bloque paralelo.
- Lectura de estados ocultos de cinco capas intermedias del objetivo (taps en L5, L15, L25, L35, L45).
- Verificación exacta contra el modelo objetivo, con cero discrepancias reportadas.
- Cobertura de vocabulario compacto de 65.536 tokens orientado a coreano, inglés y código.
- No genera texto de forma autónoma: requiere un modelo objetivo y el runtime VoltaXceed.

## Casos de uso

- Servicio de inferencia en coreano a gran escala: el drafter eleva el rendimiento medio en coreano a 290,7 tok/s en el modelo base, lo que lo hace adecuado para APIs de chat con alta concurrencia donde el coreano es el idioma principal.
- Generación de código en producción: con 305,6 tok/s en la categoría KO Code del modelo base, encaja en asistentes de autocompletado o revisión de código que necesitan baja latencia por token.
- Salida estructurada y JSON: la categoría KO Struct alcanza 359,0 tok/s en el modelo base, útil para pipelines que generan respuestas con formato fijo (extracción, clasificación, rellenado de plantillas).
- Despliegue sobre hardware Volta heredado: permite reutilizar V100 con NVLink en lugar de migrar a GPUs más nuevas, ya que el drafter está optimizado para ese entorno con cuantización Q8_0 en carga.
- Aceleración de modelos sin censura: en la variante Uncensored del objetivo logra 315,47 tok/s (2,74×), útil para entornos de investigación que trabajan con modelos no filtrados.
- Reducción de coste por token en clústeres pequeños: la configuración 4+1 (cuatro GPUs para el objetivo y una dedicada al drafter) reparte la carga y evita hardware adicional, según el autor.
- Evaluación comparativa de drafters: sirve como referencia para medir el impacto de la decodificación especulativa por bloques frente a MTP puro en tareas coreanas e inglesas.

## Benchmarks y rendimiento

Datos del autor sobre 4+1 V100 NVLink a 1.053 MHz, 12 prompts de 512 tokens, relax 0.30 y cero discrepancias:

| Objetivo | Drafter | Global (tok/s) | Aceleración | Coreano medio | Inglés medio | KO prosa | KO código | KO estruct. |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Sin MTP | 114,50 | 1,00× | 114,0 | 115,0 | 113,7 | 114,7 | 113,7 |
| Base | mtp.vxd oficial | 295,50 | 2,58× | 264,0 | 335,5 | 211,1 | 282,4 | 324,2 |
| Base | san-digital-dflash2 (B=16) | 289,77 | 2,53× | 278,2 | 302,4 | 228,5 | 287,2 | 341,7 |
| Base | incoai-dflash2 (B=16) | 317,38 | 2,77× | 284,8 | 358,4 | 230,4 | 299,2 | 350,6 |
| Base | vx-p6-ko-dflash2-gen3 | 318,64 | 2,78× | 290,7 | 352,5 | 234,7 | 305,6 | 359,0 |
| Uncensored | Sin MTP | 115,22 | 1,00× | 114,9 | 115,6 | 114,9 | 114,7 | 115,0 |
| Uncensored | mtp.vxd oficial | 297,48 | 2,58× | 276,5 | 321,9 | 219,8 | 293,9 | 345,1 |
| Uncensored | san-digital-dflash2 (B=16) | 260,21 | 2,26× | 238,2 | 286,7 | 180,0 | 246,2 | 336,0 |
| Uncensored | incoai-dflash2 (B=16) | 304,77 | 2,65× | 271,4 | 347,5 | 220,3 | 268,3 | 359,0 |
| Uncensored | vx-p6-ko-dflash2-gen3 | 315,47 | 2,74× | 288,0 | 348,7 | 234,9 | 291,4 | 366,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden throughput de decodificación, no calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,20 GB en BF16; con cuantización Q8_0 en carga, aproximadamente 0,6 GB.
- GPU recomendadas: V100 con NVLink para la configuración 4+1 documentada; el autor menciona también latencias de unos 1,4 ms por bloque en V100.
- Cabe en GPUs de consumo: sí, el drafter por sí solo ocupa muy poca VRAM, pero el modelo objetivo requiere 46,5 GB o más según la variante de la familia VX-P6.
- Despliegue: runtime VoltaXceed (build-volta/vx-spec), con variables VX_DFLASH2_MODEL, VX_DFLASH2_VOCAB y VX_DFLASH2_DEVICE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito del objetivo: GGUF cuyo token_embd.weight sea IQ4_XS (por ejemplo VX-P6-NL3-CNY256 o VX-P6-Uncensored-NL3-CNY256).
- Throughput estimado: 318,64 tok/s en base y 315,47 tok/s en Uncensored con la configuración 4+1 V100; 32K de contexto a 5.850 tok/s en la variante Uncensored según el autor.

## Comparativa con modelos similares

| Drafter | Tipo | Bloque | Parámetros | Contexto | Rendimiento (base, tok/s) | Licencia |
|---|---|---:|---|---:|---:|---|
| vx-p6-ko-dflash2-gen3 | DFlash2 5 capas | 16 | 603 M | depende del objetivo | 318,64 | Apache 2.0 |
| mtp.vxd oficial | MTP 1 capa | secuencial | no disponible | depende del objetivo | 295,50 | no disponible |
| san-digital-dflash2 | DFlash2 público | 16 | no disponible | depende del objetivo | 289,77 | no disponible |
| incoai-dflash2 | DFlash2 público | 16 | no disponible | depende del objetivo | 317,38 | no disponible |

La ventaja de este drafter se concentra en coreano (290,7 frente a 284,8 del siguiente mejor) y en código y salida estructurada, mientras que en inglés queda ligeramente por detrás de incoai-dflash2 (352,5 frente a 358,4).

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el modelo objetivo y el runtime VoltaXceed no produce texto utilizable.
- Dependencia fuerte del ecosistema VoltaXceed y de un objetivo GGUF con token_embd.weight en IQ4_XS; no se documenta compatibilidad con otros runtimes.
- Cobertura lingüística limitada a coreano e inglés (más código); el vocabulario compacto de 65.536 tokens puede degradar el rendimiento en otros idiomas.
- Los benchmarks proceden del propio autor, con 12 prompts y una configuración de hardware concreta; no hay validación independiente ni resultados en benchmarks de calidad estándar.
- Riesgo de alucinación: aunque la verificación exacta contra el objetivo evita tokens incorrectos, la calidad final depende por completo del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo (Qwen3.8-Flash-Next y su variante sin censura), que pueden diferir.
- La variante Uncensored del objetivo puede generar contenido no filtrado; es responsabilidad del desplegador aplicar salvaguardas.
- No se detallan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos específicos.
- El repositorio tiene 0 likes y 516 descargas, con lo que la validación de la comunidad es todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura del base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Familia VX-P6-NL3-XXS: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Familia VX-P6-Uncensored-NL3-XXS: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Familia VX-P6-NL3-CNY256: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Familia VX-P6-Uncensored-NL3-CNY256: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Familia VX-P6-Uncensored-T4-IQ4XS-IQ4NL: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Familia VX-P6-Uncensored-NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Familia VX-P6-Uncensored-T5-Q5K-Q51: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
