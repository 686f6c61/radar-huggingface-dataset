# koolara/Kerberos-26B-A4B-Hybrid-Global5-GGUF

## Resumen

Kerberos-26B-A4B-Hybrid-Global5-GGUF es una cuantización GGUF híbrida del modelo Kerberos-26B-A4B de Naphula, un modelo de arquitectura MoE derivado de Gemma 4 26B-A4B con 25.971.339.550 parámetros totales y aproximadamente 4B activos por token (según el sufijo A4B). El autor de esta cuantización es koolara, que aplica el método Hybrid-Global5 desarrollado por Sunny para mezclar precisión por capas: mantiene en Q6_K/Q8_0 todos los tensores críticos para la calidad y degrada únicamente los expertos enrutados de las 25 capas de atención de ventana deslizante a 4 bits (IQ4_XS/IQ4_NL).

El resultado es un único fichero GGUF v3 de 15,28 GiB (16.404.454.688 bytes), pensado para llama.cpp, que conserva un contexto entrenado de 262.144 tokens (64K verificados en pruebas del autor) y soporta entrada image-text-to-text gracias a un proyector mmproj opcional de Gemma 4.

Su relevancia radica en que permite ejecutar un MoE multimodal de ~26B en GPUs de consumo o incluso portátiles con 8 GB de VRAM, con una tasa de decodificación declarada de 55-60 tok/s en pruebas a 64K, sin una segunda pasada de cuantización que introduzca pérdida generacional. Está orientado a roleplay, ficción creativa, terror y conversación de bajo rechazo, e incluye etiquetas de contenido para adultos (not-for-all-audiences).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Gemma 4 26B-A4B) con mezcla de atención: 25 capas de ventana deslizante + 5 capas globales de atención completa (`blk.5, 11, 17, 23, 29`), head de salida no atado (`untied-lm_head`) |
| Parametros totales | 25.971.339.550 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos) |
| Longitud de contexto | 262.144 tokens (entrenado); 64K verificados en pruebas del autor |
| Tipos de cuantizacion | Mezcla híbrida: Q6_K, Q8_0, IQ4_XS, IQ4_NL y F32 (escalas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF v3, 659 tensores, alineación 32 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Gemma 4 26B-A4B con atención híbrida: 25 capas usan ventana deslizante y 5 capas (`blk.5, 11, 17, 23, 29`) usan atención global completa con `V=K`. El head de salida es independiente del embedding (`untied-lm_head`), y el modelo mantiene routers, normas y biases en F32. Esta cuantización no reentrena nada: es un empalme byte a byte de dos GGUFs de los mismos pesos de Kerberos, por lo que no hay pérdida generacional por una segunda cuantización.

El proceso es el siguiente: se toman 609 tensores (5,66 GiB) del `Q6_K` de mradermacher para embeddings, head no atado, las 30 capas de atención, FFN compartido, routers, normas y escalas, además de los expertos enrutados de las 5 capas globales; y 50 tensores (9,60 GiB) del `i1-IQ4_XS` de mradermacher para los expertos enrutados de las 25 capas de ventana deslizante (`ffn_gate_up_exps` en IQ4_XS, `ffn_down_exps` en IQ4_NL). La mezcla final de precisión es Q6_K 182, Q8_0 35 y F32 392 tensores.

El modelo base Kerberos-26B-A4B es un merge `moe_karcher` realizado con mergekit-exp por Naphula a partir de cuatro fine-tunes descensurados de Gemma 4 26B-A4B: Gemory-26B-A4B-SOMPOA, Literotica-Writer-26B-A4B-SOMPOA, G4-MeroMero-26B-A4B-it-uncensored-heretic y Dark-Scarlett-v1.0-26B-A4B-Uncensored. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y escritura creativa: roleplay de personajes, ficción oscura, terror, narrativa e historias largas.
- Conversación multi-turno con plantilla de chat canónica de Gemma 4 incluida en los metadatos.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector mmproj Q8_0 opcional de Gemma 4.
- Modo conversacional de bajo rechazo (`low-refusal`, `uncensored`), orientado a contenido sensible y para adultos.
- Contexto largo: ventana entrenada de 262.144 tokens y 64K verificados en pruebas del autor.
- Precisa una comprobación adicional: el autor no documenta explícitamente soporte de tool calling, function calling, agentes o razonamiento en modo think, por lo que no se puede afirmar su disponibilidad.

## Casos de uso

- Roleplay de personajes en producción: el modelo está afinado para mantener personajes consistentes en conversaciones multi-turno, y su ventana de 64K verificados permite conservar horas de diálogo y fichas de personaje sin truncar.
- Generación de ficción y relatos largos: los cuatro fine-tunes de origen (Gemory, Literotica-Writer, MeroMero y Dark-Scarlett) están especializados en escritura creativa, terror y narrativa para adultos, lo que lo hace adecuado para herramientas de escritura asistida de ficción oscura.
- Chat conversacional sin censura: su condición de low-refusal permite usarlo en asistentes de conversación donde los filtros estándar bloquean temáticas de terror, violencia narrativa o contenido erótico.
- Análisis de imágenes acompañado de narración: con el mmproj Q8_0 de Gemma 4 puede describir imágenes y generar texto narrativo a partir de ellas, útil en herramientas de storyboarding o generación de descripciones creativas.
- Despliegue local en portátiles con 8 GB de VRAM: el autor declara que cabe cómodamente en GPUs de portátil de 8 GB, lo que permite prototipar y usar el modelo en entornos sin GPU de datacenter mediante llama.cpp.
- Evaluación de técnicas de cuantización híbrida: el fichero sirve como caso de estudio reproducible del método Hybrid-Global5 de Sunny, útil para investigadores que comparan pérdida de calidad entre cuantizaciones homogéneas y mezcladas por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una tasa de decodificación de aproximadamente 55-60 tok/s en sus pruebas a 64K de contexto, sin especificar hardware ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 15,28 GiB en disco; con KV cache en f16 y contexto de 64K el autor lo describe como cómodo en GPUs de portátil de 8 GB, lo que implica uso de offloading parcial o ventanas de contexto reducidas; para contexto completo de 262K se requiere sustancialmente más memoria.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo menciona GPUs de portátil de 8 GB.
- Cabe en GPU de consumo: sí, según el autor, en portátiles con 8 GB de VRAM (con las matizaciones de contexto anteriores).
- Opciones de despliegue: llama.cpp (el fichero es GGUF v3 y la etiqueta es `llama.cpp`); con compatible con endpoints del Hub. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 55-60 tok/s en decodificación según las pruebas del autor a 64K, sin hardware especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| koolara/Kerberos-26B-A4B-Hybrid-Global5-GGUF | 25,97B totales (A4B activos) | 262.144 entrenados, 64K verificados | apache-2.0 | GGUF 15,28 GiB, llama.cpp | Mezcla híbrida Q6/Q8/IQ4, multimodal con mmproj opcional |
| Naphula/Kerberos-26B-A4B | 25,97B totales | no disponible | no disponible | safetensors (base) | Modelo original del que se cuantiza este fichero |
| mradermacher/Kerberos-26B-A4B-GGUF (Q6_K) | 25,97B totales | no disponible | no disponible | GGUF Q6_K | Fuente de alta precisión de este empalme; mayor tamaño |
| Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF | 26B clase A4B | no disponible | no disponible | GGUF híbrido | Referencia preconstruida del mismo método Hybrid-Global5 |

## Limitaciones y advertencias

- Contenido sensible: el modelo base advierte de contenido violento y erótico gráfico; está etiquetado como `not-for-all-audiences` y `nsfw`, por lo que no es apto para productos orientados a público general sin filtrado adicional.
- Sesgos: al ser un merge de cuatro fine-tunes descensurados, es probable que herede sesgos de sus fuentes y una tendencia a evitar rechazos que puede producir respuestas problemáticas; no se documentan análisis de sesgo.
- Alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimar su tasa de alucinación; en contextos de ficción y roleplay el riesgo de inventar hechos es relevante si se usa para tareas factuales.
- Idiomas: los idiomas soportados no están documentados; no hay garantía de rendimiento multilingüe más allá de lo heredado de Gemma 4.
- Licencia: el campo del Hub indica apache-2.0, pero la model card enlaza a la licencia de Gemma 4 (`license_link`), con posibles restricciones adicionales derivadas del modelo base; conviene revisar ambos documentos antes de uso comercial.
- Cuantización agresiva: los expertos enrutados de 25 de las 30 capas están en 4 bits (IQ4_XS/IQ4_NL); pueden producirse degradaciones en tareas de razonamiento exigente frente al modelo en precisión completa.
- No oficial: la cuantización es una aplicación independiente y no oficial del método de Sunny, no un lanzamiento respaldado por Sunny ni por Naphula.
- Contexto: los 262K entrenados no equivalen a calidad garantizada en la ventana completa; el autor solo verificó 64K.

## Enlaces

- Hugging Face: https://huggingface.co/koolara/Kerberos-26B-A4B-Hybrid-Global5-GGUF
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Repositorio del método Hybrid-Global5: https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en Hugging Face: https://huggingface.co/Sunny6938
- Híbrido de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- mergekit-exp: https://github.com/EldritchLabs/mergekit-exp
- Fuentes GGUF de mradermacher: https://huggingface.co/mradermacher/Kerberos-26B-A4B-GGUF y https://huggingface.co/mradermacher/Kerberos-26B-A4B-i1-GGUF
- Proyector mmproj de Gemma 4: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Gemma 4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelos fuente del merge: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA, https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA, https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic y https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
