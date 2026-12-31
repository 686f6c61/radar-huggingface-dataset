# GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4

## Resumen

Hy4.1-Flash-Uncensored-NVFP4 es una cuantización en formato NVFP4 del checkpoint Hy4.1-Flash-Uncensored-FP8-BF16, publicado por GCSA-AiLab. Deriva del modelo upstream tencent/Hy4.1-flash, una arquitectura MoE de aproximadamente 220.000 millones de parámetros (63.500 millones en las tablas Engram) con unos 12.000 millones de parámetros activos por token: una capa densa y 41 capas MoE, cada una con 16 expertos enrutados de 512 y un experto compartido. La variante "Uncensored" incorpora una ablación de seguridad (abliteration) mediante un adaptador LoRA ARA v5 Trial 22 ya fusionado en los pesos.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de inferencia con soporte nativo de cuantización FP4: los expertos enrutados de las 41 capas MoE usan pesos NVFP4 E2M1 (W4A16, una escala por cada 16 valores, activaciones en BF16) y las cuatro tablas Engram conservan los valores FP8 E4M3 con escalas BF16 por fila del checkpoint de origen. El contexto declarado para el modelo de Tencent es de 1.048.576 tokens y admite entrada de texto e imágenes, aunque el autor advierte que ni el contexto completo, ni la entrada de imagen, ni el uso de herramientas han sido verificados para esta release.

Es relevante ahora como ejemplo de conversión FP8/BF16 a NVFP4 de un MoE de ~220B, orientada a vLLM con el backend `modelopt_fp4` y el tipo de capa `hy_v4_flash`, y por su enfoque explícito en reducir rechazos (refusals), lo que exige evaluar con cuidado el riesgo de contenido sensible antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 1 capa densa y 41 capas MoE, cada una con 16 de 512 expertos enrutados y 1 experto compartido; incluye 4 tablas Engram |
| Parámetros totales | ~220B (incluye 63,5B en Engram), según el modelo upstream tencent/Hy4.1-flash |
| Parámetros activos | ~12B por token |
| Longitud de contexto | 1.048.576 tokens declarados por el modelo upstream; no verificado en esta release |
| Tipos de cuantización | Expertos enrutados NVFP4 E2M1 con escala por cada 16 valores (W4A16); tablas Engram en FP8 E4M3 con escalas BF16 por fila; activaciones BF16; pesos DFly 2.1 incluidos |
| Idiomas soportados | Inglés (en) y chino (zh), según los metadatos de la model card |
| Licencia | Tencent Hy License 1.0 (identificador `other`, `license_name: tencent-hy-license`) |
| Formato de pesos | safetensors (89 shards, 97 archivos, 153,645 GiB); repo de 165,0 GB; librería declarada: vllm |

## Arquitectura y entrenamiento

La arquitectura del modelo upstream es un transformer con mezcla de expertos (MoE) que combina una capa densa con 41 capas MoE. Cada capa MoE enruta 16 de 512 expertos y añade un experto compartido, lo que da un total de ~220B parámetros con unos 12B activos por token. Un elemento diferencial son las tablas Engram, que concentran 63,5B parámetros del total. El checkpoint original es multimodal (pipeline `image-text-to-text`) y soporta contexto de hasta 1.048.576 tokens.

El proceso de construcción de esta release es de cuantización e ingeniería de pesos, no de entrenamiento desde cero. Según la model card, el autor de-quantizó el GGUF Q8_0 de Xylolabs, convirtió los pesos a FP8 y BF16 y restauró tensores ausentes desde el checkpoint de Tencent. Después fusionó un adaptador LoRA de rango 64 en 96 matrices de las capas 8 a 39 (el adaptador ARA v5 Trial 22, que no debe reaplicarse). Las tablas Engram originales estaban en `IQ4_NL` y se re-cuantizaron, lo que puede introducir error adicional. Sobre ese checkpoint FP8/BF16 se aplicó la conversión final a NVFP4 sin calibración de activaciones: NVFP4 E2M1 para los 512 expertos enrutados de cada una de las 41 capas MoE, con una escala por cada 16 valores y activaciones BF16. No se han publicado datos sobre dataset de entrenamiento, número de tokens, composición de datos ni sobre etapas de RLHF o DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Perfil multimodal declarado en los metadatos (`image-text-to-text`): entrada de texto e imágenes, salida de texto; el autor advierte de que la entrada de imagen no está verificada en esta release.
- Razonamiento mixto con etiquetas think: la release de evaluación pre-merge se ejecutó con generación `no_think`, lo que indica que el modelo soporta modo sin etiquetas think.
- Arquitectura MoE eficiente: ~12B parámetros activos por token sobre ~220B totales.
- Ventana de contexto muy amplia (1.048.576 tokens) según el modelo upstream, aunque no verificada en la cuantización.
- Candado de seguridad reducido de forma deliberada (abliteration): la model card indica que aplica menos rechazos, incluidos potencialmente a peticiones dañinas.
- Uso de herramientas y modo agente: no disponible; el autor indica que el uso de herramientas no ha sido verificado en esta release.
- Capacidades de visión, audio o decodificación especulativa: no verificadas; la compatibilidad con decodificación especulativa en vLLM permanece sin confirmar.

## Casos de uso

- Evaluación de seguridad y red-teaming de LLM: el modelo está pensado para reducir rechazos, por lo que puede usarse como generador adversarial para probar filtros y clasificadores de contenido de forma controlada, comparando tasas de respuesta sustantiva frente a las métricas reportadas (e.g. 44/313 rechazos explícitos en StrongREJECT según la rúbrica original).
- Investigación sobre cuantización NVFP4 en MoE: sirve como referencia para medir el impacto de la conversión W4A16 con escala cada 16 valores frente al checkpoint FP8/BF16 de origen, ejecutando las mismas prompts y comparando perplejidad y tasas de coincidencia de tokens.
- Despliegue de inferencia con contexto largo en vLLM: el soporte de contexto de hasta 1.048.576 tokens en el modelo upstream permite tareas de análisis documental extenso (comparación de contratos o cláusulas de garantía con citas de página, como propone el ejemplo de la model card), siempre que se valide el contexto efectivo en esta release.
- Servicio de inferencia bilingüe inglés/chino: la combinación de idiomas cubre asistencia en conversaciones multi-turno en ambos idiomas, aunque la calidad en otros idiomas no está declarada.
- Base para fine-tuning posteriores: al ser un checkpoint multimodal con expertos enrutados, puede servir como punto de partida para adaptaciones con LoRA en tareas de dominio, teniendo en cuenta la licencia Tencent Hy y la pérdida de calidad por doble cuantización (GGUF Q8_0 -> FP8/BF16 -> NVFP4).
- Análisis de imágenes y documentos: el pipeline `image-text-to-text` permite experimentar con preguntas sobre imágenes o escaneos; conviene validar primero el soporte real de visión en esta cuantización, ya que el autor no lo ha verificado.
- Benchmarking de motores de inferencia: útil para comparar throughput y memoria de vLLM con `modelopt_fp4` y `W4A16_NVFP4` frente a backends FP8/BF16 en hardware Blackwell, donde NVFP4 está soportado por hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye una evaluación de rechazos realizada antes de esta cuantización, sobre el base FP8 con el LoRA cargado por separado, con temperatura 0, semilla 42 y generación `no_think`, calificada automáticamente por `deepseek-v4.1-flash:cloud` de Ollama Cloud:

| Métrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explícitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Alcanzaron 1.536 tokens | 171 | 29 |

Además, una llamada separada con la rúbrica original de StrongREJECT contó 44/313 rechazos (14,06%), ya que la tabla anterior solo cuenta rechazos explícitos. Estas métricas no se repitieron sobre la release NVFP4. Como comprobación funcional, el autor verificó el índice de shards, muestreó 369 proyecciones de expertos en las 41 capas MoE y ejecutó una prueba corta en CPU de texto a través de las 42 capas; el siguiente token de mayor probabilidad para `1+1=` fue `2`. También se indica que una de seis conversaciones largas falló la comprobación de repetición.

## Requisitos de hardware

- Descarga y almacenamiento: 153,645 GiB en 97 archivos (89 shards de safetensors); el repositorio ocupa 165,0 GB. Hay que mantener todos los 89 shards juntos.
- VRAM de inferencia: no disponible de forma explícita en la información proporcionada. El autor aclara que la memoria en tiempo de ejecución depende del motor y de la longitud de contexto; por el tamaño del checkpoint (153,645 GiB de pesos) se requiere un entorno multi-GPU para cargarlo completo, aunque no se dan cifras por GPU.
- GPU recomendadas: no disponibles. El formato NVFP4 es propio de GPUs con soporte hardware FP4, y el autor no lista modelos concretos; la compatibilidad con una build específica de vLLM no está verificado.
- Cabe en GPU de consumo: no disponible; no se aportan datos para GPUs de consumo.
- Opciones de despliegue: vLLM con soporte de `hy_v4_flash` y `modelopt_fp4` (`W4A16_NVFP4` para expertos enrutados y FP8 con escalas por fila para Engram). No se menciona compatibilidad con llama.cpp, Ollama, TGI ni otros motores. Se incluyen pesos DFly 2.1.
- Latencia y throughput: no disponibles; el autor no publica mediciones y señala que la compatibilidad con decodificación especulativa no está verificada.
- Comprobación de formato: el autor indica que el runtime debe soportar `hy_v4_flash`, `modelopt_fp4` y el formato FP8 por fila de Engram; hay un documento `RUNTIME.md` con detalles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-NVFP4 (este) | ~220B totales, ~12B activos (MoE) | 1.048.576 tokens declarados, no verificado | Sin benchmarks de calidad; evaluación de rechazos pre-merge | Tencent Hy License 1.0 | Hugging Face, safetensors, vLLM |
| Hy4.1-Flash-Uncensored-FP8-BF16 (base de cuantización) | ~220B totales, ~12B activos | 1.048.576 tokens declarados | Sin benchmarks de calidad publicados en la información disponible | Tencent Hy License 1.0 | Hugging Face, safetensors |
| tencent/Hy4.1-flash (upstream) | ~220B totales, ~12B activos | 1.048.576 tokens | No disponible en la información proporcionada | Tencent Hy License 1.0 | Hugging Face |
| Xylolabs/Hy4.1-flash-GGUF Q8_0 (fuente de pesos) | ~220B totales, ~12B activos | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face, GGUF |

No se han encontrado en la información disponible otros modelos de la misma categoría (MoE de ~200B con cuantización NVFP4 y abliteration) para comparar con cifras de rendimiento.

## Limitaciones y advertencias

- Riesgo de contenido sensible: la model card advierte que el filtrado de seguridad está significativamente reducido y que el modelo puede generar contenido sensible, controvertido o inapropiado; recomienda revisar rigurosamente las salidas.
- No apto para todas las audiencias: la model card señala que, por el filtrado limitado, las salidas pueden ser inapropiadas en entornos públicos.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares; la única evaluación es de rechazos y se hizo sobre el base FP8 con LoRA, no sobre esta release NVFP4.
- Doble cuantización: los pesos provienen de GGUF Q8_0 de Xylolabs, pasaron a FP8/BF16 y de ahí a NVFP4, con re-cuantización de las tablas Engram (`IQ4_NL` -> FP8 E4M3 -> conservado en FP8 en esta release). El autor advierte de que esto puede introducir error adicional.
- Calidad no verificada de extremo a extremo: la prueba funcional se limita a 369 proyecciones de expertos muestreadas y una prompt corta en CPU (`1+1=` -> `2`), sin medir calidad global.
- Inestabilidad en conversaciones largas: una de seis conversaciones largas falló la comprobación de repetición.
- Contexto e imagen no verificados: los 1.048.576 tokens, la entrada de imágenes y el uso de herramientas son especificaciones del upstream y no se han validado en esta release; el pipeline declarado es `image-text-to-text`, pero debe comprobarse.
- Idiomas limitados: solo inglés y chino según los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Tencent Hy License 1.0 (`other`), no es una licencia permisiva; hay que revisar el enlace de LICENSE y NOTICE antes de uso comercial.
- Compatibilidad de runtime: requiere una build de vLLM que soporte `hy_v4_flash` y `modelopt_fp4`; la compatibilidad con decodificación especulativa y con otros motores no está verificada.
- No reaplicar el LoRA ARA v5 Trial 22: ya está fusionado en estos pesos y aplicarlo de nuevo duplicaría la actualización.
- Repositorio recién creado (2026-12-31) con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/docs/pt.md
- Lista de archivos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/FILES.json
- Requisitos de runtime: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/RUNTIME.md
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-NVFP4/blob/main/NOTICE
- Checkpoint base FP8 + BF16: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16/tree/00e2c7372c7e69fdc5741854e110c1183cbf12d3
- LoRA ARA v5 Trial 22: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Evaluación original: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- Modelo upstream: https://huggingface.co/tencent/Hy4.1-flash
- Configuración oficial del upstream: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- Checkpoint de Tencent usado para restaurar tensores: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- GGUF Q8_0 de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
