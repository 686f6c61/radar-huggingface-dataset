# bleachht/Huihui-Qwen4-35B-A3B-abliterated-TH-Wisp-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-TH-Wisp-GGUF es una cuantización GGUF en tailandés del modelo Qwen4-35B-A3B de Alibaba, pasada por el proceso de abliteration de huihui-ai y parcheada en el espacio de pesos con la herramienta Wisp. El resultado es un modelo de arquitectura MoE (mezcla de expertos) con capacidades de visión, orientado a conversación multilingüe en tailandés, inglés y chino, y distribuido bajo licencia Apache 2.0. Lo publica el usuario bleachht, no el equipo original de Qwen.

El interés práctico del modelo está en dos intervenciones concretas sobre el Qwen4 base: por un lado, la abliteration de huihui-ai elimina las capas de rechazo en las capas 3 a 31, lo que produce un modelo sin censura; por otro, el parche Wisp v3.3 corrige en la práctica los artefactos de generación en tailandés (caracteres chinos o de otros alfabetos que se cuelan, subpalabras inglesas pegadas a sílabas tailandesas y fugas de razonamiento sin etiquetar tras el cierre de las etiquetas think).

La relevancia es acotada pero clara: quien necesite un modelo abliterated que además escriba tailandés limpio y conserve visión tiene aquí una opción empaquetada en dos cuantizaciones IQ3 (IQ3_S e IQ3_XXS) con el proyector multimodal incluido. No es un modelo para producción generalista, sino una variante especializada con un caso de uso muy definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidades de visión; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la cifra exacta de activos no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ3_S y UD-IQ3_XXS (Unsloth Dynamic); cabeza de salida parcheada en Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantización más mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text). Sobre ese base, huihui-ai aplica abliteration siguiendo el método de Sumandora/remove-refusals-with-transformers, que modifica las capas 3 a 31 para eliminar direcciones de rechazo. Posteriormente, Unsloth genera las cuantizaciones dinámicas UD-IQ3_S y UD-IQ3_XXS.

El parche Wisp v3.3 actúa únicamente sobre el tensor `output.weight`, que se reescribe en Q8_0 (el original era Q6_K). Construye un detector Ridge en forma cerrada de rango 3 y una máscara de 248.320 tokens que suprime caracteres chinos, vietnamitas, malayo-indonesios y cirílicos no deseados, así como artefactos BPE (camelCase, subpalabras inglesas pegadas a puntuación o a mitad de sílaba) y razonamiento sin etiquetar tras el cierre de las etiquetas think. Los 910 tensores restantes del shard 1 son idénticos byte a byte a los de huihui-ai, y el shard 2 (tabla n-gram/PLE) es idéntico al de Unsloth. El proyector de visión es el estándar de Qwen4 (mmproj-BF16.gguf). No se documentan datos de entrenamiento adicionales, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en tailandés, inglés y chino, con corrección específica de la salida en tailandés (supresión de alfabetos ajenos y artefactos BPE).
- Comprensión de imágenes: el proyector mmproj-BF16.gguf permite entrada image-text-to-text; en las pruebas del autor, la variante IQ3_S leyó correctamente 34 de 34 imágenes en 4 rondas.
- Razonamiento de múltiples pasos con etiquetas think; el parche elimina la fuga de razonamiento sin etiquetar tras el cierre.
- Respuestas sin censura gracias a la abliteration de las capas 3 a 31 (el autor no publica métricas de rechazo).
- Capacidades multilingües limitadas a th, en y zh según la model card.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de audio.

## Casos de uso

- Atención al cliente en tailandés: el parche Wisp suprime la contaminación con caracteres chinos y subpalabras inglesas, lo que reduce las respuestas incoherentes en conversaciones multi-turno con usuarios tailandeses.
- Asistentes de visión para documentos tailandeses: con el proyector multimodal incluido, el modelo puede leer capturas, formularios o imágenes con texto en tailandés y responder en el mismo idioma sin mezclar alfabetos.
- Generación de contenido sin restricciones para investigación: la abliteration permite estudiar el comportamiento del modelo sin capas de rechazo, útil en estudios de seguridad y alineación.
- Traducción th-en y th-zh: el soporte nativo de los tres idiomas y la corrección de artefactos BPE lo hacen adecuado para traducción de párrafos y tablas, conservando términos extranjeros entre paréntesis o comillas.
- Procesamiento de documentación técnica en tailandés: el parche respeta bloques de código y tablas, por lo que puede resumir o reescribir documentación sin romper la sintaxis.
- Despliegue en hardware de consumo: las cuantizaciones IQ3 ocupan aproximadamente 30 GB (IQ3_S) y 29 GB (IQ3_XXS) en disco, lo que permite ejecución local en GPUs con 24-32 GB de VRAM según configuración.
- Investigación sobre técnicas de parcheo en el espacio de pesos: el repositorio incluye la receta Wisp y las salidas de evaluación, lo que sirve como referencia reproducible para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas cualitativas de lectura de imágenes (34/34 en IQ3_S) y comparaciones de calidad entre IQ3_S e IQ3_XXS, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: IQ3_S ocupa 18,4 GB (shard 1) + 11,5 GB (shard 2) ≈ 30 GB en disco; IQ3_XXS ≈ 29 GB. En VRAM, se necesita espacio para los pesos más el proyector BF16 (0,9 GB) y el contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) para ejecución cómoda; RTX 4090 (24 GB) solo con offloading parcial o contextos muy reducidos.
- En GPU de consumo: posible en RTX 4090/3090 con descarga parcial a RAM; no cabe entero en 24 GB.
- Opciones de despliegue: el autor solo ha probado en Strata; los ficheros son GGUF estándar y deberían funcionar en llama.cpp y LM Studio, aunque no está verificado. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-TH-Wisp (este) | 56,4 B totales | no disponible | Apache 2.0 | Abliterated + parche tailandés + visión, GGUF IQ3 |
| Qwen/Qwen4-35B-A3B | 56,4 B totales | no disponible | Apache 2.0 | Base original, con censura y sin parche tailandés |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 56,4 B totales | no disponible | Apache 2.0 | Abliterated sin parche de idioma |
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 56,4 B totales | no disponible | Apache 2.0 | Misma receta Wisp sobre otra abliteration (GSQ-RCO) |

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo, por lo que el modelo puede generar contenido sensible sin filtros; no es apto para aplicaciones públicas sin moderación externa.
- El autor no publica métricas de rechazo ni evaluaciones de seguridad de la abliteration.
- El parche Wisp solo modifica `output.weight`; no corrige sesgos internos del modelo base ni garantiza calidad en otros idiomas distintos de th, en y zh.
- Solo se ha probado en Strata, no en llama.cpp ni LM Studio; la compatibilidad con otros runners GGUF no está verificada.
- La receta v3.4 (que edita expertos compartidos L26-29 y añade gating VAT) no se ha aplicado por falta de ficheros de activación publicados.
- Los benchmarks estándar no están disponibles, lo que impide comparar el rendimiento real frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado sin censura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bleachht/Huihui-Qwen4-35B-A3B-abliterated-TH-Wisp-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Commit de Wisp v0.1.0: https://github.com/centillex-labs/wisp/commit/219b7e2
- Commit de máscara upstream: https://github.com/centillex-labs/wisp/commit/ede6a40
- Método de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Runner Strata: https://github.com/Niko1221/Strata
- Receta previa del mismo autor: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
