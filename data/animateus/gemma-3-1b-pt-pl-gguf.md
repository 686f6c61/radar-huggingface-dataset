# Animateus/gemma-3-1b-pt-pl-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-GGUF` es una derivación del checkpoint base `google/gemma-3-1b-pt` de Google, convertida a GGUF para su uso con llama.cpp y con el vocabulario recortado específicamente para polaco. El autor, Animateus, mantiene el modelo para el sistema de sugerencias de texto en dispositivo TypeSeer. La diferencia principal frente al checkpoint original es la reducción del vocabulario de 262.144 tokens a 45.491, lo que reduce el tamaño del fichero cuantizado de 1,01 GB a 0,74 GB en Q6_K.

El modelo conserva intactas las capas y los pesos del checkpoint base; solo se eliminan las filas de la tabla de embeddings correspondientes a tokens que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), además de reasignar los identificadores de token. No es una versión oficial de Google y no está ajustada por instrucciones: es un modelo base pensado para continuación de texto, no para chat.

Su relevancia radica en mostrar una técnica práctica de compresión de vocabulario para modelos pequeños en dispositivos con recursos limitados, con mediciones concretas de impacto en calidad para polaco e inglés. Con 750.301.696 parámetros, es un modelo de 1B apto para inferencia en CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, checkpoint base) |
| Parametros totales | 750.301.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted), Q5_K_M (importance-weighted) |
| Idiomas soportados | Polaco (optimizado); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva directamente de `google/gemma-3-1b-pt`, un transformer de 750 millones de parámetros en su versión base preentrenada. No se ha realizado ningún ajuste adicional sobre los pesos: el proceso consistió en convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K y Q5_K_M usando la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte de vocabulario es la innovación técnica central. Se conservan 45.491 de los 262.144 tokens originales: todos los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizador (y merges donde existan), reasignando los identificadores de token y remapeando los identificadores de tokens especiales. Los scripts de recorte son propios de TypeSeer.

## Capacidades

- Generación de texto por continuación: es un modelo base, se le debe dar texto crudo para continuar, no instrucciones en formato chat.
- Sugerencias de texto en dispositivo: caso de uso principal declarado (TypeSeer), con medición de caracteres ahorrados por posición.
- Razonamiento y código: capacidades heredadas del checkpoint base Gemma 3 1B, sin datos específicos publicados en esta ficha.
- Capacidades multilingües: el vocabulario está optimizado para polaco; el inglés y otros idiomas siguen funcionando mediante tokens más cortos o bytes, pero con peor predicción.
- No dispone de tool calling, modo thinking ni capacidades de visión en esta derivación (no disponibles en la información proporcionada).

## Casos de uso

- Sugerencias de texto en dispositivo para polaco: el modelo está diseñado para autocompletar mientras el usuario escribe, con 1,27 caracteres ahorrados por posición en la prueba de continuación de TypeSeer y un 35,7 % de acierto en la primera palabra. Su tamaño reducido (0,74 GB en Q6_K) permite ejecutarlo en CPU con 236 MB de pico de memoria.
- Autocompletado en editores y teclados móviles: gracias al recorte de vocabulario, la latencia en CPU es de 0,3 s para 120 pulsaciones, adecuada para inferencia local sin GPU.
- Aplicaciones de escritura asistida con requisitos de privacidad: al ejecutarse con llama.cpp en local, los datos del usuario no salen del dispositivo.
- Prototipado de modelos pequeños en producción: sirve como referencia para evaluar el impacto de recortar vocabulario en un modelo de 1B antes de aplicarlo a otros idiomas o dominios.
- Investigación sobre compresión de embeddings: el repositorio documenta con detalle el método de recorte y las mediciones, útil para reproducir la técnica.
- Generación de texto en entornos con restricciones de memoria: las dos cuantizaciones (0,58 GB y 0,74 GB) permiten desplegarlo en dispositivos con menos de 1 GB de RAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | sí | 100,0 % | 91,1 % | 1,27 → 1,26 | 35,9 % → 35,7 % |
| en | no | 15,7 % | 50,5 % | 2,26 → 2,09 | 55,3 % → 51,8 % |

Para Q5_K_M frente al modelo completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | sí | 100,0 % | 64,9 % | 1,27 → 1,32 | 35,9 % → 36,3 % |
| en | no | 15,7 % | 38,0 % | 2,26 → 2,03 | 55,3 % → 51,0 % |

Rendimiento medido en 120 pulsaciones: modelo completo 2,1 s, 0,7 s de CPU y 334 MB de pico; modelo recortado 1,6 s, 0,3 s de CPU y 236 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: 0,74 GB para Q6_K y 0,58 GB para Q5_K_M en disco; el pico de memoria medido en CPU es de 236 MB para el modelo recortado.
- GPU recomendadas: no se especifican; el caso de uso declarado es inferencia en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 1 GB de VRAM puede cargarlo, aunque el diseño está orientado a CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-pl-GGUF:Q5_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 1,6 s para 120 pulsaciones en el modelo recortado (0,3 s de CPU), según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pl-GGUF | 750.301.696 | no disponible | Gemma | GGUF (Q6_K, Q5_K_M) | Vocabulario recortado a 45.491 tokens para polaco |
| Animateus/gemma-3-1b-pt-GGUF | no disponible | no disponible | Gemma | GGUF | Versión sin recorte de vocabulario (1,01 GB en Q6_K) |
| google/gemma-3-1b-pt | 750.301.696 (aprox.) | no disponible | Gemma | safetensors | Checkpoint base oficial de Google, vocabulario completo de 262.144 tokens |

## Limitaciones y advertencias

- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- Es un modelo base sin ajuste por instrucciones: no debe usarse con formato chat; hay que darle texto crudo para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del polaco: en inglés solo el 15,7 % de las líneas se tokenizan igual y la primera palabra correcta baja del 55,3 % al 51,8 % (Q6_K).
- Riesgo de alucinación inherente a un modelo base de 1B sin RLHF; no se han publicado evaluaciones de seguridad.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es necesario revisar ambas antes de uso comercial.
- La longitud de contexto no está documentada en la información disponible.
- Las mediciones de calidad proceden únicamente de la prueba interna de TypeSeer, no de benchmarks independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión sin recorte: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
