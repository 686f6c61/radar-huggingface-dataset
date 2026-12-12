# Animateus/gemma-3-1b-pt-pl-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-en-GGUF` es una conversión comunitaria a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del checkpoint original con el vocabulario recortado para conservar únicamente los tokens utilizados en polaco e inglés (británico y americano). El objetivo declarado es el despliegue en dispositivo (on-device) para sugerencias de texto en la aplicación TypeSeer.

La modificación principal afecta a la tabla de embeddings (`token_embd`), que en el modelo original contiene 262.144 entradas y representa aproximadamente un tercio de los parámetros totales. La versión recortada conserva 100.143 tokens, lo que reduce el tamaño del archivo de 1,01 GB a 0,81 GB en cuantización Q6_K. El resto de la arquitectura y los pesos permanecen sin cambios.

El modelo es relevante para quienes necesitan un modelo de lenguaje muy pequeño (813 millones de parámetros reales en safetensors) ejecutable en CPU con llama.cpp y con un consumo de memoria contenido, a costa de perder cobertura léxica en idiomas distintos del polaco y el inglés. Es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse para continuación de texto y no para diálogo formateado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 813.260.800 (safetensors); ~1B nominales en la familia Gemma 3 1B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Polaco e ingles (vocabulario recortado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google. Esta ficha no dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el checkpoint base; esa información corresponde a la model card oficial de Google, no incluida en la información proporcionada.

La modificación realizada por Animateus consiste en el recorte del vocabulario: se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizador (y merges cuando existen), renumerando los ids de token y remapeando los ids especiales. El proceso se realizó con scripts propios de TypeSeer, partiendo de una conversión a bf16 con `convert_hf_to_gguf.py` (build b11115) y aplicando después la cuantización Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Las capas y los pesos restantes no se modifican.

## Capacidades

- Generación de texto por continuación: al ser un checkpoint base, está pensado para completar texto plano, no para seguir instrucciones en formato chat.
- Sugerencia de texto en dispositivo: el caso de uso declarado es la continuación de texto en TypeSeer, con mediciones de caracteres ahorrados por posición.
- Cobertura léxica optimizada para polaco e inglés (británico y americano).
- Funcionamiento en otros idiomas con calidad degradada: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Sugerencias de texto en aplicaciones de escritura: el modelo está diseñado para predecir la continuación de una línea de texto en TypeSeer, con un consumo medido de 256 MB de pico y 0,4 s de CPU para 120 pulsaciones, lo que lo hace apto para ejecución local en escritorio.
- Autocompletado en editores para usuarios polacos e ingleses: al conservar el 100 % de los tokens de estos idiomas en las pruebas, mantiene la segmentación original y ofrece sugerencias con una tasa de acierto de la primera palabra del 35,8 % (pl) y 55,2 % (en).
- Prototipado rápido de generación de texto en CPU: con 0,81 GB en Q6_K, cabe en máquinas sin GPU y permite experimentar con un modelo Gemma 3 sin depender de infraestructura de aceleración.
- Filtrado y clasificación de texto ligero en pipelines locales: la baja huella de memoria permite integrarlo en herramientas de línea de comandos o scripts que necesiten continuar o completar cadenas.
- Aplicaciones de escritura asistida con requisitos de privacidad: al ejecutarse en dispositivo mediante llama.cpp, el texto del usuario no necesita salir del equipo.
- Evaluación comparativa de recorte de vocabulario: sirve como referencia para estudiar el impacto del recorte léxico en la calidad de predicción entre idiomas cubiertos y no cubiertos (los datos de alemán muestran una caída del 50,4 % al 35,8 % en acierto de primera palabra).

## Benchmarks y rendimiento

La model card incluye mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) comparando con `Animateus/gemma-3-1b-pt-GGUF` completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0 % | 93,0 % | 1,27 → 1,26 | 35,9 % → 35,8 % |
| en | si | 100,0 % | 76,7 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| de | no | 0,0 % | 25,5 % | 1,82 → 1,12 | 50,4 % → 35,8 % |

Mediciones de ejecución para 120 pulsaciones: versión completa 1,9 s, 0,6 s de CPU, 335 MB de pico; versión recortada 1,6 s, 0,4 s de CPU, 256 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q6_K ocupa 0,81 GB y el pico de memoria medido en CPU es de 256 MB.
- GPU recomendadas: no se especifican; al ser un modelo de 1B en GGUF, puede ejecutarse en cualquier GPU consumer con suficiente memoria libre, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también en Raspberry Pi y equipos similares por el bajo consumo medido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión Ollama u otros frontends compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 1,6 s para 120 pulsaciones en la prueba de TypeSeer (0,4 s de CPU), sin datos de tokens por segundo publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pl-en-GGUF | 813 M (safetensors) | no disponible | pl, en (vocabulario recortado) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~1B | no disponible | multilingue (vocabulario completo) | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | ~1B | no disponible | multilingue | Gemma Terms of Use | safetensors |

La diferencia principal frente al checkpoint completo es el tamaño (0,81 GB frente a 1,01 GB) y la cobertura léxica, con una degradación medible en idiomas no cubiertos. No se dispone de datos de benchmarks estándar para establecer comparaciones de rendimiento con otras familias de modelos.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones directas; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del polaco y el inglés; en alemán, el acierto de la primera palabra cae del 50,4 % al 35,8 % y la coincidencia de tokens es del 0 %.
- Riesgo de alucinación inherente a un modelo de 1B parámetros sin ajuste por instrucciones; no se han publicado evaluaciones de sesgo en la información disponible.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy de la sección 3.2; es obligatorio revisar los términos antes de cualquier uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se documentan la longitud de contexto ni los idiomas oficiales del modelo base en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
