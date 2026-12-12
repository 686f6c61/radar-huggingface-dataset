# Animateus/gemma-4-E4B-sv-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-sv-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y pensada para ejecución local con llama.cpp. No es una versión oficial de Google: se trata de una redistribución derivada con licencia Apache 2.0 que arrastra además las restricciones de uso de la familia Gemma. El modelo original ronda los 5.150 millones de parámetros y este archivo concreto ocupa 4,27 GB en cuantización Q6_K.

La modificación principal respecto al checkpoint original es el recorte del vocabulario: de los 262.144 tokens de `google/gemma-4-E4B` se conservan 84.337, seleccionados por frecuencia de aparición en sueco e inglés estadounidense sobre corpus FineWeb y FineWeb-2 (unos 40 millones de caracteres por idioma). Se mantienen los tokens que aparecen al menos tres veces, los necesarios para reconstruir el resto y todos los de control, byte y ASCII imprimible. Los identificadores de token se renumeran y los tokens especiales se remapean.

El resultado es un modelo de continuación de texto (no instruction-tuned) optimizado para sugerencias de escritura en dispositivo, el caso de uso de la herramienta TypeSeer. La poda reduce el tamaño de 6,22 GB a 4,27 GB y acelera la inferencia, a costa de degradar notablemente el rendimiento en idiomas distintos del sueco y el inglés. Los codificadores de audio y visión del modelo original no se incluyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base) |
| Parametros totales | 5.151.102.506 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (con importance matrix); único archivo publicado |
| Idiomas soportados | Sueco e inglés estadounidense (optimizados); otros idiomas funcionan peor |
| Licencia | Apache 2.0, con restricciones de uso adicionales de Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 4,27 GB |
| Vocabulario | 84.337 tokens (recortado desde 262.144) |
| Modelo base | google/gemma-4-E4B |
| SHA-256 | 2f291acb8b7ba8a4378e50836fa6ff0a4725a2c78efe7adc1fa5dc45d469b3b6 |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B`, un transformer de la familia Gemma 4 de Google con 5.150 millones de parámetros totales. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card de esta conversión no los documenta. Al ser un checkpoint base, no ha recibido ajuste por instrucciones.

La intervención de Animateus se limita a la tokenización y la cuantización, sin tocar capas ni pesos. El proceso fue: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario con scripts propios de TypeSeer, y cuantización a Q6_K usando la misma importance matrix que la conversión completa `Animateus/gemma-4-E4B-GGUF`. El recorte afecta a las matrices `token_embd` y `per_layer_token_embd`, eliminando las filas de los tokens descartados y ajustando el tokenizer (incluidas las fusiones BPE cuando existen). Los codificadores de audio y visión se excluyen del archivo.

## Capacidades

- Generación y continuación de texto en sueco e inglés estadounidense, con calidad prácticamente idéntica a la del modelo completo en esos dos idiomas.
- Predicción de la siguiente palabra y autocompletado de frases, orientada a sugerencias de escritura en tiempo real.
- Funcionamiento con texto en otros idiomas mediante tokens más cortos o bytes, aunque con degradación acusada de la calidad.
- No es un modelo de instrucciones: no está pensado para formato de chat ni para seguir órdenes.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de agente ni razonamiento multi-paso declaradas.
- Sin visión ni audio en este archivo (los codificadores multimodales del modelo original no se incluyen).
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Autocompletado en editores de texto: el modelo continúa texto plano en sueco o inglés con una ventana de sugerencia corta, que es exactamente para lo que fue recortado y medido (TypeSeer).
- Teclados predictivos en dispositivos: con 4,27 GB en Q6_K y un consumo medido de 418 MB de pico en una prueba de 120 pulsaciones, encaja en equipos con recursos limitados si se acepta la latencia de CPU.
- Generación de borradores de texto en sueco para redacción interna, aprovechando que el vocabulario conserva el 100 % de los tokens del corpus sueco de referencia.
- Herramientas de escritura asistida en inglés estadounidense, donde conserva el 97,6 % de los tokens y el 72,1 % de sugerencias idénticas al modelo completo.
- Experimentación con poda de vocabulario: sirve como caso de estudio reproducible de cómo afecta el recorte de embeddings a la calidad por idioma.
- Prototipado local con llama.cpp en entornos sin GPU, usando `llama-cli` o `llama-server` con el endpoint compatible.
- Filtrado o completado de formularios y campos de texto cortos en sueco, donde la predicción de la primera palabra acierta el 43,6 % de las veces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones propias de la herramienta TypeSeer comparando el modelo recortado con la conversión completa:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| sv | sí | 100,0 % | 92,0 % | 1,72 → 1,72 | 43,6 % → 43,6 % |
| en | sí | 97,6 % | 72,1 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 14,1 % | 1,84 → 0,40 | 42,8 % → 15,6 % |

Medición de latencia con 120 pulsaciones: modelo completo 5,4 s (1,2 s de CPU, pico de 537 MB); modelo recortado 4,3 s (0,7 s de CPU, pico de 418 MB).

## Requisitos de hardware

- VRAM estimada: al menos 5 GB para cargar el archivo Q6_K de 4,27 GB con margen para el contexto; en CPU basta con unos 5 GB de RAM.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4). En GPUs de 4-6 GB puede requerir descarga parcial de capas a CPU.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más; en 6 GB funciona con offload parcial.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: en la prueba de TypeSeer, 120 pulsaciones en 4,3 s con 0,7 s de CPU y pico de 418 MB; no hay datos de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-sv-en-GGUF | 5.150 M | no disponible | sv, en (optimizados) | Apache 2.0 + restricciones Gemma | GGUF, 4,27 GB |
| Animateus/gemma-4-E4B-GGUF | 5.150 M | no disponible | multilingüe (sin recorte) | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 5.150 M | no disponible | multilingüe | Apache 2.0 + restricciones Gemma | safetensors, checkpoint original |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada. Frente a la conversión completa del mismo autor, la versión recortada gana en tamaño (un 31 % menos) y velocidad, y pierde calidad fuera del sueco y el inglés.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no contemplados: en polaco la tasa de sugerencias idénticas cae al 14,1 % y los caracteres ahorrados de 1,84 a 0,40.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni esperar que siga instrucciones.
- No incluye visión ni audio, aunque el modelo original sea multimodal.
- Riesgo de alucinación y de continuaciones incoherentes en textos largos, sin datos publicados sobre este aspecto.
- Sesgos: no documentados en la model card; hereda los del corpus de entrenamiento de Gemma 4.
- Licencia: Apache 2.0, pero Google mantiene restricciones de uso (Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement) que no quedan anuladas por la etiqueta Apache y se aplican a estos pesos.
- No es una publicación oficial de Google; "Gemma" es marca registrada de Google LLC y este repositorio no está afiliado ni respaldado por la empresa.
- Solo se publica una cuantización (Q6_K); no hay versiones Q4 o Q8 para ajustar el equilibrio tamaño/calidad.
- Sin datos sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-sv-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
