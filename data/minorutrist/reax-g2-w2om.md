# minorutrist/reax-g2-w2oM

## Resumen

Reax-g2-w2oM es un modelo de lenguaje publicado en Hugging Face por el usuario minorutrist bajo licencia Apache 2.0 y acceso restringido (gated). Los metadatos lo etiquetan con el tag `gemma4`, lo que sugiere que se trata de un derivado o fine-tuning de la familia Gemma 4 de Google, aunque no se dispone de documentación oficial que confirme la relación exacta ni el proceso de entrenamiento aplicado.

El checkpoint contiene 31.273.088.876 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 31B. El repositorio ocupa 62,6 GB, un tamaño coherente con pesos en precisión BF16/FP16 sin cuantizar. No se ha publicado información sobre arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni idiomas soportados.

La relevancia de esta ficha es limitada por la escasez de información pública: el modelo acumula 4 descargas y 0 likes, no tiene model card descriptiva ni benchmarks publicados. Se documenta aquí lo estrictamente verificable a partir de los metadatos del repositorio, marcando explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere base de la familia Gemma 4) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El tag `gemma4` en los metadatos de Hugging Face apunta a que el checkpoint parte de un modelo de la familia Gemma 4, pero no se especifica si se trata de un fine-tuning completo, un ajuste con LoRA fusionado, una destilación o una modificación estructural. Tampoco se documenta si emplea atención estándar, atención lineal, arquitectura híbrida o mezcla de expertos.

Respecto al entrenamiento, se desconoce el número de tokens utilizados, la composición del dataset, la posible aplicación de RLHF, DPO u otras técnicas de alineación, así como cualquier innovación técnica como decodificación especulativa o modos de razonamiento extendido. Toda esta información debe considerarse no disponible.

## Capacidades

- No se dispone de documentación que detalle las capacidades del modelo.
- Por su tamaño (31B) y su presumible base Gemma 4, es razonable esperar generación de texto, razonamiento y código, pero no hay confirmación oficial.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dada la ausencia de documentación y benchmarks, los casos de uso que siguen son orientativos y deben validarse empíricamente antes de cualquier despliegue en producción:

- Evaluación comparativa interna: servir como checkpoint de referencia en pruebas A/B frente a otros modelos de ~31B para tareas de generación de texto, midiendo calidad con conjuntos de evaluación propios.
- Fine-tuning específico de dominio: al estar bajo Apache 2.0 y publicarse en safetensors, puede emplearse como base para ajuste supervisado en dominios verticales (legal, sanitario, financiero) siempre que se valide su calidad base.
- Generación de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales sin las restricciones de otras licencias de modelos abiertos.
- Investigación sobre linaje de modelos: útil para estudiar cómo se comportan derivados no documentados de la familia Gemma 4 frente al modelo original.
- Prototipado de pipelines de inferencia: su formato safetensors permite cargarlo con frameworks estándar (transformers, vLLM) para validar infraestructura antes de comprometerse con un modelo definitivo.
- Experimentación académica con modelos de acceso restringido: el gate permite controlar quién accede, lo que puede interesar en estudios que requieran trazabilidad de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 17-20 GB (requiere generar los pesos GGUF/AWQ, no incluidos en el repo).
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPU (2× RTX 4090 24 GB con tensor parallelism).
- Consumer GPU: en BF16 no cabe en ninguna GPU de consumo actual; en 4 bits podría ejecutarse en una RTX 4090 o RTX 5090 con llama.cpp u Ollama, sujeto a validación.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp (previa conversión a GGUF). No hay configuraciones oficiales publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reax-g2-w2oM | 31,27B | no disponible | Apache 2.0 | Gated en HF |
| Gemma 2 27B (referencia de tamano) | 27B | 8K | Gemma license | Abierto |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Abierto |
| Mistral Small 24B | 24B | 128K | Apache 2.0 | Abierto |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que solo se comparan parámetros, licencia y disponibilidad. Los datos de los modelos de referencia corresponden a sus especificaciones públicas conocidas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, sesgos o evaluación, lo que impide auditar el modelo.
- Riesgo elevado de alucinación y comportamientos no caracterizados al no existir evaluación publicada.
- Sesgos desconocidos: al no documentarse la composición del dataset, no puede estimarse el sesgo demográfico, cultural o lingüístico.
- Idiomas soportados sin confirmar: no debe asumirse cobertura multilingüe.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para uso automatizado o en CI/CD.
- Licencia Apache 2.0 declarada, pero al ser un derivado no verificado de Gemma 4 conviene revisar si las condiciones de la licencia original de Gemma imponen restricciones adicionales que prevalezcan.
- Popularidad mínima (4 descargas, 0 likes): no hay evidencia de comunidad, mantenimiento ni soporte.
- Fecha de creación futura en los metadatos (2026-12-01): conviene verificar la autenticidad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/minorutrist/reax-g2-w2oM
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
