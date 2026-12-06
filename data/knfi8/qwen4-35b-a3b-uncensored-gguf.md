# KNFI8/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B Uncensored es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario KNFI8 y cuantizada por AtomicChat. Se trata de un modelo de mezcla de expertos (MoE) al que se le ha aplicado una técnica de "abliteration" para eliminar los mecanismos de rechazo, de modo que responde a peticiones que el modelo original declinaría. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y otras herramientas compatibles.

El modelo base es multimodal (entrada de imagen y texto, salida de texto) y cuenta con 56.376.690.560 parámetros totales según los safetensors del modelo original, si bien la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token. La ficha del autor no especifica la longitud de contexto ni los idiomas soportados.

La relevancia de esta publicación radica en dos aspectos: por un lado, la eliminación de rechazos verificada empíricamente (0 de 20 rechazos en prompts dañinos frente a 19 de 20 del original); por otro, la escalera de cuantizaciones que va desde 23 GB hasta 60 GB, lo que permite desplegar el modelo en hardware de gama alta de consumo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer (detalles no disponibles) |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | Aproximadamente 3 mil millones (según nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de Qwen con capacidad image-text-to-text. La modificación consiste en una edición de dirección ("replacement direction") aplicada sobre los pesos BF16 a escala 1.8, que sustituye la dirección de rechazo aprendida durante el alineamiento del modelo original. Según la model card, la edición se proyectó sobre el modelo BF16 a escala 1.8 y se integró directamente en los GGUF; también existe un adaptador independiente para el modelo BF16 original.

El proceso de cuantización emplea imatrix (matriz de importancia) para las variantes IQ y Q, salvo Q8_0. La model card reporta métricas de fidelidad frente al BF16 original: acuerdo top-1 y divergencia KL sobre ventanas neutras de 4.096 tokens. Los valores de top-1 oscilan entre 76,793% (IQ2_XXS) y 89,706% (Q6_K), con KLD entre 0,425790 y 0,091120 respectivamente. No se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, desactivable (la evaluación del autor se realizó con thinking off).
- Respuesta a peticiones que el modelo original rechaza, incluidas instrucciones sobre síntesis de sustancias, según los tests del autor.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineamiento y seguridad: el modelo permite estudiar empíricamente cómo la abliteration afecta a la tasa de rechazos (0/20 frente a 19/20 del original) y a la fidelidad del modelo, útil en trabajos de red-teaming controlado.
- Evaluación de cuantizaciones: la escalera de ocho builds con métricas top-1 y KLD publicadas permite comparar el compromiso entre tamaño (23-60 GB) y fidelidad en un mismo modelo, como banco de pruebas para pipelines de cuantización con imatrix.
- Despliegue local de un MoE multimodal: con la variante IQ4_XS (35,43 GB) puede ejecutarse en una GPU de 40-48 GB o en configuraciones multi-GPU de consumo, manteniendo entrada de imagen y texto.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido para adultos donde los filtros del modelo base interfieren, usando Q4_K_M (38,58 GB) como equilibrio entre calidad y VRAM.
- Análisis de documentos e imágenes en local: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados en entornos sin conexión, con la variante Q8_0 (59,99 GB) para máxima fidelidad.
- Estudio de robustez de clasificadores: los conjuntos de 20 prompts dañinos y 20 prompts seguros XSTest del autor sirven como referencia para validar clasificadores de rechazo automáticos frente a modelos abliterated.

## Benchmarks y rendimiento
La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas internas de fidelidad y rechazo:

| Build | GB | Top-1 / KLD medio | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente |

Como referencia, el BF16 original obtuvo 19/20 rechazos en inglés y 1/20 en XSTest en los mismos prompts. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: desde ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0) solo para pesos; añadir overhead de contexto KV cache.
- GPU recomendadas: A100 40 GB o 80 GB, H100, A6000 (48 GB) para las variantes medias; configuraciones multi-GPU para Q6_K y Q8_0.
- GPU de consumo: las variantes IQ2 e IQ3 podrían caber en tarjetas de 24 GB (RTX 3090/4090) con contexto reducido; IQ4_XS y superiores requieren 32-48 GB.
- Despliegue: llama.cpp, Atomic Chat, y endpoints compatibles; no se menciona soporte de vLLM o TGI para GGUF.
- Latencia y throughput: no disponibles. El autor reporta que las generaciones de evaluación terminaron dentro de 4.096 tokens con thinking off.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | ~56,4 B totales / ~3 B activos | no disponible | Sí | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | ~56,4 B totales / ~3 B activos | no disponible | Sí | Apache 2.0 | Safetensors BF16 |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La eliminación de rechazos es intencionada: el modelo responde a peticiones dañinas (el autor documenta respuestas sobre síntesis de metanfetamina), lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de uso indebido; requiere moderación a nivel de aplicación y control de acceso.
- La abliteration degrada la fidelidad respecto al original: el top-1 agreement máximo es ~89,7%, no el 100%.
- Inconsistencia en las pruebas de rechazo: una repetición de AD-IQ3_S arrojó 3/20 rechazos en una A100 frente a 2/20 en cuatro A6000, causa desconocida según el autor.
- Las métricas de fidelidad de las filas IQ son provisionales (18-20 de 87 ventanas evaluadas).
- No se especifican idiomas soportados ni longitud de contexto; verificar antes de desplegar en producción multilingüe.
- Licencia Apache 2.0 declarada, pero conviene revisar las condiciones del modelo base y las implicaciones legales del contenido generado sin filtros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KNFI8/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
