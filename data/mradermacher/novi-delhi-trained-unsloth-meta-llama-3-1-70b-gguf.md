# mradermacher/Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B-GGUF

## Resumen

Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B-GGUF es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo IVentureISB/Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B, un ajuste fino (SFT) del conocido Meta-Llama-3.1-70B realizado con Unsloth y TRL. El modelo base subyacente es un transformer denso de 70.553.706.560 parámetros, orientado a conversación y con idioma declarado inglés.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de 70B en hardware de consumo o en servidores con menos VRAM gracias a las cuantizaciones GGUF en formatos Q2_K hasta Q8_0, con tamaños que van de 26,5 GB a 75,1 GB. No obstante, se trata de un fine-tune comunitario con muy poca tracción (76 descargas, 0 likes) y sin model card detallada del autor original, por lo que su calidad y su licencia deben verificarse antes de usarlo en producción.

El repositorio está etiquetado como compatible con endpoints y con la librería transformers, y el tamaño total del repo es de 481,3 GB al incluir todas las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Meta-Llama-3.1-70B) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors segun el repo original |
| Modelo base | IVentureISB/Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B |
| Libreria | transformers |
| Tamano del repo | 481,3 GB |
| Descargas / likes | 76 / 0 |
| Fecha de creacion | 2024-12-27 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Llama 3.1 con 70.553.706.560 parámetros. El ajuste fino se realizó, según las etiquetas del repositorio, mediante SFT (supervised fine-tuning) usando Unsloth y TRL sobre el checkpoint Meta-Llama-3.1-70B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

Las cuantizaciones GGUF han sido generadas por mradermacher en formato estático (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar la model card, y que podrían solicitarse mediante una discusión comunitaria. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` y el pipeline declarado.
- Ajuste fino orientado a instrucciones mediante SFT, lo que sugiere capacidad de seguir instrucciones y mantener diálogos multi-turno.
- Capacidad de razonamiento y código heredada del modelo base Llama 3.1-70B, aunque no está verificada en este fine-tune concreto.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base Llama 3.1 lo soporta, pero no se confirma en este fine-tune).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Experimentación local con modelos de 70B: las cuantizaciones Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) permiten probar un 70B en estaciones de trabajo con 48 GB de VRAM o en configuraciones con offload a CPU, algo inviable con los pesos en fp16.
- Evaluación de fine-tunes comunitarios: útil para investigadores que quieran comparar el efecto del SFT con Unsloth/TRL frente al Llama 3.1-70B original en tareas conversacionales en inglés.
- Despliegue en servidores con VRAM limitada: la variante Q2_K (26,5 GB) o Q3_K_S (31,0 GB) permite servir el modelo en GPUs de 32-48 GB con pérdida de calidad controlada.
- Integración en pipelines con llama.cpp u Ollama: el formato GGUF es directamente consumible por estos runtimes, lo que facilita prototipos de asistentes conversacionales en inglés.
- Generación de texto en entornos sin acceso a la nube: al poder ejecutarse en hardware propio, encaja en escenarios con requisitos de privacidad o sin conexión.
- Base para cuantizaciones adicionales o fine-tunes posteriores: el repositorio sirve como punto de partida para quien quiera partir de un checkpoint ya cuantizado y adaptarlo a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB (tamaños de archivo, la VRAM real añade overhead de contexto y KV cache).
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q4_K/Q5_K; GPUs de 24-32 GB solo con cuantizaciones Q2_K/Q3_K o con offload parcial a CPU.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) únicamente con Q2_K y offload parcial; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben Q4_K_S y Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo está etiquetado como `endpoints_compatible` y `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B-GGUF | 70,55 B | no disponible | no disponible | GGUF (este repo) | Fine-tune comunitario con 76 descargas |
| Meta-Llama-3.1-70B (original) | 70,55 B | 128 K (según documentación de Meta) | Llama 3.1 Community License | Pesos oficiales en safetensors y GGUF de terceros | Modelo de referencia, ampliamente evaluado |
| Llama-3.1-70B-Instruct | 70,55 B | 128 K | Llama 3.1 Community License | Pesos oficiales | Versión instruida oficial, con benchmarks publicados |
| Fine-tunes comunitarios de Llama 3.1-70B en GGUF | ~70 B | variable | variable | Hugging Face | Calidad y licencia dependen del autor; este repo es un ejemplo |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada; los datos de contexto y licencia de los modelos de referencia provienen de conocimiento general y deben verificarse en las fuentes oficiales.

## Limitaciones y advertencias

- Licencia no disponible: al no figurar la licencia en el repositorio, no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Llama 3.1 y del fine-tune original.
- Idioma limitado al inglés según el campo `language: en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 70B ajustados con SFT sin etapas de alineación documentadas (no se indica RLHF/DPO).
- Sesgos conocidos: no disponible; al ser un fine-tune comunitario sin model card detallada, no hay documentación sobre sesgos ni sobre la composición del dataset de entrenamiento.
- Longitud de contexto no documentada en este repositorio; el modelo base Llama 3.1 soporta 128 K, pero no se confirma que el fine-tune lo preserve.
- Tracción muy baja (76 descargas, 0 likes) y ausencia de benchmarks: no hay evidencia pública de calidad frente al modelo base.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan notablemente la calidad; el propio autor recomienda Q4_K_S/Q4_K_M como equilibrio.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar la model card.
- El tamaño del repo (481,3 GB) implica costes de almacenamiento y descarga considerables si se quieren todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B-GGUF
- Modelo base: https://huggingface.co/IVentureISB/Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B
- Página de descargas del autor: https://hf.tst.eu/model#Novi-Delhi-trained-unsloth-Meta-Llama-3.1-70B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
