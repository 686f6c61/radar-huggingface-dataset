# ajay-narayanan/navisense-lfm2.5-1.2b-MLX-4bit

## Resumen

NaviSense LFM2.5 1.2B — MLX 4-bit es una conversión de formato de despliegue del checkpoint fusionado en BF16 `ajay-narayanan/navisense-lfm2.5-1.2b`, publicada por el usuario ajay-narayanan. Se trata de una cuantización afín de 4 bits (tamaño de grupo 64, tensores flotantes en BF16 sobre disco) empaquetada para la librería MLX de Apple, pensada para ejecutar el modelo en hardware Apple Silicon. El repositorio ocupa 0,7 GB e incluye 1.170.340.608 parámetros según los safetensors reales.

El modelo subyacente pertenece a la familia LFM2.5 de Liquid AI, de la que hereda la licencia LFM 1.0 (etiquetada como `other` en Hugging Face). La model card indica que el autor conserva el tokenizador original, la política de sistema nativa y la licencia del modelo fuente, y que la disposición de tensores coincide con la exportación oficial MLX Q4 de 1.2B de Liquid AI. La conversión incorpora un `conversion-manifest.json` con hashes de origen y versiones de herramientas.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue con una única descarga y sin métricas publicadas. El propio autor advierte de que la conversión no establece calidad ni fiabilidad en la localización física de objetos, lo que sugiere un uso previsto orientado a tareas de percepción o navegación ("NaviSense") más que a generación de texto generalista. Cualquier evaluación debe hacerse sobre cada release concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2.5 de Liquid AI; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la política nativa usa 504 tokens de prefijo y un límite de salida de 96 tokens) |
| Tipos de cuantizacion | 4 bits afín, tamaño de grupo 64; tensores flotantes en BF16 sobre disco, convertidos a FP16 al cargar en MLX |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (MLX), repositorio de 0,7 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. Por el nombre y la familia a la que pertenece, se trata de un modelo LFM2.5 de Liquid AI con 1,2B parámetros, pero el repositorio no aporta detalles sobre tipo de transformer, capas, atención o mecanismos híbridos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de conversión: se parte del checkpoint fusionado completo en BF16 (revisión `0de63f0003e62475f3ae5acb12b53f85c71acf42`), sin aplicar de nuevo adaptadores de referencia, y se genera una cuantización afín de 4 bits con grupo de 64. El tokenizador original, la configuración compatible del tokenizador fuente, la política de sistema completa, el prompt nativo y la licencia se incluyen en el repositorio. La política nativa define 504 tokens de prefijo, EOS en el token 7, fin de llamada en el 11 y un tope de 96 tokens de salida. El layout de tensores replica la exportación oficial MLX Q4 de 1.2B de Liquid AI.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, con prompt nativo y política de sistema incluidas.
- Localización de objetos físicos: el nombre "NaviSense" y la advertencia del autor sobre "physical object-finding reliability" apuntan a un uso orientado a percepción y navegación, aunque no se detalla el mecanismo.
- Formato de llamada estructurado: la política nativa reserva el token 11 como fin de llamada, lo que sugiere soporte de algún protocolo de llamada o tool calling, sin especificación adicional.
- Control de salida: tope nativo de 96 tokens de salida, adecuado para respuestas cortas y estructuradas.
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de navegación en dispositivos Apple: el formato MLX 4-bit y los 0,7 GB permiten ejecutar el modelo en un Mac con memoria unificada, integrándolo en una aplicación de asistencia a la navegación que consuma el prompt nativo y respete el tope de 96 tokens de salida.
- Localización de objetos en flujos de robótica o visión: dado el nombre y la advertencia del autor, el modelo puede emplearse como componente de un pipeline de búsqueda de objetos, evaluando cada release por separado antes de producción.
- Prototipado rápido en portátiles Apple Silicon: la cuantización de 4 bits y la integración con MLX permiten iterar sobre prompts y políticas de sistema sin GPU dedicada.
- Respuestas cortas y estructuradas en asistentes embebidos: el límite nativo de 96 tokens de salida encaja en interfaces de voz o chat con respuestas breves y predecibles.
- Evaluación comparativa de cuantizaciones: al replicar el layout oficial de Liquid AI, sirve para contrastar la calidad del Q4 MLX frente al checkpoint BF16 en tareas concretas.
- Despliegue en entornos con restricciones de memoria: con 1,17B parámetros y pesos de 4 bits, cabe en dispositivos con pocos gigabytes disponibles, siempre que se acepte la licencia LFM 1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de localización de objetos, y advierte explícitamente de que la conversión de formato no establece calidad ni fiabilidad.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 0,7 GB en pesos de 4 bits; en ejecución, con overhead de MLX y caché KV, se puede estimar un consumo en torno a 1-1,5 GB de memoria unificada, aunque no hay medición publicada.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4); no está pensado para CUDA.
- GPU de consumo: sí cabe en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: MLX y `mlx-lm`; no se proporcionan pesos GGUF, por lo que llama.cpp u Ollama requerirían una conversión adicional no incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaviSense LFM2.5 1.2B MLX 4-bit | 1,17B | no disponible | safetensors MLX 4-bit | LFM 1.0 | Hugging Face, 1 descarga |
| NaviSense LFM2.5 1.2B (BF16) | 1,17B | no disponible | safetensors BF16 | LFM 1.0 | Hugging Face (modelo base) |
| Exportación oficial Liquid AI LFM2.5 1.2B MLX Q4 | 1,2B | no disponible | safetensors MLX Q4 | LFM 1.0 | Hugging Face (referencia de layout) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La conversión de formato no garantiza calidad ni fiabilidad en la localización física de objetos; el autor recomienda evaluar cada release.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- El tope nativo de 96 tokens de salida limita tareas que requieran respuestas largas o razonamiento extendido.
- La licencia LFM 1.0 (`other`) puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia incluido en el repositorio antes de desplegar.
- Riesgo de alucinación no cuantificado: sin benchmarks publicados no es posible estimar la tasa de error.
- El formato MLX limita el despliegue a hardware Apple; no hay pesos GGUF ni compatibilidad directa con vLLM o TGI.
- El repositorio tiene una única descarga y cero likes, lo que reduce la validación comunitaria disponible.
- Los sesgos conocidos no están documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajay-narayanan/navisense-lfm2.5-1.2b-MLX-4bit
- Modelo base BF16: https://huggingface.co/ajay-narayanan/navisense-lfm2.5-1.2b/tree/0de63f0003e62475f3ae5acb12b53f85c71acf42
- Licencia LFM 1.0: https://huggingface.co/ajay-narayanan/navisense-lfm2.5-1.2b/blob/0de63f0003e62475f3ae5acb12b53f85c71acf42/LICENSE
