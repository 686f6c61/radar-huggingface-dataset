# Animateus/gemma-3-1b-pt-hu-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-hu-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del modelo original con el vocabulario recortado a los tokens que realmente se usan en húngaro e inglés americano, orientada a la generación de sugerencias de texto en dispositivo (on-device) para la aplicación TypeSeer.

El modelo conserva la arquitectura y los pesos del Gemma 3 de 1B parámetros, pero reduce la tabla de embeddings de 262.144 tokens a 90.856, lo que rebaja el tamaño del fichero de 1,01 GB a 0,80 GB en cuantización Q6_K. Está pensado para ejecutarse en CPU con llama.cpp y obtener baja latencia en tareas de autocompletado, no para razonamiento complejo ni conversación.

Es relevante como ejemplo de optimización de vocabulario para despliegue en el borde: demuestra que recortar el vocabulario a los idiomas objetivo reduce el uso de memoria y el tiempo de CPU sin degradar apenas la calidad en esos idiomas, aunque penaliza con fuerza cualquier otro idioma. Es un checkpoint base (no instruction-tuned), por lo que debe usarse con texto en crudo para continuar, no con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos originales sin cambios |
| Parametros totales | 802.562.176 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix); único fichero publicado |
| Idiomas soportados | Húngaro e inglés americano (vocabulario recortado); otros idiomas funcionan pero con peor calidad |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint base `google/gemma-3-1b-pt`, que es un transformer decoder-only de aproximadamente 800 millones de parámetros. No se ha realizado ningún entrenamiento adicional ni ajuste fino: los pesos de las capas son idénticos a los del modelo original. El proceso consistió en convertir a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que la versión completa de Animateus.

La innovación principal es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y las entradas correspondientes del tokenizador, renumerando los ids y remapeando los ids de tokens especiales. El resultado son 90.856 tokens frente a los 262.144 originales. No se documenta el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO, ya que es un checkpoint base pre-entrenado.

## Capacidades

- Generación de texto por continuación: al ser un modelo base, su función es continuar texto en crudo, no seguir instrucciones.
- Autocompletado y sugerencia de texto en dispositivo, que es el caso de uso para el que fue adaptado.
- Capacidad multilingüe limitada a húngaro e inglés americano; otros idiomas se procesan con tokens más cortos o bytes y la calidad cae notablemente.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento, visión ni audio.
- No está pensado para agentes ni razonamiento multi-paso.
- Soporte de etiquetas think: no disponible (no es un modelo de razonamiento).

## Casos de uso

- Sugerencias de texto en dispositivo: el modelo está diseñado para predecir la continuación de texto mientras el usuario escribe, con latencia baja en CPU (1,7 s para 120 pulsaciones y 0,3 s de CPU según las mediciones del autor), lo que lo hace apto para teclados y apps de escritura.
- Autocompletado en editores ligeros: al ejecutarse con llama.cpp en CPU y ocupar 256 MB de pico de memoria, puede integrarse en editores de texto o IDE sin GPU dedicada.
- Aplicaciones de escritura en húngaro e inglés: es el escenario donde el recorte de vocabulario aporta ventaja, con un 82,9% de sugerencias idénticas en húngaro y un 76,2% en inglés respecto al modelo completo.
- Prototipado rápido de generación de texto: sirve para probar pipelines de llama.cpp con un fichero de 0,80 GB que cabe en cualquier equipo.
- Filtrado y clasificación de texto por continuación: puede usarse para puntuar la verosimilitud de frases en húngaro o inglés en tareas de corrección o ranking.
- Despliegue en entornos con recursos muy limitados: el tamaño reducido y el bajo consumo de CPU permiten ejecutarlo en dispositivos de borde o contenedores pequeños.
- Base para experimentos de recorte de vocabulario: sirve como referencia para estudiar el impacto del vocabulario en el rendimiento por idioma.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la versión completa `Animateus/gemma-3-1b-pt-GGUF`, no benchmarks estándar como MMLU o HumanEval. Se reproducen a continuación:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| hu | sí | 100,0% | 82,9% | 0,67 → 0,68 | 24,7% → 24,2% |
| en | sí | 97,6% | 76,2% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 15,4% | 1,27 → 0,40 | 35,9% → 13,5% |

Mediciones de rendimiento con 120 pulsaciones: versión completa 1,8 s, 0,6 s de CPU y 334 MB de pico; versión recortada 1,7 s, 0,3 s de CPU y 256 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,80 GB y el pico de memoria medido es de 256 MB en CPU.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU con suficiente memoria podría ejecutarlo, pero no es su objetivo.
- Cabe en cualquier GPU de consumo y en la mayoría de CPUs modernas; el autor lo ejecuta en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-hu-en-GGUF:Q6_K`), y por extensión cualquier runtime compatible con GGUF. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: 1,7 s para 120 pulsaciones con 0,3 s de CPU y 256 MB de pico de memoria (medición del autor en su test de continuación de texto, temperatura 0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-hu-en-GGUF | 802.562.176 | no disponible | 90.856 tokens | Gemma | GGUF Q6_K | Recortado para húngaro e inglés; 0,80 GB |
| Animateus/gemma-3-1b-pt-GGUF | 802.562.176 | no disponible | 262.144 tokens | Gemma | GGUF | Versión completa; 1,01 GB; referencia de comparación del autor |
| google/gemma-3-1b-pt | 802.562.176 | no disponible | 262.144 tokens | Gemma | safetensors | Checkpoint base original de Google |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con otras alternativas de 1B parámetros en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni para seguir instrucciones; hay que alimentarlo con texto en crudo para continuar.
- El recorte de vocabulario degrada gravemente idiomas distintos del húngaro y el inglés americano: en polaco la primera palabra correcta cae del 35,9% al 13,5% y los caracteres ahorrados del 1,27 al 0,40.
- Riesgo de alucinación y de continuaciones incoherentes propio de un modelo base de 1B parámetros.
- Sesgos conocidos: no documentados en la información proporcionada, pero heredados del dataset de pre-entrenamiento del modelo original.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial debe cumplir la Sección 3.2 de dichos términos.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- El modelo está orientado a un caso de uso muy concreto (sugerencias de texto en dispositivo); no se recomienda para tareas generales de generación, razonamiento o código.
- Longitud de contexto no documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-hu-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
