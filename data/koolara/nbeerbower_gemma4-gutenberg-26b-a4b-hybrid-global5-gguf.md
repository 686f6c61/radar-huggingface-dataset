# koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF

## Resumen

`koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF` es una cuantización GGUF híbrida del modelo Gemma4-Gutenberg 26B-A4B, un fine-tune ORPO orientado a escritura creativa y ficción desarrollado por nbeerbower y fusionado sobre `google/gemma-4-26B-A4B-it` por zeroxjason200. La variante Hybrid-Global5 aplica el método de Sunny (repositorio `Sunny6938/boulesis-gemma4-moe-hybrid`) para empalmar byte a byte dos GGUFs del mismo modelo: mantiene todos los tensores densos (atención, FFN compartida, embedding y expertos globales) en Q8_0 y solo degrada los expertos enrutados de las 25 capas de ventana deslizante a la fuente Q4_K_M.

El modelo tiene 25.233.142.046 parámetros totales, arquitectura MoE con 30 bloques de atención (25 de ventana deslizante y 5 globales con atención completa) y una ventana de contexto de 64K con caché KV en f16. El archivo ocupa 17,69 GiB (frente a 25,02 GiB del Q8_0 completo, un ahorro de unos 7,3 GiB), lo que permite ejecutarlo con una caché MoE razonable en GPU de portátil con 8 GB de VRAM.

Es relevante porque demuestra una técnica de cuantización selectiva que preserva la calidad de prosa de los tensores densos mientras reduce drásticamente el peso de los expertos dispersos, con una velocidad medida de 49,6–50,5 tok/s en decodificación a 64K de contexto sobre una RTX 3070 Laptop de 8 GB. La licencia declarada en los metadatos del Hub es Apache 2.0, aunque la model card enlaza adicionalmente la licencia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gemma 4 26B-A4B): 30 bloques, 25 capas de atención de ventana deslizante y 5 capas globales de atención completa |
| Parametros totales | 25.233.142.046 (26B) |
| Parametros activos | 4B (según la nomenclatura A4B del modelo base; el detalle exacto de activación no se publica en la ficha) |
| Longitud de contexto | 64K (recomendado con caché KV en f16) |
| Tipos de cuantizacion | Esquema híbrido Q8Dense + Q4KMoE: Q8_0 en embedding, atención, FFN compartida, routers, normas y expertos enrutados de las 5 capas globales; Q4_K (gate_up) y Q5_0/Q8_0 mixto (down) en los expertos enrutados de las 25 capas de ventana deslizante; escalas F32 (392 tensores F32, 216 Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (metadatos del Hub); la model card enlaza además la licencia de Gemma 4 |
| Formato de pesos | GGUF v3 (llama.cpp), 658 tensores, alineación 32, 17.69 GiB (18.993.442.304 bytes), SHA-256 `f4242638e1be21e06d08425b20ec9fe74c054c49944189bec32633eb407fb11b` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE con 30 bloques de atención. Veinticinco de esos bloques usan atención de ventana deslizante y cinco (bloques 5, 11, 17, 23 y 29) usan atención completa global, lo que explica el nombre Global5. Los expertos enrutados de esas cinco capas globales se conservan en Q8_0 junto con toda la parte densa, mientras que los de las 25 capas de ventana deslizante provienen del archivo Q4_K_M. El empalme es byte a byte entre dos GGUFs del mismo modelo, sin recuantización adicional, y cada tensor se verificó por SHA-256 de sus primeros y últimos 64 KiB.

Sobre el base se aplicó el LoRA ORPO Gemma4-Gutenberg de nbeerbower, entrenado con Merlina sobre `schneewolflabs/Alembic-DPO` y orientado a escritura creativa y ficción. zeroxjason200 fusionó el LoRA en el modelo base y generó las fuentes Q8_0 y Q4_K_M, a partir de las cuales koolara construyó esta variante Hybrid-Global5. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el esquema exacto de alineación más allá del uso de ORPO. La metadata (tokenizador, plantilla de chat) se copia literalmente de la fuente Q8_0.

## Capacidades

- Generación de texto orientada a narración y publicación: el fine-tune ORPO está entrenado para escritura creativa, ficción y estilo Gutenberg.
- Conversación multi-turno con ventana de hasta 64K tokens, útil para mantener personajes, tramas y continuidad narrativa.
- Salida compatible con plantilla de chat de Gemma 4, por lo que funciona con el pipeline `text-generation` de texto a texto.
- Ejecución local en llama.cpp mediante GGUF v3 con 658 tensores y tokenizador y plantilla incluidos en la metadata.
- Soporte de tool calling y de agentes: no documentado en la información disponible para este fine-tune.
- Razonamiento, matemáticas y código: heredados del base Gemma 4 26B-A4B-it, sin evaluación específica publicada para este fine-tune.
- Capacidades multimodales (visión o audio): no documentadas; la pipeline declarada es solo de generación de texto.
- Idiomas: no disponibles en los metadatos.

## Casos de uso

- Generación de ficción larga y novelas: el modelo mantiene hasta 64K tokens de contexto con caché KV en f16, suficiente para capítulos completos o bibles de personajes sin perder coerencia, gracias al fine-tune ORPO sobre textos de Gutenberg.
- Asistencia a escritores en brainstorming y reescritura de escenas: el ajuste ORPO favorece prosa estilizada y diálogo natural, y la plantilla de chat conversacional permite iterar sobre borradores.
- Generación de contenido interactivo y ficción ramificada: la ventana larga permite conservar el estado de tramas y elecciones del usuario a lo largo de sesiones extensas.
- Despliegue local en portátil con GPU de 8 GB: los 17,69 GiB del GGUF permiten cargar el modelo con una caché MoE reducida en una RTX 3070 Laptop, útil para prototipos sin servidor en la nube.
- Escritura de guiones y material narrativo para videojuegos: la combinación de contexto largo y capacidad conversacional permite generar descripciones de misiones, diálogos de NPC y trasfondos coherentes con un documento de lore.
- Editor de estilo en pipelines de publicación: se puede integrar en un flujo llama.cpp para proponer continuaciones o variantes de párrafo manteniendo el registro literario del autor.
- Generación de resúmenes y corrección de continuidad sobre manuscritos extensos: los 64K de contexto cubren documentos de decenas de miles de palabras sin trocear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible referentes a MMLU, HumanEval, GSM8K u otros estándares. El único dato cuantitativo publicado es el rendimiento en inferencia: 49,6–50,5 tok/s en decodificación para generaciones de 512 tokens con 64K de contexto sobre una RTX 3070 Laptop de 8 GB.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 17,69 GiB; con caché MoE reducida (`--moe-cache-mib`) y caché KV f16 a 64K, la model card afirma que cabe en 8 GB de VRAM, aunque la mayor parte de los pesos se descarga a RAM del sistema.
- GPU recomendadas: RTX 3070 Laptop 8 GB fue la plataforma de medición (≈50 tok/s). GPUs con 24 GB o más (RTX 4090, A100, H100) pueden mantener más pesos en VRAM y aumentar el throughput, aunque no hay cifras publicadas para esas configuraciones.
- Comportamiento en GPU de consumo: sí cabe en GPUs de consumo de 8 GB con caché MoE reducida; en GPUs de 16–24 GB se puede cargar una fracción mayor de expertos en VRAM.
- Opciones de despliegue: llama.cpp en primer lugar (GGUF v3 con plantilla de chat incluida); el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia estándar; Ollama, vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: ~49,6–50,5 tok/s de decodificación a 64K de contexto en RTX 3070 Laptop 8 GB, según medición del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| koolara Hybrid-Global5 (este) | 26B (25,23 mil millones) | 64K | GGUF 17,69 GiB | Apache 2.0 (metadatos) | Q8Dense + Q4KMoE, ~50 tok/s en 8 GB |
| zeroxjason200 Q8_0 fuente | 26B | 64K | GGUF 25,02 GiB | Apache 2.0 | Máxima precisión densa y de expertos, requiere más memoria |
| zeroxjason200 Q4_K_M fuente | 26B | 64K | GGUF 15,64 GiB | Apache 2.0 | Menor huella, menor precisión en capas densas |
| Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF | 26B | 64K (no confirmado en la ficha) | GGUF híbrido | no disponible | Implementación de referencia del método Hybrid-Global5 sobre otro base |

## Limitaciones y advertencias

- Es un fine-tune de escritura creativa (ORPO): puede tener un estilo muy marcado y no está optimizado para tareas técnicas, de código o de razonamiento formal.
- Al sustituir los expertos enrutados de las 25 capas de ventana deslizante por cuantización Q4_K/Q5_0/Q8_0, puede degradar ligeramente la coherencia en tareas que dependan fuertemente de esos expertos, aunque no hay benchmarks que lo cuantifiquen.
- No se han publicado evaluaciones de sesgos, alucinación ni seguridad para este modelo.
- El contexto de 64K necesita caché KV en f16; cuantizar la caché no está recomendado en la información disponible y reduciría la calidad.
- La licencia Apache 2.0 aparece en los metadatos del Hub, pero la model card enlaza además la licencia de Gemma 4; conviene revisar ambas antes de uso comercial y cumplir los términos de atribución de Sunny, nbeerbower, zeroxjason200 y Google DeepMind.
- Es un trabajo independiente y no oficial: no cuenta con soporte de Google ni de Sunny.
- Los idiomas soportados no están documentados; el fine-tune está entrenado sobre textos de Gutenberg, mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koolara/nbeerbower_Gemma4-Gutenberg-26B-A4B-Hybrid-Global5-GGUF
- Modelo base cuantizado: https://huggingface.co/zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B
- Fuentes GGUF de zeroxjason200 (Q8_0 y Q4_K_M): https://huggingface.co/zeroxjason200/nbeerbower_Gemma4-Gutenberg-26B-A4B-GGUF
- LoRA original de nbeerbower: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-26B-A4B-lora
- Hermano Gemma4-Gutenberg-31B: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-31B
- Repositorio del método Hybrid-Global5 (Sunny): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil Hugging Face de Sunny: https://huggingface.co/Sunny6938
- Híbrido de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Licencia de Gemma 4 enlazada en la model card: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset mencionado del entrenamiento ORPO: `schneewolflabs/Alembic-DPO` (sin URL directa en la información disponible)
