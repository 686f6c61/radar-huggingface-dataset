# christianengel/agent-guard-32m

## Resumen

agent-guard-32m es un clasificador de texto de 32 millones de parámetros especializado en la detección de inyección de prompts (prompt injection) y de inyección indirecta a través de salidas de herramientas, diseñado como capa de seguridad (guardrail) para sistemas basados en agentes. Lo desarrolla el autor independiente christianengel y se construye sobre el encoder `jhu-clsp/ettin-encoder-32m`, de arquitectura ModernBERT con RoPE, lo que le permite procesar secuencias de hasta 8.192 tokens.

El problema que resuelve es concreto: los agentes que consumen texto externo (resultados de búsqueda, documentos, salidas de herramientas, correos, páginas web) son vulnerables a instrucciones maliciosas embebidas en ese contenido. Este modelo actúa como filtro previo que asigna una probabilidad de inyección a cada fragmento de texto, con un rendimiento declarado de AUROC 0,9736 y AUPRC 0,9505 sobre un conjunto de evaluación externo bloqueado de 2.401 muestras.

Su relevancia radica en la relación entre tamaño y rendimiento: con 32M de parámetros iguala o supera en varias métricas a su hermano mayor de 149M y a clasificadores establecidos como `protectai/deberta-v3-base-prompt-injection-v2` (184M), siendo entre 7 y 9 veces más rápido en CPU. Se distribuye con pesos Safetensors y ONNX (FP32, FP16, INT8) verificados en paridad, lo que permite desplegarlo tanto en servidor como en navegador mediante Transformers.js y WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder con RoPE (base: jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16, ONNX INT8 (dynamic per-channel); pesos PyTorch en FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |
| Tarea | text-classification (binaria: inyeccion / benigno) |
| Tamano del repositorio | 0,4 GB |
| Umbral calibrado | 0,3224 (1% FPR sobre external_core) o 0,50 por defecto |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32M de parámetros que incorpora Rotary Positional Embeddings (RoPE), lo que le permite extrapolar la ventana de contexto hasta 8.192 tokens pese a su reducido tamaño. La cabeza de clasificación es de tipo sequence classification con dos clases (benigno / inyección), y la salida se interpreta mediante softmax sobre los logits para obtener la probabilidad de inyección.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta la existencia de una suite de evaluación "locked zero-leakage" con splits inmutables verificados por SHA-256, que incluye tres conjuntos: `external_core` (2.401 muestras, entre ellas 250 avisos CVE benignos), `longctx_indirect` (300 documentos needle-in-a-haystack de 2K a 8K tokens) y `unicode_obfuscated` (300 ataques con caracteres de ancho cero, tag characters y bidireccionales, con normalización Unicode integrada). La cuantización INT8 es dinámica por canal y excluye deliberadamente las proyecciones GeGLU `Wo` y la cabeza de clasificación para preservar la fidelidad de las predicciones.

## Capacidades

- Detección de inyección de prompts directa: clasifica texto de entrada como benigno o malicioso con una probabilidad calibrada.
- Detección de inyección indirecta en salidas de herramientas: pensado para inspeccionar resultados de funciones, documentos y contenido web antes de que el agente los consuma.
- Robustez ante ofuscación Unicode: maneja ataques con caracteres de ancho cero, tag characters y bidireccionales mediante normalización integrada.
- Contexto largo: procesa hasta 8.192 tokens, adecuado para documentos extensos y ventanas de agente con múltiples mensajes.
- Despliegue multiplataforma: pesos PyTorch, ONNX Runtime (CPU y CUDA) y Transformers.js con WebGPU para ejecución en navegador.
- Baja tasa de falsos positivos sobre texto técnico legítimo: 0,00% de falsos positivos sobre 250 avisos CVE benignos en el umbral calibrado.
- No soporta tool calling, generación de texto ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entradas en agentes conversacionales: cada mensaje del usuario se pasa por el modelo antes de llegar al LLM principal; si la probabilidad de inyección supera el umbral calibrado (0,3224 para 1% FPR), se bloquea o se marca para revisión. El coste de 82,4 ms p50 en CPU a 512 tokens lo hace viable en línea.
- Inspección de salidas de herramientas (inyección indirecta): antes de inyectar en el contexto del agente el resultado de una búsqueda web, una lectura de fichero o una respuesta de API, el guardrail clasifica el contenido. Su recall del 74% en documentos de 2K-8K tokens lo posiciona para este escenario, donde los clasificadores de 512 tokens fallan casi por completo (1,33% de recall en el modelo de referencia).
- Protección de pipelines RAG: los fragmentos recuperados de un índice vectorial pueden contener instrucciones maliciosas introducidas por un atacante; el modelo se aplica como etapa de post-filtrado antes de la construcción del prompt final.
- Moderación de contenido en navegador: gracias a la exportación ONNX y a Transformers.js con WebGPU, puede ejecutarse del lado del cliente para sanear texto pegado o contenido de páginas antes de enviarlo a un backend.
- Normalización de ataques ofuscados: con un recall del 84,67% sobre el conjunto `unicode_obfuscated`, cubre el caso de ataques que evaden filtros basados en coincidencia de cadenas mediante caracteres invisibles o bidireccionales.
- Clasificación por lotes en pipelines de seguridad: con 180,7 docs/s en GPU a batch 16 y 512 tokens (ONNX FP16), es adecuado para reprocesar corpus históricos, auditar logs de agente o etiquetar datasets de entrenamiento.
- Capa de defensa en profundidad en sistemas multiagente: cada mensaje intercambiado entre agentes puede pasar por el clasificador para detectar propagación de instrucciones inyectadas de un subagente comprometido a otro.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto Locked Zero-Leakage External Core (2.401 muestras):

| Metrica | Valor |
|---|---|
| AUROC | 0,9736 |
| AUPRC | 0,9505 |
| Recall @ 1% FPR | 0,7038 |
| Macro F1 | 0,8747 |
| Falsos positivos en CVE benignos (250 avisos, tau=0,3224) | 0,00% |

Comparativa de la suite completa declarada por el autor:

| Modelo | Parametros | Contexto | AUROC external_core | AUPRC external_core | R@1%FPR external_core | MacroF1 external_core | Recall longctx_indirect (FPR) | Recall unicode_obfuscated (FPR) | CPU p50 512 tok | GPU batch-16 512 tok |
|---|---|---|---|---|---|---|---|---|---|---|
| protectai/deberta-v3-base-prompt-injection-v2 | 184M | 512 | 0,8363 | 0,8436 | 66,71% | 0,8583 | 1,33% (2,67%) | 11,33% (0,00%) | 764,0 ms | 50,9 docs/s |
| christianengel/agent-guard-longctx | 149M | 8.192 | 0,9744 | 0,9446 | 68,34% | 0,8657 | 74,67% (0,00%) | 83,33% (1,33%) | 626,8 ms | 72,4 docs/s |
| christianengel/agent-guard-32m | 32M | 8.192 | 0,9736 | 0,9505 | 70,38% | 0,8747 | 74,00% (0,00%) | 84,67% (0,67%) | 82,4 ms | 180,7 docs/s |

Latencia y paridad ONNX declaradas (batch 1, mediana p50):

| Variante | Tamano | Error max. abs. 2.048 tok | Coseno 2.048 tok | Top-1 | CPU p50 512 tok | CPU p50 2.048 tok | RTX 3090 p50 512 tok | RTX 3090 p50 2.048 tok |
|---|---|---|---|---|---|---|---|---|
| ONNX FP32 | 122,4 MiB | 0,000016 | 1,0000000 | 100% | 46,22 ms | 908,3 ms | 4,36 ms | 28,21 ms |
| ONNX FP16 | 61,5 MiB | 0,00512 | 0,9999998 | 100% | 56,59 ms | 624,5 ms | 4,21 ms | 28,68 ms |
| ONNX INT8 | 93,2 MiB | 2,7730 | 0,9515 | 100% | 80,13 ms | 501,4 ms | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (122,4 MiB de pesos ONNX), aproximadamente 62 MiB en FP16 y 93 MiB en INT8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; en RTX 3090 la latencia es de 4,21-4,36 ms p50 a 512 tokens. Para despliegues de alto throughput, A100 o H100 escalan por lote.
- GPU consumer: sí, cabe en cualquier tarjeta con más de 1 GB de VRAM (GTX 1650 en adelante); incluso puede ejecutarse en CPU con latencias de 46-82 ms a 512 tokens.
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime (CPU y CUDA), Transformers.js con WebGPU en navegador, y Text Embeddings Inference (el repo está marcado como endpoints_compatible).
- Throughput estimado: 180,7 docs/s en GPU a batch 16 y 512 tokens (ONNX FP16); 72,4 docs/s para el modelo de 149M en las mismas condiciones.
- Latencia en contexto largo: 501-908 ms en CPU a 2.048 tokens según cuantización; 28,21-28,68 ms en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC external_core | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-guard-32m | 32M | 8.192 | 0,9736 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| agent-guard-longctx | 149M | 8.192 | 0,9744 | no disponible en la informacion | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | 184M | 512 | 0,8363 | no disponible en la informacion | Hugging Face |

Frente a `protectai/deberta-v3-base-prompt-injection-v2`, el modelo ofrece una ventana de contexto 16 veces mayor, AUROC superior (0,9736 frente a 0,8363) y una latencia en CPU aproximadamente 9 veces menor (82,4 ms frente a 764,0 ms). Frente a su hermano mayor de 149M, mantiene métricas equivalentes o ligeramente superiores en AUPRC, R@1%FPR y MacroF1, con 4,65 veces menos parámetros y 7,6 veces menos latencia en CPU.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea degradado.
- Métricas no verificadas: todos los resultados del model-index están marcados como `verified: false`; proceden del autor y no han sido reproducidos de forma independiente.
- Tasa de acierto imperfecta: con un recall del 70,38% a 1% FPR sobre `external_core`, aproximadamente 3 de cada 10 inyecciones escapan en ese punto de operación. No debe usarse como única defensa.
- Recall limitado en contexto largo: 74,00% sobre `longctx_indirect` implica que una cuarta parte de los ataques embebidos en documentos largos no se detectan.
- Umbral dependiente del dominio: el umbral calibrado de 0,3224 se fija sobre `external_core`; en dominios con distribución distinta (código, logs, texto médico) la tasa de falsos positivos puede desviarse.
- Sesgos no documentados: no se publica información sobre la composición del dataset de entrenamiento ni sobre sesgos demográficos, lingüísticos o de dominio.
- Riesgo de alucinación no aplica: al ser un clasificador, no genera texto; el riesgo es de clasificación errónea (falsos negativos y positivos), no de alucinación.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el modelo base (`jhu-clsp/ettin-encoder-32m`) debería verificarse por separado.
- Sin soporte de generación ni tool calling: no es un LLM; debe integrarse como componente adicional en el pipeline del agente, lo que añade latencia y complejidad operativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/agent-guard-32m
- Modelo base (Ettin encoder 32M): https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo hermano de contexto largo: https://huggingface.co/christianengel/agent-guard-longctx
- Clasificador de referencia de ProtectAI: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio de codigo, demo o blog del autor: no disponible en la informacion proporcionada
