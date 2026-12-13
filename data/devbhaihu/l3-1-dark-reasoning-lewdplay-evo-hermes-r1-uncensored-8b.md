# Devbhaihu/L3.1-Dark-Reasoning-LewdPlay-evo-Hermes-R1-Uncensored-8B

## Resumen

L3.1-Dark-Reasoning-LewdPlay-evo-Hermes-R1-Uncensored-8B es un modelo de lenguaje de 8.030.261.248 parametros (aproximadamente 8B) publicado por el usuario Devbhaihu en Hugging Face. Se trata de un merge de dos modelos: NousResearch/DeepHermes-3-Llama-3-8B-Preview, que aporta el sistema de razonamiento con control variable (encendido, apagado o intermedio) mediante system prompts, y Undi95/Llama-3-LewdPlay-8B-evo, que aporta el componente creativo y de roleplay sin censura. El resultado es un modelo orientado a escritura creativa, ficcion, generacion de tramas y roleplay, con capacidad de razonamiento opcional.

La arquitectura subyacente es un transformer denso de la familia Llama 3.1, con una longitud de contexto declarada de 128k tokens (aunque el autor recomienda un minimo de 4k y preferiblemente 8k para acomodar los bloques de razonamiento y salida). El modelo se distribuye en precision completa (bfloat16) en formato safetensors, lo que permite generar cuantizaciones derivadas (GGUF, GPTQ, EXL2, AWQ, HQQ). La licencia declarada es Apache 2.0.

El modelo es relevante para quienes necesitan un modelo pequeno (8B) con modo de razonamiento controlable por prompt y sin filtros de contenido, pensado para narrativa, juegos de rol y generacion de ficcion de genero. No obstante, su naturaleza descensurada y su orientacion a contenido explicito (NSFW, horror grafico) lo hacen inadecuado para practicamente cualquier despliegue de produccion orientado al publico general. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), con sistema de razonamiento de DeepHermes |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens declarados; minimo recomendado 4k, optimo 8k |
| Tipos de cuantizacion | fuente en bfloat16; el autor menciona generacion de GGUF, GPTQ, EXL2, AWQ, HQQ (cuantizaciones IQ4XS y Q8 "MAX" anunciadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, precision completa) |

## Arquitectura y entrenamiento

El modelo es un merge construido con mergekit a partir de dos modelos base de 8B de la familia Llama 3. Segun la model card, se empleo el metodo de merge "EVOLVE" (aplicado especificamente sobre MMLU) para combinar los componentes. El modelo base NousResearch/DeepHermes-3-Llama-3-8B-Preview aporta el sistema de razonamiento con etiquetas think y control variable mediante system prompts; el modelo Undi95/Llama-3-LewdPlay-8B-evo aporta el componente descensurado y de roleplay, que a su vez se construyo a partir de Unholy (para eliminar censura), Roleplay Llama 3 (con entrenamiento DPO) y LewdPlay.

El autor indica que esta version conserva las funciones del DeepHermes original pero con aproximadamente un 50-67% de su capacidad de razonamiento, y que los bloques de pensamiento son mas cortos y comprimidos, "oscurecidos" por el ADN del modelo CORE. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RLHF/DPO mas alla de la mencion al DPO de Roleplay Llama 3. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto creativo: ficcion, narrativa, cuentos, novelas, poesia y prosa vivida en todos los generos (ciencia ficcion, romance, terror, etc.).
- Generacion de tramas y subtramas, continuacion de escenas y desarrollo de historias.
- Roleplay y conversacion multi-turno, con soporte declarado para SillyTavern.
- Razonamiento opcional con etiquetas think, activable y desactivable mediante system prompts, con intensidad variable.
- Resolucion de acertijos, enigmas y problemas de logica (con capacidades limitadas respecto al DeepHermes original).
- Capacidad de adoptar "personajes" mediante system prompts (el autor documenta variantes "Evil" que hacen razonar al modelo como el Joker).
- Generacion de contenido explicito NSFW, horror grafico y lenguaje soez sin filtros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el sistema de razonamiento de DeepHermes podria habilitarlo parcialmente, pero no se confirma.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Escritura de ficcion de genero: el modelo puede generar narrativa larga y coherente en generos como terror, ciencia ficcion o romance, aprovechando la ventana de contexto de 128k para mantener arcos argumentales extensos y continuidad entre capitulos.
- Roleplay interactivo en SillyTavern: su entrenamiento sobre LewdPlay y Roleplay Llama 3 lo hace adecuado para personajes conversacionales persistentes, con memoria de contexto amplia y sin censura de contenido.
- Generacion de tramas y subtramas para guionistas: dado un planteamiento y restricciones, el modelo puede producir esquemas argumentales, giros y subtramas secundarias, con el modo de razonamiento activado para explorar opciones logicamente consistentes.
- Continuacion de escenas y "scene continue": util para escritores que necesitan prolongar un texto existente manteniendo tono y estilo, aprovechando la ventana de contexto para incluir el material previo completo.
- Creacion de contenido de terror o narrativa oscura: el autor documenta explicitamente la produccion de horror grafico y contenido perturbador, lo que lo hace util para proyectos de ficcion de terror que requieran descripciones explicitas.
- Resolucion de acertijos y enigmas con razonamiento: activando el modo think mediante system prompt, el modelo puede abordar problemas de logica que un Llama 3.1 estandar no resolveria, aunque con menor fiabilidad que el DeepHermes original.
- Prototipado de personajes y dialogos para videojuegos narrativos: permite generar arboles de dialogo ramificados y respuestas de personajes con personalidad definida por prompt, en un entorno de desarrollo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo menciona que el metodo de merge EVOLVE se aplico "sobre MMLU" sin aportar cifras, y que el razonamiento se conserva al 50-67% del DeepHermes original.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para los pesos (8.030 millones de parametros a 2 bytes), mas overhead de contexto KV cache; con contexto de 8k se recomienda al menos 18-20 GB.
- VRAM estimada en cuantizacion de 8 bits (Q8): en torno a 9-10 GB, viable en GPUs consumer de gama alta.
- VRAM estimada en cuantizacion de 4 bits (IQ4XS): en torno a 5-6 GB, cabe en GPUs consumer de gama media.
- GPU recomendadas: A100 (40/80 GB) o H100 para precision completa con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado o cuantizaciones de 8 bits; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: si, en cuantizaciones de 4 y 8 bits; en bfloat16 requiere al menos 24 GB (RTX 3090/4090) con contexto limitado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama para GGUF, vLLM y TGI para safetensors (text-generation-inference aparece en los tags), ademas de GPTQ, EXL2, AWQ y HQQ segun el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3.1-Dark-Reasoning-LewdPlay-evo-Hermes-R1-Uncensored-8B | 8B | 128k | Si, control variable (50-67% del DeepHermes) | Apache 2.0 | Hugging Face (0 descargas) |
| NousResearch/DeepHermes-3-Llama-3-8B-Preview | 8B | 128k (familia Llama 3.1) | Si, control variable completo | no disponible en la informacion | Hugging Face |
| Undi95/Llama-3-LewdPlay-8B-evo | 8B | 8k (familia Llama 3) | No documentado | no disponible en la informacion | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | 8B | 128k | No (instruct estandar) | Llama 3.1 Community License | Hugging Face, amplia adopcion |

El modelo se posiciona como una variante descensurada y orientada a creatividad del DeepHermes, a costa de reducir su capacidad de razonamiento. Frente al Llama 3.1 8B Instruct oficial, ofrece modo de pensamiento y ausencia de filtros, pero pierde garantias de seguridad y soporte de produccion. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Contenido explicito: el modelo produce NSFW, horror grafico y lenguaje soez de forma deliberada; no es apto para uso publico, menores ni entornos corporativos sin filtros adicionales.
- Razonamiento degradado: conserva solo el 50-67% de la capacidad del DeepHermes original, segun el autor.
- Inestabilidad del modo de razonamiento: el autor advierte que puede requerir regeneraciones para activar el bloque think, que a veces el bloque termina sin producir salida y hay que pedirla manualmente, y que la segunda o tercera generacion suele ser mejor.
- Sensibilidad a la temperatura: el autor recomienda temperaturas altas (1.2+, 2.2+) para contenido creativo, lo que aumenta la impredecibilidad y el riesgo de incoherencia.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un merge creativo, la propension a inventar datos es alta y no se mitiga.
- Sesgos conocidos: no documentados en la informacion disponible; los modelos descensurados de roleplay suelen arrastrar sesgos de los datasets de entrenamiento, pero no hay evaluacion publicada.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el contenido generado puede infringir normativas de moderacion o derechos de terceros; el usuario asume la responsabilidad legal.
- Adopcion practicamente nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-13), lo que sugiere posible manipulacion o error en los metadatos del repositorio.
- La model card mezcla referencias a DavidAU (autor de otros modelos) con el autor declarado Devbhaihu, lo que indica que el README podria estar copiado de otra ficha y no ser fiable.

## Enlaces

- Hugging Face: https://huggingface.co/Devbhaihu/L3.1-Dark-Reasoning-LewdPlay-evo-Hermes-R1-Uncensored-8B
- Modelo base DeepHermes: https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview
- Modelo base LewdPlay-evo: https://huggingface.co/Undi95/Llama-3-LewdPlay-8B-evo
- Perfil del autor referenciado en la model card (DavidAU): https://huggingface.co/DavidAU
- Colecciones del autor referenciado: https://huggingface.co/DavidAU/collections
- Pagina de soporte del autor referenciado: https://huggingface.co/DavidAU/support
