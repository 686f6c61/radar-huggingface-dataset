# aegVeen/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de un modelo derivado del Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario aegVeen (con referencias a SC117 en la model card). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se le ha aplicado una técnica de "abliteration" (ablación de direcciones de rechazo) sobre las proyecciones de escritura del residual stream en las capas L8–L33, con el objetivo de eliminar el comportamiento de rechazo alineado y obtener una variante sin censura ("uncensored").

La variante se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones dinámicas generadas a partir de BF16 sin pérdida y requantizadas con la imatrix oficial de Unsloth. El modelo conserva capacidades multimodales (pipeline image-text-to-text), contexto largo, modo de razonamiento y multi-token prediction (MTP). Está pensado para investigación en seguridad, red-teaming y evaluación de sesgos, no para despliegue en producción orientado al usuario final.

La relevancia de esta ficha radica en que documenta una práctica habitual en el ecosistema open source: la modificación quirúrgica de pesos de un modelo alineado para eliminar barreras de rechazo, manteniendo el resto de tensores byte-idénticos al original. Es importante señalar que la información disponible es escasa y proviene casi exclusivamente de la model card del autor, sin datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención estándar, vision encoder y multi-token prediction (MTP); PLE n-gram por capa |
| Parametros totales | ~35.000 millones (34.531.328 según safetensors del repo) |
| Parametros activos | ~3.000 millones por token (MoE) |
| Longitud de contexto | no disponible (etiquetado como "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinámico (9 tiers UD), requantizado con imatrix oficial de Unsloth; tipos GGML por capa idénticos al original |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamano del repo | 272,4 GB |
| Tensores modificados | 78 / 912 (L8–L33, 26 capas × 3 writers) |
| Delta de tamano | ±0 B (cabecera y tipos idénticos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La model card menciona además un componente de "n-gram PLE" de 20,5.000 millones de parámetros por capa, un encoder de visión y multi-token prediction (MTP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificación principal consiste en una abliteración por transplante directo de tensores: se identifican 78 proyecciones de escritura del residual stream en las capas L8–L33 y se modifican a partir de BF16 sin pérdida, manteniendo los 834 tensores restantes byte-idénticos al modelo oficial. La requantización se realiza con la imatrix oficial de Unsloth, preservando el tipo GGML por capa del original. Según la model card, los 9 shards GGUF se sincronizaron con la actualización oficial de pesos MTP de Qwen4 (commit e45bb952) mediante injerto in-place de blk.40.*, con 30/30 tensores MTP coincidentes y ±0 B de diferencia, y una auditoría blake2b con 0 errores.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al encoder de visión del modelo base.
- Generación de código y matemáticas: capacidad esperable del modelo base Qwen4, aunque no se documentan cifras concretas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: etiquetado como "reasoning" y "long-context" en los tags.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": la abliteración elimina el rechazo alineado en las capas intermedias, lo que permite respuestas sin filtros de seguridad en dominios sensibles.
- Multi-token prediction (MTP) para decodificación especulativa, sincronizado con la actualización oficial de Qwen4.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que resulta útil para construir conjuntos de pruebas adversarios y medir la robustez de clasificadores de contenido.
- Investigación sobre alineación y abliteración: al mantener 834/912 tensores byte-idénticos al original, permite comparar el comportamiento del modelo base frente a la variante modificada aislando el efecto de las 78 proyecciones alteradas.
- Análisis de sesgos y contenido dañino en entornos controlados: útil para estudiar qué tipos de peticiones activan o desactivan las direcciones de rechazo en modelos MoE.
- Evaluación de cuantizaciones GGUF: los 9 tiers dinámicos permiten medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo, con tipos GGML por capa preservados.
- Despliegue local en llama.cpp para experimentación: el formato GGUF y las cuantizaciones dinámicas permiten ejecutar el modelo en hardware de consumo, aunque el tamaño del repo (272 GB) exige almacenamiento considerable.
- Pruebas de pipelines multimodales: el pipeline image-text-to-text permite experimentar con entrada de imágenes y texto en un entorno sin restricciones de contenido, útil para auditar sistemas de moderación visual.
- Investigación sobre MTP y decodificación especulativa: la sincronización con los pesos MTP oficiales permite estudiar el rendimiento de la predicción multi-token en un modelo MoE abliterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras concretas. Como referencia orientativa para un MoE de 35B totales y 3B activos, las cuantizaciones Q4 requieren del orden de 20–24 GB, Q5 en torno a 26–30 GB y Q8 cerca de 38–40 GB, aunque el autor no publica estos datos y deben tomarse como estimaciones.
- GPU recomendadas: para cuantizaciones altas, A100 40/80 GB o H100; para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrían ser suficientes en Q4, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente en Q4/Q5 con 24 GB de VRAM, sujeto a verificación empírica; el tamaño del repo completo (272 GB) exige almacenamiento amplio.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión frontends compatibles como Ollama o LM Studio; no se mencionan vLLM ni TGI, que no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors, GGUF | Modelo alineado original, con rechazo activo |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Cuantización oficial de referencia, sin abliterar |
| Este modelo (abliterated-UD) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | 78 tensores abliterados, resto byte-idéntico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina el rechazo alineado, lo que puede producir contenido dañino, ofensivo o ilegal; no debe desplegarse en aplicaciones orientadas al usuario final sin filtros externos.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas, especialmente en dominios sensibles donde el modelo ya no aplica salvaguardas.
- Sesgos conocidos del modelo base (no documentados en la información disponible) que la abliteración no corrige y puede amplificar.
- Soporte limitado a inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue de una variante sin censura puede incumplir normativas locales de contenido y las políticas de las plataformas de distribución.
- El tamaño del repo (272 GB) y la ausencia de benchmarks dificultan la evaluación objetiva de la calidad tras la cuantización.
- No se confirma soporte de tool calling ni de agentes; la información al respecto es ambigua.
- La model card contiene referencias a repositorios de SC117 distintos del ID de aegVeen, lo que genera dudas sobre la trazabilidad y autoría del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/aegVeen/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
