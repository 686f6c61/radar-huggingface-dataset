# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs64-asym`, una versión cuantizada a INT8 del modelo `allenai/Llama-3.1-Tulu-3-8B-DPO` publicada por el usuario fbaldassarri. No es un modelo entrenado desde cero, sino un artefacto de compresión de pesos (weight-only quantization) generado con Intel AutoRound v0.16.1, pensado para ejecutar el modelo Tulu 3 8B en hardware Intel: CPU, iGPU Arc y NPU (AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

El modelo base pertenece a la familia Tulu 3 de AllenAI, un ajuste fino instruccional de Llama 3.1 8B con etapas de SFT y DPO sobre datos curados por AllenAI. La cuantización emplea el algoritmo SignRound de AutoRound con 8 bits, tamaño de grupo 64 y esquema asimétrico, calibrando sobre 128 muestras de 512 tokens durante 200 iteraciones en CPU (unas 9,4 horas de proceso según la telemetría registrada).

Su relevancia es práctica: permite desplegar un modelo conversacional de 8B en equipos sin GPU dedicada, reduciendo el peso de los pesos a la mitad respecto a bf16. El repositorio ocupa 11,5 GB y las métricas de descarga son muy bajas (35 descargas, 0 likes), lo que indica que es un artefacto de investigación más que un modelo de producción ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado post-entrenamiento |
| Parametros totales | 2.932.150.272 en safetensors (nota: el modelo base declara 8B; el recuento del artefacto corresponde a los tensores empaquetados en INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, pero la model card no lo confirma para esta versión) |
| Tipos de cuantizacion | INT8 weight-only, group size 64, asimetrica (SignRound / AutoRound) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atención por grupos (GQA) y RoPE, sobre el que AllenAI aplicó un pipeline de post-entrenamiento que incluye supervisión fina (SFT) y optimización directa de preferencias (DPO). La model card no detalla el volumen de tokens ni la composición exacta del dataset de Tulu 3; esa información corresponde a la documentación del modelo base de AllenAI, no incluida aquí.

La innovación de este artefacto es la cuantización: AutoRound aplica SignRound, un método de optimización de pesos por bloques que ajusta los parámetros cuantizados minimizando la pérdida de reconstrucción capa a capa. Se usaron 128 muestras de calibración de 512 tokens, batch de 4, 200 iteraciones y calibración en CPU con `torch.bfloat16` como tipo de carga. La telemetría reporta factores de mejora por bloque de entre 1,26 y 2,17, con el peor bloque (31) en 1,43. Los valores de pérdida inicial y final aparecen como 0.00000 en la model card, lo que sugiere un problema de registro o de precisión numérica en la telemetría y hace que esas cifras no sean interpretables como medida de calidad.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat integrada (rol user/assistant).
- Razonamiento instruccional y seguimiento de instrucciones heredado del ajuste SFT y DPO de Tulu 3.
- Generación de código y tareas de matemáticas básicas, dentro de las capacidades del Llama 3.1 8B subyacente.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card de esta versión cuantizada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este artefacto.
- Multilingüe: limitado a inglés según el campo `language` del repositorio.
- Sin visión, audio ni modo thinking documentados.

## Casos de uso

- Asistente conversacional local en equipos Intel sin GPU dedicada: el formato INT8 con group size 64 reduce el peso a la mitad y permite ejecutar el modelo en CPU, iGPU Arc o NPU mediante intel-extension-for-pytorch u OpenVINO, ideal para prototipos en portátiles Core Ultra.
- Despliegue en estaciones de trabajo con aceleración integrada: usar la NPU AI Boost para inferencia de baja latencia en tareas de chat y resumen, aprovechando que la cuantización está calibrada específicamente para ese hardware.
- Evaluación comparativa de cuantización: sirve como referencia para medir la degradación de calidad de AutoRound INT8 frente al modelo bf16 original en tareas de instrucción, gracias a la receta de replicación publicada.
- Generación de respuestas en asistentes de documentación técnica en inglés: el modelo base Tulu 3 está ajustado para seguir instrucciones y responder con formato, adecuado para bases de conocimiento internas.
- Prototipado de pipelines RAG en CPU: al caber en memoria de un servidor sin GPU, permite montar un servicio de generación aumentada con recuperación para pruebas de concepto antes de escalar a hardware mayor.
- Investigación sobre cuantización weight-only: la model card incluye la receta completa (versiones, hiperparámetros, condiciones de ejecución) para reproducir el artefacto y estudiar el impacto de distintos group sizes y esquemas simétricos/asimétricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, con valores registrados a 0.00000 que no constituyen una evaluación de calidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: al ser INT8 con pesos de aproximadamente 8 GB (repositorio de 11,5 GB incluyendo metadatos y posibles copias), se necesita del orden de 8-10 GB de memoria para cargar el modelo, más overhead de activaciones y KV cache.
- GPU recomendadas: el artefacto está calibrado para CPU Intel, iGPU Arc y NPU AI Boost; no se documenta soporte optimizado para NVIDIA o AMD, aunque al ser safetensors de transformers podría cargarse en GPU con `device_map="auto"` sin garantías de rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se acepte la ruta genérica de transformers; el objetivo declarado del autor es hardware Intel.
- Opciones de despliegue: transformers (ruta documentada), intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card, aunque el tag `text-generation-inference` aparece en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B DPO INT8) | 8B (base) | no disponible | INT8 gs64 asim, AutoRound | llama3.1 | Hugging Face, 35 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO (original) | 8B | 128K (Llama 3.1) | bf16 | llama3.1 | Hugging Face, modelo oficial de AllenAI |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K | bf16, GGUF, AWQ, GPTQ | llama3.1 | Amplia disponibilidad y ecosistema |
| Mistral 7B Instruct | 7B | 32K | bf16, GGUF, AWQ | Apache 2.0 | Hugging Face, ecosistema amplio |

La comparativa se limita a características publicadas; no hay datos de rendimiento de este artefacto frente a las alternativas, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Artefacto de terceros: no está publicado por AllenAI ni por Intel, sino por un usuario individual; no ha pasado por un proceso de validación oficial.
- Métricas de uso muy bajas (35 descargas, 0 likes) y fecha de creación futura en los metadatos, lo que reduce la confianza en su madurez.
- La telemetría de calidad de cuantización muestra pérdidas a 0.00000, lo que impide verificar la fidelidad respecto al modelo original; se recomienda evaluar empíricamente antes de usar en producción.
- Solo inglés: el campo de idioma declara únicamente `en`, sin soporte multilingüe documentado.
- Licencia Llama 3.1: impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales, obligaciones de atribución y políticas de uso aceptable); revisar antes de desplegar.
- Riesgo de alucinación inherente a los modelos de 8B, agravado potencialmente por la cuantización INT8.
- Orientado a hardware Intel: el rendimiento en otras plataformas no está garantizado ni documentado.
- El campo `inference: false` en la model card sugiere que el autor no garantiza la inferencia directa con el pipeline estándar sin configuración adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
