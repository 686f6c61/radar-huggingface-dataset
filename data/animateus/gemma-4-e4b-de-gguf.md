# Animateus/gemma-4-E4B-de-GGUF

## Resumen

`Animateus/gemma-4-E4B-de-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. Se trata de una cuantización Q6_K con importancia ponderada (importance matrix) cuyo rasgo distintivo es que el vocabulario ha sido recortado drásticamente: de los 262.144 tokens originales se conservan 47.509, seleccionados por su frecuencia en texto web en alemán. El resultado es un archivo de 3,86 GB frente a los 6,22 GB de la versión GGUF sin recortar.

El modelo está pensado para el motor de sugerencias de texto en dispositivo de TypeSeer (typeseer.com), de ahí el sufijo `-de`. No es una versión oficial de Google: es una redistribución de pesos bajo licencia Apache 2.0, sujeta además a los términos de uso de la familia Gemma, que Google no renuncia a aplicar.

Con 4.660.848.170 parámetros totales (según los safetensors del modelo base), se trata de un modelo compacto orientado a generación de texto en local. Es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con continuación de texto en bruto y no con formato de chat. Su relevancia práctica está en que demuestra una técnica de compresión de vocabulario que reduce el tamaño del modelo a costa de degradar idiomas distintos del objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base) |
| Parametros totales | 4.660.848.170 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (único archivo publicado) |
| Idiomas soportados | Alemán (objetivo del recorte); otros idiomas funcionan con degradación notable |
| Licencia | Apache 2.0, sujeta además a Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 47.509 tokens (recortado desde 262.144) |
| Tamaño del archivo | 3,86 GB |
| Codificadores de visión/audio | no incluidos |
| Build de conversión | llama.cpp `convert_hf_to_gguf.py` build b11115 |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` es un transformer de la familia Gemma 4 de Google, con 4.660.848.170 parámetros totales. Una parte importante de esos parámetros corresponde a tablas de embeddings con una fila por token (262.144 en el vocabulario original), lo que explica que el recorte de vocabulario tenga un impacto tan grande en el tamaño final del archivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica de esta ficha no está en el entrenamiento sino en el post-procesado: el autor convirtió los pesos a bf16 con `convert_hf_to_gguf.py`, recortó las filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens poco frecuentes y ajustó el tokenizador (entradas y merges) renumerando los ids de token y remapeando los especiales. La selección conserva todo token que aparezca al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens y todos los tokens de control, byte y ASCII imprimible. El resto de capas y pesos queda intacto. Finalmente se cuantizó a Q6_K con la misma importance matrix que la versión completa de Animateus.

## Capacidades

- Generación y continuación de texto en bruto (checkpoint base, sin ajuste por instrucciones).
- Predicción de siguiente token optimizada para alemán gracias al vocabulario recortado.
- Funcionamiento en dispositivo (on-device) con llama.cpp, orientado a sugerencias de escritura en tiempo real.
- Soporte de otros idiomas a nivel léxico mediante tokens más cortos o bytes, con calidad de predicción notablemente inferior.
- No incluye capacidades de visión ni de audio: los codificadores correspondientes fueron excluidos de la conversión.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento; al ser un modelo base, estas capacidades no están garantizadas.
- Capacidades multilingües limitadas de facto por el recorte de vocabulario, no por el modelo subyacente.

## Casos de uso

- Sugerencias de texto en dispositivo para teclados y editores en alemán: el modelo está diseñado específicamente para el motor de TypeSeer, con latencia medida de 2,8 s para 120 pulsaciones y 0,5 s de CPU, lo que lo hace viable en hardware de consumo.
- Autocompletado de frases en aplicaciones de escritura en alemán: la conservación del 100 % de los tokens del test y el 80,9 % de sugerencias idénticas a la versión completa lo sitúan como sustituto directo en ese idioma.
- Prototipado de modelos de lenguaje en local con llama.cpp: un único archivo GGUF de 3,86 GB se carga con `llama-cli` sin infraestructura adicional.
- Investigación sobre compresión de vocabulario: sirve como caso de estudio reproducible de cómo el recorte de embeddings afecta al tamaño y a la calidad por idioma.
- Aplicaciones embebidas con presupuesto de memoria ajustado: el pico de 391 MB medido en el test de continuación encaja en dispositivos con RAM limitada.
- Generación de texto en bruto para tareas de completado (no conversacionales): resúmenes, expansión de plantillas o continuación de documentos, siempre con prompts de texto plano.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la versión GGUF completa (`Animateus/gemma-4-E4B-GGUF`) en su test de continuación de texto (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | sí | 100,0 % | 80,9 % | 2,26 → 2,27 | 53,2 % → 53,1 % |
| en | no | 13,3 % | 44,4 % | 2,36 → 2,14 | 56,6 % → 52,9 % |

Rendimiento medido con 120 pulsaciones: versión completa 3,2 s, 1,0 s de CPU, 536 MB de pico; versión recortada 2,8 s, 0,5 s de CPU, 391 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q6_K ocupa 3,86 GB; con overhead de llama.cpp se recomienda al menos 5-6 GB de memoria disponible.
- Pico de memoria medido en el test del autor: 391 MB en el escenario de continuación de 120 pulsaciones (carga y contexto reducidos).
- GPU recomendadas: no disponible; al ser un modelo de 4,6B en Q6_K, cabe en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070).
- Cabe en GPU de consumo: sí, con 8 GB de VRAM es suficiente para el archivo completo; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; vLLM y TGI no se documentan para este archivo.
- Latencia y throughput: 2,8 s para 120 pulsaciones y 0,5 s de CPU en el test del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-de-GGUF | 4,66B | no disponible | 47.509 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 3,86 GB |
| Animateus/gemma-4-E4B-GGUF | 4,66B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 4,66B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors (checkpoint original) |

La comparación relevante es interna a la familia: frente al GGUF completo, la versión recortada reduce el tamaño un 38 % (de 6,22 a 3,86 GB) y mantiene prácticamente idéntica la calidad en alemán, a costa de una caída fuerte en inglés (13,3 % de tokens idénticos, 44,4 % de sugerencias idénticas). No se dispone de datos para comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- El recorte de vocabulario degrada seriamente el rendimiento en idiomas distintos del alemán: en inglés solo el 13,3 % de las líneas de test se tokenizan igual y la primera palabra correcta cae del 56,6 % al 52,9 %.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones.
- No incluye codificadores de visión ni de audio, por lo que no puede procesar imágenes ni sonido.
- No es una versión oficial de Google; "Gemma" es marca registrada de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- La licencia Apache 2.0 no anula las restricciones adicionales de Google sobre la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicándose a estos pesos independientemente de quién los redistribuya.
- Riesgo de alucinación inherente a un modelo base de 4,6B; no se han publicado evaluaciones de robustez ni de sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026: no hay evidencia de uso en producción por terceros.
- Los ids de token están renumerados: cualquier herramienta que asuma el vocabulario original de Gemma 4 fallará o producirá resultados incorrectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-de-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Versión GGUF completa: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
