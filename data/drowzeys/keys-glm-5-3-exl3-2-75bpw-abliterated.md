# drowzeys/keys-GLM-5.3-EXL3-2.75BPW-Abliterated

## Resumen

keys-GLM-5.3-EXL3-2.75BPW-Abliterated es una cuantizacion de 3 bits del modelo GLM-5.3, un transformer de tipo mezcla de expertos (MoE) desarrollado por Zhipu AI (Z.ai) y publicado originalmente bajo licencia MIT. Esta variante concreta la distribuye el usuario drowzeys en Hugging Face y aplica una cuantizacion EXL3 (ExLlamaV3) a 2,75 bits por peso, ademas de un proceso de "abliteration" que elimina las capas de rechazo del modelo alineado, dando lugar a una version sin censura orientada a usos conversacionales sin restricciones.

El modelo cuenta con 138.092.850.560 parametros totales (unos 138 mil millones) en formato safetensors, con una arquitectura `glm_moe_dsa` que combina mezcla de expertos con atencion dispersa (DeepSeek-style attention, segun el identificador de arquitectura). El repositorio ocupa 277 GB, lo que refleja el peso de los pesos cuantizados a 3 bits mas los metadatos y posiblemente multiples shards. El contexto y el detalle de parametros activos no se especifican en la informacion disponible.

La relevancia de esta ficha radica en que muestra un caso practico de cuantizacion agresiva de un MoE de gran tamano para hardware de consumo o estaciones de trabajo compactas, en este caso etiquetado para DGX Spark y GB10, y en que ilustra los riesgos y las consideraciones eticas de las variantes "abliterated" que eliminan los mecanismos de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer MoE con atencion dispersa) |
| Parametros totales | 138.092.850.560 (~138 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,75 bits por peso (3-bit) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `glm_moe_dsa`, que corresponde a un transformer de mezcla de expertos con atencion dispersa, una variante inspirada en las tecnicas de atencion eficiente de DeepSeek. El modelo base es GLM-5.3 de Zhipu AI, del que no se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El identificador de arquitectura sugiere que el modelo emplea expertos enrutados de forma dispersa, lo que explica el gran numero de parametros totales frente a un coste de inferencia menor.

Esta variante concreta no es un modelo entrenado desde cero, sino una cuantizacion EXL3 del checkpoint `drowzeys/keys-GLM-5.3-EXL3-2.75BPW`, a la que se ha aplicado un proceso de abliteration. La abliteration consiste en identificar la direccion de activacion asociada al rechazo de peticiones y restarla de los pesos, de modo que el modelo deja de negarse a responder a ciertos tipos de contenido. La cuantizacion EXL3 a 2,75 bits reduce drasticamente el espacio necesario para los pesos, aunque a costa de una perdida de precision que puede afectar al razonamiento complejo y a la coherencia en contextos largos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidad de seguir instrucciones sin los filtros de rechazo del modelo alineado original, gracias a la abliteration.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Capacidades de vision o audio: no disponibles en esta variante.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas, comparando con el modelo base alineado en experimentos controlados.
- Despliegue en hardware compacto: al estar cuantizado a 2,75 bits y etiquetado para DGX Spark y GB10, puede ejecutarse en estaciones de trabajo con memoria unificada limitada donde un MoE de 138 mil millones en FP16 no cabria.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo alineado rechazaria por politicas de contenido, en entornos donde el operador asume la responsabilidad editorial.
- Prototipado rapido de asistentes conversacionales en ingles y chino: la licencia MIT y el formato transformers facilitan la integracion en pipelines de investigacion sin coste de licencia.
- Experimentacion con cuantizacion EXL3: sirve como referencia para medir la degradacion de calidad de un MoE grande a 2,75 bits frente a cuantizaciones de 4 u 8 bits.
- Analisis de sesgos y contenido toxico: util para estudiar que tipo de respuestas emergen cuando se eliminan las capas de rechazo, en el marco de auditorias de seguridad de modelos.
- Evaluacion comparativa de tecnicas de abliteration: permite contrastar esta variante con otras versiones abliterated del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 138 mil millones de parametros a 2,75 bits, los pesos ocupan aproximadamente 47,5 GB, mas overhead de metadatos y cache KV; se recomienda al menos 64 GB de memoria disponible.
- GPU recomendadas: DGX Spark (GB10) segun los tags del repositorio; tambien cabe en configuraciones con memoria unificada de 64 GB o mas, o en multi-GPU con A100 80 GB o H100 80 GB.
- Cabe en consumer GPU: no en una unica RTX 4090 (24 GB); requeriria varias GPUs o memoria unificada tipo Apple Silicon de gama alta o GB10.
- Opciones de despliegue: transformers con soporte EXL3; vLLM, llama.cpp u Ollama no estan confirmados para este formato de cuantizacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keys-GLM-5.3-EXL3-2.75BPW-Abliterated | ~138B (MoE) | no disponible | EXL3 2,75 bits | MIT | gated en HF |
| drowzeys/keys-GLM-5.3-EXL3-2.75BPW (base) | ~138B (MoE) | no disponible | EXL3 2,75 bits | MIT | HF |
| GLM-5.3 original (Zhipu AI) | no disponible | no disponible | FP16/BF16 | MIT | HF (Zhipu AI) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. Frente al checkpoint base, esta version anade la abliteration; frente al GLM-5.3 original, cambia la cuantizacion y elimina los filtros de rechazo.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sexualmente explicito sin advertir; su uso en produccion requiere filtros externos y supervision humana.
- La cuantizacion a 2,75 bits degrada la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento matematico y codigo, aunque no se dispone de mediciones concretas.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo elevado de alucinacion, agravado por la cuantizacion agresiva y por la falta de datos de evaluacion publicados.
- La licencia MIT permite uso comercial, pero el operador asume toda la responsabilidad legal sobre el contenido generado por una variante sin alineacion.
- La arquitectura `glm_moe_dsa` y el formato EXL3 pueden no ser compatibles con todos los frameworks de inferencia; conviene verificar el soporte antes de desplegar.
- El repositorio ocupa 277 GB, lo que exige espacio de almacenamiento considerable incluso antes de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/drowzeys/keys-GLM-5.3-EXL3-2.75BPW-Abliterated
- Modelo base de la cuantizacion: https://huggingface.co/drowzeys/keys-GLM-5.3-EXL3-2.75BPW
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales sobre esta variante concreta.
