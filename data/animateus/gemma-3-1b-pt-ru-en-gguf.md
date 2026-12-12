# Animateus/gemma-3-1b-pt-ru-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-ru-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del modelo original con un cambio estructural importante: el vocabulario ha sido recortado para conservar únicamente los tokens relevantes para ruso e inglés americano, eliminando el resto de las 262.144 entradas del vocabulario original. El resultado es un archivo de 0,80 GB frente a los 1,01 GB de la conversión GGUF completa.

El modelo está pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, un caso de uso de autocompletado de baja latencia donde el tamaño del vocabulario impacta directamente en el consumo de memoria y en la velocidad de decodificación. Al tratarse de un checkpoint base (no ajustado con instrucciones), está diseñado para continuar texto sin formato, no para seguir instrucciones conversacionales.

Es relevante como ejemplo de técnica de poda de vocabulario aplicada a un modelo pequeño: demuestra que es posible reducir el tamaño del archivo y el coste de inferencia manteniendo prácticamente intacto el rendimiento en los idiomas objetivo, a costa de degradar notablemente el rendimiento en idiomas no contemplados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), según modelo base |
| Parametros totales | 806.565.376 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); único archivo publicado |
| Idiomas soportados | Ruso e inglés americano (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-3-1b-pt` es un transformer decoder-only de la familia Gemma 3 de Google, con aproximadamente 806 millones de parámetros. Este repositorio no entrena el modelo: parte del checkpoint base, lo convierte a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorta el vocabulario y lo cuantiza a Q6_K usando la misma importance matrix que la conversión GGUF completa de Animateus.

La innovación técnica principal es la poda del vocabulario. El vocabulario original tiene 262.144 tokens, y cerca de un tercio de los parámetros del modelo corresponden a la matriz de embeddings. Este archivo conserva 94.331 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizador (y merges), con renumeración de ids y remapeo de tokens especiales. El resto de capas y pesos permanece inalterado. Los scripts de recorte son propios de TypeSeer.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin ajuste por instrucciones).
- Autocompletado y sugerencia de texto en ruso e inglés americano, caso de uso principal declarado.
- Predicción de siguiente token con latencia baja en CPU, adecuada para teclados y editores.
- Manejo de texto en otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- No soporta de forma nativa tool calling, function calling ni razonamiento multi-paso, al ser un checkpoint base.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas al ruso y al inglés americano en condiciones óptimas.

## Casos de uso

- Autocompletado en teclados móviles y de escritorio: el modelo predice continuaciones de texto con un consumo de memoria de 257 MB de pico y 0,3 s de CPU por cada 120 pulsaciones, lo que lo hace viable en dispositivo sin GPU.
- Sugerencias de texto en editores y procesadores de texto para usuarios rusohablantes o angloparlantes: la poda mantiene el 95,2 % de sugerencias idénticas en ruso y el 76,1 % en inglés respecto a la versión completa.
- Corrección y expansión de frases cortas en aplicaciones de mensajería: el modelo continúa secuencias de texto sin necesidad de plantilla de chat.
- Prototipado rápido de funciones de generación de texto en local con llama.cpp, sin depender de servicios en la nube.
- Filtrado o clasificación ligera de texto en pipelines embebidos donde el tamaño del binario es crítico (0,80 GB frente a 1,01 GB).
- Investigación sobre poda de vocabulario y su impacto en el rendimiento multilingüe, usando las métricas comparativas publicadas por el autor.
- Generación de texto en entornos con restricciones de memoria (dispositivos de gama baja, contenedores pequeños) donde un modelo de 1B cuantizado a Q6_K es el límite superior asumible.

## Benchmarks y rendimiento

El autor publica métricas propias de su prueba de continuación de texto (longitud media, temperatura 0), comparando la versión recortada con la conversión GGUF completa:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| ru | sí | 100,0 % | 95,2 % | 1,35 → 1,35 | 36,2 % → 35,9 % |
| en | sí | 97,6 % | 76,1 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 12,1 % | 1,27 → 0,24 | 35,9 % → 9,2 % |

Mediciones de latencia y memoria para 120 pulsaciones: versión completa 1,3 s, 0,6 s de CPU, 335 MB de pico; versión recortada 1,0 s, 0,3 s de CPU, 257 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 0,80 GB; en CPU el pico medido es de 257 MB durante la prueba de continuación de 120 pulsaciones.
- GPU recomendadas: no se especifican; el caso de uso declarado es inferencia en CPU en dispositivo.
- Cabe en cualquier GPU consumer con al menos 1-2 GB de memoria libre, aunque el diseño apunta a ejecución en CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por compatibilidad de formato GGUF, otros runners basados en llama.cpp como Ollama.
- Latencia y throughput: 1,0 s de pared y 0,3 s de CPU para 120 pulsaciones en la prueba del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-ru-en-GGUF | 806,6 M (vocabulario recortado a 94.331 tokens) | no disponible | ru, en (otros degradados) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 806,6 M (vocabulario completo, 262.144 tokens) | no disponible | multilingüe | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 806,6 M | no disponible | multilingüe | Gemma Terms of Use | safetensors |

La diferencia clave frente a las otras dos variantes es el tamaño del archivo (0,80 GB frente a 1,01 GB) y el rendimiento en idiomas no contemplados, que cae de forma acusada (en polaco, la primera palabra correcta baja del 35,9 % al 9,2 %).

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del ruso y el inglés americano; el propio autor documenta la caída en polaco.
- Riesgo de alucinación inherente a un modelo de 1B sin ajuste fino; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre texto web (FineWeb, FineWeb-2) es probable que herede sesgos de esas fuentes.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está permitido bajo esas condiciones, pero deben revisarse antes de producción.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- Longitud de contexto no documentada en la información proporcionada; conviene verificar la del modelo base antes de usarlo con secuencias largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-ru-en-GGUF
- Conversión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
