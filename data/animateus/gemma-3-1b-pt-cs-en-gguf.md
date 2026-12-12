# Animateus/gemma-3-1b-pt-cs-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-cs-en-GGUF` es una cuantización GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario independiente Animateus y orientada a la generación de texto en checo e inglés estadounidense. No es una versión oficial de Google: el autor ha modificado el vocabulario del modelo para reducir su huella en disco y en memoria, manteniendo intactas las capas y los pesos del transformer original.

La modificación principal consiste en recortar la tabla de embeddings de tokens de 262.144 entradas a 92.477, eliminando los tokens que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2). Esto reduce el fichero de 1,01 GB a 0,80 GB y también el uso de RAM durante la inferencia. El modelo está pensado para el motor de sugerencias de texto en dispositivo TypeSeer, no para uso general.

El checkpoint base tiene 804.429.568 parámetros reales (según safetensors), lo que lo sitúa en la gama de modelos muy pequeños, aptos para ejecución en CPU y dispositivos con recursos limitados. La licencia es la Gemma Terms of Use, con las restricciones de uso de la sección 3.2 y la política de usos prohibidos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 804.429.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); pesos base convertidos a bf16 antes de cuantizar |
| Idiomas soportados | Checo e inglés estadounidense (vocabulario recortado para estos dos idiomas); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (uso sujeto a la sección 3.2 y a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (fichero `gemma-3-1b-pt-cs-en.Q6_K.gguf`, 0,80 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 1B, en estado base (no instruction-tuned). No se ha reentrenado: el autor parte del checkpoint `google/gemma-3-1b-pt`, lo convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y lo cuantiza a Q6_K usando la misma importance matrix que el repositorio `Animateus/gemma-3-1b-pt-GGUF`. Las capas y los pesos restantes son idénticos al original.

La innovación técnica es el recorte de vocabulario. Se conservan todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma, todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizer (y merges cuando existen), con renumeración de ids y remapeo de los ids especiales. No se documentan datos de entrenamiento propios, RLHF ni DPO.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no sigue instrucciones en formato chat).
- Sugerencia de texto en dispositivo: el caso de uso declarado es TypeSeer, con predicción de continuación a nivel de carácter.
- Cobertura léxica completa para checo e inglés estadounidense tras el recorte de vocabulario.
- Soporte degradado para otros idiomas: las palabras ausentes se representan con tokens más cortos o bytes, con peor predicción.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües limitadas por el vocabulario recortado.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el escenario para el que se construyó el modelo; con 120 pulsaciones tarda 1,5 s, consume 0,4 s de CPU y alcanza un pico de 257 MB de RAM, lo que permite integrarlo en aplicaciones de escritorio o móviles sin GPU.
- Autocompletado de campos de formulario en checo e inglés: el vocabulario recortado mantiene el 100,0% de tokens idénticos en checo y el 97,6% en inglés en las pruebas del autor, suficiente para continuaciones cortas.
- Corrección ortográfica y de tecleo en tiempo real: al predecir la siguiente palabra con un 33,2% de acierto en la primera palabra en checo y un 55,2% en inglés, sirve como capa de sugerencia en editores de texto ligeros.
- Prototipado de modelos de lenguaje en CPU: con 0,80 GB y cuantización Q6_K se puede cargar en portátiles modestos para experimentar con generación de texto base sin infraestructura GPU.
- Investigación sobre compresión de vocabulario: el repositorio documenta el método de recorte y métricas comparativas (tokens idénticos, caracteres ahorrados, acierto de primera palabra) útiles para estudiar el impacto del vocabulario en modelos pequeños.
- Pruebas de integración con llama.cpp: sirve para validar pipelines de conversión, cuantización con imatrix y ejecución con `llama-cli` en entornos de CI sin grandes requisitos de hardware.

## Benchmarks y rendimiento

El autor publica métricas propias de su prueba de continuación de texto (longitud media, temperatura 0), comparando el modelo recortado con el GGUF completo `Animateus/gemma-3-1b-pt-GGUF`. No son benchmarks estándar (MMLU, HumanEval, GSM8K).

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| cs | sí | 100,0% | 89,7% | 1,01 → 1,01 | 32,9% → 33,2% |
| en | sí | 97,6% | 76,3% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 18,9% | 1,27 → 0,51 | 35,9% → 17,8% |

Rendimiento medido con 120 pulsaciones: versión completa 2,0 s, 0,8 s de CPU y 339 MB de pico; versión recortada 1,5 s, 0,4 s de CPU y 257 MB de pico.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 0,80 GB; el pico medido en la prueba de continuación es de 257 MB, por lo que cabe en sistemas con poca memoria.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con más de 1 GB de memoria libre puede alojarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque no es necesario.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Animateus/gemma-3-1b-pt-cs-en-GGUF:Q6_K`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). vLLM y TGI no están documentados para este fichero.
- Latencia y throughput: 1,5 s para 120 pulsaciones con 0,4 s de CPU y 257 MB de pico en la prueba del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-cs-en-GGUF | 804.429.568 | no disponible | 92.477 tokens | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | no disponible (mismo checkpoint base) | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 804.429.568 (aprox.) | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

La comparación con otros modelos de la misma categoría (por ejemplo, Qwen2.5-0.5B o SmolLM2-1.7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no sigue instrucciones ni formato chat; hay que alimentarlo con texto sin formato para continuar.
- El recorte de vocabulario degrada notablemente idiomas distintos del checo y el inglés: en polaco el acierto de primera palabra cae del 35,9% al 17,8% y los caracteres ahorrados bajan de 1,27 a 0,51.
- Riesgo de alucinación y de continuaciones incoherentes propio de un modelo de 1B sin ajuste fino.
- Sesgos heredados de los datos de entrenamiento originales de Gemma 3, no evaluados en esta ficha.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y la política de usos prohibidos de Google; hay que revisar `LICENSE`, `NOTICE` y `PROHIBITED_USE_POLICY.md` antes de desplegarlo.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por la compañía.
- No se documentan la longitud de contexto ni los idiomas oficialmente soportados más allá de la cobertura del vocabulario recortado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-cs-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
