# mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s10

## Resumen

klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s10 es un checkpoint experimental de destilacion on-policy publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (conversion exacta mediante `.to(bf16)` desde un guardado en fp32) del paso 10 de entrenamiento de la ejecucion `afd_klear8b_v12s40_plain_kall_hold1`, realizada el 25 de diciembre de 2026 en un entorno interno denominado "centralia". El modelo parte de `mseo3/klear8b-planswap-rl-v12-s40`, un modelo de 8.190.735.360 parametros (~8,19B) y linaje Qwen3, segun las etiquetas del repositorio.

La tecnica empleada es destilacion on-policy restringida a un subconjunto minimo de tokens: el estudiante genera soluciones completas y un profesor de tipo Qwen3-30B-A3B en formato de plan solo puntua los tokens de las lineas de plan dentro del razonamiento y los cierres `plan`. El resto de tokens permanece anclado al modelo inicial. El repositorio ocupa 16,4 GB, coherente con pesos safetensors en bf16, y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero tecnica: documenta un metodo de destilacion selectiva por tokens (sin ensenar el cuerpo del trabajo ni la respuesta final) sobre un modelo Qwen3 de 8B, con una licencia y unos datos de evaluacion no declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen3, segun tags del Hub) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso un limite de generacion de 32.768 tokens) |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo procede de `mseo3/klear8b-planswap-rl-v12-s40` y conserva sin cambios el tokenizador y la plantilla de chat de la version v12 s40, con margen de compatibilidad con el ecosistema Qwen3. No se describe la arquitectura interna mas alla del linaje; el numero de parametros (8,19B) es consistente con un modelo denso de escala 8B.

El entrenamiento es una destilacion on-policy frente a un profesor Qwen3-30B-A3B en formato de plan (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`), con el mismo tokenizador. En cada paso el estudiante genera soluciones completas en solitario a temperatura 1,0 y con un tope de 32.768 tokens. El profesor limita su supervision al 2 % aproximadamente de los tokens: las lineas de plan dentro del bloque de razonamiento y los tokens de cierre de plan (`<|/plan|>`); no ensena el marcador `<|plan|>`, ni el trabajo, ni la respuesta final. Para los tokens no ensenados, el peso se fija con A = 1,0 x w x clamp(log p_INICIAL - log p_ANTIGUO, ±2), con w = 1 en todos los casos; para los tokens ensenados, A = clamp(log p_PROFESOR - log p_ANTIGUO, ±10). La perdida combina la media por token de -A log p_ESTUDIANTE con un termino de KL de 0,001 frente al modelo inicial sobre todos los tokens muestreados.

La configuracion de la ejecucion emplea 2 tarjetas de estudiante, 32 problemas por paso x 1, token de fin de linea, anclaje "all", profesor accesible en `http://afd_teacher_g1:8011/v1`, 60 pasos, guardado y validacion cada 10 pasos (x 2). El checkpoint publicado corresponde al paso 10. Se incluye un archivo `MANIFEST.md5` con el listado de ficheros.

## Capacidades

- Generacion de texto y razonamiento en el formato original del modelo base (plan line seguido de trabajo, sin parte de analisis).
- Escritura de lineas de plan dentro del bloque de razonamiento, segun el formato heredado de `klear8b-planswap-rl-v12-s40`.
- Hereda de Qwen3 las capacidades tipicas del modelo base (codigo, matematicas, uso de herramientas), aunque la informacion disponible no lo verifica explicitamente.
- Multi-turno y soporte de agentes: no documentado en la model card; depende de la plantilla de chat heredada.
- Capacidades multilingues: no disponibles.
- Modo "thinking" en conflicto con la plantilla del modelo base: el entrenamiento refuerza el esquema plan/trabajo, no la etiqueta think del Qwen3 original.

## Casos de uso

- Investigacion en destilacion on-policy: el checkpoint sirve como referencia reproducible de un metodo que solo ensena las lineas de plan (en torno al 2 % de los tokens), util para comparar con destilacion completa en modelos de 8B.
- Estudio de anclaje a modelo inicial: permite analizar como un termino de KL de 0,001 y pesos acotados a ±2 en tokens no ensenados preservan el comportamiento del estudiante frente a deriva por destilacion.
- Evaluacion de formatos estructurados de razonamiento: los checkpoints de la familia klear8b planifican por lineas, lo que facilita parsear y auditar el plan antes del trabajo.
- Comparacion de estrategias de profesor: alternar entre profesores Qwen3-30B-A3B en formato plan para medir sensibilidad del estudiante al profesor elegido.
- Experimentos de escalado de contexto en generacion: aunque el contexto no se especifica, las soluciones se generan con un tope de 32.768 tokens, un regimen util para tareas largas de razonamiento.
- Reproduccion de pipelines de entrenamiento AFD: la model card detalla la configuracion (puerto del servidor de profesor, paso, validacion), lo que permite replicar la ejecucion en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo de pesos, mas activaciones y KV cache; en la practica, entre 18 y 20 GB para una ventana moderada.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue estandar; RTX 4090 24 GB justa para bf16 con contexto corto, mas holgada con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB a bf16 con contexto limitado; en tarjetas de 12-16 GB requiere cuantizacion, aunque no se publican ficheros GGUF.
- Opciones de despliegue: vLLM, TensorRT-LLM o TGI para bf16; llama.cpp/Ollama solo si se generan cuantizaciones a partir de los safetensors, no documentadas por el autor.
- Latencia y throughput: no disponibles; el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s10 | 8,19B | no disponible | sin benchmarks | no disponible | repositorio publico en HF, 0 descargas |
| mseo3/klear8b-planswap-rl-v12-s40 (modelo inicial) | no disponible (familia klear8b) | no disponible | no disponible | no disponible | publico en HF |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33 (profesor) | familia 30B MoE A3B | no disponible | no disponible | no disponible | publico en HF |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita, no se puede asumir uso comercial; hereda potencialmente las restricciones del Qwen3 original, pero no hay confirmacion en la model card.
- No hay datos de idiomas; la evaluacion multilingue no esta documentada.
- El profesor solo ensena las lineas de plan y los cierres de plan; el trabajo y la respuesta final no se entrenan en esta ejecucion, por lo que el indicador de calidad central del modelo son esas lineas y no la tarea final.
- Es un checkpoint del paso 10 de 60, con validacion cada 10: no es un modelo final de ejecucion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- La model card menciona el formato `<|plan|>` y las etiquetas de cierre de plan, no la etiqueta think clasica de Qwen3; integrarlo con plantillas que esperen esa etiqueta puede degradar resultados.
- Repositorio sin descargas ni likes; sin pipeline declarado, lo que indica que no esta listo para uso estandar de produccion.
- El autor recomienda verificar `MANIFEST.md5` antes de usar los ficheros, subido al final de la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s10
- Modelo inicial: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Profesor: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33
- Manifiesto de ficheros: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s10/blob/main/MANIFEST.md5
