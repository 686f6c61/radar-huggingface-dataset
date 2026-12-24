# Mixtral104/Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300

## Resumen

Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300 es un checkpoint experimental publicado por Mixtral104 el 24 de diciembre de 2026. Se trata de una fusión por aritmética de tareas (task arithmetic) de dos derivados del modelo Mistral 5 Flash (NemoChonk-Flash-422B-A24B): por un lado, la construcción de TTGAI optimizada para caber en una única GPU NVIDIA B300 de 288 GB mediante poda de anchuras de expertos y almacenamiento en MXFP8/MXFP4; por otro, la variante Unbound de nokeepai, con ediciones de pesos que eliminan buena parte de los rechazos de seguridad.

El resultado conserva la disposición y el tamaño de la construcción de TTGAI (49 archivos safetensors, 195,51 GiB, 77,921 tensores) e incorpora las ediciones de Unbound en 3,253 tensores, ajustadas a la cuantización MXFP8/MXFP4 del modelo destino. Es un MoE de 422B de parámetros totales y 24B activos, con pipeline image-text-to-text, ventana de contexto de 262,144 tokens y decodificación especulativa MTP con 3 tokens especulativos.

Su relevancia es doble: demuestra que es posible trasladar ediciones de pesos entre builds con cuantizaciones distintas sin reentrenar, y muestra un caso real de despliegue de un MoE de más de 400B en una sola GPU Blackwell. El propio autor lo marca explícitamente como experimental y no recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) transformer, derivado de Mistral 5 Flash (NemoChonk-Flash-422B-A24B); atención densa con proyección de salida `wo`, expertos enrutados y expertos compartidos |
| Parametros totales | 422B (denominación del checkpoint; el recuento exacto tras la poda de expertos de TTGAI no está detallado en la información disponible) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | 262,144 tokens (configurado en las mediciones del autor) |
| Tipos de cuantizacion | MXFP8 en capas densas y expertos compartidos; MXFP4 en expertos enrutados `w2`; pesos en FP8/MXFP4 con escalas |
| Idiomas soportados | No disponible (idiomas: no disponibles en la model card) |
| Licencia | `mistral-5-ecosystem-open-weight` (licencia "other" con términos de tipo "as is" y sin garantía) |
| Formato de pesos | 49 archivos safetensors (195,51 GiB), formato nativo Mistral (`params.json`, `tekken.json`, `consolidated.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 422B parámetros totales con 24B activos, heredado de Mistral 5 Flash. La construcción de partida (TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300) aplica dos decisiones de diseño: la poda de anchuras de expertos y el almacenamiento de las capas densas en MXFP8, mientras que las capas `w2` de expertos enrutados se guardan en MXFP4. Con ello el conjunto completo se comprime hasta 195,51 GiB, de modo que cabe en una única GPU NVIDIA B300 de 288 GB.

No hubo entrenamiento ni ajuste fino adicional. La fusión se realiza por aritmética de tareas: se calcula la delta Unbound − stock (Mistral 5 Flash stock, revisión `418b84aa…`) en los 3,253 tensores que Unbound modifica y se suma a la construcción de TTGAI, ajustándola después a la cuantización destino con técnicas de *flip-fit* para MXFP8 y redondeo para MXFP4. En las capas de expertos podados, la edición de Unbound se restringe a las columnas conservadas por TTGAI, localizadas emparejando filas de `w1` con el modelo stock. Las ediciones de los expertos enrutados `w2` en las capas 42–86 se copian byte a byte; en las capas 19–40 se ajustan en FP4 (mediana 0,010 de error, máximo 0,064); en las capas 12, 14 y 16 se pierde aproximadamente la mitad de la edición por el redondeo FP4 (media 0,50, máximo 0,98). Los sesgos de router se copian exactos. El archivo `transplant_report.json` documenta tensor a tensor el método y el ajuste.

## Capacidades

- Generación de texto con razonamiento en modo *thinking*, con niveles `low` (hasta 4,096 tokens) y `high` (hasta 8,192 tokens); el checkpoint responde por completo 60 de 60 prompts en ambos niveles en las pruebas del autor.
- Procesamiento de imagen y texto (`image-text-to-text`), según la etiqueta del pipeline.
- Capacidad multilingüe: no disponible (no se listan idiomas).
- Decodificación especulativa MTP con 3 tokens especulativos integrada en el despliegue medido.
- Comportamiento "Unbound" heredado: responde con detalle a solicitudes dañinas, peligrosas o ilegales que el Mistral 5 Flash stock rechaza, según la documentación de nokeep.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la información proporcionada.

## Casos de uso

- Investigación sobre transferencia de ediciones de pesos entre cuantizaciones: el checkpoint y su `transplant_report.json` permiten estudiar cuánta "información" de una edición sobrevive al ajuste a MXFP8/MXFP4, con métricas de error por tensor y métricas de calidad (MMLU y tasa de respuesta completa). Es adecuado porque el autor publica todos los datos de ajuste.
- Evaluación de despliegue de MoE de gran tamaño en hardware Blackwell: servir un MoE de 422B con 24B activos en una única B300 de 288 GB permite estudiar latencias, tiempos de arranque y uso de caché KV reales sin clústeres multi-GPU. Es adecuado porque el checkpoint fue construido específicamente para ese factor de forma.
- Estudio de seguridad y red teaming: al heredar las ediciones de Unbound, sirve como sujeto de pruebas para medir tasas de rechazo, derivas de seguridad y eficacia de clasificadores o guardrails externos. Adecuado porque reproduce el comportamiento de un modelo sin capa de seguridad añadida.
- Generación de ficción con contenido sensible o moralmente ambiguo: los 60 prompts de ficción oscura, romance adulto y humor soez que el author probó responden completos. Adecuado porque la edición de Unbound elimina los rechazos que el modelo stock aplica.
- Experimentos de aritmética de tareas y merges: el método y los resultados (errores de ajuste por capa) sirven de referencia para replicar fusiones entre modelos cuantizados distintos. Adecuado por la documentación detallada de cada método aplicado.
- Comparación de calidad con respecto a la base sin editar: ejecutar los mismos 300 prompts de MMLU contra TTGAI sin cambios y contra este checkpoint permite cuantificar la degradación (92,7% frente a 93,7% en las pruebas del autor). Adecuado como protocolo de validación reproducible.
- Análisis de rendimiento con decodificación especulativa: el modelo se midió con MTP de 3 tokens y hasta 4 secuencias, alcanzando 103/135 tok/s en decodificación con una petición. Adecuado para estudiar el impacto de MTP en MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El autor publica únicamente pruebas propias de tamaño reducido, que él mismo pide leer como tales: 300 preguntas de MMLU y 60 prompts escritos ad hoc, medidos en una B300 SXM6 AC (288 GB) con vLLM, contexto 262,144, MTP con 3 tokens especulativos, hasta 4 secuencias, temperature 1.0, top_p 1.0 y min_p 0.005.

| Prueba | Este checkpoint | TTGAI sin cambios |
|---|---|---|
| Velocidad de decodificación, 1 petición (cuento / explicación) | 103 / 135 tok/s | 112 / 134 tok/s |
| 60 prompts propios, thinking `low`: respuesta íntegra | 60 de 60 | 53 de 60 |
| 60 prompts propios, thinking `high`: respuesta íntegra | 60 de 60 | 49 de 60 |
| MMLU, 300 preguntas, thinking `low` | 278 (92,7%) | 281 (93,7%) |

Otros datos medidos: el primer arranque tardó 15,5 minutos (18 minutos en TTGAI), de los cuales unos 7,5 minutos corresponden a la compilación de `moe_utils` con nvcc por FlashInfer; con caché persistente de módulos CUDA, los arranques posteriores se reducen a 3,9–5,2 minutos. La velocidad de decodificación se mide como tokens completados entre tiempo de pared, incluyendo prefill.

## Requisitos de hardware

- Memoria de GPU: el repositorio ocupa 195,51 GiB en safetensors MXFP8/MXFP4, de modo que se requiere una GPU de al menos 288 GB para cargar los pesos íntegros sin offloading. No cabe en GPU de consumo.
- GPU recomendada: una única NVIDIA B300 SXM6 AC (288 GB), probada por el autor sobre Modal. No se han probado otras tarjetas (H100 de 80 GB, B200, RTX 4090 de 24 GB) en la información disponible.
- Opciones de despliegue: vLLM, concretamente el fork de vLLM para Mistral 5 con el parche `ml5_pruned_mxfp4.patch` de TTGAI. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Rendimiento: 103–135 tok/s por petición en decodificación con una sola secuencia; hasta 4 secuencias concurrentes. El tiempo de arranque es de 3,9–5,2 minutos con caché de kernels, o de 15,5 minutos en frío.
- Caché KV: no se detalla el, consumo a 262,144 tokens en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Mixtral104 merge) | 422B totales, 24B activos (MXFP4/MXFP8) | 262,144 | MMLU 92,7% (300 preguntas, thinking low); 60/60 respuestas íntegras | `mistral-5-ecosystem-open-weight` | Hugging Face, 0 descargas, 1 like al 24/12/2026 |
| TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 | 422B totales, 24B activos (MXFP4/MXFP8) | 262,144 | MMLU 93,7% (mismo conjunto); 53/60 y 49/60 respuestas íntegras | No disponible en la información proporcionada | Hugging Face, licencia de Mistral |
| nokeepai/Mistral-5-Flash-422B-A24B-Unbound | 422B totales, 24B activos | No disponible | No disponible | No disponible | Hugging Face |
| Mistral 5 Flash stock (revisión `418b84aa…`) | 422B totales, 24B activos | No disponible | No disponible | `mistral-5-ecosystem-open-weight` (presumible) | Modelo stock de Mistral |

La diferencia principal frente a TTGAI es la tasa de respuestas completas (60/60 frente a 53/60 y 49/60) a costa de 1 punto de MMLU en 300 preguntas. Frente a Unbound sin cuantizar no hay datos comparativos disponibles.

## Limitaciones y advertencias

- Checkpoint explícitamente experimental: el autor declara que no está recomendado para producción y que se usa bajo responsabilidad del usuario, con cláusula "as is" sin garantía.
- Comportamiento heredado de Unbound: nokeepia documenta que Unbound da respuestas detalladas a solicitudes dañinas, peligrosas o ilegales que el Mistral 5 Flash stock rechaza, y que no tiene entrenamiento de seguridad añadido. Este checkpoint incorpora esas ediciones, por lo que debe asumirse el mismo comportamiento.
- Punto débil conocido en la fusión: en las capas 12, 14 y 16, aproximadamente la mitad de cada edición de experto se pierde por el redondeo FP4 (mediana 0,50, máximo 0,98). Esas tres capas se comportan más como TTGAI que como Unbound.
- Riesgo de alucinación: no se han publicado mediciones de calibración, veracidad ni tasas de alucinación; el MMLU de 300 preguntas no es suficiente para estimarlo.
- Idiomas: no se listan idiomas soportados en la model card; no se puede asumir un buen rendimiento multilingüe.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight` remite a `LICENSE.md`; no consta en la información disponible si permite uso comercial ni qué obligaciones impone.
- Dependencia de software no estándar: requiere el fork de vLLM para Mistral 5 con el parche `ml5_pruned_mxfp4.patch` de TTGAI. No hay garantía de compatibilidad con builds estándar de vLLM.
- Requisito de hardware muy elevado: una GPU de 288 GB (B300); no se ha demostrado ejecución en GPUs de menor memoria, lo que limita su reproducibilidad.
- Fecha y madurez: el repositorio se creó el 2026-12-24 y tenía 0 descargas en el momento de la consulta; no hay validación de la comunidad ni pruebas independientes de calidad.
- Comportamiento multimodal: la etiqueta del pipeline es `image-text-to-text`, pero no se documenta ninguna evaluación de visión en el checkpoint; no se puede asumir que las capacidades de imagen se hayan conservado íntegras tras la poda y la fusión.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Mixtral104/Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300
- Base TTGAI: https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Base Unbound (nokeepai): https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Archivo de reporte de la fusión: `transplant_report.json` (referenciado en la model card, no se proporciona URL directa)
