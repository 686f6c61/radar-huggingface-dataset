# MoonMath-ai/GLM-5.3-Uncensored-NVFP4

## Resumen

GLM-5.3-Uncensored-NVFP4, publicado por MoonMath-ai bajo el nombre Dolly 2 Security, es una version cuantizada en NVFP4 del checkpoint GLM-5.3-Uncensored-FP8, que a su vez deriva del modelo base zai-org/GLM-5.3. Se trata de un modelo de lenguaje de arquitectura MoE con 753.329.940.480 parametros totales, sometido a un proceso de abliteracion quirurgica (eliminacion del comportamiento de rechazo aprendido sin reentrenamiento) y orientado explicitamente a investigacion en ciberseguridad defensiva.

La relevancia de esta publicacion es doble. Por un lado, reduce el peso del repositorio de 756 GB (FP8) a 464 GB en NVFP4, lo que permite servir el modelo en un solo nodo con ocho GPU Blackwell de 96 GB. Por otro lado, reproduce tensor a tensor el layout de nvidia/GLM-5.3-NVFP4, de modo que se carga con la misma ruta de codigo de SGLang y conserva las escalas de calibracion de NVIDIA para los expertos enrutados.

El modelo no es un asistente de proposito general: la propia model card lo describe como un artefacto de investigacion sin evaluacion de seguridad, con advertencia explicita de que puede responder a peticiones que el modelo base rechazaria. Su interes practico esta en flujos de analisis de exploits, revision de flujos de autenticacion y analisis de abuso de servicios donde los rechazos bloquean trabajo legitimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (MoE con atencion dispersa, segun tag de transformers) |
| Parametros totales | 753.329.940.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, grupo 16, escalas de bloque FP8 y escala global FP32) en expertos enrutados; FP8 por tensor en MLP denso; BF16 en atencion, indexer DSA, expertos compartidos, capa MTP, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato ModelOpt), 464,2 GB de repositorio |
| Libreria | transformers |
| Modelo base | MoonMath-ai/GLM-5.3-Uncensored-FP8 (a su vez derivado de zai-org/GLM-5.3) |
| Hardware requerido | GPU Blackwell (SM100/SM120) para NVFP4 |
| Descargas / likes | 1239 / 10 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) identificado en los metadatos como glm_moe_dsa, lo que sugiere atencion dispersa (DSA, DeepSeek-style sparse attention) combinada con enrutamiento de expertos. La cuantizacion se aplica de forma selectiva: los expertos enrutados de las capas 3 a 77 van en NVFP4, el MLP denso de las capas 0 a 2 en FP8 por tensor, y el resto de componentes (atencion, indexer DSA, expertos compartidos, capa MTP, embeddings y lm_head) permanece en BF16. Las proyecciones gate y up comparten una unica escala global para poder fusionarse en un solo kernel.

La abliteracion es el rasgo distintivo del entrenamiento. MoonMath describe un procedimiento quirurgico que modifica 29 modulos en 21 capas: proyecciones de salida de atencion (self_attn.o_proj) en las capas 30 a 62 y proyecciones down de expertos compartidos (mlp.shared_experts.down_proj) en las capas 34 a 44. Todos los modulos tocados por la abliteracion se mantienen en BF16 en esta release. Los pesos de los expertos enrutados son identicos al modelo base, de modo que las escalas de activacion provienen de la calibracion de NVIDIA sobre GLM-5.3; las escalas globales por experto coinciden exactamente con las de NVIDIA en los 57.600 expertos cuantizados, con una SNR de pesos de aproximadamente 20,4 dB frente al padre FP8. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de modo de razonamiento (thinking) segun la configuracion de muestreo documentada (temperature 1.0, top_p 0.95, thinking habilitado).
- Razonamiento matematico de competicion: el autor reporta 76,7 en AIME 2025, por encima del 73,3 del checkpoint FP8.
- Seguimiento de instrucciones estrictas: 89,0 en IFEval a nivel de prompt (strict).
- Conocimiento general y razonamiento experto: 86,5 en MMLU-Pro con 5-shot CoT.
- Tool calling: la configuracion de SGLang incluye un parser de llamadas a herramientas (tool-call-parser glm47), lo que confirma soporte de function calling.
- Razonamiento multi-paso y agentes: el parser de razonamiento glm45 permite separar el bloque de pensamiento de la respuesta final.
- Capacidades de ciberseguridad: analisis de exploits, revision de flujos de autenticacion y analisis de abuso de servicio, segun los usos previstos declarados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de exploits en laboratorio: el modelo puede diseccionar tecnicas de explotacion y revisar mitigaciones sin que los rechazos del modelo base interrumpan el flujo de trabajo, gracias a la abliteracion de 29 modulos en las capas 30 a 62.
- Revision de flujos de autenticacion: auditoria de implementaciones de OAuth, SAML o sesiones propias, donde el modelo razona sobre estados y transiciones y senala condiciones de carrera o validaciones ausentes.
- Analisis de abuso de servicio: modelado de vectores de abuso (rate limiting, enumeracion de cuentas, logica de negocio) en plataformas propias, con el modelo actuando como analista adversarial.
- Generacion de reglas de deteccion: redaccion de firmas y reglas para SIEM o IDS a partir de descripciones de comportamiento malicioso, aprovechando el conocimiento general medido en MMLU-Pro.
- Asistente de triaje en un SOC: conversaciones multi-turno sobre alertas, con soporte de tool calling para consultar inventarios o APIs internas mediante el parser glm47 de SGLang.
- Evaluacion de robustez de modelos: uso del checkpoint como contraparte "sin rechazos" en estudios comparativos de calibracion de seguridad frente al GLM-5.3 original.
- Razonamiento matematico y verificacion formal: resolucion de problemas tipo competicion (AIME 2025) en pipelines de evaluacion de agentes con presupuesto de generacion de 65.536 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), medidos con lm-evaluation-harness 0.4.13 sin scorers personalizados:

| Benchmark | Items | FP8 | NVFP4 | Delta | Error estandar NVFP4 |
|---|---|---|---|---|---|
| IFEval (prompt-level strict) | 100 prompts | 91,0 | 89,0 | -2,0 | ±3,1 |
| MMLU-Pro (5-shot CoT) | 208 preguntas | 89,0 | 86,5 | -2,5 | ±2,4 |
| AIME 2025 | 30 problemas x 2 muestras | 73,3 | 76,7 | +3,4 | ±5,5 |

Las tres diferencias quedan dentro de aproximadamente un error estandar, por lo que el autor concluye que NVFP4 iguala al modelo FP8 a estos tamanos de muestra. Las cifras FP8 proceden de la model card del checkpoint FP8 (8x AMD MI325X); las de NVFP4 se midieron en 8x NVIDIA RTX PRO 6000 Blackwell con SGLang. IFEval y MMLU-Pro usaron un presupuesto de generacion de 32.768 tokens; AIME, de 65.536. MMLU-Pro se evaluo sobre una muestra proporcional de las 14 materias (--limit 0.0166). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas de codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 464,2 GB en NVFP4; el checkpoint padre FP8 ocupa 756 GB. Se necesita un nodo con ocho GPU de 96 GB para servirlo con tensor parallelism 8.
- GPU compatibles: exclusivamente Blackwell (SM100/SM120) para NVFP4. La configuracion probada es 8x NVIDIA RTX PRO 6000 Blackwell. El checkpoint FP8 se midio en 8x AMD MI325X.
- GPU de consumo: no cabe en ninguna GPU consumer actual; el modelo completo exige un nodo multi-GPU de clase servidor.
- Despliegue: SGLang 0.5.22 con los flags --tp-size 8, --quantization modelopt_fp4, --reasoning-parser glm45, --tool-call-parser glm47, --disable-shared-experts-fusion y --trust-remote-code. El flag --disable-shared-experts-fusion es obligatorio porque el experto compartido en BF16 no puede fusionarse en el kernel NVFP4 de expertos enrutados.
- Alternativa gestionada: el modelo se sirve como Dolly 2 Security en la plataforma Zro de MoonMath.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoonMath-ai/GLM-5.3-Uncensored-NVFP4 | 753,3 B | NVFP4 + FP8 + BF16 | no disponible | IFEval 89,0; MMLU-Pro 86,5; AIME 2025 76,7 | glm-5.3 | Hugging Face, 464 GB |
| MoonMath-ai/GLM-5.3-Uncensored-FP8 | 753,3 B (mismo base) | FP8 | no disponible | IFEval 91,0; MMLU-Pro 89,0; AIME 2025 73,3 | glm-5.3 | Hugging Face, 756 GB |
| nvidia/GLM-5.3-NVFP4 | no disponible | NVFP4 (layout de referencia) | no disponible | no disponible | no disponible | Hugging Face |
| zai-org/GLM-5.3 | no disponible | no disponible | no disponible | no disponible | glm-5.3 | Hugging Face |

La comparativa se limita a la familia GLM-5.3 porque la informacion proporcionada no incluye datos de modelos alternativos de otros autores. Frente al checkpoint FP8, la version NVFP4 reduce el peso un 38,6 por ciento (de 756 a 464 GB) con una perdida dentro del error estadistico en las tres tareas medidas. Frente a nvidia/GLM-5.3-NVFP4, comparte layout tensor a tensor y escalas de calibracion, pero anade la abliteracion y no esta evaluado por safety.

## Limitaciones y advertencias

- Modelo abliterado sin evaluacion de seguridad: puede responder a peticiones que el GLM-5.3 original rechazaria. No debe desplegarse como asistente de proposito general en entornos sensibles sin una evaluacion propia.
- La abliteracion sacrifica calibracion de seguridad a cambio de utilidad; el autor lo declara explicitamente en la model card.
- No afiliado a Z.ai, creador de GLM-5.3. Sin garantia de ningun tipo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks declarados no incluyen tareas de factualidad.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan declarados; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- Longitud de contexto no declarada: no se puede planificar su uso en contextos largos sin verificacion previa.
- Restricciones de licencia: la licencia glm-5.3 se etiqueta como "other" en Hugging Face; deben revisarse los terminos del modelo base zai-org/GLM-5.3 antes de cualquier uso comercial.
- Dependencia de hardware: NVFP4 exige GPU Blackwell (SM100/SM120); no funciona en generaciones anteriores ni en GPU de consumo.
- Configuracion de serving fragil: requiere --disable-shared-experts-fusion y la version concreta de SGLang 0.5.22 probada por el autor.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; los tamanos de muestra son pequenos (100 prompts en IFEval, 208 preguntas en MMLU-Pro, 30 problemas en AIME).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-NVFP4
- Pesos NVFP4: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-NVFP4/tree/main
- Checkpoint padre FP8: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-FP8
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3
- Referencia de layout NVFP4 de NVIDIA: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Plataforma de inferencia Zro: https://zro.moonmath.ai
- Documentacion de Dolly 2 Security en Zro: https://zro.moonmath.ai/docs/models/dolly2-security
