# FJ-Martinez/Qwen3.8-Flash-Next-VortiaxFlow-GGUF

## Resumen

Qwen3.8 Flash Next Vortiax Flow GGUF es una redistribución cuantizada del modelo Qwen3.8 Flash Next (~125B parámetros totales, ~6B activos) publicada por el usuario FJ-Martinez. El paquete combina dos cuantizaciones ya existentes —la GSQ-RCO Q2_0 de ISTA-DASLab para la mayoría de tensores y la UD-IQ1_S de Unsloth para las matrices gate y up de los expertos— y las reempaqueta para que funcionen con Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. El resultado es un modelo de ~125B que corre íntegramente en un iPhone 18 Pro Max (12 GB de RAM) a hasta 14,6 tokens por segundo, sin conexión a red.

La relevancia de esta ficha no está en el modelo base (Qwen3.8 Flash Next, de Qwen) sino en la ingeniería de despliegue: demuestra que un MoE de ~66 GB puede ejecutarse en hardware móvil mediante streaming de expertos desde almacenamiento, caché en memoria compartida con la GPU y predictores de expertos aprendidos que precargan los pesos antes de que el kernel los solicite. Es un caso práctico de interés para quien investigue inferencia en el borde, compresión extrema o arquitecturas híbridas.

El modelo conserva la arquitectura del original: 48 capas con 36 Gated DeltaNet y 12 de atención dispersa (QSA), 512 expertos con 10 activos más un experto compartido, y multiplicadores de hiperconexión. La licencia es qwen-community-1.0 (marcada como "other" en los metadatos), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas (36 Gated DeltaNet + 12 sparse attention QSA), 512 expertos con 10 activos + experto compartido, hiperconexiones x4 |
| Parametros totales | ~125B (177.817.157.852 según metadatos del Hub) |
| Parametros activos | ~6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO Q2_0 + UD-IQ1_S (IQ2_XXS / IQ2_S) en gate/up de expertos; hiperconexiones Q5_0; predictores en f16 (convertidos a q8_0 al cargar) |
| Idiomas soportados | no disponibles (la cabeza podada limita la salida a latín, ASCII, símbolos, puntuación, emoji y tokens de byte) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (2 archivos: 36,97 GB + 28,80 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8 Flash Next es un transformer MoE con 48 capas que alterna 36 capas de Gated DeltaNet (atención lineal recurrente) y 12 capas de atención dispersa QSA. Cada capa contiene 512 expertos enrutados, de los cuales se activan 10 por token, más un experto compartido. Incorpora además cuatro multiplicadores de hiperconexión por capa y una tabla de embeddings n-gram de 28,8 GB que se lee desde el SSD. El paquete Vortiax Flow no reentrena el modelo: solo reordena tensores, recuantiza las matrices de hiperconexión de BF16 a Q5_0 (~0,7 GB menos en memoria) y añade una copia podada de la cabeza de salida y cinco predictores aprendidos.

Los predictores (`vx.pred.n1`, `n2`, `n3`, `l0`, `reuse`) se entrenaron sobre 100 conversaciones trazadas con el propio modelo, su plantilla de chat y su muestreo. El predictor de capa siguiente acierta el 81,7 % del top-10 de media, frente al 66,5 % de reutilizar el router. Se almacenan como bytes crudos en tensores I8 dentro del GGUF y solo Vortiax Flow los interpreta; también se publican por separado en `predictors/` en formato VPR1 (f16) y safetensors. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `text-generation`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8 Flash Next (no se detallan en la model card).
- Generación de código: presumible por el modelo base, aunque no se documenta explícitamente.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo limitado: la cabeza podada restringe la salida a escritura latina, ASCII, símbolos, puntuación, emoji y tokens de byte; no puede escribir chino, japonés ni cirílico salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`.
- Ejecución totalmente offline en dispositivo móvil (iOS/iPhone) mediante streaming de expertos.
- Etiquetas think: la model card no las menciona explícitamente para este paquete.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo corre íntegramente en el dispositivo con ~2,2 GB de pesos residentes en GPU y ~4,2 GB de caché de expertos, lo que permite conversaciones privadas sin conexión ni servidor.
- Demostración de inferencia en el borde para investigación: útil para estudiar el comportamiento de MoE con streaming desde SSD, medir prefill y generación en hardware móvil y validar predictores de expertos.
- Evaluación de técnicas de compresión extrema: sirve para comparar la calidad de la combinación GSQ-RCO Q2_0 + UD-IQ1_S frente a otras cuantizaciones del mismo modelo base.
- Prototipado de aplicaciones iOS con modelos grandes: integrable en apps que necesiten un LLM de ~125B sin depender de la nube, aceptando latencias de 10-15 tok/s.
- Estudio de predictores de expertos: los archivos `predictors/` permiten reentrenar o reutilizar los predictores fuera del GGUF en proyectos propios de scheduling de MoE.
- Pruebas de privacidad y cumplimiento: al no requerir red, encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, entornos regulados).
- Benchmarking de kernels y motores: útil para comparar Vortiax Flow con llama.cpp estándar, Ollama o vLLM en cuanto a throughput y tiempo hasta el primer token.

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-13 con ajustes por defecto del motor, decodificación greedy, generación medida sobre los tokens 10-149:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 48 tokens | 23 tok/s | 2,10 s | 14,6 tok/s |
| 749 tokens | 56 tok/s | 13,45 s | 14,5 tok/s |
| 2.357 tokens | 69 tok/s | 34,23 s | 14,2 tok/s |

En chat real (muestreo en lugar de greedy, dos mensajes seguidos): 12,2 y 10,2 tok/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,2 GB de pesos residentes en GPU más ~4,2 GB de caché de expertos (69 de 512 expertos por capa) en el caso medido; el resto (~66 GB) permanece en SSD y se lee bajo demanda.
- GPU recomendadas: el caso documentado es iPhone 18 Pro Max con A20 Pro y 12 GB. No se documentan GPUs de escritorio en la información disponible.
- Cabe en GPU de consumo: sí, en el escenario móvil documentado; para escritorio no hay datos.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). No se garantiza compatibilidad con llama.cpp estándar, Ollama, vLLM ni TGI, ya que los tensores están reordenados y los predictores solo los lee Vortiax Flow.
- Latencia y throughput: prefill de 23-69 tok/s según longitud de prompt; generación de 10,2-14,6 tok/s en el dispositivo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8 Flash Next Vortiax Flow GGUF (este) | ~125B totales / ~6B activos | no disponible | 14,6 tok/s en iPhone 18 Pro Max | qwen-community-1.0 | GGUF, 2 archivos, Vortiax Flow |
| Qwen/Qwen3.8-Flash-Next (base) | ~125B / ~6B activos | no disponible | no disponible | qwen-community-1.0 | safetensors y GGUF en Hub |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~125B / ~6B activos | no disponible | no disponible | no disponible | GGUF Q2_0 |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~125B / ~6B activos | no disponible | no disponible | no disponible | GGUF UD-IQ1_S |

## Limitaciones y advertencias

- La cabeza de salida podada impide generar chino, japonés, cirílico y otros alfabetos no latinos salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, con el coste de memoria y tiempo asociado.
- Solo es compatible con Vortiax Flow; no funciona con llama.cpp estándar, Ollama, vLLM ni TGI sin adaptación.
- La cuantización extrema (Q2_0 + IQ1_S/IQ2) degrada la calidad respecto al modelo base; no se han publicado métricas de calidad en la información disponible.
- Los predictores de expertos se entrenaron sobre 100 conversaciones, por lo que su acierto puede degradarse en dominios distintos al chat.
- El texto generado puede diferir del de otros dispositivos porque los kernels rápidos de GPU redondean de forma distinta.
- La licencia qwen-community-1.0 impone restricciones que deben revisarse antes de uso comercial; el campo `license: other` en los metadatos añade ambigüedad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de ~125B cuantizado a 2 bits.
- No se documentan la longitud de contexto, los idiomas soportados ni el rendimiento en tareas de razonamiento, código o matemáticas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen3.8-Flash-Next-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- README en español: README.es.md (en el repositorio del modelo)
- README en chino: README.zh.md (en el repositorio del modelo)
- README en francés: README.fr.md (en el repositorio del modelo)
- README en alemán: README.de.md (en el repositorio del modelo)
- README en portugués: README.pt.md (en el repositorio del modelo)
- README en italiano: README.it.md (en el repositorio del modelo)
- Predictores: carpeta `predictors/` del repositorio del modelo
