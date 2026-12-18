# doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality

## Resumen

Hy4-flash-VeloQ1-3.35bpw-Quality es una cuantización de precisión mixta del modelo tencent/Hy4-flash, publicada por el usuario doth4580 bajo el formato VeloQ1. Se trata de un empaquetado de cuantización heterogénea a 3,35 bits por peso (bpw) con esquema RTAQ Asym-TFQ5 aplicado a los expertos enrutados de la arquitectura MoE, manteniendo el núcleo denso y la espina dorsal en BF16/FP32 al 100 % ("Gold"). El resultado es un backbone de aproximadamente 78 GiB más tablas Engram compartidas externas.

El modelo base, tencent/Hy4-flash, es un modelo MoE desarrollado por Tencent, pero la información disponible no detalla su número de parámetros, longitud de contexto ni datos de entrenamiento. La relevancia de esta ficha radica en que documenta una cuantización de bajo bit-width orientada a calidad (la variante "Quality" del pack VeloQ1), pensada para reducir el peso en disco y memoria de un MoE grande manteniendo los componentes críticos en precisión completa.

El repositorio ocupa 9,3 GB y depende de las tablas Engram externas alojadas en el repositorio original de tencent/Hy4-flash, por lo que no es autocontenido: requiere enlazar el directorio `engram_source` a una copia local del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con núcleo denso y tablas Engram externas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VeloQ1 3,35 bpw heterogéneo; RTAQ Asym-TFQ5 en expertos enrutados (rate_x2 <= 8); BF16/FP32 en núcleo denso y espina dorsal |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (148 shards; 4 shards Engram externos en tencent/Hy4-flash) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura de mezcla de expertos (MoE). La cuantización VeloQ1 aplica un esquema heterogéneo: los expertos enrutados se cuantizan a 3,35 bits por peso mediante RTAQ Asym-TFQ5, con el límite `rate_x2 <= 8`, mientras que el núcleo denso y la espina dorsal se conservan íntegramente en BF16/FP32 ("Gold"). El backbone resultante pesa aproximadamente 78 GiB.

Las tablas Engram (4 shards de embeddings, `model-00001-of-00148.safetensors` a `model-00004-of-00148.safetensors`) permanecen en el repositorio original tencent/Hy4-flash y se referencian de forma externa mediante el enlace `engram_source`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base tencent/Hy4-flash, si bien no se documentan detalles específicos en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue de un MoE grande en hardware con memoria limitada: la cuantización a 3,35 bpw reduce el peso del backbone a unos 78 GiB, lo que permite cargar el modelo en configuraciones de GPU de alta capacidad (por ejemplo, múltiples A100/H100 de 80 GB) donde la versión BF16 completa no cabría.
- Evaluación de la variante "Quality" del pack VeloQ1: útil para investigadores que comparan el impacto de distintos esquemas de cuantización (RTAQ Asym-TFQ5 frente a otras configuraciones) sobre la calidad de generación del modelo base.
- Servir el modelo mediante frameworks de inferencia que soporten safetensors y arquitecturas MoE: el formato de pesos estándar permite integrarlo en pipelines existentes una vez enlazadas las tablas Engram externas.
- Experimentación con modelos MoE cuantizados en entornos de investigación: el tamaño reducido del repositorio (9,3 GB) facilita la distribución y el almacenamiento en caché local frente al modelo base completo.
- Reproducción de benchmarks del modelo base en precisión reducida: permite medir la degradación introducida por la cuantización de los expertos enrutados manteniendo el núcleo denso en BF16/FP32.
- Integración en entornos con almacenamiento restringido: al mantener las tablas Engram fuera del repositorio, se puede compartir una única copia del modelo base entre varias cuantizaciones que referencien el mismo `engram_source`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone cuantizado ocupa aproximadamente 78 GiB, a lo que hay que sumar las tablas Engram externas del modelo base y la memoria de activaciones y KV cache (no cuantificada en la información disponible).
- GPU recomendadas: no disponible de forma explícita; por el tamaño del backbone, se requerirían configuraciones multi-GPU de alta capacidad (por ejemplo, A100/H100 de 80 GB) o GPUs con memoria agregada suficiente.
- ¿Cabe en consumer GPU? No es probable con el backbone de ~78 GiB; no se dispone de datos para confirmarlo.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-VeloQ1-3.35bpw-Quality | no disponible (MoE) | no disponible | no disponible | other | Hugging Face (doth4580) |
| tencent/Hy4-flash (base) | no disponible (MoE) | no disponible | no disponible | no disponible | Hugging Face (tencent) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 3,35 bpw de los expertos enrutados puede introducir degradación de calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El repositorio no es autocontenido: requiere enlazar manualmente `engram_source` a una copia local de tencent/Hy4-flash; sin ese enlace el modelo no puede cargarse.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar la licencia del modelo base tencent/Hy4-flash antes de usarlo en producción.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no está garantizado ni documentado.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan frameworks de inferencia compatibles ni requisitos de hardware verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality
- Modelo base: https://huggingface.co/tencent/Hy4-flash
