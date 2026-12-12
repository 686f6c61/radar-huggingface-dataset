# Animateus/gemma-4-E2B-sv-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-sv-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B`, redistribuida por el usuario Animateus para su uso con llama.cpp. No es una versión oficial de Google: se trata de una cuantización Q6_K con ponderación por importancia (imatrix) y, sobre todo, con el vocabulario drásticamente recortado para cubrir únicamente los tokens que necesitan el sueco y el inglés estadounidense. El objetivo declarado es alimentar las sugerencias de texto en dispositivo de la aplicación TypeSeer.

El modelo base cuenta con 2.781.187.875 parámetros (aproximadamente 2,78 mil millones), de los cuales cerca de la mitad corresponden a tablas de embeddings con una fila por token. El vocabulario original de Gemma 4 E2B es de 262.144 tokens; este repositorio conserva 84.337, lo que reduce el tamaño del fichero de 3,85 GB a 2,30 GB. La arquitectura, las capas y el resto de pesos permanecen inalterados respecto al checkpoint de Google.

Es relevante para desarrolladores que necesiten un modelo de autocompletado o continuación de texto de baja latencia en CPU, con una huella de memoria reducida y un vocabulario optimizado para dos idiomas concretos. Conviene subrayar que es un checkpoint *base*, no ajustado por instrucciones, y que los codificadores de audio y visión han sido eliminados en esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base sin ajuste por instrucciones |
| Parámetros totales | 2.781.187.875 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Sueco e inglés estadounidense (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, sujeta además a los términos y políticas de uso de Gemma de Google |
| Formato de pesos | GGUF (`gemma-4-E2B-sv-en.Q6_K.gguf`, 2,30 GB) |
| Vocabulario | 84.337 tokens (frente a 262.144 del modelo original) |
| SHA-256 | `9043d3d7b783c3e13e546b4f5a96e768cc27180cdd4f49d037d84550e942b511` |
| Codificadores multimodales | No incluidos (audio y visión eliminados) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de aproximadamente 2,78 mil millones de parámetros. Una particularidad estructural relevante es que cerca de la mitad de los parámetros residen en tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que hace que el tamaño del vocabulario tenga un impacto enorme en el peso total del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el checkpoint original.

El trabajo de este repositorio es puramente de conversión y poda de vocabulario, no de reentrenamiento. El proceso fue: conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario con scripts propios de TypeSeer y cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva todo token que aparece al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas restantes de las tablas de embeddings y las entradas y fusiones correspondientes del tokenizador, con renumeración de ids y remapeo de los ids de tokens especiales. Las capas y el resto de pesos no se modifican.

## Capacidades

- Generación y continuación de texto en modo *base*: el modelo predice el siguiente token a partir de texto plano, sin formato de chat.
- Autocompletado y sugerencias de escritura de baja latencia, que es el caso de uso para el que fue recortado.
- Manejo nativo de sueco e inglés estadounidense con el vocabulario completo conservado.
- Capacidad degradada pero funcional en otros idiomas: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma fiable en un modelo base.
- Modo *thinking*: no disponible; la model card no menciona etiquetas think.
- Visión y audio: no disponibles en esta conversión (codificadores eliminados).

## Casos de uso

- Autocompletado en dispositivo para teclados y editores: el modelo está pensado para generar continuaciones cortas de texto con latencia baja en CPU; las mediciones del autor indican 1,8 s para 120 pulsaciones con un pico de 251 MB de memoria.
- Sugerencias de escritura en sueco para aplicaciones de productividad: al conservar el 100 % de los tokens del test en sueco, mantiene el 92,7 % de las sugerencias idénticas al modelo completo.
- Sugerencias de escritura en inglés estadounidense: conserva el 97,6 % de la tokenización idéntica y el 72,1 % de sugerencias idénticas, con una pérdida mínima de caracteres ahorrados (2,36 a 2,37 por posición).
- Prototipado de modelos de lenguaje en hardware modesto: con 2,30 GB en Q6_K cabe en equipos con poca RAM y permite experimentar con llama.cpp sin GPU dedicada.
- Investigación sobre poda de vocabulario: el repositorio documenta con métricas concretas el impacto del recorte en distintos idiomas, lo que lo hace útil como referencia metodológica.
- Filtrado o clasificación ligera de texto en sueco e inglés: al ser un modelo base, puede usarse para puntuar continuaciones o calcular verosimilitudes en pipelines de procesamiento de texto.
- Integración en aplicaciones de escritorio o móviles con llama.cpp: el formato GGUF y el tamaño reducido facilitan el despliegue embebido sin dependencias de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de calidad de tokenización y de sugerencias, comparando el modelo recortado con el GGUF completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Sueco (sv) | Sí | 100,0 % | 92,7 % | 1,64 → 1,66 | 44,1 % → 44,1 % |
| Inglés (en) | Sí | 97,6 % | 72,1 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| Polaco (pl) | No | 0,0 % | 12,6 % | 1,75 → 0,37 | 40,4 % → 13,5 % |

Mediciones de latencia y memoria para 120 pulsaciones: modelo completo 2,3 s, 0,9 s de CPU y 373 MB de pico; modelo recortado 1,8 s, 0,5 s de CPU y 251 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 2,30 GB; en inferencia con llama.cpp el pico medido por el autor es de 251 MB adicionales sobre el modelo cargado en su escenario de prueba, por lo que un equipo con 4 GB de RAM libre es suficiente.
- GPU recomendadas: no se especifican; al ser un modelo de 2,78 mil millones de parámetros en Q6_K, cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutarlo con holgura, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y `llama-server`, compatible con endpoints), y por extensión cualquier frontend que consuma GGUF vía llama.cpp.
- Latencia y throughput: 1,8 s para 120 pulsaciones en el test del autor, con 0,5 s de CPU; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas del vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-sv-en-GGUF` (este) | 2,78 B | no disponible | Sueco e inglés (recortado) | Apache 2.0 + términos Gemma | GGUF Q6_K, 2,30 GB |
| `Animateus/gemma-4-E2B-GGUF` | 2,78 B | no disponible | Multilingüe completo (262.144 tokens) | Apache 2.0 + términos Gemma | GGUF, 3,85 GB |
| `google/gemma-4-E2B` | 2,78 B | no disponible | Multilingüe completo | Apache 2.0 + términos Gemma | safetensors (checkpoint original) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento frente a modelos de otros fabricantes. La diferencia clave entre las tres versiones es el tamaño del vocabulario y, en consecuencia, el tamaño del fichero y la calidad en idiomas distintos del sueco y el inglés.

## Limitaciones y advertencias

- Es un checkpoint *base*: no está ajustado por instrucciones y no debe usarse con formato de chat; hay que alimentarlo con texto plano para que continúe.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del sueco y el inglés: en polaco la primera palabra correcta cae del 40,4 % al 13,5 % y los caracteres ahorrados bajan de 1,75 a 0,37.
- Los codificadores de visión y audio han sido eliminados, por lo que el modelo no puede procesar imágenes ni audio.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada; al haberse entrenado con texto web (FineWeb y FineWeb-2) es previsible que herede sesgos de esas fuentes.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, los términos de uso de Gemma, la política de uso prohibido y la declaración de uso previsto de Google siguen aplicándose a los pesos.
- No es una versión oficial de Google y no está afiliada ni respaldada por la compañía; "Gemma" es una marca de Google LLC.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento en distintos entornos.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar ventanas largas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-sv-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
