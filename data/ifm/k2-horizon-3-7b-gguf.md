# IFM/K2-Horizon-3.7B-GGUF

## Resumen

K2-Horizon-3.7B es un modelo de lenguaje denso, decoder-only, desarrollado por IFM (Instituto de Fundamentos de Modelos) como el miembro pequeno de la familia K2-Horizon. Con un nucleo de 3.7B parametros (3.8B sin contar las capas de embedding de entrada y la LM head; 5.1B contando ambas), esta disenado para ofrecer un baseline solido en tareas de razonamiento, codigo y agentes dentro de un presupuesto de computo reducido.

Su caracteristica diferencial es una ventana de contexto nativa de 512K tokens (524.288), extendida durante la fase de midtraining, lo que lo situa en una categoria poco habitual para un modelo de su tamano. Ademas, el proyecto es completamente abierto: se publican los datos de entrenamiento, la receta, el codigo de entrenamiento y los recursos de evaluacion, junto con checkpoints intermedios para estudiar la evolucion de capacidades a lo largo del entrenamiento.

La version GGUF aqui descrita, publicada el 3 de septiembre de 2026 y actualizada el 18 de diciembre de 2026, permite ejecutar el modelo con llama.cpp en multiples precisiones (BF16, Q8_0, Q6_K, Q5_K_M, Q5_0 y Q4_K_M). Con 112.321 descargas y 72 likes, es una de las variantes mas populares del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 3.8B sin embedding ni LM head; 5.1B con ambas capas (5.058.255.360 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 30,1 GB) |

## Arquitectura y entrenamiento

K2-Horizon-3.7B es un transformer decoder-only de arquitectura densa, sin mezcla de expertos. El modelo se entrena en fases: pretraining, midtraining (donde se extiende el contexto hasta 512K tokens) y fases posteriores de ajuste. Todos los checkpoints desde el final del midtraining soportan la ventana completa de 524.288 tokens.

Los datasets publicados por IFM incluyen TxT360-v2 (corpus de texto general), Code-Reasoning (datos de razonamiento sobre codigo), Math-Reasoning (razonamiento matematico) y Pretrain-Behaviors (datos de comportamiento durante el pretraining). El proyecto publica tambien la receta de entrenamiento completa, el codigo y los recursos de evaluacion, lo que permite reproducir y auditar el proceso. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion mas destacable es la combinacion de un modelo denso de solo 3.7B con un contexto de 512K tokens, algo inusual en esta escala, junto con la publicacion de checkpoints intermedios para estudiar la evolucion de capacidades durante el entrenamiento.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso.
- Razonamiento sobre codigo: el modelo se evalua en benchmarks de coding y agentic tasks.
- Razonamiento matematico: entrenado con el dataset Math-Reasoning.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades agenticas: evaluado en los mismos benchmarks agenticos que el resto de la familia K2-Horizon.
- Compatible con llama.cpp y con el chat template incluido en los ficheros GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Analisis de documentos extensos: con 512K tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de codigo enteras en una sola pasada sin necesidad de chunking ni recuperacion externa.
- Generacion de codigo en produccion: el modelo se entrena con Code-Reasoning y se evalua en benchmarks de coding, por lo que es adecuado para autocompletado, generacion de funciones y revision de codigo en pipelines de desarrollo.
- Razonamiento matematico asistido: util para resolver problemas paso a paso, explicar derivaciones y verificar calculos en entornos educativos o de analisis tecnico.
- Agentes de proposito general: al evaluarse en benchmarks agenticos, puede integrarse en flujos de agentes que requieran planificacion multi-paso y uso de herramientas, siempre que se implemente el tool calling a nivel de aplicacion.
- Atencion al cliente automatizada: la ventana de 512K permite mantener conversaciones muy largas con historial completo, aunque el soporte se limita al ingles.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo, lo que lo hace viable para prototipos, entornos de desarrollo local y aplicaciones edge.
- Investigacion sobre entrenamiento: los checkpoints intermedios publicados permiten estudiar como emergen capacidades a lo largo del entrenamiento, util para estudios de interpretabilidad y scaling laws.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos densos open-weight de tamano similar (Qwen3.5-4B, G9v3-3B, Granite 4.2-3B y Nemotron 3 Nano-4B), pero los valores numericos de los benchmarks no estan disponibles en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M, 3,5-4 GB en Q6_K, 4-4,5 GB en Q8_0 y 7-8 GB en BF16 (estimaciones basadas en el numero de parametros y la precision; no confirmadas en la informacion disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100 para contextos muy largos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (requiere la release b11454 o posterior, donde se fusiono el soporte de la arquitectura K2 Horizon), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-3.7B | 3.7B (denso) | 512K | Apache 2.0 | GGUF y pesos base en Hugging Face |
| Qwen3.5-4B | 4B (denso) | No disponible | No disponible | No disponible |
| G9v3-3B | 3B (denso) | No disponible | No disponible | No disponible |
| Granite 4.2-3B | 3B (denso) | No disponible | No disponible | No disponible |
| Nemotron 3 Nano-4B | 4B (denso) | No disponible | No disponible | No disponible |

Los modelos comparables aparecen en la tabla de benchmarks de la model card, pero no se dispone de sus especificaciones completas (contexto, licencia) en la informacion proporcionada. La ventaja diferencial de K2-Horizon-3.7B frente a ellos es su contexto de 512K tokens y su licencia Apache 2.0 con datos y receta abiertos.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al entrenarse solo en ingles, es probable que presente sesgos culturales anglosajones.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de 3.7B, el riesgo es mayor que en modelos de mayor escala.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; no se garantiza un rendimiento equivalente en otros idiomas. El contexto de 512K es nativo, pero el rendimiento efectivo en contextos muy largos no esta documentado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: es necesario usar llama.cpp b11454 o posterior para el soporte de la arquitectura; las cuantizaciones GGUF empaquetan tensores con escalas adicionales, por lo que el numero de parametros que muestra el Hub no coincide con el del modelo real; el soporte de tool calling y function calling no esta confirmado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Release de llama.cpp con soporte de K2 Horizon (b11454): https://github.com/ggml-org/llama.cpp/releases?page=5#release-b11454
- Paper: https://arxiv.org/abs/2611.21003
- Datasets: IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning, IFM/Pretrain-Behaviors (en Hugging Face)
