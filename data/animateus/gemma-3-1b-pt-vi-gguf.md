# Animateus/gemma-3-1b-pt-vi-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-vi-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. El cambio principal respecto al modelo original no es la cuantización en sí, sino un recorte drástico del vocabulario: de los 262.144 tokens del tokenizer original se conservan 32.295, seleccionados para cubrir el vietnamita. El resultado es un fichero de 0,72 GB frente a los 1,01 GB de la versión GGUF sin recortar del mismo autor.

El modelo está pensado para inferencia en dispositivo (on-device) dentro de TypeSeer, un sistema de sugerencias de texto, y se distribuye en un único fichero Q6_K cuantizado con importance matrix. No es una versión instruction-tuned: es un checkpoint base, por lo que debe usarse con texto plano para continuación, no con formato de chat.

La relevancia de esta ficha es acotada: se trata de una variante muy especializada, con cero descargas y cero likes en el momento de la consulta, orientada a un caso de uso concreto (autocompletado en vietnamita en local) y no a propósito general. El recorte de vocabulario degrada de forma medible el rendimiento en otros idiomas, incluido el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), según el modelo base `google/gemma-3-1b-pt` |
| Parámetros totales | 735.099.904 (dato real de safetensors del modelo base); el GGUF recortado reduce las filas de `token_embd` |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q6_K con importance matrix (único fichero publicado) |
| Idiomas soportados | Vietnamita (objetivo del recorte); otros idiomas funcionan pero con peor predicción |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo deriva directamente de `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 735 millones de parámetros. No se ha reentrenado ni ajustado: el autor indica explícitamente que "todo lo demás es igual: mismas capas, mismos pesos". El proceso aplicado fue: conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario y cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario es la innovación técnica central. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminaron el resto de filas de `token_embd` y las entradas correspondientes del tokenizer (y merges cuando aplica). Los ids de token se renumeran y los ids de tokens especiales se remapean. Dado que cerca de un tercio de los parámetros del modelo original corresponden a la tabla de embeddings, esta poda reduce el tamaño de forma sustancial. No se dispone de información sobre el dataset de preentrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto por continuación de texto plano (modelo base, sin instrucciones).
- Predicción de siguiente token optimizada para vietnamita: el 100,0 % de las líneas de test en vietnamita se tokenizan igual que con el vocabulario completo y el 97,5 % produce la misma sugerencia.
- Sugerencia de texto en local con latencia baja: 120 pulsaciones en 2,2 s, 0,3 s de CPU y 234 MB de pico de memoria.
- Manejo de otros idiomas a nivel de bytes: las palabras ausentes del vocabulario se deletrean con tokens más cortos o bytes, aunque la calidad cae.
- Soporte de tool calling / function calling: no disponible (es un checkpoint base, no instruction-tuned).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas por el recorte; el inglés baja al 19,3 % de líneas con la misma tokenización.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocompletado en vietnamita en dispositivo: es el caso para el que se creó. El modelo se integra en un teclado o editor y sugiere la continuación del texto que el usuario escribe, con un pico de 234 MB de memoria que permite ejecutarlo en móvil o portátil sin GPU.
- Sugerencia de siguiente palabra en aplicaciones de mensajería: con 0,3 s de CPU por cada 120 pulsaciones, encaja en un flujo interactivo donde la latencia percibida debe ser mínima.
- Procesamiento de texto vietnamita en entornos sin conectividad: al ser un GGUF ejecutable con llama.cpp, funciona offline en dispositivos de gama baja, útil para aplicaciones de campo o kioscos.
- Prototipado rápido de funciones de continuación de texto: sirve para validar una UX de autocompletado antes de invertir en un modelo mayor o en un servicio en la nube.
- Investigación sobre poda de vocabulario: el repositorio documenta el método y las métricas de degradación por idioma, lo que lo convierte en una referencia útil para estudiar el equilibrio entre tamaño de embeddings y cobertura lingüística.
- Filtrado y generación de texto auxiliar en vietnamita dentro de pipelines ligeros: por ejemplo, expansión de plantillas o normalización de texto donde no se requiere un modelo grande.

## Benchmarks y rendimiento

El autor publica métricas propias de su test de continuación de texto (longitud media, temperatura 0), comparando el modelo recortado con el GGUF completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para | Misma tokenización | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | sí | 100,0 % | 97,5 % | 1,87 → 1,87 | 59,1 % → 58,7 % |
| en | no | 19,3 % | 48,7 % | 2,26 → 2,14 | 55,3 % → 52,1 % |

Mediciones de rendimiento con 120 pulsaciones: el modelo completo tarda 2,0 s (0,6 s de CPU, 333 MB de pico) y el recortado 2,2 s (0,3 s de CPU, 234 MB de pico).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 0,72 GB; con overhead de llama.cpp, cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Cualquier GPU con al menos 1-2 GB de memoria libre puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`); compatible con endpoints según los tags del repositorio. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: 0,3 s de CPU y 234 MB de pico para 120 pulsaciones en el test del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-vi-GGUF | ~735 M (embeddings recortados) | no disponible | 32.295 tokens (vietnamita) | Gemma Terms of Use | GGUF, 0,72 GB |
| Animateus/gemma-3-1b-pt-GGUF | ~735 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF, 1,01 GB |
| google/gemma-3-1b-pt | ~735 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors (Hugging Face) |

La comparación con modelos de otros tamaños o familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no debe usarse con formato de chat ni con instrucciones; solo continuación de texto plano.
- El recorte de vocabulario degrada el rendimiento fuera del vietnamita: en inglés la tokenización coincide solo en el 19,3 % de las líneas y la sugerencia correcta baja al 48,7 %.
- Riesgo de alucinación inherente a un modelo base de 735 M de parámetros; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo preentrenado con web, es esperable que herede sesgos del corpus original.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es obligatorio revisar ambas antes de cualquier uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del modelo base.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por terceros.
- El autor no publica los scripts de recorte ("TypeSeer's own scripts"), lo que dificulta la reproducibilidad del proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-vi-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
