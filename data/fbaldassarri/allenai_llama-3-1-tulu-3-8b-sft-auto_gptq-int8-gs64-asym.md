# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym

## Resumen

Este repositorio contiene una cuantización INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri. No es un modelo entrenado desde cero, sino un artefacto de compresión de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.16.1 y exportado en formato AutoGPTQ. El modelo base es el checkpoint de ajuste supervisado (SFT) de la familia Tulu 3 de AI2, construido sobre la arquitectura Llama 3.1 de 8B parámetros con una ventana de contexto nativa de 128 000 tokens.

La relevancia de esta ficha es práctica: ofrece una variante de 8 bits pensada para inferencia en CPU Intel, iGPU Arc (mediante intel-extension-for-pytorch) y NPU de las series Core Ultra (vía OpenVINO), lo que permite ejecutar un modelo conversacional de 8B en hardware sin GPU dedicada. La cuantización emplea grupo de 64, esquema asimétrico y calibración sobre 128 muestras de 512 tokens.

Conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que el número de parámetros reportado en los safetensors (2 933 395 456) no coincide con los 8B nominales del modelo base, lo que sugiere que el recuento corresponde solo a un subconjunto de tensores o a los pesos empaquetados en INT8. Esta discrepancia debe verificarse antes de usar el artefacto en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3.1 (model_type: llama) |
| Parámetros totales | 8B nominales del modelo base; 2 933 395 456 según safetensors del repo (discrepancia a verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1; no confirmada explícitamente en la model card) |
| Tipos de cuantización | INT8, group size 64, asimétrica (sym: false), WoQ GPTQ/AutoGPTQ |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuración AutoGPTQ (gptq, auto-gptq) |
| Modelo base | allenai/Llama-3.1-Tulu-3-8B-SFT |
| Framework de cuantización | Intel AutoRound 0.16.1 |
| Precisión de calibración | torch.bfloat16 |
| Tamaño del repo | 11,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atención causal estándar (no se documentan variantes híbridas ni atención lineal en este artefacto). El modelo base Tulu 3 SFT de AI2 se entrena mediante ajuste supervisado sobre el checkpoint instruct de Llama 3.1, con un conjunto de datos de instrucciones curado por AI2; la model card de esta cuantización no detalla el número de tokens ni la composición del dataset de SFT, por lo que esos datos deben consultarse en la ficha del modelo base.

La innovación técnica de este repositorio es exclusivamente la compresión: AutoRound aplica optimización de escalas y puntos de redondeo mediante SignSGD durante 200 iteraciones por bloque, con 128 muestras de calibración de 512 tokens y batch de 4, sobre CPU en bfloat16. La telemetría de pérdida por bloque reportada es 0.00000 en todos los bloques, lo que indica que las métricas no se registraron correctamente (loss_initial y loss_best a cero), aunque el factor de mejora medio reportado es 1,33×. El proceso completo tardó 33 863 segundos (unas 9,4 horas).

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat integrada (modelo instruct/chat).
- Razonamiento y respuesta a instrucciones, heredados del ajuste SFT de Tulu 3.
- Generación de código y matemáticas a nivel de modelo de 8B (sin benchmarks publicados en este repo).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este artefacto; depende de las capacidades del modelo base.
- Razonamiento agéntico multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idioma.
- Modo thinking: no disponible.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente conversacional en CPU: el formato INT8 con AutoGPTQ permite desplegar el modelo en servidores sin GPU, usando intel-extension-for-pytorch para acelerar la inferencia en procesadores Xeon o Core.
- Inferencia en portátiles con iGPU Arc: la cuantización está pensada para iGPU Intel Arc (por ejemplo Core Ultra 185H), lo que habilita un chatbot local de 8B en equipos de consumo.
- Despliegue en NPU de Core Ultra: mediante OpenVINO se puede ejecutar en la NPU AI Boost, reduciendo el consumo energético en asistentes de escritorio.
- Generación de documentación técnica en inglés: el modelo base Tulu 3 SFT está optimizado para seguir instrucciones, adecuado para redactar borradores y resúmenes.
- Prototipado de pipelines RAG: con contexto largo heredado de Llama 3.1, puede usarse para responder sobre documentos extensos en inglés, siempre que se valide la ventana efectiva tras la cuantización.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de calidad de AutoRound INT8 frente al modelo en bfloat16 en tareas de instrucciones.
- Fine-tuning ligero sobre la variante cuantizada: no recomendado directamente, pero útil como base para experimentos de QLoRA si se reconstruyen los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría interna de reconstrucción por bloque de AutoRound, con pérdidas reportadas a 0.00000 que no permiten extraer conclusiones de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-9 GB para los pesos INT8 (8B parámetros a 1 byte por peso) más overhead de activaciones y caché KV; el repo ocupa 11,5 GB.
- GPU recomendadas: no es el objetivo principal de esta cuantización; para GPU se recomienda usar el modelo base en bfloat16 o una cuantización GPTQ pensada para CUDA.
- CPU Intel: Xeon o Core con intel-extension-for-pytorch; la calibración se realizó en CPU.
- iGPU Intel Arc: soportada vía intel-extension-for-pytorch con el flag `--intel-xpu` del pipeline de reproducción.
- NPU Intel Core Ultra: soportada vía OpenVINO.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el rendimiento óptimo no está garantizado para CUDA con este formato.
- Opciones de despliegue: transformers con AutoGPTQ, text-generation-inference (tag presente), intel-extension-for-pytorch, OpenVINO. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Tulu-3-8B-SFT INT8) | 8B (2,93B en safetensors) | 128k (heredado) | INT8 GPTQ gs64 asim | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT | 8B | 128k | bfloat16 | Apache 2.0 | Hugging Face, oficial |
| Llama-3.1-8B-Instruct | 8B | 128k | bfloat16 / GPTQ / AWQ | Llama 3.1 Community License | Hugging Face, oficial |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | bfloat16 / GPTQ / AWQ | Apache 2.0 | Hugging Face, oficial |

La ventaja de este artefacto frente a los anteriores es el soporte explícito para CPU, iGPU y NPU Intel; su desventaja es la falta de validación publicada y el bajo uso comunitario.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Discrepancia en el recuento de parámetros (2,93B en safetensors frente a 8B nominales): verificar la integridad de los pesos antes de desplegar.
- Telemetría de calidad de cuantización con pérdidas a 0.00000: no permite evaluar la degradación introducida por el INT8.
- Idioma limitado al inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 8B, no mitigado por la cuantización.
- Sesgos heredados del dataset de SFT de Tulu 3 y de Llama 3.1; no se documentan evaluaciones de sesgo en este repo.
- Licencia Apache 2.0 en este artefacto, pero el modelo base Llama 3.1 arrastra la Llama 3.1 Community License, que impone restricciones adicionales (por ejemplo, cláusula de 700 millones de usuarios mensuales); revisar la compatibilidad antes de uso comercial.
- El pipeline de reproducción apunta a un repositorio externo (git.epicdynamic.com) no verificado.
- No se documenta soporte para llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue estándar.
- El tag `inference: false` en la model card sugiere que el autor no garantiza la inferencia directa con todas las herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de reproducción: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
- Resultado de búsqueda web proporcionado (Reuters, no relacionado con el modelo): https://www.reuters.com/business/autos-transportation/tesla-streamline-its-ai-chip-design-work-musk-says-2025-08-07/
