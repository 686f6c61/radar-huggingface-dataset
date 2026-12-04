# Digilidaahz/Freedream-1B-Instruct-V2

## Resumen

Freedream-1B-Instruct-V2 es un modelo de lenguaje de aproximadamente 977 millones de parámetros desarrollado por el autor independiente Digilidaahz, entrenado desde cero (sin partir de pesos de Llama, Qwen ni ningún otro modelo preexistente) sobre una única GPU de consumo RTX 5080 con 16 GB de VRAM. Se trata de una arquitectura transformer decoder-only de diseño propio con SwiGLU, RoPE y embeddings con pesos atados, con una longitud de contexto de 4096 tokens. La versión V2 final parte de un modelo base que ha visto 50.000 millones de tokens, lo que supone 2,56 veces el óptimo de Chinchilla para su tamaño.

El modelo resuelve el problema de demostrar que es posible construir un LLM funcional íntegramente con hardware de consumo y presupuesto de cómputo mínimo, sirviendo como referencia para desarrolladores interesados en arquitecturas personalizadas y pipelines de entrenamiento eficientes. Su relevancia radica en la documentación detallada del proceso de ingeniería (tokenizer hot-swapping, purificación de datos, DataPrefetcher asíncrono, entrenamiento en FP8) y en la publicación de benchmarks comparativos frente a Llama-3.2-1B.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor. No se dispone de información adicional sobre idiomas soportados más allá del inglés, ni sobre formatos de pesos distintos de los del repositorio original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT personalizado, from-scratch) |
| Parámetros totales | 977.300.992 (~977M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | No disponible (no se especifican en la model card) |
| Idiomas soportados | Inglés (según el campo `language: en` de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | No disponible (repo de 9,8 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas, 1792 dimensiones ocultas y 16 cabezas de atención, con SwiGLU como función de activación, RoPE para codificación posicional y embeddings con pesos atados (weight-tied). El vocabulario es de 32.001 tokens tras el hot-swapping que añadió el token `{`, que en versiones previas se trataba como UNK. El modelo base se preentrenó con 50.000 millones de tokens sobre un corpus diverso compuesto por FineWeb, DCLM, The Stack v3 (código) y matemáticas filtradas, sustituyendo el corpus previo de la preview basado solo en FineWeb con 24.100 millones de tokens.

El ajuste fino supervisado (SFT) se realizó sobre aproximadamente 198.000 muestras de un solo turno, con un total documentado de más de 220.000 muestras en pasadas previas, procedentes de SmolTalk (Magpie, Everyday Chats), OpenHermes (código y lógica), Ember (escritura creativa) y un dataset propio de anclaje de identidad. El entrenamiento se llevó a cabo en una sola RTX 5080 (16 GB) con 64 GB de DDR5, usando precisión mixta FP8, cross-entropy por chunks y AdamW8bit, alcanzando 20.300 tokens/segundo durante el SFT. Se documenta también una variante entrenada con un algoritmo propio denominado LAPSDR, con rendimiento similar en ARC-Challenge al uso de AdamW.

## Capacidades

- Generación de texto en inglés con coherencia conversacional, fruto del SFT sobre SmolTalk y OpenHermes.
- Razonamiento básico de sentido común y comprensión lectora a nivel de modelo de 1B (ARC-Challenge ~30%, HellaSwag ~45,5%).
- Aritmética de dígitos mixtos: la V2 final alcanza un 24,0% de exactitud, frente al 1,0% de la preview.
- Modelado de código: perplejidad de 2,97 en soluciones de HumanEval (mejora de 1,6x respecto a la preview), aunque sin resultados de pass@1 publicados.
- Escritura creativa, gracias al dataset Ember incluido en el SFT.
- Anclaje de identidad propio mediante un dataset específico de grounding.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación académica y educativa: el modelo sirve como caso de estudio reproducible de entrenamiento from-scratch en hardware de consumo, con documentación detallada del pipeline (tokenizer, FP8, DataPrefetcher) que puede replicarse en cursos de sistemas de ML.
- Generación de texto creativo en inglés: adecuado para prototipos de escritura asistida, relatos cortos y ejercicios de estilo, gracias al entrenamiento sobre Ember y a su contexto de 4096 tokens.
- Chatbots de dominio acotado: puede gestionar conversaciones multi-turno simples en inglés para demos y prototipos, aunque su ventana de 4096 tokens limita la profundidad del historial.
- Modelado y autocompletado de código en entornos de desarrollo locales: su perplejidad de 2,97 en código y su tamaño de 1B permiten ejecutarlo en portátiles y estaciones de trabajo sin GPU dedicada de gama alta.
- Investigación en eficiencia de entrenamiento: sirve como baseline para estudiar el impacto de la tokenización (vocabulario de 32K frente a 128K), el SFT agresivo y las técnicas de precisión mixta en modelos pequeños.
- Pruebas de concepto de asistentes con identidad propia: el dataset de anclaje de identidad permite experimentar con personalización controlada del modelo en aplicaciones de marca o personajes.
- Evaluación de técnicas de cuantización y despliegue: al ser un modelo pequeño, es útil para comparar latencia y calidad entre backends (llama.cpp, vLLM, TGI) en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Métrica | V1 | V1.1 | V2 (Preview) | V2 | Llama-3.2-1B (referencia) |
|---|---|---|---|---|---|---|
| ARC-Challenge | acc_norm | 29,69% | 30,46% | 30,63% | 30,12% | ~59,4% |
| HellaSwag | acc_norm | 45,82% | 45,68% | 45,93% | 45,50% | ~59,0% |
| PIQA | acc | 68,38% | 68,55% | 67,95% | 68,23% | ~74,0% |
| WinoGrande | acc | 52,64% | 53,27% | 53,67% | 53,91% | ~59,0% |
| Wikitext-2 | word_ppl | ~26,45 | 26,31 | 25,94 | 25,93 | ~11,8 |
| GSM8K | exact match | N/A | N/A | 0,5% | 1,0% | ~44,4% |
| Aritmética (dígitos mixtos) | exact match | N/A | N/A | 1,0% | 24,0% | N/A |
| HumanEval | pass@1 | N/A | N/A | N/A | N/A | ~24,4% |
| Perplejidad de código | token_ppl (soluciones HumanEval) | N/A | N/A | 4,82 | 2,97 | N/A |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 2 GB para los pesos (977M parámetros); en cuantizaciones de 8 bits, en torno a 1 GB, y en 4 bits, alrededor de 0,5 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar el modelo con holgura; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. El autor lo entrenó en una RTX 5080 (16 GB), pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el tag `text-generation-inference` sugiere compatibilidad con TGI; también son viables llama.cpp, Ollama y vLLM, aunque el autor no documenta configuraciones específicas.
- Latencia y throughput estimados: no disponibles. El autor solo reporta 20.300 tokens/segundo durante el SFT, no en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ARC-Challenge | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Freedream-1B-Instruct-V2 | ~977M | 4096 | 30,12% | 45,50% | creativeml-openrail-m | Hugging Face |
| Llama-3.2-1B | ~1,24B | 128K | ~59,4% | ~59,0% | Llama 3.2 Community License | Hugging Face, Meta |
| Qwen2.5-1.5B | ~1,54B | 32K | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face, Alibaba |
| SmolLM2-1.7B | ~1,7B | 8K | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |

La comparación directa con Llama-3.2-1B es la única que el autor documenta con cifras. Freedream queda por debajo en todos los benchmarks de conocimiento general, pero se entrenó con aproximadamente el 0,1% de los tokens de Llama (50.000 millones frente a 15 billones), lo que contextualiza la brecha. Los demás modelos de la tabla se incluyen como referencia de categoría, sin datos de benchmarks verificados en la información disponible.

## Limitaciones y advertencias

- Alucinaciones matemáticas: el propio autor advierte de que el modelo puede fallar en aritmética; GSM8K se queda en un 1,0% de exactitud y la aritmética de dígitos mixtos en un 24,0%.
- Rendimiento general muy por debajo de modelos de tamaño similar entrenados con presupuestos masivos: ARC-Challenge (~30%) y HellaSwag (~45,5%) son inferiores a Llama-3.2-1B (~59% en ambos).
- Perplejidad en Wikitext-2 de 25,93 frente a ~11,8 de Llama-3.2-1B, atribuida por el autor al vocabulario de 32K y al sesgo introducido por el SFT conversacional.
- Idioma: solo inglés documentado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo, recuperación documental extensa o conversaciones muy prolongadas.
- Licencia CreativeML OpenRAIL-M: permite uso comercial pero impone restricciones de uso (prohibición de usos dañinos, obligación de incluir las restricciones en redistribuciones). Conviene revisar los términos antes de integrarlo en productos.
- Modelo de un solo desarrollador y sin auditoría externa: los benchmarks son autodeclarados y no han sido verificados de forma independiente.
- Sin datos publicados sobre tool calling, agentes, cuantizaciones soportadas ni formatos de pesos alternativos, lo que limita la planificación de despliegues en producción.
- Riesgo de sesgos inherente a los datasets de SFT (SmolTalk, OpenHermes, Ember) y al corpus de preentrenamiento (FineWeb, DCLM, The Stack v3), no evaluado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Digilidaahz/Freedream-1B-Instruct-V2
- Modelo base: https://huggingface.co/Digilidaahz/Freedream_1B_BaseModel
- Perfil del autor en Hugging Face: https://huggingface.co/Digilidaahz
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
