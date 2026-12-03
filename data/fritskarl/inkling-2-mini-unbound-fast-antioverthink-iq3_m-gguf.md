# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF es una cuantización GGUF en formato IQ3_M del modelo Inkling-2-Mini, un transformer de tipo Mixture of Experts (MoE) de aproximadamente 26.070 millones de parámetros totales. El trabajo de cuantización lo firma el usuario fritskarl, que parte de una reconstrucción de precisión de release del finetune de thiagovelsa, que a su vez combina el modelo base thinkingmachines/Inkling-2-Mini con las variantes Lucebox Fast, Unbound v2.1 y Anti-Overthinking. El resultado es un modelo de texto sin censura (las restricciones de rechazo se han eliminado en gran medida) orientado a despliegue local en GPUs de consumo.

La propuesta principal del artefacto es encajar un modelo MoE de 26B en tarjetas de 16 GB de VRAM manteniendo contexto largo: según la model card, en una RTX 5060 Ti el modelo completo cabe en GPU con 64K de contexto sin spill, usando cuantización IQ3_M de 12,0 GiB. El autor lo presenta como la mejor build para GPUs NVIDIA de 16 GB y también como la build más rápida en Mac (65,2 tok/s en un M3 Max con Splash).

Es relevante ahora por dos motivos contrapuestos. Por un lado, demuestra técnicas de cuantización con imatrix calculada sobre la fuente de precisión completa y ofrece métricas de divergencia KL frente a la referencia. Por otro, el propio autor ha marcado el repositorio como superado (superseded): en pruebas con el agente de código pi, esta build entró en bucle de llamadas a herramientas (286 llamadas idénticas seguidas) y en otra ejecución se detuvo a mitad de tarea. El autor recomienda migrar a las builds Unbound v3 + Fast + pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; layout `inkling2_loop` |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en RTX 5060 Ti (16 GB) sin spill con `-ub 128`; hasta 128K configurado en Splash (Mac) |
| Tipos de cuantizacion | IQ3_M (esta build, 12,0 GiB); IQ4_NL (16,4 GiB); IQ4_NL-16GB (14,0 GiB); oQ4e en la build sucesora para Apple Silicon |
| Idiomas soportados | no disponible (modelo solo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `imatrix-full-precision.gguf` y `mtp.safetensors` (drafter oficial DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 26,07 B de parámetros totales, según el dato de safetensors del modelo original. El layout de pesos se denomina `inkling2_loop` y es el mismo que emplea el GGUF de thiagovelsa, lo que garantiza compatibilidad con llama.cpp, LM Studio y Splash. El modelo es exclusivamente de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada.

La build que nos ocupa es una reconstrucción de precisión de release que combina tres componentes sobre el modelo base: Lucebox Fast (optimización de velocidad), Unbound v2.1 (eliminación de rechazos, es decir, versión sin censura) y Anti-Overthinking (reducción del razonamiento excesivo). La matriz de importancia (imatrix) se calculó sobre esa fuente de precisión completa, no sobre una cuantización previa, lo que explica la calidad de la IQ3_M. El repositorio incluye además el drafter oficial DSpark en `mtp.safetensors` (607 MiB), pensado para decodificación especulativa, aunque llama.cpp no ejecuta drafter para este modelo según la model card.

## Capacidades

- Generación de texto conversacional y finalización de texto (`text-generation`, etiqueta `conversational`).
- Generación de código: en el subconjunto de 40 problemas de HumanEval obtiene 38/40 con ejecución real de los tests.
- Uso como agente de código: soporta tool calling y bucles agénticos multi-paso a través del agente pi, aunque con fallos documentados de bucle (ver limitaciones).
- Razonamiento con esfuerzo configurable: la model card menciona niveles `high` y `low` de reasoning effort.
- Capacidad sin censura: el merge Unbound elimina la mayoría de rechazos.
- Compatible con endpoints (`endpoints_compatible`) y con el formato de plantilla Jinja (`--jinja`).
- No soporta visión, audio ni otros modalidades: es solo texto.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre GPU de 16 GB: con 64K de contexto y HumanEval 38/40, el modelo puede resolver tareas de programación en un RTX 5060 Ti sin depender de la nube, manteniendo el código y los datos en la máquina.
- Agente de código en pipelines controlados: el soporte de tool calling y el formato Jinja permiten integrarlo con agentes tipo pi o frameworks propios; conviene monitorizar bucles de llamadas idénticas por los fallos reportados.
- Despliegue en Mac con contexto largo: en un M3 Max con Splash alcanza 65,2 tok/s y permite configurar hasta 128K de contexto, adecuado para análisis de repositorios o documentos extensos en local.
- Generación de texto sin restricciones para investigación: al ser una build sin censura, sirve para estudiar comportamiento de modelos sin filtrado, con la responsabilidad de aplicar el filtrado que requiera la aplicación.
- Prototipado rápido con LM Studio o llama.cpp: el formato GGUF y el layout estándar permiten cargarlo directamente en herramientas de escritorio para pruebas de prompts y evaluación cualitativa.
- Evaluación de cuantizaciones: el repositorio incluye la imatrix de precisión completa y métricas de divergencia KL, útil para comparar el impacto de IQ3_M frente a IQ4_NL en tareas de código y documentación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| HumanEval (subconjunto fijo de 40 problemas, ejecutado) | 38/40 | Greedy, reasoning effort `high`, máx. 8.192 tokens por problema |
| Tarea agente pi (3 bugs, 4 tests fallando, 3 ejecuciones) | 3/3 | RTX 5060 Ti |
| Throughput en RTX 5060 Ti | ~58-60 tok/s | Prompt corto, llama.cpp |
| Throughput en M3 Max (Splash) | 65,2 tok/s | Build más rápida en Mac según el autor |

Calidad de cuantización frente a la reconstrucción de precisión completa (llama.cpp `--kl-divergence`, 60 × 512 tokens de código y documentación reservados):

| Build | Tamano | KL medio | KL percentil 99 | Top-1 coincidente | PPL vs referencia |
|---|---:|---:|---:|---:|---:|
| thiagovelsa IQ4_NL | 16,4 GiB | 0,0082 | 0,121 | 97,9 % | +0,29 % |
| IQ4_NL-16GB | 14,0 GiB | 0,0145 | 0,199 | 97,1 % | +1,04 % |
| IQ3_M (esta build) | 12,0 GiB | 0,0223 | 0,293 | 96,5 % | +0,39 % |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos más caché KV de aproximadamente 40 KB por token en q8_0; con 64K de contexto cabe en 16 GB sin spill usando `-ub 128`.
- GPU probada: RTX 5060 Ti (16 GB), headless, build b12776 con CUDA 13.5.
- En la misma tarjeta, la build IQ4_NL-16GB (14,0 GiB) solo admite unos 24K de contexto; la IQ3_M admite 64K.
- Cabe en GPUs de consumo de 16 GB; en tarjetas de 24 GB (RTX 4090, RTX 3090) habría margen para contexto mayor o batch más grande, aunque no se documenta en la información disponible.
- Mac: M3 Max (GPU de 40 núcleos, 128 GB, 400 GB/s) con Splash 1.7.3 / oMLX 0.8.4 y DFlash2 como drafter.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Splash (Mac), oMLX; el repositorio indica compatibilidad con endpoints.
- Ajustes recomendados en llama.cpp: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -b 512 -c 65536 --jinja --temp 0.6 --top-p 0.95`.
- Con `-ub 512` (por defecto) hay spill ya a 64K porque el buffer de cómputo crece con el batch; con `-ub 128` hay un spill de unos 0,4 GB a 80K.
- En Windows, configurar CUDA - Sysmem Fallback Policy en "Prefer No Sysmem Fallback" para que la falta de VRAM dé error en lugar de ralentización silenciosa.
- Throughput: ~58-60 tok/s en RTX 5060 Ti con prompt corto; 65,2 tok/s en M3 Max con Splash. llama.cpp no ejecuta drafter para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink IQ3_M (esta build) | 26,07 B (MoE) | 64K en 16 GB | GGUF IQ3_M, 12,0 GiB | Apache 2.0 | HumanEval 38/40; bucles en agente pi; marcada como superseded |
| thiagovelsa Inkling-2-Mini-Unbound-Fast-AntiOverthink IQ4_NL | 26,07 B (MoE) | menor que IQ3_M en 16 GB | GGUF IQ4_NL, 16,4 GiB | Apache 2.0 | Mejor KL (0,0082) y top-1 (97,9 %), pero no cabe en 16 GB con contexto largo |
| IQ4_NL-16GB (misma familia) | 26,07 B (MoE) | ~24K en RTX 5060 Ti | GGUF IQ4_NL, 14,0 GiB | Apache 2.0 | Compromiso entre tamano y contexto |
| Inkling-2-Mini-Unbound-v3-Fast-pi (sucesora recomendada) | 26,07 B (MoE) | no disponible | GGUF IQ3_M y oQ4e | Apache 2.0 | 8 ejecuciones sin bucles, 3,9 min de media, 38 llamadas a herramientas |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Repositorio marcado como superseded por el propio autor: recomienda usar Unbound v3 + Fast + pi en su lugar; los archivos se mantienen solo por reproducibilidad.
- Fallo documentado en bucle agéntico: en una de dos ejecuciones con el agente pi realizó 286 llamadas idénticas seguidas antes de ser detenido; en la otra se paró a mitad de tarea.
- Usuarios reportaron que toma las instrucciones de forma demasiado literal y repite llamadas a herramientas en pi.
- Modelo sin censura: el merge Unbound elimina la mayoría de rechazos; la responsabilidad del filtrado recae en la aplicación.
- Pruebas limitadas: un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea agéntica pequeña; no hay validación a gran escala.
- Contexto limitado a 64K en GPUs de 16 GB por el tamano de la caché KV (~40 KB por token en q8_0), superior a lo esperado por las visitas de atención completa.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el modelo es solo texto y no se especifica cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura puede implicar obligaciones adicionales de moderación según el contexto de despliegue.
- En Windows, sin configurar la política de fallback de memoria, la falta de VRAM provoca ralentización silenciosa en lugar de error.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF
- Sucesora para Apple Silicon (oQ4e): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Sucesora para llama.cpp / 16 GB (IQ3_M): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Fuente del finetune: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Lucebox: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Variante nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Agente pi: `@earendil-works/pi-coding-agent` (paquete npm)
