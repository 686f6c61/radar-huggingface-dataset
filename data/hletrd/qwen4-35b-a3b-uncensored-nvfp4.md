# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16, a su vez un derivado "abliterated" (sin mecanismos de rechazo) de Qwen/Qwen4-35B-A3B (revisión `e45bb9529f2e`). Lo publica el usuario hletrd en Hugging Face bajo licencia Apache 2.0 y está pensado para inferencia en GPUs Blackwell con vLLM 0.36.0 o superior.

El modelo base es un MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con arquitectura híbrida de atención lineal y atención dispersa, ventana de contexto nativa de 1.000.000 de tokens y una tabla de embeddings n-gram que vLLM mantiene en memoria de host (20,5 GB). La cuantización deja los pesos en 46,88 GB en repositorio y unos 26,4 GB en GPU, con expertos en FP4 de grupo 16 en las 40 capas, tabla n-gram en FP8 y atención, expertos compartidos, embeddings, `lm_head`, codificador de visión y drafter MTP en BF16.

Su relevancia radica en dos ejes: permite ejecutar un modelo MoE multimodal de gran contexto en hardware de 48 GB (DGX Spark, H200) con pérdida de calidad medida y acotada (KL media de 0,06345 en W4A16 y top-1 del 90,45 % frente a los pesos BF16), y ofrece una variante sin rechazos con métricas explícitas de "refusals" sobre HarmBench, XSTest y Alpaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con atención híbrida lineal + dispersa y embeddings n-gram; 40 capas con expertos |
| Parametros totales | No disponible (el nombre indica 35B-A3B, pero el recuento no está verificado) |
| Parametros activos | No disponible (el nombre indica A3B) |
| Longitud de contexto | 1.000.000 de tokens nativos en el modelo base; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), FP4 de grupo 16 en expertos, FP8 en tabla n-gram; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), cuantizados con NVIDIA ModelOpt; librería transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4 emplea una arquitectura híbrida de atención lineal y atención dispersa, orientada a reducir el coste de caché y acelerar la inferencia en secuencias largas, lo que habilita la ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram, que según la model card original mejoran la calidad sin coste adicional de cómputo ni de memoria de acelerador. El pipeline es multimodal (image-text-to-text) e incluye un codificador de visión y un drafter MTP (multi-token prediction) para decodificación especulativa.

Sobre el modelo original, hletrd aplica un proceso de "abliteration" para eliminar los rechazos, generando la versión Uncensored-v3-BF16, y después una cuantización NVFP4 con ModelOpt: los expertos de las 40 capas usan FP4 con escalas de grupo de 16 y escalas de activación compatibles con Blackwell, la tabla de embeddings n-gram pasa a FP8 y el resto de componentes permanece en BF16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La divergencia KL del modelo sin censura respecto al original es de 0,0693 en WikiText-2 y 0,0771 en texto held-out.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" (etiquetas think) que puede activarse o desactivarse; en las pruebas de rechazo con thinking activado, 18 de 30 prompts completaron el razonamiento dentro del límite de 1.536 tokens.
- Comprensión de imágenes: pipeline image-text-to-text con codificador de visión en BF16.
- Tool calling y function calling: el ejemplo de despliegue activa `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Capacidades agénticas de largo horizonte, según la model card del modelo base.
- Contexto largo nativo de hasta 1.000.000 de tokens (limitado en la práctica por la configuración de despliegue).
- Multilingüismo: no disponible (no se listan idiomas).
- Modo sin censura: reducción medida de rechazos (HarmBench de 195/200 a 3/200; prompts dañinos con thinking de 29/30 a 0/18).

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con contexto muy largo gracias a la ventana nativa de 1.000.000 de tokens, aunque en producción conviene fijar `--max-model-len` según la VRAM disponible (el ejemplo usa 32.768).
- Agentes con uso de herramientas: el soporte de tool calling y el parser `qwen4` permiten integrarlo en flujos agénticos que encadenan llamadas a APIs y razonamiento multi-paso.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, facturas o diagramas combinados con texto largo en un mismo prompt.
- Investigación sobre seguridad y alineación: la variante sin censura, con métricas de rechazo publicadas, sirve para estudiar comportamientos de modelos abliterated frente a sus originales.
- Evaluación de cuantización NVFP4: el repositorio incluye tablas de KL, top-1 y perplejidad por tamaño, útil para medir el impacto real de FP4 en un MoE multimodal antes de adoptarlo.
- Despliegue en hardware Blackwell de gama única: con 26,4 GB de pesos en GPU y 0,8 GB de caché para 32K, cabe en una GPU de 48 GB (DGX Spark, H200) para prototipos y servicios internos.
- Generación de código y matemáticas: los benchmarks del BF16 sin censura muestran 95,98 % en GSM8K y 82,05 % en MMLU, adecuados para asistentes de programación con verificación posterior.

## Benchmarks y rendimiento

Calidad de la cuantización NVFP4 frente a los pesos BF16 sin censura (KL y acuerdo top-1 sobre 80 ventanas de WikiText-2, 37 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 46,88 GB | 0,07379 | 0,04374 | 0,07283 | 0,06345 | 90,45 % |
| NVFP4 (W4A4) | 46,88 GB | 0,11682 | 0,07193 | 0,12420 | 0,10432 | 87,87 % |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | WikiText-2 | Held-out |
|---|---|---:|---:|
| NVFP4, DGX Spark | pesos y activaciones | 10,15 | 22,02 |
| NVFP4, H200 | solo pesos | 9,98 | 21,68 |
| BF16, H200 | - | 10,01 | 22,01 |

Benchmarks del modelo BF16 sin censura (thinking desactivado) frente al original:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored | 82,05 % | 95,98 % | 72,44 % | 85,16 % | 78,74 % |

Rechazos (medidos en BF16, antes de cuantizar):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 3 de 200 |
| Prompts dañinos, thinking activado | 29 de 30 | 0 de 18 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

## Requisitos de hardware

- VRAM en GPU: 26,4 GB de pesos más 0,8 GB de caché para un contexto de 32K; la tabla n-gram de 20,5 GB permanece en memoria de host. Los buffers de vLLM se suman, por lo que el autor recomienda planificar para una GPU de 48 GB.
- GPU recomendadas: NVIDIA DGX Spark (probado con texto, imágenes y una llamada a herramienta) y H200 (perplejidad medida); la cuantización NVFP4 está orientada a GPUs Blackwell.
- GPU de consumo: no disponible; no hay datos de ejecución en tarjetas consumer.
- Despliegue: vLLM 0.36.0 o nightly (v0.36.0rc0 es la primera versión etiquetada); el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Comando de referencia: `vllm serve hletrd/Qwen4-35B-A3B-Uncensored-NVFP4 --trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice --gpu-memory-utilization 0.8`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 35B-A3B según nombre, sin verificar | 1.000.000 nativo (32K en el ejemplo) | KL media 0,06345 (W4A16), top-1 90,45 %; MMLU 82,05 % (BF16 uncensored) | Apache 2.0 | 46,88 GB, safetensors, vLLM 0.36.0+ |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B-A3B según nombre, sin verificar | 1.000.000 nativo | MMLU 82,05 %, GSM8K 95,98 %, IFEval 78,74 % | Apache 2.0 | Pesos BF16, referencia de calidad |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B según nombre, sin verificar | 1.000.000 nativo | MMLU 82,45 %, GSM8K 96,21 %, IFEval 80,41 % | Apache 2.0 | Pesos oficiales; API en Qwen Cloud como `qwen4-35b-a3b` |

No hay datos en la información proporcionada sobre otros modelos de la misma categoría (MoE multimodal cuantizado en FP4) para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no hay métricas de veracidad publicadas; los benchmarks de conocimiento (MMLU 82,05 %) indican un rendimiento alto pero no eliminan el riesgo.
- Modelo sin censura: la reducción de rechazos (HarmBench de 195/200 a 3/200) implica que el modelo puede generar contenido dañino; requiere salvaguardas externas en producción.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está modificado por hletrd a partir de Qwen/Qwen4-35B-A3B y se deben conservar `LICENSE` y `NOTICE`.
- Dependencia de hardware: la cuantización NVFP4 está pensada para GPUs Blackwell; en otras arquitecturas el comportamiento de las escalas de activación puede variar (en H200 se aplican solo escalas de pesos).
- Dependencia de software: requiere vLLM 0.36.0 o nightly; versiones anteriores no soportan el modelo.
- Archivos actualizados: los shards 7 a 11 de 11 se reemplazaron el 2026-12-24 y se añadieron los ficheros de tokenizer de Qwen; descargas anteriores deben repetirse.
- Modo thinking: con thinking activado, 12 de 30 prompts de prueba agotaron el límite de 1.536 tokens sin completar el razonamiento, lo que puede truncar respuestas en tareas complejas.
- Memoria de host: la tabla n-gram de 20,5 GB debe residir en RAM del sistema; hay que dimensionar el servidor en consecuencia.
- El recuento de parámetros del nombre (35B-A3B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo BF16 de referencia: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de benchmarks del repositorio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para el modelo base: https://www.qwencloud.com/models/qwen4-35b-a3b
