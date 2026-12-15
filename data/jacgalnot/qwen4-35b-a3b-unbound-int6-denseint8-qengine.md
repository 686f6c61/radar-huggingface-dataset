# jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine

## Resumen

`jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine` es un checkpoint cuantizado en formato QEngine del modelo `nokeepai/Qwen4-35B-A3B-Unbound`, un fine-tune del Qwen4-35B-A3B de Alibaba, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token segun nomenclatura. El fine-tune aplica AlphaEdit (edicion de pesos en subespacios nulos) para eliminar rechazos, tono aleccionador y contaminacion de caracteres chinos simplificados o ingleses en lenguas europeas, manteniendo capacidades de codigo, JSON y razonamiento.

La aportacion de este repositorio es el empaquetado para QEngine, un motor de inferencia C++/CUDA: expertos MoE en INT6 con `group_size=128`, capas densas y de atencion en BF16 cuantizadas a INT8 en carga, tabla n-gram precomprimida en INT8 (~20,8 GB en RAM del host), decodificacion especulativa con DFlash2 y cabezas MTP, y soporte multimodal de imagen a texto (`--vision 1`). Es relevante porque permite ejecutar un MoE de 35B con contexto de 327.680 tokens en 2x RTX 3090 (o incluso 1x RTX 3090), algo fuera del alcance de implementaciones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-MoE), con encoder de vision preservado |
| Parametros totales | 35B segun nomenclatura (recuento sin verificar) |
| Parametros activos | 3B segun nomenclatura A3B (no verificado) |
| Longitud de contexto | 327.680 tokens (configuracion de servidor) |
| Tipos de cuantizacion | INT6 (expertos enrutados, group_size=128), INT8 en carga para capas densas y atencion (group_size=128), tabla n-gram INT8 |
| Idiomas soportados | no disponible (el fine-tune menciona lenguas europeas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout QEngine: `experts-00..39`, `layer-00..39`, `base.safetensors`, `ngram_int8.safetensors`, `mtp.safetensors`, `dflash2/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4-35B-A3B. El fine-tune `nokeepai/Qwen4-35B-A3B-Unbound` se obtiene mediante AlphaEdit, una tecnica de edicion de pesos que proyecta actualizaciones en el subespacio nulo de activaciones clave para eliminar comportamientos de rechazo y desviaciones linguisticas sin reentrenar el modelo completo. No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion disponible.

El empaquetado QEngine incorpora innovaciones de inferencia: decodificacion especulativa con un drafter DFlash2 y cabezas MTP actualizadas, tabla de embeddings n-gram precomprimida en INT8, y cuantizacion dual (INT6 para expertos enrutados, INT8 para capas densas y atencion). El autor reporta experimentos con 24 expertos activos mediante modificacion personalizada del motor, aunque la configuracion estandar no especifica ese valor.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Codigo y salida estructurada (JSON) preservados tras el fine-tune segun el autor.
- Capacidad multimodal imagen-texto via encoder de vision en `base.safetensors` (`--vision 1`).
- Decodificacion especulativa integrada (DFlash2 + MTP) para acelerar generacion.
- Contexto largo de hasta 327.680 tokens en configuracion de servidor.
- Fine-tune orientado a reducir rechazos y tono aleccionador (modelo "uncensored").
- Compatibilidad con API de servidor OpenAI/Anthropic desde QEngine.
- Soporte multilingue parcial: el fine-tune corrige contaminacion de caracteres chinos simplificados e ingleses en lenguas europeas; lista de idiomas no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 327.680 tokens, suficiente para historiales largos sin truncado, y el fine-tune reduce respuestas aleccionadoras que degradan la experiencia.
- Generacion de codigo en produccion: el fine-tune preserva capacidades de codigo y JSON segun el autor, y el servidor expone API compatible con OpenAI para integrarse en pipelines y herramientas de CI/CD.
- Analisis de documentos extensos con imagenes: con `--vision 1` y contexto de 327.680 tokens puede procesar informes con tablas o graficos y responder preguntas sobre ellos en una sola pasada.
- Investigacion en evolucion de estrategias y agentes autonomos: el autor documenta su uso en un framework autonomo de evolucion de estrategias de trading con 100k+ tokens de contexto en produccion, donde el modelo mantiene reglas de diseno y meta-reglas entre generaciones.
- Despliegue on-premise con presupuesto de VRAM limitado: la cuantizacion INT6/INT8 permite servir un MoE de 35B en 2x RTX 3090 (~22,7 GB por tarjeta) o incluso 1x RTX 3090, util para entornos sin GPUs de datacenter.
- Generacion de codigo y JSON en entornos sin censura: para aplicaciones donde los rechazos del modelo base interrumpen flujos automatizados, el fine-tune Unbound elimina esas fricciones manteniendo formato estructurado.
- Prototipado de asistentes multimodales: la combinacion de vision, contexto largo y decodificacion especulativa permite iterar rapido en tareas de imagen-texto con latencias de 300-450 tok/s segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas de rendimiento de inferencia en 2x RTX 3090 con QEngine: ~300-375 tok/s de decodificacion (hasta 300-450 tok/s con 24 expertos activos en su modificacion personalizada) y ~2.200+ tok/s de prefill (7000-8000 tok/s en el experimento con 24 expertos activos). No hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad.

## Requisitos de hardware

- VRAM: 2x 24 GB (por ejemplo, 2x RTX 3090 o 2x RTX 4090), con ~22,7 GB por tarjeta a contexto de 327.680 tokens. El autor indica que funciona incluso en 1x RTX 3090 (sin detallar configuracion).
- RAM del sistema: 64 GB+ recomendada, con ~20,8 GB fijados para `ngram_int8.safetensors` y archivo KV.
- GPU recomendadas: RTX 3090 o RTX 4090 en configuracion multi-GPU; no hay datos para A100/H100.
- Cabe en GPU consumer: si, en 1-2x RTX 3090/4090 segun el autor.
- Despliegue: QEngine 1.7.4+ con servidor Python compatible OpenAI/Anthropic (`server/app.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~300-375 tok/s decode y ~2.200+ tok/s prefill en 2x RTX 3090 con TP2 sin P2P; hasta 300-450 tok/s decode y 7000-8000 tok/s prefill con 24 expertos activos.
- Tamano del repositorio: 55,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine | 35B (A3B) | 327.680 | INT6/INT8 | Apache-2.0 | QEngine |
| bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine | 35B (A3B) | no disponible | INT6/INT8 | Apache-2.0 | QEngine |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (A3B) | no disponible | BF16 (fine-tune) | Apache-2.0 | no disponible |
| Qwen4-35B-A3B (base Alibaba) | 35B (A3B) | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa se limita a los modelos de la cadena de derivacion; no hay datos de benchmarks ni de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune elimina rechazos y tono aleccionador, lo que aumenta el riesgo de generar contenido inapropiado o inseguro si se expone a usuarios finales; el autor recomienda seguir las guias de seguridad de los modelos upstream.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; el contexto largo de 327.680 tokens puede aumentar el riesgo de degradacion en el extremo de la ventana.
- Lista de idiomas no disponible: aunque el fine-tune menciona lenguas europeas, no se especifica cobertura ni calidad por idioma.
- Recuento de parametros sin verificar: el tamano de 35B/A3B proviene de la nomenclatura, no de un recuento verificado; no debe inferirse VRAM a partir de el.
- Dependencia de QEngine: el formato safetensors con layout QEngine no es directamente compatible con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere QEngine 1.7.4+ y su servidor.
- Requisitos de RAM del host: ~20,8 GB fijados para la tabla n-gram, lo que exige 64 GB+ de RAM del sistema.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y de un fine-tune Unbound; deben respetarse las condiciones y guias de seguridad upstream.
- El experimento de 24 expertos activos requiere una modificacion personalizada del motor no incluida en el repositorio.
- No hay datos de rendimiento en A100/H100 ni de latencia en configuraciones distintas a 2x RTX 3090.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Checkpoint QEngine de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Motor QEngine: https://github.com/bpx03/QEngine
- Perfil del autor del fine-tune: https://huggingface.co/nokeepai
- Perfil del autor del motor: https://huggingface.co/bpx03
- Perfil del empaquetador: https://huggingface.co/jacgalnot
