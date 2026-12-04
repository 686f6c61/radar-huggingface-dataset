# KRxEspork-JiWu/JiWu-code-1.3-120.5b-Flash-Lite

## Resumen

JiWu-code-1.3-120.5b-Flash-Lite es un ajuste fino (finetune) del modelo base JiWu-code-1.3-125.5b-Flash, publicado por el usuario KRxEspork-JiWu en Hugging Face. Se trata de un modelo de lenguaje de gran tamano (120.500 millones de parametros segun su denominacion) orientado a tareas de codigo y con un enfoque linguistico especifico en chino tradicional y el contexto de Taiwan. La nomenclatura "Lite" y la reduccion nominal de parametros respecto al modelo base (125.5b frente a 120.5b) sugieren una variante optimizada o podada del modelo original.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. La libreria declarada es transformers y los tags indican compatibilidad con endpoints. No se dispone de informacion publica sobre arquitectura interna, datos de entrenamiento ni resultados de evaluacion.

La relevancia de esta ficha es limitada por la escasez de documentacion oficial: no hay model card sustantiva, pipeline declarado ni benchmarks publicados. Aun asi, se documentan a continuacion las especificaciones deducibles de los metadatos disponibles, marcando explicitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 120.5B (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino; tag explicito Traditional-Chinese y Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers; safetensors presumible, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. Por la libreria declarada (transformers) y la convencion de nombres, cabe esperar un transformer decoder-only, pero no hay confirmacion oficial. Tampoco se detalla si emplea mezcla de expertos (MoE), atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, los metadatos indican que es un finetune del modelo KRxEspork-JiWu/JiWu-code-1.3-125.5b-Flash. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El enfoque declarado en chino tradicional y Taiwan sugiere un ajuste orientado a ese registro linguistico, pero no hay detalles verificables.

## Capacidades

- Generacion de texto y codigo: por su denominacion "code" y su base, se orienta a tareas de programacion, aunque no hay evaluacion publica que lo confirme.
- Soporte multilingue: limitado al chino (tag zh), con enfasis en chino tradicional y variante de Taiwan.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistencia a desarrolladores en chino tradicional: el modelo puede emplearse para autocompletar, explicar y revisar codigo en entornos donde el equipo trabaja en chino de Taiwan, aprovechando su ajuste linguistico especifico.
- Generacion de documentacion tecnica en zh-TW: util para redactar comentarios, README y guias en chino tradicional a partir de codigo o especificaciones.
- Migracion y refactorizacion de bases de codigo: puede apoyar la reescritura de fragmentos y la traduccion de logica entre lenguajes, siempre con revision humana dada la ausencia de benchmarks.
- Chatbot de soporte tecnico en chino tradicional: adecuado para entornos de atencion donde el usuario final escribe en zh-TW, con la cautela de validar el contexto maximo real antes de desplegar.
- Traduccion tecnica chino simplificado a chino tradicional: puede asistir en la localizacion de contenido tecnico hacia la variante de Taiwan.
- Experimentacion e investigacion: como modelo base para estudios de ajuste fino en dominios de codigo y chino tradicional, dado su licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 120.5B parametros, en FP16 se requieren aproximadamente 240 GB de VRAM; en cuantizacion de 8 bits, unos 120 GB; en 4 bits, unos 60-70 GB. Estas cifras son estimaciones teoricas, no confirmadas por el autor.
- GPU recomendadas: para FP16, multiples A100 80GB o H100 80GB (al menos 3-4 unidades); para cuantizacion 4 bits, configuraciones de 2x A100 80GB o 1x H100 80GB podrian ser suficientes.
- Consumer GPU: no cabe en GPUs de consumo individuales (RTX 4090 con 24 GB) ni siquiera en 4 bits; requeriria configuraciones multi-GPU o descarga a CPU/RAM, con latencia muy alta.
- Opciones de despliegue: vLLM, TGI o llama.cpp (si se generan GGUF), aunque no hay confirmacion de soporte oficial para ninguna de ellas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre modelos comparables de la misma familia o categoria con datos verificables de rendimiento, contexto y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Documentacion escasa: no hay model card sustantiva, benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publica no puede acotarse su magnitud.
- Sesgos: el ajuste a chino tradicional de Taiwan puede introducir sesgos regionales y un rendimiento inferior en otros registros del chino o en castellano.
- Limitaciones de idioma: el tag oficial solo declara zh; el uso en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de acceso gated y las posibles restricciones del modelo base.
- Caveat para produccion: la ausencia de datos sobre contexto maximo, cuantizaciones soportadas y throughput obliga a realizar pruebas propias antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.3-120.5b-Flash-Lite
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.3-125.5b-Flash
