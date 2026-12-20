# Nateshh/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Nateshh/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF en formato Unsloth Dynamic (UD) de una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35 000 millones de parametros totales y 3000 millones activos por token. El modelo base del que deriva esta cuantizacion es unsloth/Qwen4-35B-A3B-GGUF, y el pipeline declarado es image-text-to-text, lo que indica soporte multimodal de imagen y texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran eficiencia computacional (solo 3B parametros activos), una ventana de contexto larga (etiqueta long-context en la model card) y una modificacion abliterated que elimina las capas de rechazo del modelo original para usos de red-teaming y generacion sin filtros. La distribucion en GGUF permite ejecucion en llama.cpp y entornos de inferencia local.

El repositorio ocupa 272,4 GB y contiene multiples niveles de cuantizacion (la model card menciona "ALL 9 TIERS + P3 LoRA LIVE"). No hay descargas ni likes registrados en el momento de la consulta, y el autor no publica resultados de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE, transformer), etiqueta mixture-of-experts |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador A3B; recuento sin verificar) |
| Longitud de contexto | No disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | GGUF Unsloth Dynamic (UD), 9 niveles declarados |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modalidad | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Tamano del repositorio | 272,4 GB |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de tipo transformer, con 35B parametros totales de los que aproximadamente 3B se activan por token, segun el identificador del modelo. Esta configuracion reduce el coste computacional por token frente a un modelo denso de 35B, manteniendo la capacidad de representacion del conjunto de expertos. El pipeline image-text-to-text indica que el modelo procesa tanto imagenes como texto.

El modelo deriva de una cuantizacion previa de Unsloth (unsloth/Qwen4-35B-A3B-GGUF) y ha sido modificado mediante tecnicas de "abliteration" (eliminacion de direcciones de rechazo en los pesos) y "tensor-transplant", segun las etiquetas de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card menciona una LoRA ("P3 LoRA LIVE") integrada en la distribucion, pero no se detallan sus caracteristicas ni su proposito exacto.

## Capacidades

- Generacion de texto y razonamiento, con etiqueta reasoning en la model card (modo de razonamiento, sin detalles de implementacion).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte de contexto largo (etiqueta long-context, sin cifra publicada).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored" / abliterated: el modelo no aplica los filtros de rechazo del modelo original, orientado a red-teaming.
- No se documenta soporte explicito de tool calling, function calling ni uso agentico multi-paso en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo original rechazaria, lo que lo hace util para probar la robustez de sistemas de moderacion y filtros de contenido en pipelines de evaluacion adversarial.
- Investigacion sobre alineacion y censura: permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en tareas de razonamiento y generacion, comparando con la version base sin modificar.
- Inferencia local en equipos con VRAM limitada: al ser MoE con 3B parametros activos y estar en GGUF, puede ejecutarse en llama.cpp con cuantizaciones bajas en GPUs de consumo, manteniendo la capacidad del modelo de 35B.
- Procesamiento de documentos largos en ingles o chino: la ventana de contexto larga permite analizar contratos, informes o articulos extensos en esos dos idiomas.
- Generacion de codigo y matematicas en entornos sin restricciones de contenido: util en pipelines de automatizacion donde los filtros de rechazo interrumpen tareas legitimas de generacion tecnica.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o extraccion de informacion de imagenes, aunque no se detallan las capacidades visuales concretas.
- Despliegue en entornos air-gapped: el formato GGUF y la licencia Apache-2.0 facilitan la ejecucion offline en infraestructura propia sin dependencias de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia orientativa basada en el tamano del modelo (35B totales, 3B activos), las cuantizaciones GGUF de 4 bits suelen requerir del orden de 18-22 GB de VRAM, y las de 8 bits del orden de 35-40 GB, pero estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar ejecucion en GPUs de 24 GB o superiores (RTX 4090, A6000) con cuantizaciones bajas, y en A100/H100 para cuantizaciones mayores o contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores, segun la estimacion anterior; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato GGUF, etiqueta llama-cpp), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nateshh/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible (long-context) | Apache-2.0 | GGUF | Abliterated, multimodal, en/zh |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF | Version sin abliterar, cuantizacion Unsloth Dynamic |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF | Variante abliterated del mismo modelo base, referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original bloquearia. No es adecuado para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto concreta no esta publicada, solo la etiqueta long-context.
- El recuento de parametros (35B totales, 3B activos) proviene del identificador del modelo y no esta verificado por el autor.
- El repositorio ocupa 272,4 GB, lo que implica un coste de almacenamiento considerable si se descargan todos los niveles de cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero la modificacion abliterated puede entrar en conflicto con las politicas de uso aceptable de plataformas de despliegue.
- No hay descargas ni likes registrados, lo que indica que la variante no ha sido validada por la comunidad.
- No se documenta soporte de tool calling ni uso agentico, lo que limita su integracion en pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Nateshh/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante abliterated de referencia (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
