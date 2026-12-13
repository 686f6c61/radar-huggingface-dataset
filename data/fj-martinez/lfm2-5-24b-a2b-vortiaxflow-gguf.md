# FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF

## Resumen

LFM2.5-24B-A2B-VortiaxFlow-GGUF es un reempaquetado del modelo LFM2.5-24B-A2B de Liquid AI, un transformer MoE de aproximadamente 24.000 millones de parámetros totales con unos 2.000 millones activos por token, preparado específicamente para ejecutarse en dispositivos iOS mediante streaming de expertos desde el SSD. Lo publica el usuario FJ-Martinez y parte de la cuantización dinámica UD-IQ2_XXS de Unsloth, sin recuantizar los pesos.

La relevancia del artefacto no está en el modelo base sino en el formato: reordena los tensores para que los pesos residentes se mapeen en memoria y los expertos enrutados se lean bajo demanda, y añade tres predictores de expertos entrenados que anticipan qué expertos necesitará el modelo en las siguientes capas. El autor reporta 58 tokens por segundo de generación en un iPhone 18 Pro Max con 12 GB de RAM, un dispositivo donde el modelo completo no cabe en la memoria que iOS concede a una aplicación.

La arquitectura del modelo base combina 40 capas (30 de convolución corta y 10 de atención), con las dos primeras capas densas y el resto MoE con 64 expertos y 4 activos sin experto compartido. El motor Vortiax Flow, un fork de llama.cpp con streaming de expertos, no se ha publicado todavía, lo que limita el uso práctico del repositorio por ahora.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (convolución corta + atención) con capas MoE; 40 capas (30 short convolution, 10 attention) |
| Parámetros totales | 23.999.899.792 (~24B) |
| Parámetros activos | ~2B (4 de 64 expertos por capa, sin experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); routers en bf16; predictores en f16 convertidos a q8_0 al cargar |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (archivo `LFM2.5-24B-A2B-UD-IQ2_XXS-VortiaxFlow.gguf`, 7,50 GB) + predictores en `.vpr` y safetensors f16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer híbrido de Liquid AI: 40 capas en las que 30 son de convolución corta y 10 de atención, con las capas 0-1 densas y las 38 restantes MoE con 64 expertos enrutados y 4 activos por token, sin experto compartido. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La modificación de este repositorio es puramente de empaquetado e inferencia. Los tensores se reordenan (residentes primero, expertos enrutados al final) manteniendo los bytes; los routers F32 se almacenan como bf16 con valores idénticos; y se añaden tres predictores de expertos (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.n3`, de 9,3, 9,0 y 8,7 MiB respectivamente) entrenados sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo del propio modelo. El predictor de la capa siguiente acierta el 86,7 % del top-4 de media, frente al 82,2 % de reutilizar el router. Los predictores se publican también por separado en `predictors/` en formato VPR1 (f16) y safetensors.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`).
- Razonamiento y respuesta multi-turno heredados del modelo base LFM2.5-24B-A2B.
- Ejecución en dispositivo (on-device) totalmente offline en iOS, con streaming de expertos desde el SSD.
- Inferencia con caché por capa de expertos en memoria compartida con la GPU (~5,1 GB de caché, 50 de los 64 expertos por capa).
- Salida determinista respecto a la ruta de streaming simple del motor: las optimizaciones producen el mismo texto token a token.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales offline en iPhone: el modelo genera a ~58 tok/s en un iPhone 18 Pro Max leyendo expertos del SSD, lo que permite un chatbot privado sin conexión ni servidores externos.
- Aplicaciones de privacidad estricta en móvil: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen del teléfono, adecuado para sectores regulados.
- Investigación sobre streaming de expertos MoE: el repositorio y los predictores publicados en `predictors/` permiten estudiar y reentrenar la predicción de expertos sin parsear el GGUF.
- Pruebas de concepto de inferencia de modelos de ~24B en hardware de 12 GB de RAM: sirve para validar arquitecturas de memoria híbrida GPU/SSD antes de portar a otros dispositivos.
- Evaluación de cuantización agresiva: útil para medir la pérdida de calidad de UD-IQ2_XXS frente al modelo en precisión completa en tareas conversacionales.
- Desarrollo de motores de inferencia alternativos: el formato VPR1 y los tensores `vx.pred.*` documentados permiten implementar soporte en otros runtimes.
- Escenarios de demo y benchmarking en ferias o entornos sin red: la ejecución offline con latencia de primer token de 0,34 s en prompts cortos facilita demostraciones en vivo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy, generación medida sobre los tokens 10-149:

| Prompt | Prefill | Time to first token | Generación |
|---|---|---|---|
| 46 tokens | 135 tok/s | 0,34 s | 58,1 tok/s |
| 658 tokens | 446 tok/s | 1,47 s | 58,4 tok/s |
| 2.058 tokens | 623 tok/s | 3,31 s | 57,7 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,5 GB de pesos residentes en memoria de GPU más ~5,1 GB de caché de expertos en memoria compartida con la GPU en el caso medido; el resto (hasta los 7,50 GB del archivo) permanece en SSD.
- GPU recomendadas: el caso documentado es un SoC Apple A20 Pro (iPhone 18 Pro Max). No hay datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos publicados; el diseño está orientado a móvil con almacenamiento SSD, no a GPU de escritorio.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos), obligatorio. llama.cpp estándar no lo soporta porque los tensores `vx.pred.*` no forman parte de la arquitectura `lfm2moe`. Para escritorio o servidor, el autor remite al GGUF original de Unsloth.
- Latencia y throughput: prefill de 135 a 623 tok/s según longitud de prompt; generación estable en torno a 57-58 tok/s; primer token entre 0,34 s y 3,31 s.
- El motor Vortiax Flow no se ha publicado todavía, por lo que no es posible desplegarlo actualmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-24B-A2B-VortiaxFlow-GGUF | ~24B | ~2B | no disponible | GGUF + predictores | LFM Open License v1.0 | Motor Vortiax Flow no publicado |
| LiquidAI/LFM2.5-24B-A2B (original) | ~24B | ~2B | no disponible | safetensors | LFM Open License v1.0 | Disponible en Hugging Face |
| unsloth/LFM2.5-24B-A2B-GGUF | ~24B | ~2B | no disponible | GGUF (UD-IQ2_XXS entre otras) | LFM Open License v1.0 | Disponible; compatible con llama.cpp estándar |

## Limitaciones y advertencias

- La cuantización UD-IQ2_XXS es agresiva en bits bajos; se espera pérdida de calidad respecto al modelo en precisión completa.
- La velocidad depende de la longitud del prompt, los parámetros de muestreo y la temperatura del dispositivo; conversaciones largas seguidas van más lentas que un teléfono frío.
- Requiere Vortiax Flow: no funciona en llama.cpp estándar ni en otros runtimes sin soporte para los tensores `vx.pred.*`.
- El motor Vortiax Flow no se ha publicado todavía, así que el repositorio no es utilizable de forma inmediata.
- Los predictores se entrenaron solo sobre 100 conversaciones, lo que puede limitar su generalización a otros dominios o plantillas.
- Licencia LFM Open License v1.0: conviene revisar sus restricciones antes de uso comercial; la model card no detalla condiciones adicionales.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos del modelo base no cuantificado en la información disponible.
- Solo hay mediciones en un dispositivo concreto (iPhone 18 Pro Max); no hay datos de rendimiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Cuantización de Unsloth: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en español: README.es.md (dentro del repositorio)
- Motor Vortiax Flow: no disponible (sin publicar según la model card)
