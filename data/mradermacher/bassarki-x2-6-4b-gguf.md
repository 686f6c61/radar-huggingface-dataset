# mradermacher/Bassarki-X2.6-4B-GGUF

## Resumen

Bassarki-X2.6-4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base nassimjp/Bassarki-X2.6-4B, un modelo de lenguaje de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) publicado bajo licencia Apache 2.0. Las cuantizaciones han sido generadas por mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF, y estan pensadas para su uso con llama.cpp y herramientas compatibles como Ollama o LM Studio.

El modelo base aparece etiquetado con los identificadores "spark2_5" y "unsloth", lo que sugiere que fue entrenado o afinado con la libreria Unsloth y posiblemente deriva de la familia Spark. La model card declara soporte para pastun (ps) e ingles (en), lo que lo situa como un modelo de nicho orientado a una comunidad linguistica concreta y poco representada en el ecosistema open source.

Este repositorio resulta relevante porque ofrece el modelo en un rango amplio de cuantizaciones (desde Q2_K de 1,9 GB hasta f16 de 8,3 GB), lo que permite ejecutarlo en hardware muy modesto, incluidos equipos de consumo sin GPU dedicada. La informacion tecnica detallada sobre arquitectura, entrenamiento y rendimiento del modelo base no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como transformer via libreria transformers) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pastun (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base nassimjp/Bassarki-X2.6-4B. La libreria declarada es transformers y la etiqueta "spark2_5" sugiere vinculacion con la familia de modelos Spark, mientras que "unsloth" indica que el entrenamiento o afinado pudo realizarse con esa libreria de optimizacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El repositorio que nos ocupa es exclusivamente una coleccion de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas por mradermacher a partir del modelo base. El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion, y que podrian solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Soporte declarado de pastun e ingles, lo que cubre generacion y comprension en ambos idiomas.
- Compatibilidad con text-generation-inference y transformers en el modelo base.
- Ejecucion en llama.cpp y derivados (Ollama, LM Studio, servidores GGUF) gracias al formato de pesos.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en pastun: el modelo puede mantener dialogos multi-turno en pastun, un idioma con escasa representacion en modelos abiertos, lo que lo hace util para aplicaciones de atencion al usuario en esa comunidad linguistica.
- Traduccion pastun-ingles: dado el soporte bilingue declarado, puede emplearse como motor de traduccion en pipelines de documentacion o comunicacion interna.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M de 2,7 GB, cabe en portatiles con 8 GB de RAM y permite prototipado local sin GPU dedicada.
- Educacion y preservacion linguistica: generacion de material didactico, ejercicios o textos de practica en pastun para plataformas de aprendizaje de idiomas.
- Procesamiento de texto en entornos con recursos limitados: al poder ejecutarse en CPU mediante llama.cpp, es adecuado para dispositivos edge o servidores sin aceleracion grafica.
- Investigacion sobre modelos de baja资源 para idiomas de bajos recursos: sirve como punto de partida para estudiar el rendimiento de modelos de 4B en pastun y comparar con alternativas multilingues de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K ~1,9 GB, Q4_K_M ~2,7 GB, Q6_K ~3,5 GB, Q8_0 ~4,5 GB, f16 ~8,3 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; una RTX 3060 de 12 GB o superior permite cargar Q8_0 o f16 con contexto amplio. Para f16 completo, se recomienda una RTX 4090, A100 o H100 si se busca maxima velocidad.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores para cuantizaciones Q4 y Q5. Tambien funciona en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors) y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bassarki-X2.6-4B (este) | 4,1B | no disponible | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-3B | 3,1B | 32K (tipico) | Apache 2.0 | GGUF y safetensors |
| Llama-3.2-3B | 3,2B | 128K (tipico) | Llama 3.2 Community | GGUF y safetensors |
| Gemma-2-2B | 2,6B | 8K (tipico) | Gemma Terms | GGUF y safetensors |

Los datos de contexto y rendimiento de los modelos comparables son orientativos y pueden variar; no se dispone de benchmarks del modelo Bassarki para una comparacion cuantitativa rigurosa. La principal diferencia frente a las alternativas es su enfoque bilingue pastun-ingles, ausente en los modelos generalistas citados.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base; al entrenarse con datos de pastun e ingles, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad factual.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El soporte linguistico se limita a pastun e ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base nassimjp/Bassarki-X2.6-4B antes de un uso comercial, ya que podria incorporar datos o componentes con restricciones adicionales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- El autor advierte que las cuantizaciones con imatrix no estan disponibles, lo que puede afectar a la calidad en comparacion con versiones ponderadas de otros repositorios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bassarki-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Bassarki-X2.6-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
