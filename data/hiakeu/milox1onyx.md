# Hiakeu/MiloX1Onyx

## Resumen

MiloX1 (también referido como Milo) es un modelo de lenguaje compacto de aproximadamente 251 millones de parámetros, desarrollado por Hiakeu (HIAKEU) y entrenado desde cero específicamente para conversación en español. Se distribuye a través de Hugging Face bajo el identificador Hiakeu/MiloX1Onyx, con la etiqueta de biblioteca "custom", lo que implica que no se carga con las clases estándar de Transformers y requiere código de inferencia propio.

El modelo se posiciona como un asistente ligero capaz de ejecutarse en una GPU modesta o incluso en CPU, orientado a conversación general, redacción y reescritura de textos cortos, explicaciones sencillas y resúmenes. Su propuesta diferencial es el entrenamiento nativo en español desde cero, en lugar de partir de un modelo multilingüe preentrenado y adaptarlo.

Es relevante por su tamaño reducido y su enfoque monolingüe, que lo sitúan en la categoría de modelos pequeños para despliegue en entornos con recursos limitados. No obstante, la documentación pública es escasa: no se detallan la arquitectura interna, los datos de entrenamiento, la licencia ni resultados de benchmarks, y el propio autor advierte de que puede equivocarse, inventar datos o repetirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, sin detalle de variante) |
| Parametros totales | 251.409.052 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible (la model card remite a un archivo LICENSE no publicado; se sugiere uso solo de inferencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card lo describe como un modelo de lenguaje entrenado desde cero en espanol, con aproximadamente 250 millones de parametros, pero no especifica si se trata de un transformer decoder-only convencional, ni aporta datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion o tokenizador.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion tuning. La unica referencia tecnica relevante es que el modelo puede responder con o sin razonamiento visible (etiquetas think) y que puede apoyarse en resultados de busqueda aportados en el prompt, citando fuentes con marcadores numericos. La biblioteca de carga es "custom", lo que confirma que el autor publica su propio codigo de inferencia y plantilla de chat, no compatibles con AutoModel estandar.

## Capacidades

- Generacion de texto conversacional en espanol para preguntas cotidianas y dialogo general.
- Redaccion y reescritura de textos cortos.
- Explicaciones sencillas y resumenes de contenido breve.
- Modo de razonamiento visible opcional mediante etiquetas think, que el modelo puede activar o no.
- Uso de resultados de busqueda inyectados en el prompt, con citacion de fuentes mediante marcadores como [1], [2].
- Soporte de plantilla de chat propia para estructurar turnos de conversacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del espanol.

## Casos de uso

- Asistente conversacional ligero en espanol: el modelo puede gestionar dialogos de preguntas y respuestas cotidianas con una huella de recursos minima, adecuado para prototipos y demos en GPU modesta o CPU.
- Redaccion y reescritura de textos breves: util para tareas de correccion de estilo, parafraseo y generacion de parrafos cortos en espanol, donde el tamano del modelo es suficiente para textos de baja complejidad.
- Resumenes de documentos cortos: puede condensar notas, correos o articulos breves, aunque requiere supervision humana por el riesgo de omision o invencion de datos.
- Respuestas aumentadas con busqueda (RAG ligero): el modelo acepta resultados de busqueda en el prompt y cita fuentes con marcadores, lo que permite construir un asistente documental sencillo con recuperacion externa.
- Educacion y explicaciones divulgativas: apropiado para generar explicaciones simplificadas de conceptos, siempre que no se use para decisiones medicas, legales o financieras.
- Despliegue en entornos con recursos limitados: por sus aproximadamente 251 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de integracion, chatbots internos o entornos embebidos.
- Experimentacion e investigacion en modelos desde cero en espanol: sirve como base para estudiar el comportamiento de modelos pequenos monolingues y para tareas de evaluacion comparativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, los pesos en safetensors de 251 millones de parametros ocupan aproximadamente 1 GB en precision fp32 y alrededor de 0,5 GB en fp16/bf16; el repo completo ocupa 6,0 GB, lo que sugiere artefactos adicionales no detallados.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas o CPU.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM en cuantizacion reducida, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: la model card indica que no se carga con AutoModel estandar y que requiere codigo de inferencia propio de HIAKEU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa fiable. A continuacion se ofrece una comparacion estructural con alternativas de tamano similar, marcando como no disponible cualquier dato que no se haya verificado.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiloX1 (Hiakeu) | 251 M | no disponible | no disponible | safetensors (carga custom) | Entrenado desde cero en espanol; sin benchmarks publicados |
| Alternativa pequena multilingue tipo Qwen2.5-0.5B | ~500 M | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Ecosistema amplio y herramientas estandar; no verificado en esta busqueda |
| Alternativa pequena tipo Gemma 2 2B | ~2 B | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Mayor tamano y ecosistema maduro; no verificado en esta busqueda |

La comparacion con modelos concretos queda como no disponible al no haberse aportado datos verificables de benchmarks ni especificaciones de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte de que, por su tamano, el modelo puede equivocarse, inventar datos o repetirse; se recomienda verificar siempre la informacion importante.
- No apto para decisiones medicas, legales, financieras o de seguridad.
- Limitado en calculo exacto y razonamiento matematico complejo.
- Sin acceso a datos de actualidad salvo que se le aporten resultados de busqueda en el prompt.
- Contexto maximo no documentado, lo que impide planificar conversaciones largas o documentos extensos con garantias.
- Monolingue: solo se declara soporte de espanol, sin capacidades multilingues documentadas.
- Licencia no disponible: la model card remite a un archivo LICENSE y sugiere que los pesos se publican solo para uso e inferencia, sin autorizacion para entrenar, destilar o replicar modelos derivados; esto debe confirmarse antes de cualquier uso comercial.
- Carga no estandar: requiere codigo de inferencia propio y plantilla de chat especifica, lo que complica la integracion en pipelines habituales basados en Transformers, vLLM o llama.cpp.
- Documentacion tecnica muy escasa: sin datos de arquitectura, dataset, alineacion ni evaluacion, lo que limita su adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hiakeu/MiloX1Onyx
- Perfil del autor en Hugging Face: https://huggingface.co/Hiakeu
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
