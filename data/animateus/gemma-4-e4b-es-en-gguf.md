# Animateus/gemma-4-E4B-es-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-es-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y orientada a inferencia en dispositivo con llama.cpp. No es una versión oficial de Google: se trata de una redistribución no afiliada que mantiene las capas y los pesos del modelo original, pero modifica de forma sustancial el vocabulario. El resultado es un fichero único de 4,34 GB en cuantización Q6_K, frente a los 6,22 GB de la conversión GGUF completa del mismo autor.

La modificación principal es el recorte del vocabulario: de los 262.144 tokens del checkpoint original se conservan 91.172, seleccionados a partir de los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para español e inglés americano. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, se reindexan los identificadores de token y se remapean los tokens especiales. El modelo conserva 5.242.090.026 parámetros en el checkpoint de referencia.

El caso de uso declarado es TypeSeer, un sistema de sugerencias de texto en dispositivo, por lo que el modelo está pensado para continuación de texto en bruto y no para instrucciones conversacionales. Al ser un checkpoint base sin ajuste por instrucciones, su valor está en la generación de continuaciones y en el ahorro de memoria y CPU, no en el diálogo ni en el seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), checkpoint base; incluye codificadores de audio y visión en el modelo original, no incluidos en este GGUF |
| Parametros totales | 5.242.090.026 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); un único fichero publicado |
| Idiomas soportados | Español e inglés americano (vocabulario recortado para ambos); otros idiomas funcionan con peor calidad al tokenizarse por fragmentos o bytes |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 en su variante E4B, con 5.242.090.026 parámetros en el checkpoint de referencia. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; se trata de un checkpoint base, no ajustado por instrucciones. Tampoco se especifican innovaciones de atención o decodificación más allá de lo que corresponde a la familia Gemma.

La aportación técnica de esta publicación no está en el entrenamiento, sino en la compresión del vocabulario. Partiendo del checkpoint convertido a bf16 con `convert_hf_to_gguf.py` (build b11115), se conservan 91.172 de los 262.144 tokens: todos los que aparecen al menos tres veces en aproximadamente 40 millones de caracteres por idioma de FineWeb y FineWeb-2, los necesarios para que el tokenizador construya esos tokens, y todos los de control, byte y ASCII imprimible. Se eliminan las filas sobrantes de `token_embd` y `per_layer_token_embd`, se reindexan los ids y se remapean los especiales. Posteriormente se cuantiza a Q6_K con la misma importance matrix que la conversión completa. Las capas y los pesos restantes no se modifican, y los codificadores de audio y visión quedan fuera del fichero.

## Capacidades

- Generación de texto por continuación: el modelo está diseñado para recibir texto en bruto y continuarlo, no para seguir instrucciones en formato de chat.
- Sugerencia de texto en dispositivo: el caso de uso declarado es TypeSeer, con continuaciones de longitud media y temperatura 0.
- Cobertura bilingüe español e inglés americano: el vocabulario recortado está optimizado para ambos idiomas, con una tasa de tokenización idéntica del 100,0 % en español y del 97,6 % en inglés respecto al modelo completo.
- Capacidad multilingüe residual: otros idiomas siguen funcionando mediante tokens más cortos o bytes, pero con calidad notablemente inferior.
- Sin soporte declarado de tool calling, function calling, agentes, modo thinking, visión ni audio en este fichero.
- Sin ajuste por instrucciones: no se debe esperar seguimiento de instrucciones ni formato conversacional.

## Casos de uso

- Sugerencias de texto en dispositivo: integrar el GGUF en una aplicación de escritorio o móvil con llama.cpp para predecir la continuación de lo que escribe el usuario, aprovechando el bajo consumo de CPU y memoria medido (0,6 s de CPU y 423 MB de pico en 120 pulsaciones).
- Autocompletado en editores y formularios: usar el modelo como motor de continuación para campos de texto libre en español o inglés, con latencia aceptable en hardware sin GPU.
- Procesamiento de texto en local con requisitos de privacidad: desplegar el modelo en equipos de usuario final donde los datos no pueden salir del dispositivo, ya que el fichero de 4,34 GB cabe en memoria de sistemas convencionales.
- Generación de borradores y plantillas: producir continuaciones de párrafos o frases a partir de un prefijo en aplicaciones de escritura, sin necesidad de infraestructura de servidor.
- Prototipado de pipelines de generación de texto: emplear el modelo como base ligera para experimentar con decodificación y cuantización en llama.cpp antes de escalar a modelos mayores.
- Filtrado y clasificación por continuación: puntuar textos según la probabilidad de continuación del modelo en tareas de ranking o detección de texto anómalo en español e inglés.
- Investigación sobre compresión de vocabulario: servir como referencia reproducible para estudiar el impacto del recorte de vocabulario en la calidad de tokenización y predicción entre idiomas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son mediciones internas de TypeSeer sobre su propia prueba de continuación de texto, comparando el modelo completo con el recortado:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| es | sí | 100,0 % | 92,5 % | 2,13 → 2,13 | 51,3 % → 51,0 % |
| en | sí | 97,6 % | 72,5 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 14,8 % | 1,84 → 0,42 | 42,8 % → 15,7 % |

En rendimiento de ejecución, con 120 pulsaciones: el modelo completo tarda 3,4 s con 1,1 s de CPU y 535 MB de pico; el recortado tarda 3,0 s con 0,6 s de CPU y 423 MB de pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 4,34 GB; en inferencia con llama.cpp se puede mantener en RAM o VRAM según el backend, con un pico de memoria medido de 423 MB en la prueba de continuación de TypeSeer (cifra específica de esa carga, no del modelo completo en contexto largo).
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo de 5.242 millones de parámetros en Q6_K, es viable en GPU de consumo con al menos 6-8 GB de memoria si se carga completo en VRAM.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y el flag `-hf`); no se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 3,0 s para 120 pulsaciones en la prueba de TypeSeer con el modelo recortado; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-es-en-GGUF | 5.242.090.026 | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 91.172 tokens; 4,34 GB; solo texto |
| Animateus/gemma-4-E4B-GGUF | 5.242.090.026 | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Conversión completa del mismo checkpoint; 6,22 GB en la comparación de la model card |
| google/gemma-4-E4B | 5.242.090.026 | no disponible | safetensors (checkpoint original) | Apache 2.0 + restricciones Gemma | Modelo base de Google; incluye codificadores de audio y visión |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado, respaldado ni patrocinado por Google.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni esperar seguimiento de instrucciones.
- El recorte de vocabulario degrada gravemente idiomas distintos del español y el inglés americano: en polaco la tasa de misma sugerencia cae al 14,8 % y los caracteres ahorrados bajan de 1,84 a 0,42.
- Incluso en inglés, la tasa de misma sugerencia es del 72,5 %, lo que indica divergencias apreciables respecto al modelo completo pese a mantener el 97,6 % de tokenización idéntica.
- Los codificadores de audio y visión no están incluidos, por lo que el modelo es solo de texto.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma de Google (Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicando a estos pesos.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la información disponible.
- La longitud de contexto no está especificada, lo que impide planificar cargas con ventanas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-es-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
