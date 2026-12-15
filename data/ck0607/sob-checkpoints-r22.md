# CK0607/sob-checkpoints-r22

## Resumen

`CK0607/sob-checkpoints-r22` es un repositorio de checkpoints experimentales derivados de Qwen3.5, publicado por el usuario CK0607 en Hugging Face. No es un modelo único, sino un contenedor con cuatro exportaciones independientes: dos variantes denominadas `antidoom` y dos denominadas `star`, cada una en versión de texto con cuantización FP8 y en versión completa. Todas comparten el sufijo `8p95b`, que sugiere aproximadamente 8,95 mil millones de parámetros, aunque el autor no lo confirma explícitamente en la model card.

El propósito declarado es la investigación: el autor indica que son checkpoints de investigación y que no se ha evaluado su rendimiento ni su idoneidad para producción. El repositorio ocupa 61,1 GB y contiene únicamente pesos en formato `safetensors`, junto con un archivo `SHA256SUMS` para verificar la integridad de cada fichero.

Su relevancia actual es limitada pero informativa: sirve como ejemplo de publicación de variantes experimentales de una familia de modelos Qwen3.5, con nomenclatura que apunta a experimentos de mitigación de colapso de entrenamiento (`antidoom`) y de ajuste o selección de checkpoints (`star`). Al no existir model card técnica, licencia ni idiomas declarados, cualquier uso debe tratarse como exploratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints derivados de Qwen3.5; el autor no detalla la arquitectura) |
| Parametros totales | No disponible de forma explícita; el sufijo `8p95b` sugiere aproximadamente 8,95 mil millones |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (variantes `text-fp8`) y precisión completa sin especificar (variantes sin sufijo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (un `model.safetensors` por carpeta) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Lo único que se afirma es que son checkpoints experimentales de Qwen3.5, lo que implica que heredan la arquitectura de esa familia, pero el repositorio no incluye configuración, número de capas, dimensión de atención ni detalles de atención lineal o decodificación especulativa. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

La única información técnica verificable es la organización en cuatro carpetas: `S4-R22-antidoom-8p95b-text-fp8`, `S4-R22-antidoom-8p95b`, `S4-R22-star-8p95b-text-fp8` y `S4-R22-star-8p95b`. Cada una contiene su propio `model.safetensors`, y el archivo `SHA256SUMS` permite comprobar la integridad. Los nombres sugieren dos ejes experimentales (antidoom frente a star) y dos formatos (FP8 para texto frente a precisión completa), pero no se aporta ninguna descripción de qué cambia entre ellos ni de cómo se obtuvieron.

## Capacidades

- Generación de texto: capacidades heredadas de Qwen3.5, no verificadas en este repositorio.
- Razonamiento y matemáticas: no documentadas para estos checkpoints.
- Generación de código: no documentada.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el campo de idiomas está vacío.
- Modo de pensamiento (etiquetas think): no documentado.
- Visión o audio: no documentado; las variantes `text-fp8` sugieren un enfoque exclusivamente textual en esas exportaciones.

## Casos de uso

- Evaluación comparativa de checkpoints experimentales: descargar las cuatro carpetas y medir diferencias de perplejidad, calidad de generación y estabilidad entre `antidoom` y `star`, usando el mismo prompt set para aislar el efecto de cada variante.
- Investigación sobre mitigación de colapso de entrenamiento: la nomenclatura `antidoom` apunta a experimentos contra el colapso durante el entrenamiento; el repositorio permite reproducir y analizar esos checkpoints en un entorno de laboratorio.
- Pruebas de cuantización FP8: comparar la variante `text-fp8` con la versión completa para medir la degradación de calidad y la reducción de memoria en un pipeline de inferencia controlado.
- Estudio de formatos de exportación: cada carpeta es un export independiente, lo que facilita analizar cómo se estructura un `model.safetensors` por variante y validar el flujo de carga con `SHA256SUMS`.
- Reproducción de experimentos académicos: si el autor publica posteriormente resultados, estos checkpoints permiten replicar las mediciones sobre las mismas variantes exactas.
- Análisis de integridad y trazabilidad de artefactos: el archivo `SHA256SUMS` permite integrar la verificación de pesos en un pipeline de MLOps antes de cargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el sufijo `8p95b`, un modelo de aproximadamente 8,95 mil millones de parámetros en FP16 requeriría del orden de 18 GB solo para pesos, y en FP8 del orden de 9 GB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: no disponibles. Por tamaño, las variantes FP8 podrían encajar en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A10), y las versiones completas requerirían GPUs de 24 GB o superiores (A100, H100, L40S) según la precisión efectiva.
- Cabe en GPU de consumo: probablemente sí en el caso de las variantes FP8 en tarjetas de 24 GB, aunque no está confirmado por el autor.
- Opciones de despliegue: no documentadas. Al ser `safetensors`, son compatibles con runtimes habituales como vLLM, TGI o transformers, pero el repositorio no incluye configuración ni instrucciones de carga más allá de indicar que se use la carpeta deseada como ruta del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CK0607/sob-checkpoints-r22 | ~8,95B (sugerido) | No disponible | No disponible | Hugging Face, 0 descargas | Checkpoints experimentales sin evaluar |
| Qwen3.5 (familia base) | No disponible en esta ficha | No disponible | No disponible | Hugging Face | Modelo de referencia del que derivan estos checkpoints |
| Alternativas de ~8-9B open source | Variable | Variable | Variable | Hugging Face | No se dispone de datos suficientes para una comparación rigurosa |

No hay información suficiente para establecer una comparativa cuantitativa fiable con modelos concretos de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que son checkpoints de investigación y que no se ha evaluado su rendimiento ni su idoneidad para producción.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; en la práctica, la ausencia de licencia debe tratarse como restricción total hasta que el autor la aclare.
- No se especifican idiomas soportados, arquitectura, contexto ni datos de entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- El tamaño de 61,1 GB para cuatro variantes de un modelo de ~8,95B sugiere que las versiones completas van en precisión alta; conviene verificar el espacio en disco antes de descargar.
- La nomenclatura `antidoom` y `star` no está explicada; no debe asumirse que indiquen mejoras de calidad sin evidencia.
- Al no haber pipeline declarado, es posible que falten archivos de configuración (`config.json`, tokenizer) y la carga directa con runtimes estándar falle; habría que inspeccionar cada carpeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-r22
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
