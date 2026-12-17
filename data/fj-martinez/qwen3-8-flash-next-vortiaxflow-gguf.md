# FJ-Martinez/Qwen3.8-Flash-Next-VortiaxFlow-GGUF

## Resumen

Qwen3.8-Flash-Next-VortiaxFlow-GGUF es una cuantización GGUF empaquetada por FJ-Martinez a partir de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de aproximadamente 125 000 millones de parámetros totales y unos 6000 millones activos por token. El paquete combina dos cuantizaciones ya publicadas: la GSQ-RCO Q2_0 de ISTA-DASLab para la mayor parte de los pesos y la UD-IQ1_S de Unsloth para las matrices gate y up de los expertos, con las matrices de hiperconexión requantizadas a Q5_0.

Su relevancia no está en el modelo base, sino en el formato de despliegue: está preparado para Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. Con ello, el autor reporta hasta 14,6 tokens por segundo en un iPhone 18 Pro Max de 12 GB, pese a que el modelo (66 GB en dos ficheros) no cabe en la memoria que iOS concede a una aplicación.

El repositorio incluye además un vocabulario de salida podado (147 561 de 248 320 tokens) y cinco predictores de expertos entrenados con trayzas de conversación, orientados a precargar expertos desde el SSD antes de que los solicite la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas (36 Gated DeltaNet y 12 de atención dispersa QSA), 512 expertos con 10 activos más un experto compartido, ×4 hiperconexiones, tabla de embeddings n-grama de 28,8 GB leída desde SSD |
| Parametros totales | ~125B (177 817 157 852 parámetros en metadatos del Hub) |
| Parametros activos | ~6B |
| Longitud de contexto | No disponible (el autor menciona prompts de hasta 2814 tokens en sus mediciones, sin especificar el máximo) |
| Tipos de cuantizacion | GSQ-RCO Q2_0 (mayoría de pesos), UD-IQ1_S con IQ2_XXS e IQ2_S (gate/up de expertos), Q5_0 (hiperconexiones) |
| Idiomas soportados | No disponible en los metadatos; con el vocabulario podado, el modelo no puede escribir otros alfabetos distintos del latino (chino, japonés, cirílico) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF en dos ficheros: 36,97 GB (parte 1) y 28,80 GB (parte 2, tabla de embeddings n-grama) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina 36 capas de Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención dispersa QSA, con un MoE de 512 expertos del que se activan 10 por token más un experto compartido. Incluye cuatro hiperconexiones por bloque y una tabla de embeddings n-grama de 28,8 GB que se lee desde el SSD en lugar de residir en memoria. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Las modificaciones respecto al GGUF original son tres. Primero, se reordenan los tensores: los residentes van al principio y los expertos enrutados al final, de modo que el motor mapea la parte residente y lee solo los expertos necesarios por token en una caché por capa en memoria compartida con la GPU. Segundo, se añade una copia podada de la cabeza de salida (`output.kept`) con 147 561 tokens (alfabeto latino, ASCII, símbolos, emoji, tokens de byte y especiales), que reduce memoria y tiempo por token; la cabeza completa sigue en el fichero y se activa con `LLAMA_VOCAB_FULL_HEAD=1`. Tercero, se incorporan cinco predictores de expertos en tensores `I8` (n1, n2, n3, l0 y reuse) entrenados con 100 conversaciones trazadas sobre el propio modelo; el predictor de capa siguiente acierta el 81,7 % del top 10 frente al 66,5 % de reutilizar el router.

## Capacidades

- Generación de texto conversacional en inglés y alfabetos latinos (el vocabulario podado limita otros alfabetos).
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-Flash-Next.
- Generación de código, aunque no se documenta soporte explícito de tool calling en la información disponible.
- Ejecución totalmente offline en dispositivo móvil con transmisión de expertos desde SSD.
- Precarga aprendida de expertos mediante predictores internos (solo con Vortiax Flow).
- Decodificación con muestreo o greedy; el autor reporta 12,2 y 10,2 tok/s en chat real con dos mensajes consecutivos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo mantiene conversaciones multi-turno sin conexión gracias a la transmisión de expertos desde SSD, con 12,2 y 10,2 tok/s medidos en chat real con muestreo.
- Privacidad en dispositivo para datos sensibles: al no requerir red, encaja en escenarios donde la información no puede salir del teléfono, como notas médicas o financieras personales.
- Evaluación de cuantizaciones extremas (Q2_0 / IQ1_S): útil para investigadores que estudian la degradación de calidad de modelos MoE de 125B comprimidos a ~66 GB.
- Investigación sobre predicción de enrutamiento MoE: los predictores publicados por separado en `predictors/` permiten estudiar, reutilizar o reentrenar la precarga de expertos sin parsear el GGUF.
- Prototipado de motores de inferencia con streaming de pesos: sirve como banco de pruebas para forks de llama.cpp que leen pesos bajo demanda desde almacenamiento.
- Demostraciones de inferencia en móvil: el rendimiento medido (14,6 tok/s en generación, 137 tok/s de prefill con prompts de 2814 tokens en v0.2) es un dato de referencia para presentaciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor en un iPhone 18 Pro Max (12 GB, A20 Pro), con decodificación greedy y generación medida entre los tokens 10 y 149:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 48 tokens | 23 tok/s | 2,10 s | 14,6 tok/s |
| 749 tokens | 56 tok/s | 13,45 s | 14,5 tok/s |
| 2814 tokens (v0.2) | 137 tok/s | ~20,5 s | 14,6 tok/s |

En chat real con muestreo y dos mensajes consecutivos: 12,2 y 10,2 tok/s. Con la versión v0.1 del motor, el prompt de 2357 tokens dio 69 tok/s de prefill.

## Requisitos de hardware

- VRAM: el autor reporta ~2,2 GB de pesos residentes en memoria de GPU y una caché de ~4,2 GB de expertos (69 de los 512 expertos por capa) en el iPhone de 12 GB; el resto permanece en SSD y se lee bajo demanda.
- Almacenamiento: 66 GB para los dos ficheros GGUF (36,97 GB + 28,80 GB), más espacio para la caché.
- GPU recomendadas: no hay datos para GPU de escritorio; el único dispositivo medido es un iPhone 18 Pro Max con A20 Pro.
- Cabe en GPU de consumo: no disponible; el diseño está orientado a memoria unificada de móvil con streaming desde SSD, no a VRAM de escritorio.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD, obligatorio para los predictores y el layout reordenado); no se documenta compatibilidad con vLLM, Ollama, TGI u otras.
- Latencia y throughput: prefill de 23 a 137 tok/s según longitud de prompt; time to first token de 2,10 s (48 tokens) a ~20,5 s (2814 tokens); generación de 14,5 a 14,6 tok/s en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-VortiaxFlow-GGUF (este) | ~125B totales / ~6B activos | No disponible | 14,6 tok/s en iPhone 18 Pro Max; sin benchmarks de calidad | qwen-community-1.0 | Hugging Face, requiere Vortiax Flow |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~125B / ~6B activos (base) | No disponible | No disponible | No disponible | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~125B / ~6B activos (base) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | ~125B / ~6B activos | No disponible | No disponible | qwen-community-1.0 | Hugging Face |

Los tres modelos de comparación son las fuentes de las que se derivan los pesos de este paquete; no se dispone de datos de benchmarks ni de contexto para establecer diferencias de calidad entre ellos.

## Limitaciones y advertencias

- Con la cabeza de salida podada, el modelo no puede escribir chino, japonés, cirílico ni otros alfabetos no latinos; hay que activar `LLAMA_VOCAB_FULL_HEAD=1` para recuperar el vocabulario completo.
- Los predictores de expertos y el layout reordenado solo los lee Vortiax Flow; otros motores GGUF probablemente no funcionen correctamente con estos ficheros.
- La cuantización es extremadamente agresiva (Q2_0 e IQ1_S), por lo que cabe esperar degradación de calidad frente al modelo original, aunque no se publican mediciones.
- El rendimiento medido corresponde a un único dispositivo (iPhone 18 Pro Max, A20 Pro); no hay datos para otros teléfonos ni para GPU de escritorio.
- Los kernels de GPU rápidos usados en ese teléfono redondean de forma distinta, por lo que el texto generado puede diferir del de otros dispositivos.
- La licencia qwen-community-1.0 impone condiciones de uso comunitario que deben revisarse antes de un despliegue comercial.
- No se documentan sesgos conocidos, riesgo de alucinación ni longitud máxima de contexto en la información disponible.
- El repositorio tiene 0 likes y 1646 descargas; es un empaquetado de terceros, no una publicación oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen3.8-Flash-Next-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
