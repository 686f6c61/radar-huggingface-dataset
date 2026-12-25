# chleba/breadwen-35b-a3b-NVFP4-basalt

## Resumen

Breadwen-35B-A3B-NVFP4-Basalt es un ajuste fino (post-entrenamiento) de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 55.000 millones de parámetros totales y 3.000 millones activos, publicado por el usuario `chleba` en formato Basalt NVFP4. El artefacto principal pesa 34,4 GB y está pensado para ejecutarse de forma nativa en una única GPU de consumo NVIDIA Blackwell (RTX 5090, 32 GiB de VRAM), con una ventana de contexto de 262.144 tokens.

El modelo destaca por haberse post-entrenado integramente en una sola RTX 5090 mediante el framework `chleba/jepa_rsi_llm` y por incorporar un proceso de fusión bit-exacto de 160/160 adaptadores LoRA sobre el formato NVFP4, manteniendo intacta la capacidad multimodal de visión. Según la model card, el autor reporta mejoras sobre la base en tareas de código y herramientas (+5,9 %), GLSL y Rust (+7,5 %), razonamiento 3D (+5,45 %) y un resultado agregado de 81,20 % en macro sobre 2.396 tareas del banco Matilda-24.

Su relevancia radica en demostrar que un MoE de gran tamaño con contexto de 262k puede caber y ejecutarse a aproximadamente 260 tokens por segundo con decodificación especulativa en hardware de consumo, lo que reduce la barrera de entrada para experimentación y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B; el tipo exacto de bloque (transformer, híbrido) no está detallado en la información disponible |
| Parametros totales | 55.000 millones (55B) según la model card; el nombre del repositorio indica 35B-A3B |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | NVFP4 (formato Basalt); la model card remite a documentación externa para GGUF, vLLM o MLX |
| Idiomas soportados | No disponibles de forma explícita; la evaluación incluye Belebele (97,0 %) y Global-MMLU (84,0 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt NVFP4 (`.basalt`, 34,4 GB); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 55B parámetros totales y 3B activos, y se post-entrena sin SFT (la model card menciona "Zero-SFT Q...", el texto queda cortado en la información disponible). El post-entrenamiento se realizó sobre una única RTX 5090 de 32 GiB con el framework `chleba/jepa_rsi_llm`, empleando técnicas etiquetadas como JEPA, INtact-JEPA, GRPO, DR-GRPO y RL verificable (verifiable RL). Posteriormente se fusionaron 160 adaptadores LoRA con precisión bit-exacta (160/160) sobre los pesos cuantizados en NVFP4.

La model card reporta métricas de diversidad latente (`mean_eff_rank_z9 = 69,47` frente a 66,71 de la base) para argumentar que no se produjo colapso de representación. También se incluye un paquete complementario de LoRA de 30 MB y un verificador INtact-JEPA en el repositorio `chleba/breadwen4-35b-a3b-lora`. No se detallan el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto con modo de razonamiento activable (thinking ON en las evaluaciones).
- Programación y uso de herramientas: HumanEval+ 92,7 %, MBPP+ 85,8 %, LiveCodeBench 31,2 %, CRUXEval 95,0 % y BFCL 92,2 % según la model card.
- Razonamiento matemático y científico: MATH-500 92,7 %, SciBench 83,0 %, GPQA Diamond 83,3 %.
- Capacidad multimodal de visión, indicada como intacta y activable con `--vision dynamic`.
- Razonamiento 3D y generación de geometría (Three.js), con 100 % en geometría sólida en el conjunto fijo 3D-55 (15/15).
- Generación de shaders GLSL (90,0 %, 18/20) y código Rust (60,0 %) en el conjunto retenido GLSL+Rust.
- Seguimiento de instrucciones: IFEval 85,8 %.
- Contexto largo: RULER 100 %, LongBench v2 79,2 %.
- Soporte multilingüe evaluado mediante Belebele (97,0 %) y Global-MMLU (84,0 %); no disponible el listado explícito de idiomas.
- Despliegue nativo con decodificación especulativa (`--spec 8`) en el runtime Basalt.

## Casos de uso

- Atención al cliente con historial extenso: la ventana de 262k tokens permite mantener conversaciones multi-turno con documentación adjunta y RULER al 100 % facilita la recuperación en posiciones lejanas del contexto.
- Asistentes de programación integrados en el IDE: el buen rendimiento en HumanEval+ y BFCL permite generar código y ejecutar llamadas a funciones estructuradas dentro de flujos de autocompletado.
- Automatización de CI/CD para revisión de código: el soporte de tool calling (BFCL 92,2 %) y la ventaja en LiveCodeBench y MBPP+ lo hacen adecuado para etapas de generación de pruebas o parcheo automático.
- Desarrollo de escenas 3D y visualizaciones web: la puntuación del 100 % en geometría sólida y del 66,7 % en Three.js en el banco 3D-55 lo orienta a prototipado de escenas interactivas.
- Generación de shaders GLSL para gráficos en tiempo real: el 90 % en el subconjunto retenido de GLSL lo hace apropiado para pipelines de efectos y shaders en motores gráficos.
- Evaluación local de modelos en hardware de consumo: al ejecutarse a unos 260 tok/s en una RTX 5090, sirve para experimentación en investigación con contexto de 262k sin infraestructura de centro de datos.
- Tareas científicas y profesionales asistidas: las puntuaciones en MedQA (98 %) y LegalBench (81,2 %) permiten usarlo como base para prototipos de asistencia documental, siempre con revisión humana.

## Benchmarks y rendimiento

Resultados tomados de la model card, comparados con la base Qwen4-35B-A3B en el mismo entorno Basalt NVFP4 (`temp=1.0, top_p=0.95, top_k=20`, razonamiento activado).

| Benchmark | Base Qwen4 | Breadwen v5.4 | Variación |
|---|---|---|---|
| Macro-24 (2.396 tareas) | 80,44 % | 81,20 % | +0,76 % |
| Micro-All (2.396 tareas) | 80,88 % | 82,26 % | +1,38 % (+33 resueltas) |
| HumanEval+ | 80,5 % (implícito) | 92,7 % | +12,2 % |
| MBPP+ | 76,6 % (implícito) | 85,8 % | +9,2 % |
| LiveCodeBench | 26,2 % (implícito) | 31,2 % | +5,0 % |
| CRUXEval | 93,0 % (implícito) | 95,0 % | +2,0 % |
| BFCL | 91,1 % (implícito) | 92,2 % | +1,1 % |
| IFEval | 85,0 % (implícito) | 85,8 % | +0,8 % |
| LongBench v2 | 77,1 % (implícito) | 79,2 % | +2,1 % |
| RULER | no disponible | 100,0 % | no disponible |
| Belebele | no disponible | 97,0 % | no disponible |
| SciBench | 78,0 % (implícito) | 83,0 % | +5,0 % |
| GPQA Diamond | 81,8 % (implícito) | 83,3 % | +1,5 % |
| MMLU-Pro | no disponible | 83,6 % | no disponible |
| Global-MMLU | no disponible | 84,0 % | no disponible |
| BBEH | 50,0 % | 50,0 % | 0,0 % |
| MATH-500 | 90,7 % / 92,0 % (2 ejecuciones) | 92,7 % | superior a ambas |
| HMMT | no disponible | 70,0 % | no disponible |
| MedQA | no disponible | 98,0 % | no disponible |
| FinQA | 60,0 % (ejecución #2) | 60,0 % | 0,0 % |
| LegalBench | 80,2 % (ejecución #2) | 81,2 % | +1,0 % |
| GLSL + Rust (retenido, n=40) | 67,5 % | 75,0 % | +7,5 % |
| 3D-55 fijo (n=55) | 60,0 % | 65,45 % | +5,45 % |
| General-60 (temp=0.0) | 75,0 % | 76,67 % | +1,67 % |

Nota: los valores base marcados como "implícito" se derivan de las variaciones porcentuales publicadas en la model card, no de una tabla base completa. No se dispone de otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 34,4 GB para los pesos NVFP4 (tamaño del archivo `.basalt`), más la reserva de KV cache en int8; la orden de ejemplo fija `--vram-reserve-mib 700`, por lo que cabe en una GPU de 32 GiB.
- GPU recomendadas: NVIDIA Blackwell `sm_120` con al menos 24-32 GiB de VRAM; el caso validado es la RTX 5090 (32 GiB). Se requiere driver R580 o superior y CUDA 13.
- GPU de consumo: sí, específicamente RTX 5090; en tarjetas de 24 GiB habría que reducir la ventana de contexto. No disponible el comportamiento en GPUs con menos VRAM.
- Opciones de despliegue: runtime Basalt versión 0.7.0 o superior (`basalt serve`). La model card menciona GGUF, vLLM y MLX como formatos/entornos alternativos remitiéndose a `docs/MERGE_AND_DEPLOYMENT.md`, sin confirmar que estén probados.
- Rendimiento y latencia: aproximadamente 260 tokens por segundo con `--spec 8` (decodificación especulativa) en una RTX 5090 según la model card.
- Otros recursos: el checkpoint ocupa 68,8 GB en el repositorio de Hugging Face; descarga con `hf download`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breadwen-35B-A3B-NVFP4-Basalt | 55B totales / 3B activos | 262.144 | 81,20 % macro Matilda-24; 92,7 % HumanEval+ | Apache 2.0 | Hugging Face, formato Basalt NVFP4 |
| Qwen/Qwen4-35B-A3B (base) | 55B totales / 3B activos | No disponible en la información | 80,44 % macro Matilda-24 | Apache 2.0 | Hugging Face, formatos habituales |
| chleba/breadwen4-35b-a3b-lora | LoRA de 30 MB sobre Qwen4 | Heredado de la base | Complementario al verifier INtact-JEPA | No disponible | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; un ajuste fino con RL verificado sobre bancos específicos puede concentrar mejoras en las tareas evaluadas.
- Riesgo de alucinación: no cuantificado; las puntuaciones del 98 % en MedQA y del 81,2 % en LegalBench no garantizan fiabilidad en producción y requieren supervisión humana.
- Limitaciones de contexto e idioma: aunque hay evaluaciones multilingües (Belebele 97 %, Global-MMLU 84 %), no se enumeran los idiomas oficialmente soportados.
- Licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución de la licencia. Se debe verificar el cumplimiento al derivar de Qwen4-35B-A3B.
- Dependencia de hardware y runtime: requiere NVIDIA Blackwell `sm_120`, Bashalt >= 0.7.0, driver R580+ y CUDA 13; fuera de ese entorno el modelo no se ha validado.
- Formato exótico: NVFP4 `.basalt` no es compatible directamente con vLLM, llama.cpp u Ollama sin conversión, y la model card no documenta resultados probados en esos entornos.
- Variaciones reportadas negativas: en el banco Matilda-24 el modelo cae 1,9 % en razonamiento, 1,8 % en matemáticas y 1,7 % en profesional frente a la base, aunque el autor atribuye esas diferencias a la varianza de la base a `temp=1.0`.
- Tamaño de las evaluaciones retenidas: GLSL+Rust (n=40) y 3D-55 (n=55) tienen muestras pequeñas, por lo que sus porcentajes tienen alta incertidumbre.
- Reproducibilidad: muchos resultados provienen de autoinformes del autor; no se dispone de terceros independientes que los verifiquen.

## Enlaces

- Sitio del modelo en Hugging Face: https://huggingface.co/chleba/breadwen-35b-a3b-NVFP4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA complementario y verificador: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Framework de entrenamiento JEPA-RSI: https://github.com/chleba/jepa_rsi_llm
- Guía de fusión y despliegue: https://github.com/chleba/jepa_rsi_llm/blob/master/docs/MERGE_AND_DEPLOYMENT.md
- Runtime Basalt: https://github.com/jesdga95/basalt
- Artículo de referencia citado: arXiv:2607.26056 (referenciado en las etiquetas del repositorio)
