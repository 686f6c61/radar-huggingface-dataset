# artorialabs/MiniIndo-1B-A100M-MoE-FP8

## Resumen

MiniIndo-1B-A100M-MoE-FP8 es la variante cuantizada en FP8 del modelo MiniIndo-1B-A100M-MoE, desarrollado por Nagisa Artoria bajo el sello artorialabs. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) de arquitectura Qwen2MoE, con 1.012.487.040 parametros totales y una ventana de contexto no especificada en la informacion disponible. El modelo esta orientado a generacion de texto conversacional en indonesio e ingles.

El interes de esta version concreta reside en la cuantizacion blockwise FP8 E4M3 con bloques de (128, 128), que reduce el tamano de los pesos un 49,0% (de 1931,5 MiB a 984,5 MiB) manteniendo una fidelidad muy alta respecto al modelo original en FP16: similitud coseno media de 0,999644 y RMSE global de pesos de 5,31e-04. Las dimensiones internas del modelo (hidden_size=896, moe_intermediate_size=384, shared_expert_intermediate_size=128) son multiplos exactos de 128, lo que permite cuantizar limpiamente todas las proyecciones lineales y tensores de expertos 3D en la rejilla de bloques.

Es relevante para desarrolladores que necesiten desplegar un modelo MoE pequeno en GPUs modernas con soporte nativo de FP8, ya que reduce el uso de memoria practicamente a la mitad sin degradar de forma medible las metricas de evaluacion en indonesio. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoE (Mixture of Experts, transformer) |
| Parametros totales | 1.012.487.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 blockwise (128, 128) con weight_scale_inv en FP32; familia GGUF disponible en repo hermano (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2MoE, un transformer con capas de mezcla de expertos de grano fino. Los tensores cuantizados incluyen 2.904 matrices y expertos, mientras que los embeddings, la LM head, las RMSNorms, los sesgos y las puertas del router se conservan en FP16 para preservar la precision en los componentes sensibles. El modelo base es artorialabs/MiniIndo-1B-A100M-MoE, del que esta version es una cuantizacion directa sin reentrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card se centra exclusivamente en el proceso de cuantizacion y su fidelidad respecto al original. La innovacion tecnica destacable es la cuantizacion blockwise FP8 E4M3 con escala FP32, que aprovecha que todas las dimensiones lineales son multiplos de 128 para cuantizar sin padding ni residuos.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento y respuesta a preguntas de conocimiento cultural indonesio (evaluado mediante IndoMMLU, IndoCulture e IndoStoryCloze).
- Comprension lectora y tareas de cloze en indonesio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a indonesio e ingles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno en indonesio con un coste de memoria reducido gracias a la cuantizacion FP8, adecuado para despliegues en GPUs Ada Lovelace o Hopper con soporte nativo de FP8.
- Clasificacion y respuesta a preguntas sobre cultura indonesia: util para construir asistentes educativos o de divulgacion que respondan sobre temas culturales locales, aprovechando su rendimiento en IndoCulture.
- Generacion de texto en aplicaciones de bajo consumo de memoria: al ocupar menos de 1 GB en FP8, puede desplegarse en entornos con restricciones de VRAM donde un modelo FP16 equivalente no cabria.
- Procesamiento de texto bilingue indonesio-ingles: para pipelines de traduccion asistida, resumen o reescritura en ambos idiomas.
- Prototipado rapido de aplicaciones NLP en indonesio: su tamano compacto y licencia Apache 2.0 permiten iterar rapidamente en entornos de desarrollo con GPUs consumer modernas.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como caso de estudio para medir el impacto de FP8 blockwise en un MoE pequeno, dado que la model card documenta metricas de fidelidad detalladas.
- Despliegue en produccion con vLLM o SGLang: la integracion nativa de FineGrainedFP8 en estos frameworks permite servir el modelo con throughput mejorado en hardware compatible.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion y tres evaluaciones de cloze en indonesio, comparando FP16 frente a FP8:

| Metrica | FP16 | FP8 E4M3 |
|---|---|---|
| Tamano SafeTensors | 1931,5 MiB | 984,5 MiB (-49,0%) |
| Tensores cuantizados | 0 | 2.904 |
| Similitud coseno media | 1,000000 | 0,999644 |
| RMSE global de pesos | 0,0 | 5,31e-04 |
| IndoMMLU Cloze (n=499) | 26,1% | 26,3% |
| IndoCulture Cloze (n=240) | 25,0% | 26,2% |
| IndoStoryCloze (n=1135) | 50,7% | 50,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 1 GB para los pesos (984,5 MiB), mas overhead de activaciones y cache KV segun la longitud de contexto.
- GPU recomendadas: aquellas con Compute Capability >= 8.9 (Ada Lovelace o Hopper o superior), como RTX 4090, L40S, A100 (verificar CC 8.0, requiere comprobacion), H100. La carga nativa de FineGrainedFP8 en Transformers, vLLM y SGLang exige CC >= 8.9.
- GPUs consumer: cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre, siempre que soporte FP8 nativo (serie RTX 40 en adelante). Para GPUs anteriores o CPU, usar el repositorio GGUF hermano.
- Opciones de despliegue: Transformers, vLLM, SGLang (soporte nativo de FineGrainedFP8); llama.cpp/Ollama mediante la variante GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el propio modelo base en otras precisiones:

| Modelo | Parametros | Precision | Tamano | Licencia |
|---|---|---|---|---|
| MiniIndo-1B-A100M-MoE-FP8 | 1,01 B | FP8 E4M3 | 984,5 MiB | Apache 2.0 |
| MiniIndo-1B-A100M-MoE | 1,01 B | FP16 | 1931,5 MiB | Apache 2.0 |
| MiniIndo-1B-A100M-MoE-GGUF | 1,01 B | F16 a Q3_K_M | variable | Apache 2.0 |

Comparacion con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en indonesio e ingles, puede presentar sesgos culturales y linguisticos propios de esos datos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de 1B parametros, es esperable una tasa de alucinacion superior a la de modelos de mayor tamano.
- Limitaciones de contexto o idioma: solo soporta indonesio e ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Requisito de hardware: la carga nativa de FP8 exige GPUs con Compute Capability >= 8.9; en hardware anterior debe usarse la variante GGUF.
- Rendimiento absoluto modesto: las puntuaciones de cloze en indonesio (26,1% en IndoMMLU, 25,0% en IndoCulture) indican un conocimiento limitado, coherente con el tamano del modelo.
- Sin datos de benchmarks estandar: no hay resultados publicados en MMLU, HumanEval ni GSM8K, lo que dificulta la comparacion con otros modelos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-FP8
- Modelo base FP16: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE
- Variante GGUF: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-GGUF
