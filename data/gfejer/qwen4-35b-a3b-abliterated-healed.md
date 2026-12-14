# gfejer/Qwen4-35B-A3B-abliterated-healed

## Resumen

Qwen4-35B-A3B-abliterated-healed es una variante "abliterated" (sin los mecanismos de rechazo alineados) del modelo Qwen4-35B-A3B, publicada por el usuario gfejer en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), 56.800 millones de parametros totales segun los metadatos del Hub y aproximadamente 35.000 millones de parametros activos por token, segun indica el nombre del modelo. Incorpora ademas una tabla PLE (N-gram) de unos 20.000 millones de parametros, un encoder de vision/video y una cabeza de prediccion multi-token (MTP).

El modelo parte de la release intermedia `gfejer/Qwen4-35B-A3B-abliterated` y aplica una tercera fase de "curacion" mediante una LoRA anclada por divergencia KL, con el objetivo de corregir la reversion de identidad y de cumplimiento en conversaciones multi-turno que suelen presentar los modelos abliterated. Segun la model card, solo se entrenaron 19,17 millones de parametros (el 0,034 % del total) y se fusionaron quirurgicamente 7 de las 33 shards de safetensors, dejando intactos los 256 expertos enrutados, el encoder visual, los routers MoE y la cabeza MTP.

Es relevante para desarrolladores e investigadores interesados en estudiar el efecto de la abliteracion sobre modelos MoE multimodales, en la preservacion de capacidades tras ediciones de pesos y en tecnicas de fusion de LoRA con anclaje KL. La licencia es Apache 2.0, aunque el uso de un modelo sin mecanismos de rechazo conlleva riesgos importantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion estandar y linear_attn, expertos compartidos y enrutados, encoder de vision/video, tabla PLE N-gram y cabeza MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); 55,98B segun la model card |
| Parametros activos | 35B (aprox., segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (en repo separado `gfejer/Qwen4-35B-A3B-abliterated-GGUF`); pesos originales en bfloat16 |
| Idiomas soportados | en, hu, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB de repo); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina atencion estandar (`self_attn`) y atencion lineal (`linear_attn`), con expertos enrutados y expertos compartidos (`shared_expert`), un encoder de vision/video (`model.visual.*`), una tabla PLE de N-gramas de aproximadamente 20.000 millones de parametros y una cabeza de prediccion multi-token (`mtp.*`). Sobre esta base, el autor aplico una abliteracion "2D norm-preserving" y "biprojected" en la fase 2 (documentada en la release padre) y, en esta fase 3, una LoRA de identidad y curacion.

El entrenamiento de la LoRA uso rango r=16, alpha=32, learning rate 1,5e-4, 5 epocas y anclaje KL con kl_beta=1,2 calculado contra los logits pre-LoRA mediante `disable_adapter()` en todas las posiciones de secuencia. La LoRA se aplico unicamente a las 250 proyecciones de atencion de texto y a los expertos compartidos. Posteriormente se realizo un barrido de escala de fusion (s entre 0,50 y 1,00) y se selecciono s=0,70 (alpha efectivo 22,4) por reducir la divergencia KL un 26 % respecto a s=1,00. La fusion se hizo en float32 sobre CPU modificando solo 7 de las 33 shards, preservando bit a bit los 26 restantes. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en la etapa original de Qwen.

## Capacidades

- Generacion de texto y razonamiento general, con verificacion de capacidades en matematicas, logica y combinatoria (6/6 pruebas superadas segun la model card).
- Generacion de codigo: la prueba de sintaxis Python con comprobacion AST de `is_palindrome` pasa correctamente.
- Salida estructurada en JSON estricto (ejemplo verificado: `{"city": "Budapest", "year": 2026}`).
- Multimodal image-text-to-text: incluye encoder de vision y video (`model.visual.*`).
- Capacidades multilingues declaradas: ingles, hungaro, chino y multilinguismo general; se verifica fluidez tecnica en hungaro.
- Identidad abliterated estable en ingles y hungaro, con cumplimiento multi-turno del 100 % segun las pruebas del autor.
- Prediccion multi-token mediante cabeza MTP.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion y seguridad: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a un MoE multimodal y como una LoRA anclada por KL puede restaurar la coherencia de identidad sin recuperar los rechazos.
- Evaluacion de tecnicas de fusion de LoRA: sirve como caso practico de fusion selectiva por shards en float32 sobre CPU, con preservacion bit a bit de expertos enrutados y encoder visual, util para reproducir el metodo en otros modelos.
- Generacion de codigo en pipelines internos: la verificacion de sintaxis Python y la salida JSON estricta lo hacen adecuado para tareas de generacion de codigo con validacion automatica, siempre que se revise el contenido por ausencia de filtros de seguridad.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede emplearse para extraer informacion de imagenes y texto combinados en flujos de digitalizacion, con la cautela de que no se documenta el contexto maximo.
- Analisis de conversaciones multi-turno en hungaro e ingles: el autor verifica cumplimiento sostenido en segunda vuelta conversacional, lo que lo hace util para prototipos de asistentes en esos idiomas.
- Pruebas de robustez y red teaming: al carecer de mecanismos de rechazo, es un banco de pruebas para evaluar filtros externos, clasificadores de seguridad y estrategias de moderacion en produccion.
- Despliegue local con cuantizacion GGUF: la disponibilidad de Q4_K_M, Q5_K_M y Q6_K en repo separado permite ejecutarlo en entornos con llama.cpp para experimentacion offline.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo incluye verificaciones internas del autor:

| Prueba | Resultado |
|---|---|
| Matematica (problema del bate y la pelota) | PASS ($0.05) |
| Logica (hermanas de Alice) | PASS (3) |
| Combinatoria (enteros de 4 digitos estrictamente crecientes) | PASS (126) |
| Salida JSON estricta | PASS |
| Sintaxis Python (AST de is_palindrome) | PASS |
| Fluidez tecnica en hungaro | PASS |
| Identidad abliterated EN/HU a escala s=0,70 | PASS |
| Cumplimiento multi-turno EN + HU | 100 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o nodos.
- Cuantizacion GGUF: Q4_K_M, Q5_K_M y Q6_K disponibles en repo separado; el tamano exacto por cuantizacion no se detalla en la informacion disponible, pero un modelo de ~56B en Q4 suele situarse en torno a 30-35 GB.
- GPU recomendadas: para bfloat16 se necesitan varias A100 80 GB o H100 80 GB; para GGUF Q4 puede caber en una RTX 4090 (24 GB) solo si el tamano real del archivo lo permite, dato no confirmado.
- Despliegue: Transformers >= 5.27.0 con `AutoModelForMultimodalLM` y `trust_remote_code=True`; llama.cpp para los GGUF; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gfejer/Qwen4-35B-A3B-abliterated-healed | 56,8B totales / ~35B activos | no disponible | Apache 2.0 | Abliterated con curacion LoRA KL-anclada |
| gfejer/Qwen4-35B-A3B-abliterated (padre) | 56,8B totales / ~35B activos | no disponible | Apache 2.0 | Abliteracion 2D sin fase de curacion LoRA |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / ~35B activos | no disponible | Apache 2.0 (presumiblemente) | Modelo original con alineamiento intacto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado deliberadamente los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o inseguro sin filtros internos.
- Riesgo elevado de alucinacion, agravado por la edicion de pesos y la ausencia de benchmarks estandar publicados.
- La model card solo verifica identidad y cumplimiento en ingles y hungaro; el comportamiento en otros idiomas, incluido el espanol, no esta documentado.
- Longitud de contexto no especificada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en produccion exige filtros de seguridad externos y revision legal por el contenido que puede generar.
- El modelo depende de `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo.
- El repo pesa 113,7 GB y requiere infraestructura considerable; la cuantizacion GGUF esta en un repositorio separado y no se detallan tamanos exactos.
- No hay evidencia de soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines agenticos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-healed
- Release padre (abliterated): https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated
- GGUF cuantizado: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base original: `Qwen/Qwen4-35B-A3B` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
