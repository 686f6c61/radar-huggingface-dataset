# cooler8/yejin-korean-8b-v3-cpt750-p1v4lora-nothink-v2

## Resumen

Yejin Korean 8B v3 cpt750-p1v4lora-nothink-v2 es un modelo de lenguaje de 7.241.740.288 parametros (~7,24 B) especializado en generacion de texto conversacional en coreano, publicado por el usuario cooler8 en Hugging Face. Segun los tags del repositorio, deriva de la familia Qwen3 y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo esta orientado a instrucciones en coreano y emplea una plantilla de chat propia con etiquetas de rol (`<|user|>`, `<|assistant|>`, `<|end|>`) y etiquetas think. El nombre del repositorio sugiere un pipeline de ajuste en varias fases (CPT con 750, una fase P1v4 con LoRA y una variante "nothink"), aunque la model card no documenta detalles de esas fases.

Su relevancia es limitada pero practica: cubre el nicho de modelos conversacionales en coreano de tamano 8B con licencia permisiva, lo que facilita su despliegue en entornos de investigacion y produccion sin restricciones comerciales. El repositorio es de reciente creacion (13 de octubre de 2026) y cuenta con 43 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (segun tags del Hub); detalles no disponibles |
| Parametros totales | 7.241.740.288 (~7,24 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura mas alla de los tags del Hub, que apuntan a Qwen3. El recuento de parametros (7.241.740.288) es coherente con un modelo denso de la clase 7-8B. No se dispone de informacion sobre numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion especificos.

Tampoco se documentan los datos de entrenamiento: no hay cifras de tokens, composicion del dataset, ni confirmacion de tecnicas de alineacion como RLHF o DPO. El nombre del repositorio sugiere un proceso de continuacion de preentrenamiento (CPT) hasta 750 y una fase posterior con LoRA ("p1v4lora"), seguido de una variante sin modo de razonamiento ("nothink-v2"), pero estos detalles no estan confirmados en la documentacion disponible.

## Capacidades

- Generacion de texto conversacional en coreano con seguimiento de instrucciones.
- Plantilla de chat definida con etiquetas de rol y etiquetas think; la variante "nothink" sugiere que el modelo puede operar sin exponer razonamiento interno, aunque no se detalla el comportamiento exacto.
- Compatibilidad con la API de `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `apply_chat_template`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo coreano segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales en coreano: el modelo puede gestionar dialogos multi-turno mediante la plantilla de chat documentada, siendo adecuado para prototipos de atencion al cliente en coreano donde se requiera una licencia permisiva.
- Generacion de respuestas en aplicaciones de soporte tecnico: con 7,24 B de parametros y safetensors en bfloat16, puede desplegarse en infraestructura de una sola GPU para servir respuestas en coreano con baja latencia.
- Investigacion en ajuste fino de modelos coreanos: al estar bajo Apache 2.0 y en formato estandar de `transformers`, sirve como punto de partida para LoRA o SFT adicionales sobre dominios especificos.
- Evaluacion comparativa de modelos Qwen3 ajustados: el repositorio permite reproducir el pipeline de inferencia documentado y comparar con variantes "think" del mismo autor.
- Generacion de contenido en coreano para prototipos: tareas de redaccion asistida, resumen o reescritura en coreano en entornos de desarrollo.
- Integracion en pipelines de `transformers`: el ejemplo de codigo de la model card facilita su inclusion en notebooks y scripts de evaluacion sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14-15 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 7-8 GB y en 4 bits unos 4-5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponible en la documentacion; por tamano, una GPU con 16 GB o mas (RTX 4090, A100 40GB, H100) permite inferencia en bfloat16 sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bfloat16; en 8 GB seria necesario cuantizar, aunque no se publican pesos cuantizados.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yejin Korean 8B v3 (este modelo) | 7,24 B | No disponible | Coreano | Apache 2.0 | Hugging Face, safetensors |
| Qwen3 8B (base declarada en tags) | ~8 B | No disponible en esta ficha | Multilingue | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Alternativas coreanas de ~8 B | No disponible | No disponible | Coreano | No disponible | No disponible |

La comparativa se limita a la referencia a Qwen3 indicada en los tags; no se dispone de datos de benchmarks ni de otros modelos coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen3 con datos no especificados, pueden heredarse sesgos del modelo base y del corpus coreano utilizado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de contexto o idioma: solo se declara coreano; la longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 43 descargas y 0 likes, sin benchmarks ni documentacion de entrenamiento; la plantilla de chat incluye etiquetas think que deben respetarse para obtener el comportamiento esperado, y el ejemplo oficial requiere eliminar `token_type_ids` del diccionario de entrada. No hay pesos cuantizados publicados, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/yejin-korean-8b-v3-cpt750-p1v4lora-nothink-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
