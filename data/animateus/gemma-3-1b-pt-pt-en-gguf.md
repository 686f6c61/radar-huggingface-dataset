# Animateus/gemma-3-1b-pt-pt-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pt-en-GGUF` es una cuantización GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es una versión oficial de Google: se trata de una conversión a llama.cpp con una modificación sustancial de la tabla de embeddings y del tokenizador, recortada para conservar únicamente los tokens que aparecen con frecuencia en portugués y en inglés estadounidense. El objetivo declarado es servir de motor de sugerencias de texto en dispositivo para el producto TypeSeer.

El modelo conserva la arquitectura y los pesos del Gemma 3 de 1B parámetros, pero reduce el vocabulario de 262.144 tokens a 95.905, lo que rebaja el tamaño del fichero de 1,01 GB a 0,80 GB y acelera la inferencia en CPU. Es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse para continuación de texto y no para diálogo formateado.

Su relevancia es acotada: interesa a quien necesite un modelo de lenguaje muy pequeño, con huella de memoria reducida y buen rendimiento en portugués e inglés, ejecutable en CPU sin GPU. Para cualquier otro idioma el recorte del vocabulario degrada notablemente la calidad, como reconocen las propias mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos convertidos a GGUF |
| Parametros totales | 808.378.624 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (único fichero publicado) |
| Idiomas soportados | Portugués y inglés estadounidense (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 con 808 millones de parámetros y un vocabulario original de 262.144 tokens. Aproximadamente un tercio de los parámetros corresponde a la tabla de embeddings `token_embd`. El checkpoint es base, es decir, preentrenado sin ajuste por instrucciones ni preferencias (no hay RLHF ni DPO documentados en la información disponible).

La modificación introducida por Animateus consiste en recortar el vocabulario a 95.905 tokens: se conservan los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos según el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas y merges del tokenizador, renumberedo los ids y remapeando los ids especiales. El resto de capas y pesos no se modifica. El flujo fue: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte con scripts propios de TypeSeer y cuantización a Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generación y continuación de texto sin formato de chat (modelo base).
- Predicción de siguiente token optimizada para portugués e inglés estadounidense.
- Soporte de otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multimodales, de audio ni de visión en esta conversión (solo texto).
- Sin modo "thinking" ni etiquetas think.
- Ejecución en CPU con llama.cpp, orientada a inferencia en dispositivo.

## Casos de uso

- Sugerencias de texto en teclado móvil o escritorio: el modelo está pensado para TypeSeer y predice continuaciones cortas con latencia baja (1,1 s para 120 pulsaciones en CPU, con 257 MB de pico de memoria), lo que encaja en autocompletado en tiempo real.
- Autocompletado en editores de texto para portugués e inglés: la conservación del 95,2 % de sugerencias idénticas en portugués y el 76,3 % en inglés respecto al modelo completo permite sustituir el checkpoint íntegro ahorrando 0,21 GB de disco.
- Aplicaciones de escritorio con recursos limitados: al caber en 0,80 GB y ejecutarse en CPU, puede integrarse en utilidades locales sin GPU.
- Prototipado rápido de modelos de lenguaje pequeños: sirve para validar pipelines de llama.cpp y medir latencia antes de escalar a modelos mayores.
- Generación de texto en portugués para herramientas de productividad: redacción asistida de frases cortas y corrección de continuaciones en portugués brasileño o europeo.
- Filtrado y clasificación ligera de texto en inglés: al ser un modelo base, puede usarse para puntuar continuaciones o completar plantillas en tareas de bajo coste computacional.
- Investigación sobre recorte de vocabulario: el propio repositorio documenta métricas de comparación (tokens idénticos, sugerencias idénticas, caracteres ahorrados) que sirven como referencia para estudiar el impacto del pruning de embeddings.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a `Animateus/gemma-3-1b-pt-GGUF` (modelo completo), no benchmarks estándar como MMLU o HumanEval. Se reproducen a continuación:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| pt | sí | 100,0 % | 95,2 % | 1,47 → 1,49 | 37,5 % → 38,0 % |
| en | sí | 97,6 % | 76,3 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 11,5 % | 1,27 → 0,21 | 35,9 % → 8,6 % |

Mediciones de latencia para 120 pulsaciones: modelo completo 1,5 s y 0,6 s de CPU con 335 MB de pico; modelo recortado 1,1 s y 0,3 s de CPU con 257 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,80 GB y el pico de memoria medido en CPU es de 257 MB durante la prueba de continuación.
- GPU recomendadas: no aplica; el autor lo orienta a CPU. Cualquier GPU con al menos 1 GB de memoria libre podría cargarlo mediante llama.cpp con offload, aunque no se documenta.
- Cabe en GPU de consumo: sí, en cualquier GPU con 1 GB o más de VRAM, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y el flag `-hf`); compatible con endpoints según los tags del repositorio.
- Latencia y throughput estimados: 1,1 s para 120 pulsaciones con 0,3 s de CPU en el entorno de prueba del autor; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pt-en-GGUF | 808 M | no disponible | 95.905 tokens | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 808 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 808 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

No se dispone de datos de benchmarks estándar para comparar el rendimiento frente a alternativas de otros autores; la única comparación documentada es la del propio autor frente a su versión sin recortar, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas.
- El recorte del vocabulario degrada gravemente idiomas distintos del portugués y el inglés: en polaco la tasa de sugerencias idénticas cae al 11,5 % y los caracteres ahorrados bajan de 1,27 a 0,21.
- Incluso en inglés, la coincidencia de sugerencias con el modelo completo es del 76,3 %, lo que implica divergencias frecuentes en la continuación generada.
- Riesgo de alucinación inherente a un modelo de 1B parámetros preentrenado; no se documentan mitigaciones.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo entrenado con texto web, es probable que herede sesgos de esos datos.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial requiere cumplir esas condiciones y no está afiliado a Google.
- Longitud de contexto no documentada en la información disponible; no debe asumirse una ventana concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- El autor declara que no es una release oficial de Google y que "Gemma" es una marca de Google LLC.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pt-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
