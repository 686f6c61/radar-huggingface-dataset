# mradermacher/Hamanasu-4B-PT-GGUF

## Resumen

Hamanasu-4B-PT-GGUF es la colección de cuantizaciones en formato GGUF del modelo base Delta-Vector/Hamanasu-4B-PT, un finetune de 4.512.746.560 parámetros (aproximadamente 4,5 mil millones) orientado a roleplay y escritura narrativa. La cuantización la ha realizado el usuario mradermacher, conocido por publicar versiones GGUF de modelos de terceros para su uso en entornos de inferencia local.

El modelo base ha sido ajustado sobre un conjunto de datasets de storytelling y roleplay en inglés: Mielikki/Erebus-87k, NewEden/Orion-Asstr-Stories-16K, NewEden/Orion-LIT y NewEden/Fujin-Cleaned-Final. La etiqueta "llama" en los tags sugiere una arquitectura derivada de la familia Llama, aunque la model card no detalla la arquitectura concreta.

Su relevancia actual reside en que ofrece una alternativa de 4,5B parámetros cuantizada para consumo en hardware de gama media o consumer, con opciones desde 1,9 GB (Q2_K) hasta 9,1 GB (f16), lo que permite ejecutar el modelo en GPUs de 8 GB o incluso en CPU con llama.cpp. El repo acumula 246 descargas y no tiene likes, lo que indica un uso nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | familia Llama (según tag "llama"); detalles concretos no disponibles |
| Parametros totales | 4.512.746.560 (~4,5B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna más allá del tag "llama" y la etiqueta de librería `transformers`. Por el número de parámetros (4.512.746.560) y la nomenclatura "4B", se trata presumiblemente de un transformer decoder-only de la familia Llama, pero no se confirman capas, dimensión de atención, tipo de atención (MHA/GQA/MQA) ni tamaño de vocabulario.

El modelo base fue sometido a un finetune (partition fine-tuning, según el sufijo "PT") sobre cuatro datasets en inglés dedicados a narrativa y roleplay: Mielikki/Erebus-87k, NewEden/Orion-Asstr-Stories-16K, NewEden/Orion-LIT y NewEden/Fujin-Cleaned-Final. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF, DPO o preferencia. Tampoco se describe ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a narrativa: roleplay y storywriting, según los tags del modelo.
- Continuación de historias y diálogo de personajes (capacidad inferida de los datasets de entrenamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- No se documenta visión, audio ni modo "thinking".
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener conversaciones de personaje en inglés con un coste de VRAM reducido gracias a las cuantizaciones Q4_K_M (2,9 GB), adecuado para aplicaciones de entretenimiento en escritorio.
- Generación de ficción y relatos cortos: el finetune sobre datasets de storytelling (Orion, Erebus, Fujin) lo hace apto para continuar o generar narrativa en inglés dentro de pipelines de escritura asistida.
- Prototipado de chatbots de personaje en entornos sin GPU dedicada: la versión Q2_K de 1,9 GB puede ejecutarse en CPU con llama.cpp, útil para pruebas de concepto.
- Integración en herramientas de escritura interactiva (por ejemplo, front-ends tipo SillyTavern conectados vía llama.cpp): el formato GGUF es compatible con estos ecosistemas.
- Investigación sobre finetunes pequeños de roleplay: sirve como referencia para comparar el efecto de distintos datasets de narrativa en modelos de 4B.
- Despliegue en dispositivos con 8 GB de VRAM: la Q4_K_M o Q5_K_M dejan margen para el contexto KV cache, permitiendo ejecución local en RTX 3060 o similar (estimación, no confirmada por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero): desde ~1,9 GB (Q2_K) hasta ~9,1 GB (f16); la Q4_K_M ocupa 2,9 GB.
- GPU recomendadas (estimación a partir del tamaño): cualquier GPU con 4-8 GB de VRAM puede ejecutar cuantizaciones Q4/Q5; para f16 se requieren ~10 GB o más. Modelos como RTX 3060, RTX 4060, RTX 4090 o A100 son viables según la cuantización elegida.
- Cabe en consumer GPU: sí, en cuantizaciones Q2_Q4 en GPUs de 4-8 GB; la f16 requiere una GPU de gama alta o superior.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio); vLLM y TGI no soportan GGUF de forma nativa en todas las versiones, por lo que se requeriría el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hamanasu-4B-PT-GGUF | ~4,5B | no disponible | no disponible | GGUF | Hugging Face |
| Hamanasu-4B-PT (base) | ~4,5B | no disponible | no disponible | safetensors | Hugging Face |
| Hamanasu-4B-PT-i1-GGUF | ~4,5B | no disponible | no disponible | GGUF (imatrix) | Hugging Face |
| Otras alternativas de roleplay 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; los finetunes de roleplay/narrativa suelen heredar sesgos del dataset de entrenamiento (Erebus, Orion, Fujin), pero no se detalla su composición.
- Riesgo de alucinación: inherente a modelos de 4B; no hay evaluación publicada que lo cuantifique.
- Limitaciones de idioma: el modelo solo declara inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia no está indicada, por lo que el uso comercial no puede asumirse sin consultar el modelo base Delta-Vector/Hamanasu-4B-PT.
- Contexto: no se ha publicado la longitud de contexto; aplicaciones que requieran ventanas largas deben verificarla en la model card del modelo base.
- Es una cuantización de terceros, no oficial; no hay validación independiente de la calidad de las cuantizaciones más agresivas (Q2_K, Q3_K_S).
- El repo ocupa 40,6 GB en total (suma de todas las variantes), pero cada fichero individual es descargable por separado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Hamanasu-4B-PT-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Hamanasu-4B-PT
- Versión imatrix: https://huggingface.co/mradermacher/Hamanasu-4B-PT-i1-GGUF
- Página resumen de mradermacher: https://hf.tst.eu/model#Hamanasu-4B-PT-GGUF
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/Mielikki/Erebus-87k, https://huggingface.co/datasets/NewEden/Orion-Asstr-Stories-16K, https://huggingface.co/datasets/NewEden/Orion-LIT, https://huggingface.co/datasets/NewEden/Fujin-Cleaned-Final
