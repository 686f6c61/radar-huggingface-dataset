# kjarni-ai/Qwen3.5-35B-A3B

## Resumen

Qwen3.5-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario kjarni-ai en Hugging Face. Por su nomenclatura y sus etiquetas (`qwen3_5_moe`), se trata de una variante o derivado de la familia Qwen3.5 de Alibaba, con aproximadamente 36.000 millones de parametros totales (35.951.822.704 exactamente, segun los pesos en safetensors) y un subconjunto de parametros activos por token que el sufijo "A3B" sugiere en torno a 3.000 millones, aunque este dato no esta confirmado en la informacion disponible.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el repositorio incluye pesos en safetensors y GGUF, ademas de ficheros de cuantizacion con tecnica imatrix. La model card esta practicamente vacia ("Card in progress"), de modo que la mayor parte de las especificaciones tecnicas, datos de entrenamiento, capacidades y benchmarks no estan documentados por el autor.

Su relevancia potencial radica en la combinacion de un tamano total moderado con activacion dispersa, lo que en teoria permite desplegar un modelo de calidad cercana a la clase 30B con un coste de computo por token mucho menor. No obstante, al carecer de documentacion y de resultados publicados, cualquier evaluacion debe hacerse de forma empirica antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tag `qwen3_5_moe`; detalles de capas y atencion no disponibles |
| Parametros totales | 35.951.822.704 (aprox. 36B) |
| Parametros activos | no disponible (el sufijo "A3B" sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La etiqueta de arquitectura `qwen3_5_moe` indica que el modelo sigue el diseno de mezcla de expertos de la familia Qwen3.5: un transformer con capas MoE en las que solo se activa un subconjunto de expertos por token. El numero total de parametros (36B) y el sufijo "A3B" apuntan a una configuracion con aproximadamente 3.000 millones de parametros activos, lo que situaria el coste de inferencia en el orden de un modelo denso de 3B pese a la capacidad de representacion de un 36B. No se dispone de informacion sobre el numero de expertos, el numero de expertos activados por token, la dimension oculta ni el mecanismo de atencion.

Tampoco hay datos publicos sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones especificas como decodificacion especulativa o atencion lineal. La model card del autor se limita a indicar "Card in progress", por lo que toda la informacion de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere un ajuste orientado a dialogo multi-turno.
- Razonamiento y generacion de codigo: presumiblemente heredadas de la familia Qwen3.5, aunque no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision o audio: no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repositorio esta preparado para desplegarse en la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Despliegue en inference endpoints: la etiqueta `endpoints_compatible` y la licencia Apache 2.0 permiten subir el modelo directamente a Hugging Face Inference Endpoints para servir una API de chat sin trabajo de empaquetado adicional.
- Servicio de chat con coste contenido: al tratarse de un MoE de 36B con activacion dispersa, puede ofrecer respuestas de calidad propia de un modelo grande con un coste por token mas cercano al de un modelo de 3B, adecuado para productos de asistente conversacional con trafico moderado.
- Inferencia en hardware de gama alta para consumo: los ficheros GGUF con imatrix permiten ejecutar versiones cuantizadas con llama.cpp u Ollama en estaciones de trabajo con GPU de 24 GB o en configuraciones CPU con suficiente RAM, lo que facilita prototipado local sin depender de la nube.
- Fine-tuning sobre dominio propio: al ser Apache 2.0 y distribuirse en safetensors, es viable ajustar el modelo con LoRA o QLoRA sobre datos internos (soporte tecnico, documentacion legal, etc.) y redistribuir el resultado.
- Evaluacion comparativa interna: util como candidato en pruebas A/B frente a modelos densos de tamano similar para medir latencia, throughput y calidad en las tareas concretas de la organizacion antes de comprometerse con un proveedor.
- Generacion de codigo en pipelines de CI/CD: si se confirman las capacidades de codigo heredadas de Qwen3.5, podria integrarse en revisiones automatizadas de pull requests o generacion de tests, aunque requiere validacion previa por la ausencia de benchmarks.
- Procesamiento por lotes de documentos: la naturaleza MoE reduce el coste por token en cargas de trabajo de alto volumen, lo que lo hace apto para resumen o extraccion de informacion sobre grandes corpus, siempre que la longitud de contexto (no documentada) sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 72 GB solo para pesos, mas overhead de KV cache; requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- VRAM en cuantizacion de 8 bits: aproximadamente 36-40 GB, viable en una A100 40 GB o H100.
- VRAM en cuantizacion de 4 bits (GGUF Q4): en torno a 18-22 GB, lo que permite ejecucion en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o L40S para 8 bits; RTX 4090, RTX 3090 o RTX 5090 para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: si, en versiones GGUF de 4 bits en GPUs de 24 GB; en CPU requiere al menos 24-32 GB de RAM para cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI si el soporte de la arquitectura `qwen3_5_moe` esta implementado en esas herramientas (no confirmado); Hugging Face Inference Endpoints por la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 3B activos, el throughput por token deberia ser sustancialmente mayor que el de un denso de 36B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (kjarni-ai) | ~36B | no disponible (~3B por el sufijo) | no disponible | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3-30B-A3B (Alibaba) | 30,5B | ~3,3B | 32K-128K segun variante | Apache 2.0 | Hugging Face, amplia documentacion |
| Mixtral 8x7B (Mistral AI) | 46,7B | ~12,9B | 32K | Apache 2.0 | Hugging Face |
| DeepSeek-V2-Lite | 15,7B | ~2,4B | 32K | MIT (codigo) / licencia propia (pesos) | Hugging Face |

La comparacion con Qwen3-30B-A3B es la mas directa por tamano y filosofia de diseno, pero este ultimo cuenta con model card detallada y benchmarks publicados, mientras que la variante de kjarni-ai carece de ambos. Frente a Mixtral 8x7B, el modelo aqui descrito activa muchos menos parametros por token, lo que deberia traducirse en menor coste de inferencia, aunque sin datos de calidad no puede establecerse una equivalencia.

## Limitaciones y advertencias

- Model card vacia: no hay documentacion sobre entrenamiento, datos, alineacion ni evaluaciones; cualquier uso en produccion exige una evaluacion propia previa.
- Riesgo de alucinacion: desconocido y no mitigado por documentacion del autor; debe asumirse el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles; al no documentarse la composicion del corpus, no puede evaluarse el sesgo por idioma, genero o dominio.
- Idiomas: no se especifica que idiomas soporta; el rendimiento en castellano es incierto y requiere prueba empirica.
- Longitud de contexto: no documentada; planificar cargas de trabajo con contexto largo sin asumir una ventana concreta.
- Procedencia: el autor es un usuario individual (kjarni-ai) y no Alibaba; se trata de una publicacion derivada o reempaquetada, sin garantia de integridad ni de soporte por parte del desarrollador original.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que los pesos subyacentes de Qwen3.5 se distribuyan efectivamente bajo esa licencia y no bajo la licencia propia de Qwen.
- Soporte en herramientas: la integracion en vLLM, TGI o llama.cpp depende de que estas reconozcan la arquitectura `qwen3_5_moe`; verificar antes de disenar el despliegue.
- Repositorio de 93,9 GB: el almacenamiento y la transferencia de los pesos completos tienen un coste logistico relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-35B-A3B
- Repositorio de Qwen3.5 de Alibaba (referencia de la familia): no disponible en la informacion proporcionada
- Paper o blog oficial de Qwen3.5: no disponible en la informacion proporcionada
- Documentacion de llama.cpp (para GGUF): https://github.com/ggml-org/llama.cpp
- Documentacion de vLLM: https://docs.vllm.ai
- Hugging Face Inference Endpoints: https://huggingface.co/docs/inference-endpoints
