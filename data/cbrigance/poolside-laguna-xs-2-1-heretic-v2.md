# cbrigance/Poolside-Laguna-XS-2.1-heretic-v2

## Resumen

Poolside-Laguna-XS-2.1-heretic-v2 es un fine-tune comunitario del modelo base poolside/Laguna-XS-2.1, desarrollado por el usuario cbrigance. Se trata de una variante "abliterated" (tambien etiquetada como "heretic") que elimina o atenua el rechazo del modelo ante contenido sensible mediante tecnicas de modificacion de direcciones de activacion, sin reentrenar los pesos desde cero. El resultado es un modelo conversacional de 33.400 millones de parametros orientado a generacion de texto, con licencia openmdw-1.1 y acceso restringido en Hugging Face.

El modelo hereda la arquitectura y el conocimiento del Laguna-XS-2.1 de Poolside, un modelo enfocado originalmente en tareas de ingenieria de software y razonamiento tecnico. La intervencion "heretic" actua sobre el comportamiento de rechazo, no sobre las capacidades base, por lo que conserva el rendimiento del modelo original en tareas de codigo y razonamiento, pero con una politica de seguridad relajada que lo hace inadecuado para despliegues sin supervision.

Es relevante ahora porque representa un ejemplo de la creciente familia de modelos "sin censura" derivados de modelos tecnicos de alta calidad, utiles para investigacion sobre alineamiento, red teaming y estudios de robustez. No obstante, su acceso gated, su escasa traccion (2 descargas, 0 likes) y la ausencia de documentacion tecnica detallada limitan seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de poolside/Laguna-XS-2.1); requiere `custom_code` |
| Parametros totales | 33.442.617.088 (aproximadamente 33,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (etiquetada tambien como `license:other`) |
| Formato de pesos | safetensors (repo de 66,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del poolside/Laguna-XS-2.1, un transformer decoder-only de aproximadamente 33,4 mil millones de parametros. La modificacion "heretic"/"abliterated" consiste en la identificacion y sustraccion de la direccion de rechazo en el espacio de activaciones (tipicamente en capas medias), de modo que el modelo pierde la tendencia a negarse a responder ante peticiones que el modelo base rechazaria. Este proceso no requiere reentrenamiento completo y suele preservar en gran medida las capacidades originales, aunque puede degradar ligeramente la coherencia en ciertos dominios.

No se dispone de informacion publica sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus ni si hubo fases de RLHF o DPO en el proceso de "heretic". Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) mas alla de las heredadas del modelo base. La model card no incluye detalles sobre la metodologia exacta de ablacion ni sobre hiperparametros.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento tecnico y generacion de codigo, heredados del modelo base de Poolside.
- Respuestas sin rechazo ante contenido sensible (comportamiento "abliterated"), lo que incluye temas que el modelo original filtraria.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los tags del repositorio.
- Modo thinking con etiquetas think: no disponible (no documentado).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de la direccion de rechazo afecta al comportamiento conversacional, comparando respuestas con el modelo base para analizar que capacidades se preservan y cuales se degradan.
- Red teaming y evaluacion de robustez: util para generar respuestas adversarias y probar sistemas de moderacion o clasificadores de contenido en entornos controlados.
- Generacion de codigo en entornos de investigacion: al heredar las capacidades del Laguna-XS-2.1, puede emplearse para prototipado de scripts y tareas de programacion donde no se requiera filtrado de seguridad.
- Estudio de sesgos y toxicidad: sirve como caso de control en experimentos que miden la eficacia de tecnicas de mitigacion frente a modelos alineados.
- Analisis de degradacion por fine-tune: permite cuantificar cuanto rendimiento se pierde al aplicar tecnicas de abliteration sobre un modelo tecnico de 33 B.
- Docencia y demostraciones: util para ilustrar en clase o talleres como funcionan las tecnicas de modificacion de activaciones y sus riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 67 GB (33,4 B x 2 bytes), lo que exige multiples GPU o una GPU de 80 GB.
- Cuantizacion a 8 bits (INT8): en torno a 34 GB de VRAM; cabe en una A100 40 GB o H100.
- Cuantizacion a 4 bits (NF4/GPTQ/AWQ): aproximadamente 17-20 GB; viable en RTX 4090 (24 GB) con margen limitado para el contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090 o RTX 3090 para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits; en tarjetas de 16 GB solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el `custom_code`), vLLM y TGI si el modelo base es compatible, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Poolside-Laguna-XS-2.1-heretic-v2 | 33,4 B | no disponible | openmdw-1.1 | Gated | Fine-tune abliterated comunitario |
| poolside/Laguna-XS-2.1 | 33,4 B | no disponible | openmdw-1.1 (segun base) | Gated | Modelo base original, con alineamiento intacto |
| Modelos abliterated de 30-35 B (familia generica) | 30-35 B | variable | variable | variable | Alternativas comunitarias con metodologia similar; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el rechazo ante contenido sensible; puede generar material ofensivo, ilegal o danino sin filtro.
- Riesgo elevado de alucinacion, agravado por la falta de documentacion sobre el proceso de fine-tune.
- Idiomas: solo ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de cualquier uso comercial; el acceso esta restringido y requiere aceptar condiciones en Hugging Face.
- Requiere `trust_remote_code=True` por el `custom_code`, lo que implica ejecutar codigo no auditado.
- Escasa traccion (2 descargas, 0 likes) y ausencia de validacion externa; no apto para produccion sin evaluacion propia.
- No se documentan sesgos especificos, pero hereda los del modelo base y puede amplificarlos al eliminar el filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Poolside-Laguna-XS-2.1-heretic-v2
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
