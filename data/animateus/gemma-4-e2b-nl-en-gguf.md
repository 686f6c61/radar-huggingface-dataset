# Animateus/gemma-4-E2B-nl-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-nl-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus y orientada a inferencia en dispositivo con llama.cpp. No es una versión oficial de Google: se trata de una redistribución comunitaria de los pesos de Gemma 4 E2B con el vocabulario recortado específicamente para neerlandés e inglés estadounidense, pensada para el motor de sugerencias de texto TypeSeer.

El cambio principal respecto al modelo original es la poda del vocabulario: de los 262.144 tokens del tokenizador de Gemma 4 E2B se conservan 87.353, eliminando las filas correspondientes de `token_embd` y `per_layer_token_embd` y remapeando los identificadores. Esto reduce el tamaño del fichero de 3,85 GB a 2,33 GB en cuantización Q6_K, algo relevante porque aproximadamente la mitad de los parámetros del modelo son tablas de embeddings con una fila por token.

El modelo resuelve un problema muy concreto: autocompletado y continuación de texto de baja latencia en local para dos idiomas, con una huella de memoria reducida. Es relevante para desarrolladores que necesiten un modelo de 2.800 millones de parámetros ejecutable en CPU o GPU modesta, pero no es un modelo generalista: al ser un checkpoint base (sin ajuste por instrucciones) y con el vocabulario recortado, su uso fuera de neerlandés e inglés se degrada de forma medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, checkpoint base) |
| Parametros totales | 2.812.843.811 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); el repo solo distribuye Q6_K |
| Idiomas soportados | Neerlandes e ingles estadounidense (vocabulario recortado para estos dos); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, un transformer decoder-only de 2.812.843.811 parámetros según los safetensors del checkpoint original. La model card indica que aproximadamente la mitad de los parámetros corresponden a tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que explica el impacto desproporcionado del recorte de vocabulario en el tamaño final. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el checkpoint es explícitamente base, no ajustado por instrucciones.

El proceso de conversión partió del checkpoint en bf16 mediante `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguido de un recorte del vocabulario con scripts propios de TypeSeer y una cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva todo token que aparezca al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan las filas restantes de las tablas de embeddings y las entradas y fusiones correspondientes del tokenizador, con renumeración de identificadores y remapeo de tokens especiales. Las capas y el resto de pesos quedan intactos. Los codificadores de audio y visión no están incluidos.

## Capacidades

- Generación de texto y continuación de texto sin formato de chat: es un checkpoint base, se le pasa texto crudo para que lo continúe.
- Autocompletado y sugerencia de texto de baja latencia en local, el caso de uso para el que fue recortado.
- Procesamiento de neerlandés e inglés estadounidense con vocabulario nativo completo para ambos.
- Manejo degradado de otros idiomas: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con peor predicción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint base no está ajustado para ello.
- Capacidades de visión y audio: no incluidas en esta conversión (los codificadores fueron descartados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado en dispositivo para neerlandés e inglés: el escenario de diseño. El modelo consume 254 MB de pico de memoria y 0,5 s de CPU en una prueba de 120 pulsaciones, lo que permite integrarlo en aplicaciones de escritorio o móviles sin backend.
- Sugerencia de siguiente palabra en editores de texto: con una tasa de acierto de primera palabra del 52,4 % en neerlandés y 55,9 % en inglés en la prueba de continuación de TypeSeer, es adecuado para sugerencias inline no intrusivas.
- Teclados predictivos y barras de sugerencias en sistemas con recursos limitados: el fichero de 2,33 GB y la cuantización Q6_K permiten ejecución en CPU sin GPU dedicada.
- Prototipado de funciones de escritura asistida en neerlandés: al conservar el 100 % de los tokens en neerlandés, es la opción preferente frente a la versión completa cuando el objetivo es reducir memoria y latencia.
- Filtrado y generación de texto en pipelines de datos en inglés y neerlandés: útil para tareas de continuación simple donde no se requiere seguir instrucciones.
- Evaluación comparativa de recortes de vocabulario: sirve como referencia para medir el impacto del truncado de vocabulario en calidad por idioma antes de adoptar una estrategia similar.
- Inferencia embebida con llama.cpp en entornos sin GPU: el binario `llama-cli` con `-hf` permite desplegarlo directamente desde Hugging Face sin conversión adicional.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | sí | 100,0 % | 94,7 % | 2,14 → 2,15 | 52,3 % → 52,4 % |
| en | sí | 97,6 % | 72,4 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 15,6 % | 1,75 → 0,62 | 40,4 % → 20,3 % |

Medición de latencia y memoria en 120 pulsaciones: versión completa 2,4 s, 0,9 s de CPU y 373 MB de pico; versión recortada 2,0 s, 0,5 s de CPU y 254 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q6_K ocupa 2,33 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) más el espacio de contexto.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con 4 GB o más de memoria podría alojarlo, pero no se confirma en la documentación.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 4-8 GB de VRAM, aunque no se especifica.
- Despliegue: llama.cpp (probado con build b11115 para la conversión); el autor documenta `llama-cli -hf Animateus/gemma-4-E2B-nl-en-GGUF:Q6_K`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 120 pulsaciones en 2,0 s con 0,5 s de CPU y 254 MB de pico en la prueba del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-nl-en-GGUF | 2,81 B | no disponible | nl, en (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E2B-GGUF | 2,81 B | no disponible | multilingüe (vocabulario completo) | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E2B | 2,81 B | no disponible | multilingüe | Apache 2.0 + restricciones Gemma | safetensors |

La diferencia entre las tres variantes es el vocabulario y el formato: la versión de este repositorio pesa 2,33 GB frente a 3,85 GB de la versión GGUF completa, a costa de perder cobertura en idiomas distintos del neerlandés y el inglés. No se dispone de datos de benchmarks frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga órdenes; hay que alimentarlo con texto crudo para continuar.
- El recorte de vocabulario degrada seriamente idiomas no contemplados: en polaco la tasa de primera palabra correcta cae del 40,4 % al 20,3 % y los caracteres ahorrados de 1,75 a 0,62.
- En inglés, aunque se conserva el 97,6 % de los tokens, la coincidencia de sugerencia baja al 72,4 %, lo que indica pérdida de calidad medible frente al modelo completo.
- Sin codificadores de visión ni audio: no admite entradas multimodales.
- Riesgo de alucinación inherente a un modelo base de 2,8 B; no se documentan evaluaciones de sesgo ni de robustez.
- La licencia Apache 2.0 no exime de las restricciones adicionales de Google para la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicándose a estos pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no procede de Google; conviene verificar el SHA-256 del fichero antes de usarlo en producción.
- No se especifica la longitud de contexto soportada ni el comportamiento con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-nl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
