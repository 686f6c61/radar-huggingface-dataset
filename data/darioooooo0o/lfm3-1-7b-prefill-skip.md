# darioooooo0o/lfm3-1.7b-prefill-skip

## Resumen

`lfm3-1.7b-prefill-skip` es un conjunto de proyectores de tipo ridge (regresión lineal en forma cerrada) que se acoplan a los pesos oficiales de `LiquidAI/LFM3-1.7B` para acelerar la fase de prefill en contextos largos sin reentrenar el modelo base. El autor es `darioooooo0o`, y la técnica se documenta en un preprint titulado "Closed-Form Prefill Skipping Across Six Open LLMs", con código de reproducibilidad en el repositorio `riceharvest/direct-kv-fill`. No se trata de un modelo nuevo, sino de un artefacto de inferencia: un fichero `.safetensors` de entre 4 y 24 MiB que proyecta los estados de las capas globales de atención que se omiten durante el prefill.

El problema que aborda es el coste cuadrático del prefill en ventanas de contexto largas. En LFM3-1.7B, la arquitectura combina convolución causal (`L=7`) y atención de ventana deslizante (`W=256`) con solo tres capas de atención global (índices 14, 18 y 22). La propuesta mantiene exactos los estados locales de la cola del prompt mediante un "halo cónico" que se estrecha capa a capa, y proyecta únicamente las capas globales omitidas. La decodificación posterior ejecuta las 24 capas originales sin modificar, de modo que la generación es exacta en profundidad completa.

Es relevante porque ofrece un compromiso medible entre tiempo hasta el primer token (TTFT) y fidelidad de recuperación en contexto largo, con tiers conmutables en caliente (sin recargar el modelo base) y con una alternativa de referencia honesta frente a la cuantización de pesos `Q8_0`. El modelo base LFM3-1.7B es un transformer híbrido de 1.700 millones de parámetros de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores ridge en forma cerrada sobre LFM3-1.7B (transformer híbrido con convolución causal y atención de ventana deslizante más capas globales) |
| Parametros totales | Modelo base: 1.700 millones (1.7B). Proyectores: entre 4.2M y 12.6M parámetros según tier |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado de 8K a 64K en RULER; `tail_tokens` por defecto de 4096 |
| Tipos de cuantizacion | No disponible para los proyectores (se distribuyen en bfloat16); el modelo base admite cuantización estándar (se compara con `Q8_0` block-32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (proyectores); pesos base en el formato oficial de `LiquidAI/LFM3-1.7B` |

## Arquitectura y entrenamiento

LFM3-1.7B es un transformer híbrido con 24 capas que alterna mecanismos locales (convolución causal de longitud 7 y atención de ventana deslizante de 256 tokens) con tres capas de atención global en las posiciones 14, 18 y 22. Esta estructura permite que el prefill de las capas locales sea inherentemente acotado, mientras que las capas globales concentran la carga de recuperación de largo alcance. El artefacto `prefill-skip` explota esa asimetría: para un prompt de longitud superior a `tail_tokens`, mantiene exactos los estados locales de la cola mediante un halo cónico que se estrecha capa a capa, y sustituye el cómputo de las capas globales omitidas por una proyección ridge ajustada en forma cerrada.

No hay entrenamiento en el sentido habitual: los proyectores se obtienen resolviendo una regresión ridge sobre pares de estados, de ahí la etiqueta "zero-training". Los pesos base no se modifican en absoluto. El paquete incluye varios tiers (`s=19`, `s=15`, `s=11`, y variantes compact) que difieren en cuántas capas globales se proyectan y en el tamaño del proyector. El tier recomendado es `s=15` (16 MiB, 8.4M parámetros), que omite 9 de 24 capas y proyecta solo las capas globales 18 y 22, manteniendo exacta la capa 14 por su alta carga de recuperación. La decodificación siempre ejecuta las 24 capas originales, y los prompts cortos (longitud menor o igual a `tail_tokens`) caen en prefill exacto con diferencia máxima de 0.0.

## Capacidades

- Aceleración de prefill en contextos largos: reduce el TTFT en eager-PyTorch hasta 1.72× (tier `s=11`) y 1.40× (tier `s=15`) sobre 32K tokens con `tail_tokens=4096`, según mediciones del autor en Intel Arc Pro B70.
- Conmutación en caliente de tiers: permite pasar de `exact` a `s=19`, `s=15` o `s=11` sin recargar el modelo base, útil para pruebas A/B.
- Fallback exacto: prompts cortos se procesan con prefill bit a bit idéntico al modelo original.
- Decodificación exacta en profundidad completa: todos los tokens generados atraviesan las 24 capas sin modificar.
- Evaluación de logits y perplejidad: el método `forward_logits` permite medir NLL y KL sobre prompts largos.
- Hereda las capacidades del modelo base LFM3-1.7B (generación de texto, razonamiento y código), aunque la model card no las detalla.
- Soporte de dispositivos `cuda`, `xpu`, `mps` y `cpu`.

## Casos de uso

- Procesamiento de documentos largos en producción: con `tail_tokens=4096` y el tier `s=15`, se puede reducir el TTFT en pipelines de resumen o extracción sobre documentos de 32K tokens manteniendo una recuperación del 99.7% en RULER a 64K.
- Evaluación de modelos en contextos extensos: el método `forward_logits` con `keep_last` permite calcular perplejidad y KL sobre prompts de decenas de miles de tokens sin reentrenar nada.
- Pruebas A/B de calidad frente a latencia: `clear_projector()` y `load_projector()` permiten comparar la salida exacta con la aproximada en la misma sesión, sin recargar pesos.
- Servicio de agentes con prompts largos: en escenarios donde el prompt del sistema y el historial superan los 8K tokens, el tier `s=11` ofrece hasta 1.72× de aceleración de prefill con una pérdida de recuperación de clave medible (+0.835 nats de NLL en `k2k`).
- Investigación sobre eficiencia de inferencia: el paquete incluye los JSON crudos por experimento y un manifiesto `verified_numbers.json` que mapea cada sección del paper a su fichero de resultados, lo que facilita la replicación.
- Despliegue en hardware de consumo: al no requerir GPU de centro de datos, los proyectores de 8-24 MiB se pueden cargar junto al modelo base en equipos con `mps` o `cpu`, aunque las ganancias medidas son en eager-PyTorch y el autor espera mayores mejoras en motores fusionados.
- Integración en pipelines de CI/CD para regresión de calidad: el script `tests/test_parity.py` permite verificar que la salida aproximada se mantiene dentro de tolerancias antes de desplegar un tier nuevo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (LFM3-1.7B en bfloat16, Intel Arc Pro B70, `tail=4096`; TTFT medido en eager-PyTorch sobre un documento de 32K, mediana de 3 ejecuciones en caliente):

| Tier | Tamano proyector | Capas omitidas (globales proyectadas) | TTFT 32K (`t4096` / `t2048`) | KL_all / KL_key a 32K | Delta NLL `n512` / `k2k` | RULER 8K-64K (64K) |
|---|---|---|---|---|---|---|
| Exact BF16 | 0 MiB | 0 / 24 | 1.00× / 1.00× | 0.0000 / 0.0000 | +0.000 / +0.000 | 100.0% (100.0%) |
| Q8_0 (referencia) | cuantización de pesos | 0 / 24 | no disponible | 0.0023 / 0.0042 | +0.0005 / +0.000 | no disponible |
| Ultra-Lossless `s=19` | 8.0 MiB (4.2M) | 5 / 24 (`[22]`) | 1.19× / 1.21× | 0.0067 / 0.0294 | +0.0109 / +0.087 | no disponible |
| Near-Lossless `s=15` (recomendado) | 16.0 MiB (8.4M) | 9 / 24 (`[18, 22]`) | 1.40× / 1.46× | 0.0088 / 0.0374 | +0.0145 / +0.090 | 98.8% (99.7%) |
| Near-Lossless Compact `s=15` | 8.0 MiB (4.2M) | 9 / 24 (`[18, 22]`) | ~1.40× | 0.0079 / 0.0394 | +0.0124 / +0.146 | 96.6% (98.7%) |
| Fast `s=11` | 24.0 MiB (12.6M) | 13 / 24 (`[14, 18, 22]`) | 1.72× / 1.85× | 0.0409 / 0.4757 | +0.0260 / +0.835 | 98.0% (97.4%) |
| Fast Compact `s=11` | 12.0 MiB (6.3M) | 13 / 24 (`[14, 18, 22]`) | ~1.72× | no disponible | +0.0288 / +0.970 | 97.7% (96.2%) |

El autor indica que RULER cubre 214 ítems needle-in-prefix en 4 tareas NIAH entre 8K y 64K, con intervalos de confianza del 95% por bootstrap de clúster. La comparación con `Q8_0` es explícita: la cuantización de pesos mantiene un `KL_all` unas 3.8 veces menor y un `KL_key` unas 8.9 veces menor que el tier `s=15`, aunque operan sobre ejes ortogonales (memoria de pesos frente a FLOPs de prefill).

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.7B en bfloat16 ocupa aproximadamente 3.4 GB; los proyectores añaden entre 8 y 24 MiB, un coste despreciable.
- GPU recomendadas: el autor midió en una Intel Arc Pro B70; la API soporta `cuda`, `xpu`, `mps` y `cpu`. No se publican cifras para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo base en bfloat16 cabe en GPUs de consumo con 8 GB o más de VRAM; con cuantización del base, en tarjetas de 4-6 GB. Los proyectores no cambian este requisito.
- Opciones de despliegue: el paquete se instala en modo editable (`pip install -e ".[hub]"`) y se usa con PyTorch eager. El autor señala que motores fusionados como vLLM, SGLang o llama.cpp deberían obtener mayores ganancias, pero no aporta cifras para ellos.
- Latencia y throughput: TTFT relativo de 1.40× (`s=15`) y 1.72× (`s=11`) sobre 32K en eager-PyTorch; no se publican valores absolutos en milisegundos ni throughput de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lfm3-1.7b-prefill-skip` (este) | 1.7B base + 4.2M-12.6M proyector | Evaluado 8K-64K | Aceleración de prefill sin entrenamiento sobre LFM3-1.7B | Apache 2.0 | Hugging Face (105 descargas) |
| `LiquidAI/LFM3-1.7B` | 1.7B | No disponible en la información | Modelo base híbrido sin aceleración | No disponible en la información | Hugging Face (oficial) |
| `Q8_0` sobre LFM3-1.7B | 1.7B | Igual que el base | Cuantización de pesos block-32 | Depende del base | Referencia interna del paper |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparativa se limita al modelo base y a la referencia de cuantización del propio autor.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar los pesos oficiales de `LiquidAI/LFM3-1.7B` y el paquete `lfm3_prefill_skip`; no funciona como checkpoint independiente en pipelines estándar de transformers.
- Las ganancias de TTFT están medidas en eager-PyTorch sobre una Intel Arc Pro B70; no hay cifras para CUDA, A100, H100 ni para motores fusionados, por lo que la extrapolación a producción es incierta.
- El tier `s=11` degrada notablemente la recuperación de tokens clave (`k2k` delta NLL de +0.835 nats y `KL_key` de 0.4757), lo que puede afectar a tareas de recuperación exacta en contexto largo.
- El tier `s=15` recomendado sigue perdiendo fidelidad frente a la cuantización `Q8_0` en `KL_all` y `KL_key`; no es una alternativa equivalente a la cuantización, sino complementaria.
- Los prompts con longitud menor o igual a `tail_tokens` no se benefician de la aceleración, ya que caen en prefill exacto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del artefacto; estos heredan los del modelo base, cuya model card no se incluye en la información disponible.
- La licencia Apache 2.0 del artefacto no exime de verificar la licencia del modelo base para uso comercial.
- El repositorio tiene 0 likes y 105 descargas, y el preprint no está publicado en una venue revisada por pares según la información disponible; conviene tratar los resultados como preliminares.
- El README original está truncado en la sección de citación, por lo que pueden faltar referencias o instrucciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/lfm3-1.7b-prefill-skip
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del fitter y reproducibilidad: https://github.com/riceharvest/direct-kv-fill
- Preprint: `paper.pdf` (referenciado en el repositorio de Hugging Face, sin URL absoluta en la información disponible)
