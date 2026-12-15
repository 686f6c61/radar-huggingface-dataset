# CK0607/sob-checkpoints-r16

## Resumen

`CK0607/sob-checkpoints-r16` es un repositorio de checkpoints experimentales derivados de Qwen3.5, publicado por el usuario CK0607 en Hugging Face. No se trata de un modelo único, sino de un contenedor con varios exports independientes en formato safetensors que deben descargarse y usarse por separado, seleccionando la carpeta deseada como ruta del modelo. El autor lo describe explícitamente como checkpoints de investigación sin evaluación de rendimiento ni idoneidad para producción.

Los nombres de las carpetas indican variantes con etiquetas como `soup50` (posiblemente un model soup o promedio de pesos), `8p95b` (sugiriendo aproximadamente 8,95 mil millones de parámetros) y `fp8` (cuantización en punto flotante de 8 bits), además de una variante `-text-` que apunta a un export solo de texto. El tamaño total del repositorio es de 41,5 GB, coherente con varios exports de un modelo de ese orden de magnitud. No hay información pública sobre licencia, idiomas, arquitectura detallada ni pipeline.

Su relevancia es limitada y de carácter experimental: resulta útil para quien quiera inspeccionar o reproducir variantes intermedias de ajuste de Qwen3.5, pero no hay evidencia publicada de calidad, seguridad ni soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5, arquitectura concreta no especificada) |
| Parametros totales | no disponible (el nombre de carpeta sugiere ~8,95B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (según nombre de carpeta); variantes sin cuantizar también presentes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los artefactos son exports de Qwen3.5, un modelo de la familia Qwen, pero no se detalla si se trata de un transformer denso o de una variante MoE, ni el número exacto de capas, cabezas o dimensión oculta. El sufijo `soup50` sugiere un promedio de pesos (model soup) sobre checkpoints intermedios, y `R16`/`R18` podrían referirse a rondas o revisiones de entrenamiento, aunque esto es una inferencia a partir de la nomenclatura y no está confirmado por el autor.

No se aportan datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye un archivo `SHA256SUMS` con los digests de cada fichero de pesos, lo que permite verificar integridad tras la descarga.

## Capacidades

- Generación de texto: capacidad esperable por ser un derivado de Qwen3.5, aunque no evaluada en este repositorio.
- Razonamiento y matemáticas: no disponible; sin benchmarks ni pruebas publicadas.
- Generación de código: no disponible; sin evidencia específica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Existe una variante `-text-` que sugiere un export solo de texto, pero no se detalla si otras variantes incluyen multimodalidad.

## Casos de uso

- Investigación sobre model soups: el sufijo `soup50` permite estudiar cómo el promedio de pesos afecta a la estabilidad y al rendimiento frente a los checkpoints individuales, comparando las variantes `R16` y `R18`.
- Análisis de cuantización fp8: las carpetas `fp8` y sin sufijo permiten medir el impacto de la cuantización a 8 bits en perplejidad, latencia y tamaño en disco sobre el mismo modelo base.
- Reproducción de experimentos académicos: el archivo `SHA256SUMS` facilita la verificación de integridad en pipelines de evaluación reproducibles.
- Comparación de exports texto vs. completo: la variante `-text-` sirve para aislar el comportamiento del componente de texto frente a exports potencialmente multimodales.
- Punto de partida para fine-tuning posterior: los checkpoints intermedios pueden usarse como inicialización en experimentos de ajuste supervisado, siempre que se respete la licencia del modelo base (no disponible aquí).
- Auditoría de artefactos: el repositorio permite inspeccionar la estructura de pesos y metadatos de exports de Qwen3.5 sin necesidad de acceso a los checkpoints originales del autor del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repo (41,5 GB repartidos en varios exports) y en el nombre `8p95b`, cada export individual rondaría los 9 GB en fp8 y aproximadamente 18 GB en precisión de 16 bits, pero son estimaciones no confirmadas.
- GPU recomendadas: no disponibles. Un modelo de ~9B en fp8 podría caber en GPUs consumer de 16-24 GB (RTX 4080, RTX 4090) y en datacenter (A100, H100), pero no hay datos del autor.
- Cabe en consumer GPU: probablemente sí en fp8 con 16 GB o más, sin confirmar.
- Opciones de despliegue: no documentadas. Al estar en safetensors, sería compatible con frameworks estándar (vLLM, TGI, transformers) si la arquitectura subyacente lo permite, pero no se indica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CK0607/sob-checkpoints-r16 | no disponible (~8,95B según nombre) | no disponible | no disponible | Hugging Face, repo experimental |
| Qwen3.5 (modelo base) | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo oficial de Qwen) |
| Qwen2.5-7B / Qwen3-8B (referencia de la familia) | ~7-8B | hasta 128K en algunas variantes | Apache 2.0 en versiones abiertas (verificar) | Hugging Face |

La comparación directa no es posible con los datos disponibles: el repositorio no declara parámetros, contexto ni licencia, y no hay benchmarks. Cualquier comparación con modelos de la familia Qwen debe hacerse contra el modelo base oficial, no contra estos checkpoints experimentales.

## Limitaciones y advertencias

- El autor declara explícitamente que son checkpoints de investigación y que no se ha evaluado su rendimiento ni su idoneidad para producción.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen3.5 antes de cualquier uso.
- No se declaran idiomas soportados ni longitud de contexto.
- Riesgo de alucinación y sesgos: no evaluados; al ser checkpoints intermedios o promediados, el comportamiento puede ser inestable.
- La nomenclatura (`soup50`, `R16`, `R18`, `8p95b`, `fp8`) sugiere el contenido de cada carpeta, pero no está documentada formalmente; conviene verificar cada export antes de usarlo.
- El repositorio ocupa 41,5 GB, por lo que la descarga completa es costosa; es preferible descargar solo la carpeta necesaria.
- Sin pipeline declarado, no se garantiza compatibilidad directa con `transformers` u otros frameworks sin configuración adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-r16
- Modelo base de referencia (Qwen): no se proporciona enlace en la información disponible.
