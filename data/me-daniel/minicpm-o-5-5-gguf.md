# Me-Daniel/MiniCPM-o-5.5-GGUF

## Resumen
MiniCPM-o 5.5 GGUF es una cuantización comunitaria del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por el usuario Me-Daniel. El modelo original es un modelo abierto de aproximadamente 35.000 millones de parámetros orientado a conversación, comprensión de imágenes y uso de herramientas, con soporte declarado para inglés y chino. Esta versión GGUF está pensada para ejecutarse en llama.cpp en tarjetas gráficas de 16 GB, reduciendo el peso a unos 12,9 GB mediante una mezcla de cuantizaciones con matriz de importancia.

La relevancia de esta publicación radica en que permite desplegar en hardware de consumo un modelo multimodal de 35B con contexto de 32.000 tokens, manteniendo un rendimiento declarado cercano al de la versión de 8 bits (Q8_0, 36,9 GB) en tareas de llamada a herramientas, matemáticas e instrucciones exactas. La model card indica que la voz no está soportada todavía en llama.cpp estándar, por lo que las capacidades utilizables se limitan a texto e imagen.

La ficha se basa en la información disponible en Hugging Face y en la model card del repositorio; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base MiniCPM-o 5.5 es multimodal (image-text-to-text) y la cuantización conserva atención, atención lineal, expertos compartidos y cabeza de salida en mayor precisión |
| Parametros totales | 34.659.988.096 (~34,7B) según metadatos del Hub; la model card lo describe como modelo abierto de 35B |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens en la configuración probada por el autor (`-c 32768`) |
| Tipos de cuantizacion | GGUF híbrido DMix IQ3_XXS: expertos a 2,6-3,1 bits; atención, atención lineal, expertos compartidos y cabeza de salida a 4-8 bits; proyector visual en Q8_0 o F16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo principal `MiniCPM-o-5.5-12.9G-DMix-IQ3_XXS.gguf` de 12,9 GB, más `mmproj` Q8_0 (0,7 GB) y F16 (1,1 GB) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text y de la mención, en la descripción de la cuantización, a capas de atención, atención lineal, expertos compartidos y una cabeza de salida. La model card del GGUF indica que el modelo contiene 10.240 expertos, lo que apunta a una arquitectura con componentes de mezcla de expertos, aunque no se publican el número de capas activas ni otros detalles estructurales. La cuantización se realizó a partir del GGUF oficial de 16 bits de OpenBMB.

El proceso de cuantización utilizó una matriz de importancia (imatrix) calculada sobre el propio modelo con conversaciones, llamadas a herramientas, formatos estrictos y modo de razonamiento, alcanzando los 10.240 expertos. Se generaron tres versiones del mismo tamaño y se eligió una con textos separados; los resultados finales se evaluaron con textos no utilizados durante la construcción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (image-text-to-text) mediante el proyector `mmproj`; en las pruebas del autor se verificaron diez preguntas simples sobre formas, colores y posiciones.
- Llamada a herramientas (tool calling / function calling): 90,8 % en BFCL con 400 ejemplos y modo de razonamiento desactivado.
- Razonamiento matemático: 97,5 % en GSM8K con 200 ejemplos.
- Seguimiento de instrucciones exactas: 90,0 % en IFEval con 200 ejemplos.
- Modo de razonamiento opcional mediante `--reasoning on`; el valor por defecto es `--reasoning off`.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp versión b13810 o superior.
- No soporta voz en llama.cpp estándar según la model card.

## Casos de uso
- Asistente conversacional local en tarjetas de 16 GB: el archivo de 12,9 GB con contexto de 32K permite mantener conversaciones multi-turno con historial extenso en un equipo de consumo, usando `llama-server` y el proyector visual Q8_0.
- Análisis básico de imágenes en local: preguntas sobre formas, colores y posiciones de objetos en capturas o fotos, adecuado para prototipos de accesibilidad o clasificación visual sencilla.
- Automatización de llamadas a herramientas: integración en flujos donde el modelo decide qué función invocar y con qué argumentos, con un 90,8 % en BFCL en pruebas de un solo paso.
- Asistencia matemática de nivel escolar: resolución de problemas de aritmética y álgebra básica con un 97,5 % en GSM8K, útil en herramientas educativas sin conexión.
- Generación con formatos estrictos: tareas que exigen cumplir instrucciones literales (90,0 % en IFEval), como extracción de campos o plantillas de salida.
- Despliegue en macOS con 24 GB: la model card indica que el archivo cabe en un Mac de 24 GB con unos 14,0 GiB de memoria calculada, permitiendo inferencia local en portátiles Apple.
- Evaluación y benchmarking de cuantizaciones: el repositorio sirve como referencia para comparar deriva (KL) frente a Q2_K y Q8_0 en modelos multimodales de 35B.

## Benchmarks y rendimiento
Los datos provienen de la model card del autor y comparan esta cuantización con la versión Q8_0 de 36,9 GB (no con los pesos originales de 16 bits), con razonamiento desactivado y temperatura 0.

| Tarea | Este archivo | Q8_0 (8 bits) | Diferencia (IC 95 %) |
|---|---:|---:|---:|
| Llamadas a herramientas (BFCL, 400) | 90,8 % | 89,8 % | +1,0 (-1,0 a +3,0) |
| Matemáticas (GSM8K, 200) | 97,5 % | 97,5 % | 0,0 (-1,5 a +1,5) |
| Instrucciones exactas (IFEval, 200) | 90,0 % | 86,5 % | +3,5 (0,0 a +7,0) |

| Deriva (KL) sobre texto nuevo | Este archivo | Q2_K (Xylolabs) | Reducción |
|---|---:|---:|---:|
| Documentos, 24.552 tokens | 0,0746 | 0,1703 | 56 % menor (52 a 60) |
| Respuestas propias del modelo, 137 prompts, 17.714 tokens | 0,0430 | 0,1216 | 65 % menor (62 a 67) |

El autor advierte que las diferencias en las tareas pueden deberse al azar. No se midieron puntuaciones con razonamiento activado ni pruebas de documentos, gráficos o vídeo.

## Requisitos de hardware

| Equipo | Uso | Descarga | Memoria GPU |
|---|---|---:|---:|
| NVIDIA con 16 GB | Texto e imágenes (ajustado) | 13,7 GB | 14,0 GiB |
| NVIDIA con 24 GB | Texto e imágenes | 13,7 GB | 14,0 GiB |
| Mac con 24 GB | Texto e imágenes (calculado) | 13,7 GB | ~14,0 GiB |

- VRAM estimada: 14,0 GiB para una conversación con contexto de 32K, medido con CUDA en una tarjeta mayor; en 16 GB el uso es ajustado y se recomienda cerrar aplicaciones o usar `--no-mmproj` para solo texto (13,3 GiB).
- GPU recomendadas: NVIDIA de 16 GB (ajustado) o 24 GB; en Mac de 24 GB el ajuste es calculado, no medido.
- Cabe en GPU de consumo de 16 GB con limitaciones de memoria; no se aportan datos para GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (versión b13810 o superior) mediante `llama-server`; el proyector visual Q8_0 se carga automáticamente, o se puede usar el F16 con `--mmproj`.
- Latencia y throughput: no disponibles; la model card solo indica que el archivo pesa 12,70 GB en GPU frente a 12,76 GB del Q2_K.
- El archivo incorpora los ajustes de muestreo del autor original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 GGUF DMix IQ3_XXS (este) | ~34,7B | 32K en configuración probada | BFCL 90,8 %, GSM8K 97,5 %, IFEval 90,0 % | Apache 2.0 | Hugging Face, llama.cpp |
| MiniCPM-o 5.5 Q8_0 (36,9 GB) | ~34,7B | 32K en configuración probada | BFCL 89,8 %, GSM8K 97,5 %, IFEval 86,5 % | Apache 2.0 | Hugging Face |
| MiniCPM-o 5.5 Q2_K (Xylolabs, 12,9 GB) | ~34,7B | No disponible | Deriva KL 0,1703 en documentos; 0,1216 en respuestas propias | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- La comparación de rendimiento se hizo contra la versión Q8_0 del propio modelo (36,9 GB), no contra los pesos originales de 16 bits.
- Las diferencias observadas en BFCL, GSM8K e IFEval pueden ser estadísticamente compatibles con el azar, según el propio autor.
- Las pruebas de imagen se limitaron a diez preguntas simples sobre formas, colores y posiciones; no se evaluaron documentos, gráficos ni vídeo.
- Las herramientas se probaron paso a paso, no en ejecuciones de agente largas; no hay resultados con razonamiento activado.
- La voz no está soportada en llama.cpp estándar.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- En tarjetas de 16 GB el uso de memoria es ajustado (14,0 GiB de 16 GB); en Mac de 24 GB el dato es calculado y no medido.
- Riesgo de alucinación y sesgos no evaluados en la model card; se trata de una cuantización de 2,6-3,1 bits en los expertos, con deriva KL no nula frente a 8 bits.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo original.
- Requiere llama.cpp b13810 o superior; versiones anteriores pueden no cargar el archivo o el proyector.

## Enlaces
- Hugging Face: https://huggingface.co/Me-Daniel/MiniCPM-o-5.5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del cuantizador: https://huggingface.co/Me-Daniel
