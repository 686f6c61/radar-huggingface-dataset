# AlmostNobody/Pronghorn-35M-V5

## Resumen
Pronghorn-35M-V5 es un modelo de lenguaje de 36,6 millones de parametros entrenado desde cero por el usuario AlmostNobody sobre texto de filosofia (dataset AlmostNobody/QUALIA-2B). Sigue la arquitectura de LlamaForCausalLM con RoPE, RMSNorm, SwiGLU, atencion con query grouping (GQA) y embeddings compartidos (tied embeddings), con 14 capas, tamano oculto 384 y 6 cabezas de atencion (2 cabezas clave/valor). Es, por tanto, un modelo muy pequeno, orientado a experimentacion y a la investigacion sobre modelos de lenguaje de escala reducida en un dominio concreto.

Su relevancia radica en el proceso: entrenamiento desde cero con el optimizador Muon en matrices ocultas y AdamW en embeddings y normalizaciones, sobre 2 GPU Tesla T4 en 8,19 horas de tiempo de reloj y 729.415.680 tokens vistos (11.130 pasos con batch efectivo de 64 x 1024). La ventana de contexto es de 1024 tokens y el vocabulario de 16.384 entradas con tokenizador ByteLevel BPE.

No es un modelo para produccion general ni para tareas factuales: el propio autor lo describe como un modelo muy pequeno que puede mantener coherencia en tramos cortos pero es debil en recuperacion de hechos y razonamiento, y sin ajuste por instrucciones. Su interes es practico para estudiar tecnicas de entrenamiento, cuantizacion y despliegue de modelos diminutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (RoPE, RMSNorm, SwiGLU, grouped-query attention, tied embeddings) |
| Parametros totales | 36.580.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 14 |
| Tamano oculto | 384 |
| Cabezas de atencion | 6 (2 cabezas clave/valor) |
| Tokenizador | ByteLevel BPE, vocabulario 16.384 |
| Tamano del repo | 9.2 GB |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de tipo Llama. Emplea atencion con agrupacion de cabezas (6 cabezas de consulta y 2 de clave/valor), embeddings de posicion rotatorios (RoPE), normalizacion RMSNorm pre-norm, activacion SwiGLU en las capas FFN y embeddings compartidos entre la capa de entrada y la cabeza de salida. El corpus de entrenamiento es AlmostNobody/QUALIA-2B; en total se procesaron 729.415.680 tokens en 11.130 pasos con batch efectivo de 64 secuencias de 1024 tokens.

La optimizacion combina Muon para las matrices ocultas con AdamW para embeddings y normalizaciones, una tasa de aprendizaje maxima de 0,0003, calentamiento lineal de 200 pasos y decaimiento coseno hasta el 10%. El entrenamiento se realizo en dos Tesla T4 con precision float16 en 8,19 horas. La validacion se midio como entropia cruzada media sobre 200 secuencias retenidas: perdida final de entrenamiento 3,4814, ultima perdida de validacion 3,3937 y mejor perdida de validacion 3,3932 en el paso 11.000. El repositorio principal contiene el modelo final; los pesos del mejor checkpoint de validacion se conservan en la subcarpeta best/. No se documenta uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generacion de texto autoregresiva en ingles sobre dominio filosofico.
- Contexto maximo de 1024 tokens, adecuado para parrafos y conversaciones cortas.
- Capacidad de continuacion textual con coherencia local limitada.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento, agentes ni ejecucion multi-paso.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Sin ajuste por instrucciones: responde como modelo base, no como asistente.
- Multilingue: no; solo ingles segun la model card.

## Casos de uso
- Investigacion de tecnicas de entrenamiento: sirve como banco de pruebas reproducible para comparar optimizadores como Muon frente a AdamW en modelos diminutos, dado que el proceso completo (pasos, tasas de aprendizaje, perdidas) esta documentado.
- Experimentos de cuantizacion y compresion: con 36,6 millones de parametros es un candidato ideal para validar pipelines de cuantizacion a int8 o 4 bits y medir el impacto en la perplejidad sin coste de infraestructura.
- Generacion de texto filosofico de relleno: puede producir continuaciones estilisticamente reconocibles de prosa filosofica en ingles para prototipos editoriales o demos, aceptando que la exactitud factual no es fiable.
- Docencia y formacion: util para explicar de forma practica que son RoPE, GQA, SwiGLU y embeddings compartidos, inspeccionando pesos y activaciones de un modelo real de 14 capas.
- Pruebas de integracion de transformers y TGI: su tamano permite probar rapidamente pipelines de carga, generacion y despliegue en entornos con recursos muy limitados.
- Base para fine-tuning ligero: puede usarse como punto de partida para experimentos de fine-tuning de dominio en filosofia o humanidades en ingles con presupuestos de computo minimos (una sola GPU consumer).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la entropia cruzada de validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 3,4814 |
| Ultima perdida de validacion | 3,3937 |
| Mejor perdida de validacion | 3,3932 |
| Paso del mejor checkpoint | 11.000 |
| Evaluacion | Entropia cruzada media sobre 200 secuencias retenidas |

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,07 GB de pesos (36,6 millones de parametros x 2 bytes) mas la memoria de activaciones y prefijo KV; el modelo cabe holgadamente en cualquier GPU consumer moderna y tambien en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100) o incluso ejecucion en CPU.
- Cabe en GPU consumer: si, con margen amplisimo en todas las gamas actuales.
- Opciones de despliegue: transformers (metodo oficial), text-generation-inference (etiqueta TGI y endpoints_compatible), vLLM y llama.cpp/Ollama si se dispone de conversion a GGUF (no documentada en la informacion disponible).
- Latencia y throughput estimados: no disponibles; el entrenamiento se hizo en 2x Tesla T4 en float16, lo que indica que la inferencia sera muy rapida en hardware similar o superior.
- Nota sobre el repositorio: ocupa 9.2 GB a pesar del tamano de los pesos, lo que sugiere la presencia de checkpoints adicionales o historial; conviene revisar antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Pronghorn-35M-V5 | 36,6 M | 1024 | Apache 2.0 | en | Perdida val 3,3932 (dominio filosofia) | HF, transformers |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | en (multilenguaje parcial) | Benchmarks publicos disponibles | HF, amplia adopcion |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | en | Benchmarks publicos disponibles | HF, transformers |
| GPT-2 small | 124 M | 1024 | MIT | en | Benchmarks historicos | HF, amplia adopcion |

Los tres modelos de referencia tienen entre 3,4 y 30 veces mas parametros que Pronghorn-35M-V5 y contextos iguales o superiores; no se dispone de comparaciones directas de rendimiento en el mismo dominio.

## Limitaciones y advertencias
- Modelo muy pequeno (36,6 M de parametros) entrenado con solo 729 millones de tokens: capacidad de razonamiento y recuperacion factual muy limitada.
- Sin ajuste por instrucciones: no responde a ordenes como asistente; produce continuaciones de texto.
- Ventana de contexto de 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; el uso en castellano no esta soportado.
- Riesgo alto de alucinacion en datos factuales; el propio autor advierte de que no se use su salida como hecho.
- Sesgos desconocidos: no se documenta analisis de sesgos del dataset QUALIA-2B; el dominio filosofico puede introducir sesgos de estilo y terminologia.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no obstante, la utilidad practica en produccion es muy reducida.
- El repositorio pesa 9.2 GB frente a unos 73 MB de pesos en fp16; es necesario identificar que contiene el resto antes de desplegarlo.
- No hay informacion sobre cuantizaciones publicadas, por lo que el despliegue en llama.cpp/Ollama exigiria conversion propia.

## Enlaces
- Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-35M-V5
- Dataset de entrenamiento: AlmostNobody/QUALIA-2B (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
