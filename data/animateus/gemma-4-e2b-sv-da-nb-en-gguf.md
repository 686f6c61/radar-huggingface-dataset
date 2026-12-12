# Animateus/gemma-4-E2B-sv-da-nb-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-sv-da-nb-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo entrenado desde cero ni de una variante afinada, sino de una redistribución con una modificación estructural concreta: el vocabulario original de 262.144 tokens se ha recortado a 94.561, conservando únicamente los tokens relevantes para sueco, danés, noruego bokmål e inglés estadounidense. El objetivo declarado es reducir el tamaño en disco de 3,85 GB a 2,39 GB para integrarlo en el motor de sugerencias de texto en dispositivo de TypeSeer.

El modelo cuenta con 2.888.498.979 parámetros totales (aproximadamente 2,9 mil millones), de los cuales una parte sustancial corresponde a las tablas de embeddings, una por token. Al eliminar las filas de `token_embd` y `per_layer_token_embd` asociadas a tokens descartados, se reduce tanto el peso como el consumo de memoria en inferencia. Los pesos se han convertido a bf16 con `convert_hf_to_gguf.py` (build b11115) y posteriormente cuantizado a Q6_K con una importance matrix.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual de poda de vocabulario aplicada a un modelo Gemma 4; por otro, advierte de que el resultado es un artefacto muy especializado, sin encoder de audio ni de visión, pensado exclusivamente para continuación de texto en cuatro idiomas. Es un checkpoint base, no instruction-tuned, por lo que no debe emplearse con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), sin encoder de audio ni visión en este artefacto |
| Parametros totales | 2.888.498.979 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted); único archivo publicado |
| Idiomas soportados | Sueco, danés, noruego bokmål e inglés estadounidense (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma que Google no renuncia |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 2,4 GB |
| Tamano del archivo | 2,39 GB (`gemma-4-E2B-sv-da-nb-en.Q6_K.gguf`) |
| SHA-256 | `546608ec092e575a29a954fee6de0c1f1b2bf27bebe96cf5ed6927d85cee84f0` |
| Vocabulario | 94.561 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-4-E2B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B, un transformer decoder-only de aproximadamente 2,9 mil millones de parámetros. Un rasgo destacable de esta familia, según la model card, es que cerca de la mitad de los parámetros corresponden a tablas con una fila por token, lo que explica que la poda de vocabulario tenga un impacto tan grande en el tamaño final. Este artefacto no incluye los encoders de audio ni de visión del modelo original; conserva las mismas capas y los mismos pesos, salvo las filas de embeddings eliminadas.

El proceso de construcción fue: conversión del checkpoint Hugging Face a bf16 con `convert_hf_to_gguf.py`, recorte de vocabulario con scripts propios de TypeSeer, y cuantización a Q6_K con la misma importance matrix que el repo `Animateus/gemma-4-E2B-GGUF`. El criterio de conservación fue mantener todo token que aparezca al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las merges del tokenizer, y todos los tokens de control, byte y ASCII imprimible. Los ids de token se renumeraron y los ids de tokens especiales se remapearon. No se documenta en la información disponible ningún proceso de RLHF, DPO ni afinado de instrucciones: es un checkpoint base.

## Capacidades

- Continuación de texto sin formato de chat: al ser un modelo base, se le pasa texto en crudo y continúa la secuencia.
- Generación de texto en sueco, danés, noruego bokmål e inglés estadounidense con vocabulario nativo.
- Generación degradada en otros idiomas: las palabras ausentes se representan con tokens más cortos o bytes, con peor predicción.
- Predicción de continuación de texto corto orientada a sugerencias de escritura en dispositivo (caso de uso declarado por el autor).
- No incluye tool calling ni function calling documentado.
- No incluye modo de razonamiento explícito ni etiquetas think documentadas.
- No incluye capacidades de visión ni de audio en este artefacto.
- No se documentan capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Sugerencias de texto en dispositivo: el modelo está pensado para predecir la continuación de lo que escribe el usuario en un teclado o editor, con latencia y memoria reducidas (2,0 s y 263 MB de pico en la prueba de 120 pulsaciones del autor).
- Autocompletado en aplicaciones nórdicas: al conservar el vocabulario de sueco, danés y noruego bokmål, es adecuado para editores y formularios dirigidos a esos mercados.
- Integración en aplicaciones de escritorio o móviles vía llama.cpp: el formato GGUF y el tamaño de 2,39 GB permiten empaquetarlo en binarios de aplicación sin depender de la nube.
- Prototipado de correctores o predictores de siguiente palabra: la métrica de "primera palabra correcta" (44,1% en sueco, 46,9% en danés, 42,1% en noruego, 56,0% en inglés) da una referencia útil para validar el comportamiento antes de integrarlo.
- Generación de texto base para experimentos de investigación: sirve como checkpoint de partida para estudiar el efecto de la poda de vocabulario en modelos multilingües pequeños.
- Reducción de huella en pipelines con presupuesto de memoria ajustado: frente a la versión completa (376 MB de pico), la recortada baja a 263 MB, lo que facilita su despliegue en entornos con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones internas de TypeSeer comparando la versión completa con la recortada:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| sv | sí | 100,0% | 93,2% | 1,64 → 1,66 | 44,1% → 44,1% |
| da | sí | 100,0% | 84,6% | 1,65 → 1,65 | 46,9% → 46,9% |
| nb | sí | 100,0% | 74,6% | 1,55 → 1,55 | 42,1% → 41,9% |
| en | sí | 97,6% | 72,4% | 2,36 → 2,37 | 56,0% → 55,9% |
| pl | no | 0,0% | 14,9% | 1,75 → 0,48 | 40,4% → 16,4% |

Medición de rendimiento con 120 pulsaciones: versión completa 2,4 s, 0,9 s de CPU y 376 MB de pico; versión recortada 2,0 s, 0,5 s de CPU y 263 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q6_K ocupa 2,39 GB; en la prueba del autor el pico de memoria fue de 263 MB en un escenario de continuación corta, aunque la carga completa del modelo requiere espacio para los pesos.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargarlo.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4-6 GB de VRAM o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extensión otros frontends compatibles con GGUF.
- Latencia y throughput: solo se documenta la medición de 120 pulsaciones (2,0 s, 0,5 s de CPU, 263 MB de pico); no hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-sv-da-nb-en-GGUF | 2,89 B | no disponible | sv, da, nb, en (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K (2,39 GB) |
| Animateus/gemma-4-E2B-GGUF | 2,89 B | no disponible | multilingüe completo | Apache 2.0 + restricciones Gemma | GGUF (3,85 GB) |
| google/gemma-4-E2B | 2,89 B | no disponible | multilingüe completo | Apache 2.0 + restricciones Gemma | safetensors |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El vocabulario recortado degrada gravemente el rendimiento en idiomas no contemplados; en polaco, la tasa de primera palabra correcta cae del 40,4% al 16,4% y los caracteres ahorrados pasan de 1,75 a 0,48.
- No incluye los encoders de audio ni de visión del modelo original.
- Riesgo de alucinación inherente a un modelo base de 2,9 B parámetros; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: aunque la etiqueta es Apache 2.0, Google aplica restricciones de uso de la familia Gemma (Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement) que no quedan anuladas por la licencia Apache y siguen aplicando a estos pesos.
- El autor declara explícitamente que no es una publicación oficial de Google y que "Gemma" es una marca de Google LLC.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del artefacto.
- El recorte se realizó con scripts propios del autor; no hay una auditoría independiente del proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-sv-da-nb-en-GGUF
- Repositorio completo de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
