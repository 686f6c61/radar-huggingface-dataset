# Animateus/gemma-4-E2B-ru-GGUF

## Resumen

Animateus/gemma-4-E2B-ru-GGUF es una conversión a GGUF del checkpoint base google/gemma-4-E2B, publicada por el desarrollador independiente Animateus para su uso con llama.cpp. No es un modelo nuevo ni un ajuste fino: es el mismo modelo de Google con los pesos convertidos a bf16, el vocabulario recortado y una cuantización Q6_K con matriz de importancia. Su propósito concreto es la generación de sugerencias de texto en dispositivo para la aplicación TypeSeer, con el vocabulario optimizado para ruso.

El modelo base tiene 2.207.067.171 parámetros (aproximadamente 2,2 mil millones), lo que lo sitúa en la gama pequeña de la familia Gemma 4. La innovación de esta ficha no está en la arquitectura, sino en el recorte del vocabulario: Gemma 4 E2B dispone de 262.144 tokens y cerca de la mitad de sus parámetros son tablas de embedding con una fila por token; este archivo conserva solo 29.638 tokens, reduciendo el tamaño de 3,85 GB a 1,83 GB.

Es relevante para desarrolladores que necesiten un modelo de autocompletado ligero, ejecutable en CPU y con huella de memoria reducida (216 MB de pico en la prueba del autor), a costa de degradar notablemente el rendimiento en idiomas distintos del ruso. Al ser un checkpoint base, no está ajustado para instrucciones ni para formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), pesos en GGUF; codificadores de audio y visión no incluidos |
| Parametros totales | 2.207.067.171 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); único archivo publicado |
| Idiomas soportados | Ruso (optimizado); otros idiomas funcionan con peor rendimiento al dividirse en tokens más cortos o bytes |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma que Google mantiene |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Gemma 4 con 2,2 mil millones de parámetros. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base (no instruction-tuned), no se espera un ajuste por preferencias.

La modificación respecto al original es puramente de vocabulario y de formato. El autor convirtió el checkpoint a bf16 con convert_hf_to_gguf.py de llama.cpp (build b11115), recortó las filas de token_embd y per_layer_token_embd correspondientes a tokens poco frecuentes y cuantizó a Q6_K con la misma matriz de importancia que Animateus/gemma-4-E2B-GGUF. El criterio de conservación fue: todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las merges del tokenizador y todos los tokens de control, byte y ASCII imprimible. Los ids de token se renumeran y los ids de tokens especiales se remapean. Las capas y los pesos restantes son idénticos al modelo base.

## Capacidades

- Generación de texto por continuación de texto sin formato; no es un modelo de instrucciones ni de chat.
- Predicción de la siguiente palabra o fragmento para autocompletado y sugerencias en escritura, que es el caso de uso para el que se publicó.
- Manejo de vocabulario ruso con fidelidad casi completa: el 100,0% de las líneas de prueba se tokenizan igual que con el modelo completo y el 97,3% de las sugerencias coinciden.
- Capacidad multilingüe residual: el texto en otros idiomas sigue generándose, pero con peor calidad porque las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- No incluye capacidades de visión ni de audio: los codificadores correspondientes se han eliminado en la conversión.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada; al ser un checkpoint base, no se espera un formato de herramientas integrado.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado en dispositivo para aplicaciones de escritura: es el escenario de diseño del modelo; con 216 MB de pico de memoria y 0,4 s de CPU en 120 pulsaciones, puede ejecutarse localmente sin depender de la nube.
- Sugerencias de texto en ruso en teclados y procesadores de texto: el vocabulario recortado conserva la tokenización completa del ruso, por lo que la latencia y la calidad se mantienen prácticamente idénticas al modelo completo con un archivo un 52% más pequeño.
- Prototipado rápido de funciones de continuación de texto con llama.cpp: un único archivo GGUF de 1,83 GB que se descarga y ejecuta con llama-cli sin infraestructura adicional.
- Aplicaciones de accesibilidad con recursos limitados: la baja huella de memoria permite integrarlo en dispositivos con poca RAM donde un modelo de 3,85 GB no cabría.
- Filtrado y previsualización de texto en pipelines de edición: el modelo puede generar continuaciones cortas para validar o completar fragmentos antes de un procesamiento posterior.
- Evaluación comparativa de técnicas de recorte de vocabulario: sirve como referencia reproducible para medir el impacto del pruning de embeddings en calidad y latencia, con las métricas publicadas por el autor.
- Generación de texto en ruso en entornos sin GPU: al ejecutarse en CPU con llama.cpp, encaja en servidores modestos o en estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

El autor publica mediciones propias frente al modelo completo Animateus/gemma-4-E2B-GGUF, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| ru | sí | 100,0% | 97,3% | 1,31 → 1,29 | 36,6% → 36,6% |
| en | no | 10,8% | 47,2% | 2,36 → 2,14 | 56,0% → 51,7% |

| Métrica (120 pulsaciones) | Modelo completo | Modelo recortado |
|---|---|---|
| Tiempo total | 2,2 s | 2,4 s |
| Tiempo de CPU | 0,9 s | 0,4 s |
| Memoria pico | 372 MB | 216 MB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 1,83 GB y el autor reporta 216 MB de memoria pico en una prueba de continuación de texto en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está pensado para ejecución en CPU con llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño (1,83 GB) cabría en tarjetas con 4 GB o más de VRAM, pero no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 2,4 s totales y 0,4 s de CPU para 120 pulsaciones en la prueba del autor, en CPU; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-ru-GGUF | 2,21 B | no disponible | 29.638 tokens (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E2B-GGUF | 2,21 B | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E2B | 2,21 B | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye alternativas de otros desarrolladores. La diferencia principal entre las tres versiones es el tamaño del vocabulario y el formato de pesos; el resto de capas y pesos es idéntico.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con prompts en formato de chat ni esperar que siga órdenes.
- El recorte del vocabulario degrada el rendimiento en idiomas distintos del ruso: en inglés solo el 10,8% de las líneas se tokenizan igual y la primera palabra correcta cae del 56,0% al 51,7%.
- Los codificadores de visión y audio no están incluidos, por lo que el modelo no puede procesar imágenes ni audio.
- Riesgo de alucinación inherente a un modelo de 2,2 mil millones de parámetros; no se han publicado evaluaciones de sesgo ni de robustez.
- La licencia Apache 2.0 no anula las restricciones adicionales de Google para la familia Gemma (Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicándose a estos pesos.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por la compañía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción por terceros.
- No se dispone de información sobre la longitud de contexto soportada ni sobre el comportamiento del modelo con secuencias largas tras el remapeo de ids de token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-ru-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión GGUF sin recorte: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
