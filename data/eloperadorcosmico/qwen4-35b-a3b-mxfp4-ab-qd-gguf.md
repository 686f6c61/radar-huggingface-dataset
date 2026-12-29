# eloperadorcosmico/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF

## Resumen

QWEN4-35b-A3B-mxfp4-AB-QD-GGUF es una conversión a GGUF de la arquitectura MoE Qwen3.5-35B-A3B (35 000 millones de parámetros totales, ~3 000 millones activos por token), empaquetada por el usuario eloperadorcosmico. El modelo base es Qwen/Qwen3.5-35B-A3B y esta variante aplica tres modificaciones acumulativas: abliteración para eliminar direcciones de rechazo, eliminación de los tensores multimodales para dejarlo como modelo solo de texto y cuantización mixta dinámica en formato MXFP4 con calibración mediante imatrix.

El repositorio publica dos variantes con filosofías de compromiso distintas: la variante QD, en un único archivo GGUF de 42,1 GB (39 230 GiB) con expertos en MXFP4 y la tabla PLE en Q8_0, y la variante QE, de 26,3 GB (24 529 GiB), que comprime 32 de los 41 bloques de expertos a Q2_K guiado por un imatrix estratificado de 128 fragmentos y reduce la tabla PLE de Q8_0 a MXFP4, lo que supone un ahorro del 37,5 % respecto a la variante dinámica.

La relevancia de este empaquetado es práctica: la arquitectura MoE híbrida qwen4exp, con SSM, atención, hyper-connections y 256 expertos por capa, queda disponible en llama.cpp con soporte CUDA, Flash Attention y descarga selectiva de tensores a RAM del sistema. Esto permite ejecutar las 41 capas activas completas en un rango de 16 GB a 24 GB de VRAM en el caso de la variante QE, o incluso en GPUs de 6 GB a 16 GB mediante rotación de expertos en RAM, con una ventana de contexto configurable de 16 384 a 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida qwen4exp (SSM + atención + hyper-connections), 256 expertos por capa, 35B-A3B |
| Parametros totales | 35B (56 376 690 560 parametros segun metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No especificada en la model card; los ejemplos de uso configuran 16 384 y 32 768 tokens |
| Tipos de cuantizacion | GGUF mixta: F32 (routers, ssM y normas), Q8_0/Q6_K (tronco denso), MXFP4 y Q2_K (expertos), Q8_0 y MXFP4 (tabla PLE) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos archivos: 42,1 GB variante QD y 26,3 GB variante QE) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-35B-A3B emplea una arquitectura híbrida denominada qwen4exp en la documentación del empaquetador: combina capas de espacio de estados (SSM), atención y hyper-connections, con 256 expertos por capa y 41 capas activas más la tabla per_layer_token_embd (PLE). La tasa de activación de ~3 000 millones de parámetros por token mantiene un coste computacional por token similar al de un modelo denso de 3B, lo que explica la viabilidad de técnicas de descarga a RAM y rotación de expertos.

El empaquetador no documenta datos de entrenamiento del modelo base, número de tokens, composición del dataset ni procesos de RLHF o DPO. Sí detalla el proceso de cuantización: en la variante QE se calibra con un imatrix estratificado de 128 fragmentos repartidos en cinco dominios, se mantienen intactos los routers, los tensores ssm_* y las normas en F32, se preserva el tronco denso (token_embd, output, attn, hc_*, shexp) en Q8_0 y Q6_K, se fijan 9 de 41 capas de expertos como anclas en MXFP4 y se comprimen 32 de 41 bloques de expertos a Q2_K. El resultado es un grafo de cómputo activo de aproximadamente 14,0 GiB. La abliteración se realizó mediante intervención sobre activaciones para anular direcciones ortogonales de rechazo.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Razonamiento analítico y seguimiento de instrucciones, según declara el autor tras la abliteración.
- Generación de código fuente y respuesta con formato estructurado.
- Matemáticas: no se documentan benchmarks, pero el autor menciona la preservación de la fidelidad en razonamiento y formato tras la cuantización.
- Capacidad de contexto extendido: los ejemplos oficiales usan 16 384 y 32 768 tokens, con atención Flash activada.
- Enrutamiento MoE con 256 expertos por capa, usado para rotación de expertos y descarga selectiva de tensores.
- Modo solo texto: los tensores multimodales del modelo base han sido eliminados.
- No incluye soporte de visión, audio ni vídeo.

## Casos de uso

- Asistentes conversacionales en español con VRAM limitada: la variante QE ejecuta las 41 capas activas en 16 a 24 GB de VRAM manteniendo el contexto en 16 384 tokens, adecuada para atención al cliente en producción.
- Rotación de expertos en hardware modesto: con GPU de 6 GB a 16 GB y descarga de los tensores ffn_.*_exps a RAM del sistema, el modelo permite entornos de desarrollo o prototipado en una única RTX 3060 o RTX 4060.
- Procesamiento de documentos largos en pipelines de análisis: el contexto de 16 384 a 32 768 tokens con la tabla PLE en RAM permite analizar informes o contratos sin segmentación previa.
- Generación y revisión de código en entornos con GPU de 24 GB: al estar en formato GGUF y soportar llama-server, se puede integrar como endpoint HTTP compatible con OpenAI en flujos de CI o revisión automática de PR.
- Fine-tuning y cuantización experimental: el imatrix documentado y la separación entre anclas MXFP4 y expertos Q2_K sirve de referencia para equipos que investigan calibración de MoE en baja precisión.
- Evaluación de arquitecturas híbridas SSM + atención: investigadores pueden comparar el comportamiento del modelo en contextos largos con Flash Attention y descarga de tensores, útil para validar estrategias de asignación VRAM/RAM.
- Despliegue serverless con tolerancia a latencia moderada: la activación de ~3B parámetros por token mantiene un throughput razonable en esquemas híbridos, permitiendo atender concurrencia media en un servidor con una única GPU de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Variante QD (42,1 GB, 39 230 GiB): requiere GPU con al menos 48 GB de VRAM (A100 80 GB, H100, RTX 6000 Ada o A6000 de 48 GB) para carga completa de las capas en GPU.
- Variante QE (26,3 GB, 24 529 GiB): las 41 capas activas caben en 16 GB a 24 GB de VRAM si se descarga la tabla PLE a RAM del sistema, por lo que es ejecutable en una RTX 4090 (24 GB) o una RTX A6000. El grafo de cómputo activo aproximado es de 14,0 GiB.
- Modo de rotación de expertos: con GPU de 6 GB a 16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) descargando además los tensores ffn_.*_exps a RAM del sistema, a costa de mayor latencia.
- Opciones de despliegue: llama.cpp y llama-server con soporte CUDA, Flash Attention (-fa) y opciones de offload (-ot); no se documenta compatibilidad con vLLM, TGI, Ollama ni endpoints textuales, aunque el tag endpoints_compatible figura en el Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QWEN4-35b-A3B-mxfp4-AB-QD-GGUF | 35B totales / ~3B activos | No especificada; 16 384-32 768 en ejemplos | Sin benchmarks publicados | apache-2.0 | Hugging Face, GGUF en dos variantes |
| Qwen/Qwen3.5-35B-A3B (base) | 35B / ~3B activos | No disponible en esta búsqueda | Sin datos en la información disponible | No disponible en esta búsqueda | Hugging Face |
| Alternativas MoE de 30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada otros modelos de la misma categoría con datos comparables. La única referencia documental es el modelo base Qwen/Qwen3.5-35B-A3B, del que esta ficha no reproduce benchmarks.

## Limitaciones y advertencias

- Alucinaciones: al ser un modelo cuantizado con expertos en Q2_K, la variante QE puede incrementar la tasa de errores factuales frente a la variante QD y frente al modelo base; el autor no publica métricas de evaluación.
- Idiomas: solo se documentan español e inglés; el comportamiento en otros idiomas no está garantizado.
- Abliteración: la modificación de activaciones puede aumentar la probabilidad de respuestas sensibles a preguntas delicadas y alterar filtros de seguridad estándar; revisar antes de exponerlo a usuarios finales.
- Cuantización agresiva: la tabla PLE en MXFP4 y 32 de 41 bloques de expertos en Q2_K suponen pérdidad de precisión que puede afectar a tareas de código y razonamiento prolongado; para producción estable, considerar la variante QD.
- Licencia: apache-2.0 según el Hub, sin restricciones comerciales documentadas por el empaquetador, pero el uso debe verificar también las condiciones del modelo base Qwen/Qwen3.5-35B-A3B.
- Hardware: el modo de rotación de expertos descarga tensores a RAM del sistema, por lo que la latencia depende del ancho de banda de la memoria principal y puede degradarse notablemente respecto a la ejecución completa en GPU.
- Solo texto: no ofrece capacidades multimodales por diseño.
- Modelo pequeño generador de código: no hay datos publicados de HumanEval, MMLU ni GSM8K que respalden afirmaciones de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eloperadorcosmico/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
