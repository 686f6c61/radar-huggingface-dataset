# fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk

## Resumen

Qwen4-35B-A3B-FP8-EXL3-6bit-trunk es un overlay de cuantización publicado por el usuario fly9i sobre el modelo oficial Qwen/Qwen4-35B-A3B-FP8. No se trata de un modelo independiente, sino de un conjunto de tensores que re-cuantiza parte del trunk en BF16 a códigos trellis EXL3 de 6 bits (K=6), manteniendo los expertos enrutados y la tabla PLE como tensores FP8 oficiales. El resultado es un formato mixto (expertos FP8 oficiales + trunk EXL3 + BF16 remanente) que requiere un motor de inferencia personalizado y no es cargable directamente por exllamav3 ni por transformers.

El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos (según la nomenclatura A3B), del que no se dispone de ficha técnica detallada en la información proporcionada. La contribución del overlay es reducir el coste de decodificación: en un nodo DGX Spark (GB10) un paso de decode sin especulación baja de 27,7 ms con FP8 oficial a 20,9 ms con la variante E6A y 19,3 ms con E6AH, con incrementos de throughput servido del 12-27% y 16-34% respectivamente.

La relevancia actual reside en que demuestra una vía práctica de compresión selectiva del trunk en modelos MoE grandes sin degradar significativamente la distribución de salida: la divergencia KL frente al modelo BF16 original se mantiene en 0,029-0,030, y la concordancia top-1 frente al FP8 oficial es del 96,0-96,2%. La licencia Apache-2.0 heredada del base facilita su uso comercial, aunque la dependencia de un motor custom limita su adopción inmediata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con trunk híbrido (GDN, QSA, HC, PLE, MTP); detalles completos no disponibles |
| Parámetros totales | 35B (según nomenclatura del base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (según nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 trellis 6 bits (K=6) en trunk; FP8 en expertos enrutados y tabla PLE; BF16 remanente |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores `.trellis` y BF16/FP8) |
| Variantes | E6A (261 lineales EXL3) y E6AH (423 lineales EXL3, recomendada) |
| Tamaño del overlay | 1,35 GiB (E6A) / 1,59 GiB (E6AH); repo total 3,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un MoE con expertos enrutados y una serie de componentes que la model card del overlay identifica por siglas: GDN (proyecciones qkv/z/out), QSA (q/k/v/o/indexer), shared expert, lm_head, router, HC (down/up e inject rows), proyecciones PLE y MTP. La información disponible no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO en el base.

El overlay se genera con exllamav3 `quantize_exl3` en modo K=6, calibrado con Hessiano y partiendo de los pesos BF16 originales (no de los FP8). La variante E6A cuantiza 261 capas lineales (GDN, QSA, shared expert y lm_head); E6AH añade las capas HC down/up en los 81 sitios, totalizando 423 lineales. Los tensores `.trellis` sombrean a los BF16 del mismo nombre al superponerse sobre el repo FP8 oficial. La innovación principal es la cuantización selectiva del trunk manteniendo los expertos en FP8, lo que preserva la precisión del routing MoE (sensible a perturbaciones) mientras reduce el coste de las operaciones densas del trunk.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin datos específicos en la información disponible.
- Generación de código y matemáticas: presumiblemente soportadas por el base, pero no verificadas en la documentación del overlay.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- La model card no documenta capacidades funcionales del modelo, solo métricas de fidelidad de la cuantización.

## Casos de uso

- Despliegue en hardware con memoria limitada: el overlay reduce el peso del trunk a 1,35-1,59 GiB adicionales sobre el repo FP8, permitiendo servir el modelo en nodos con VRAM ajustada como el DGX Spark (GB10) citado en las mediciones.
- Inferencia de baja latencia en producción: la reducción del paso de decode de 27,7 ms a 19,3 ms (E6AH) y el aumento de throughput del 16-34% lo hacen adecuado para servicios interactivos donde la latencia por token es crítica.
- Evaluación comparativa de técnicas de cuantización: las métricas KL y de concordancia top-1 permiten usar el overlay como referencia para estudiar el impacto de la cuantización selectiva del trunk en modelos MoE.
- Investigación sobre robustez del routing MoE: la observación de que cualquier perturbación visible del trunk altera las selecciones top-8 y de bloque convierte este overlay en un banco de pruebas para estudiar la sensibilidad del enrutamiento.
- Servicio en clústeres con motores custom: entornos que ya dispongan de un motor de inferencia capaz de cargar el formato mixto (FP8 + EXL3 + BF16) pueden beneficiarse del ahorro de latencia sin cambiar de modelo base.
- Reproducción de experimentos de cuantización: la separación en variantes E6A y E6AH con métricas publicadas facilita replicar y extender el estudio con otros valores de K o calibraciones.

## Benchmarks y rendimiento

| Pesos | KL vs BF16 original | KL vs FP8 oficial | Concordia top-1 vs FP8 |
|---|---:|---:|---:|
| FP8 oficial | 0,0277 | 0,0045 (suelo numérico) | 98,6% |
| E6A | 0,0290 | 0,0193 | 96,2% |
| E6AH | 0,0295 | 0,0212 | 96,0% |

Mediciones de latencia y throughput en DGX Spark (GB10), paso de decode sin especulación:

| Pesos | Decode por paso | Throughput servido |
|---|---:|---:|
| FP8 oficial | 27,7 ms | referencia |
| E6A | 20,9 ms | +12-27% |
| E6AH | 19,3 ms | +16-34% |

Conjunto de evaluación: held-out de 54.566 filas puntuadas con teacher forcing. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el overlay añade 1,35 GiB (E6A) o 1,59 GiB (E6AH) sobre el repo FP8 oficial; el total depende del base (35B en FP8, aproximadamente 35 GB más overhead).
- GPU recomendadas: DGX Spark (GB10) validado en las mediciones; para el base completo se requiere probablemente A100 80 GB, H100 o configuraciones multi-GPU, aunque no se especifica en la información disponible.
- Consumer GPU: no cabe en GPU de consumo individuales por el tamaño del base; el overlay por sí solo no es suficiente para inferencia.
- Opciones de despliegue: exclusivamente mediante motor de inferencia custom capaz de cargar el formato mixto; no es cargable por exllamav3 ni transformers tal cual.
- Latencia y throughput: 19,3-20,9 ms por paso de decode sin especulación en DGX Spark; throughput servido 12-34% superior al FP8 oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales, ~3B activos | no disponible | Apache-2.0 | safetensors FP8 | Oficial, cargable por motores estándar |
| Este overlay (E6AH) | 35B totales, ~3B activos | no disponible | Apache-2.0 | safetensors mixto FP8+EXL3+BF16 | No standalone, requiere motor custom |
| Cuantización 8-bit RTN del trunk | 35B totales, ~3B activos | no disponible | Apache-2.0 | safetensors | Referencia de KL 0,0199 vs FP8, citada en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no es standalone: solo contiene tensores overlay y requiere copiar o enlazar todos los archivos del repo FP8 oficial más los de una carpeta de variante.
- No es cargable por exllamav3 ni transformers; exige un motor de inferencia personalizado, lo que limita su uso en producción sin desarrollo adicional.
- La divergencia KL frente al FP8 oficial es de 0,019-0,021, con concordancia top-1 del 96%, lo que implica un 4% de discrepancias en la selección de token respecto al modelo oficial.
- El KL del modelo es escalonado: cualquier perturbación visible del trunk altera selecciones MoE top-8 y de bloque, por lo que ~0,02 frente al FP8 es el suelo para cualquier cuantización del trunk (8-bit RTN mide 0,0199).
- Sesgos conocidos: no documentados en la información disponible; se heredan del modelo base.
- Riesgo de alucinación: no cuantificado en la documentación; se hereda del base.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un motor custom puede condicionar el despliegue real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
