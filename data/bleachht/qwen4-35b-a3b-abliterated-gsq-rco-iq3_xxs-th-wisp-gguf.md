# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF IQ3_XXS (3,25 bits por peso) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades de visión desarrollado por Alibaba Qwen. La build parte del modelo abliterated de SC117, que a su vez deriva de la cuantización GSQ-RCO de ISTA-DASLab, y añade un parche en el espacio de pesos mediante la herramienta Wisp para corregir la salida en tailandés. El autor del repositorio es bleachht.

El interés principal reside en tres factores: el tamaño reducido del shard 1 (15,66 GB), que permite ejecutar un modelo de 35B parámetros totales en hardware de consumo; la eliminación de mecanismos de rechazo (abliteration) sobre 78 escritores residuales de las capas 8 a 33; y el parche Wisp v3.3 que suprime la fuga de tokens en escrituras extranjeras (hanzi, vietnamita, malayo, cirílico) y artefactos BPE en la generación en tailandés. ISTA-DASLab reporta que esta cuantización alcanza el 100,2 % del promedio de tareas del modelo BF16 original.

El modelo soporta tailandés, inglés y chino, y su pipeline es image-text-to-text, por lo que incluye un proyector multimodal mmproj en el propio repositorio. La licencia es Apache 2.0. El repositorio tiene 3.284 descargas y fue creado el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision; 78 escritores residuales en capas 8-33 modificados por abliteration |
| Parametros totales | 35B (denominacion del modelo: 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bpw) en shard 1; cabeza `output.weight` en Q8_0; shard 2 (tabla n-gram) disponible en Q8_0 (21,76 GB) o IQ4_NL (11,52 GB) |
| Idiomas soportados | th, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 15.661.081.024 bytes + mmproj BF16 de 902.822.624 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, según la convención de nomenclatura A3B. La abliteration aplicada por SC117 es de rango 2 sobre los 78 escritores residuales de las capas 8 a 33, y SC117 reporta entre un 5 y un 10 % de rechazos para esta receta en su build UD. La cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab opera a 3,25 bits por peso y, según ISTA, alcanza el 100,2 % del promedio de tareas del modelo BF16.

El parche Wisp v3.3 actúa exclusivamente sobre `output.weight`, aplicando un detector Ridge de forma cerrada de rango 3 y una máscara de 248.320 tokens que se fusiona en la cabeza de salida. La versión actual (11 de diciembre de 2026) usa el commit `219b7e2` de Wisp, que decodifica K-quants, de modo que la cabeza Q6_K se lee del propio fichero de SC117 y se reescribe como Q8_0; los otros 910 tensores se copian byte a byte. La receta es `recipes/thai-v33-mask-ede6a40.wisp`, con máscara de tokens alineada con `examples/qwen4_thai_fix.wisp` tras el commit `ede6a40`: los tokens han reciben un `B[i,0] = -1.2` adicional y los tokens foráneos duros un `B[i,1] = -6.0` adicional. El cambio relativo de `output.weight` es de 0,269. La primera release carecía de esas dos reglas de máscara y se conserva en el historial de commits del repositorio.

## Capacidades

- Generación de texto en tailandés, inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Modo de razonamiento con etiquetas think, con corrección de fugas de cadena de pensamiento posteriores a la etiqueta de cierre.
- Generación sin mecanismos de rechazo (abliterated), con supresión de respuestas evasivas.
- Supresión de fugas de escrituras extranjeras (hanzi, vietnamita, malayo/indonesio, cirílico) en la salida en tailandés.
- Corrección de artefactos BPE (camelCase, subpalabras inglesas pegadas a puntuación o en medio de sílabas).
- Preservación de términos extranjeros intencionados cuando aparecen entre paréntesis, comillas, tablas o bloques de código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en tailandés de producción: el parche Wisp elimina la fuga de hanzi y cirílico y los artefactos BPE, lo que hace viable desplegar el modelo en aplicaciones de contenido en tailandés sin post-procesado correctivo.
- Asistentes conversacionales multilingües th/en/zh: el modelo cubre las tres lenguas declaradas y mantiene términos extranjeros intencionados dentro de paréntesis, comillas y tablas, lo que resulta adecuado para respuestas con citas y referencias técnicas.
- Procesamiento de documentos con imagen: al incluir el mmproj en el propio repositorio, se puede usar para image-text-to-text (descripción de capturas, extracción de texto en imágenes) sin descargar componentes adicionales.
- Inferencia en hardware de consumo: con 15,66 GB para el shard 1, cabe en GPUs de 16 GB o superiores, y la tabla n-gram puede residir en RAM del sistema (21,76 GB en Q8_0 o 11,52 GB en IQ4_NL), nunca en VRAM.
- Despliegue de alto rendimiento con Strata: el autor reporta aproximadamente 170 tok/s en la build principal con Strata, lo que permite servir cargas interactivas.
- Investigación sobre alineación y abliteration: la build permite estudiar el comportamiento de un modelo con los escritores residuales de rechazo suprimidos, comparándolo con la versión no abliterated de ISTA-DASLab.
- Evaluación de técnicas de parcheo en el espacio de pesos: las recetas Wisp y los logs de evaluación incluidos (`eval/patch-IQ3_XXS-v2.log`, `eval/ab-report.txt`) sirven como material reproducible para investigar edición de pesos en cabezas de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente que ISTA-DASLab mide un 100,2 % del promedio de tareas del modelo BF16 a 3,25 bits por peso, y una velocidad de aproximadamente 170 tok/s en Strata con la build principal. Los resultados de calidad del parche Wisp se midieron sobre la primera release; el fichero repatcheado solo se ha probado en velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,66 GB para el shard 1 en IQ3_XXS, más el mmproj BF16 (902 MB) si se usa visión.
- La tabla n-gram (shard 2) reside en RAM del sistema, no en VRAM: 21,76 GB en Q8_0 (recomendado) o 11,52 GB en IQ4_NL (ahorra unos 10 GB de RAM, con un incremento de perplejidad de aproximadamente +0,66 % según ISTA).
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del shard 1, encaja en GPUs de 16 GB o más (por ejemplo, RTX 4090 de 24 GB, A100, H100). No se especifican modelos concretos en la información.
- Cabe en GPU de consumo: sí, siempre que dispongan de al menos 16 GB de VRAM para el shard 1; el consumo total de RAM del sistema debe cubrir además la tabla n-gram.
- Opciones de despliegue: el autor menciona Strata como runtime principal (aproximadamente 170 tok/s). No se detallan otras opciones como llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: aproximadamente 170 tok/s en Strata con la build principal, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / 3B activos | no disponible | IQ3_XXS + Q8_0 head | Apache 2.0 | Parche tailandés Wisp, 15,66 GB shard 1 |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GSQ-RCO IQ3_XXS | Apache 2.0 (presumible) | Base abliterated sin parche tailandés |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GSQ-RCO IQ3_XXS | Apache 2.0 (presumible) | Build de referencia, 100,2 % del BF16 |
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 35B totales / 3B activos | no disponible | Q5_K_M (43 GB) | Apache 2.0 (presumible) | Hermano mayor con parche tailandés, mayor tamaño |

## Limitaciones y advertencias

- La abliteration suprime los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin salvaguardas; no es apto para aplicaciones que requieran moderación integrada.
- SC117 reporta entre un 5 y un 10 % de rechazos residuales para esta receta en su build UD; el autor no ha vuelto a probar la tasa de rechazos en esta build.
- El parche Wisp solo modifica `output.weight`; no corrige sesgos ni comportamientos en capas internas.
- Los resultados de calidad del parche se midieron sobre la primera release (9 de diciembre); el fichero repatcheado (11 de diciembre) solo se ha probado en velocidad, por lo que la calidad de la versión actual no está verificada empíricamente.
- El shard 2 (tabla n-gram) no está incluido en el repositorio y debe descargarse por separado desde ISTA-DASLab; sin él, el modelo no es autocontenido.
- La ventana de contexto no está especificada en la información disponible, lo que impide planificar despliegues con requisitos de contexto largo.
- El soporte de tool calling y de agentes no está documentado en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated puede incumplir políticas de plataformas o requisitos regulatorios en determinados contextos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano mayor con parche tailandés (Q5_K_M): https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Commit Wisp v0.1.0 (219b7e2): https://github.com/centillex-labs/wisp/commit/219b7e2
- Commit Wisp de máscara (ede6a40): https://github.com/centillex-labs/wisp/commit/ede6a40
