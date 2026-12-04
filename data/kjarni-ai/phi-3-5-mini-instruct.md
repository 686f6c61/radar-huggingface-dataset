# kjarni-ai/Phi-3.5-mini-instruct

## Resumen

Phi-3.5-mini-instruct es un modelo de lenguaje de tipo transformer decoder-only desarrollado originalmente por Microsoft, distribuido en este repositorio por el usuario kjarni-ai. Con 3.821.079.552 parametros totales (aproximadamente 3.8 mil millones), se posiciona en la gama de modelos pequenos optimizados para instrucciones, pensado para tareas de razonamiento, generacion de codigo y conversacion con un equilibrio entre calidad y coste computacional.

El modelo pertenece a la familia Phi-3.5 de Microsoft, que se caracteriza por un entrenamiento intensivo en datos sinteticos y filtrados de alta calidad, lo que le permite competir con modelos de mayor tamano en benchmarks de razonamiento y matematicas. Su ventana de contexto es de 128.000 tokens, una de las mas amplias de su categoria.

La relevancia de esta ficha radica en que el repositorio incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos de servidor como en hardware de consumo. No obstante, la model card del autor esta practicamente vacia ("Card in progress"), por lo que gran parte de los datos tecnicos proceden de la familia Phi-3.5-mini-instruct de Microsoft y de la informacion estructural del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3.5) |
| Parametros totales | 3.821.079.552 (~3.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (familia Phi-3.5-mini) |
| Tipos de cuantizacion | GGUF (incluye variantes con imatrix); safetensors en BF16/FP16 |
| Idiomas soportados | no disponible en el repositorio; la familia Phi-3.5 soporta principalmente ingles y multilingue limitado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, siguiendo el diseno de la familia Phi-3.5-mini de Microsoft. El modelo no emplea mezcla de expertos, por lo que los 3.8 mil millones de parametros se activan en su totalidad en cada paso de inferencia. El repositorio incluye codigo personalizado (tag `custom_code`), lo que implica que la carga del modelo requiere confiar en implementaciones remotas o revisar el codigo empaquetado.

En cuanto al entrenamiento, la model card del repositorio no aporta informacion sobre el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La familia Phi-3.5 de Microsoft se entreno con una mezcla de datos web filtrados, datos sinteticos generados por modelos mayores y datos especificos de razonamiento y codigo, seguida de ajuste por instrucciones y preferencias, pero estos detalles no estan confirmados en este repositorio concreto. El tag `imatrix` en los GGUF sugiere que las cuantizaciones se generaron usando matrices de importancia para preservar la calidad en precision reducida.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones multi-turno.
- Razonamiento logico y matematico de nivel medio, herencia de la familia Phi-3.5.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, etc.).
- Soporte de tool calling / function calling segun el formato de la familia Phi-3.5 (no confirmado en este repositorio).
- Capacidad de razonamiento multi-paso y uso como base para agentes simples.
- Capacidades multilingues limitadas; el foco principal es el ingles.
- No se ha confirmado vision ni audio en esta variante (la familia Phi-3.5 incluye variantes multimodales separadas).

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar funciones, explicar errores y generar tests unitarios, con un tamano que permite ejecucion local en GPUs de consumo.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 128k tokens) para mantener historial de cliente y politicas en una sola ventana.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos o informes extensos gracias a la ventana de contexto ampliada.
- Generacion de codigo en pipelines de CI/CD: integrable via API compatible con endpoints para revisiones automatizadas y sugerencias de parches.
- Chatbot educativo y tutoria: explicaciones paso a paso de conceptos de matematicas y ciencias, adecuado por su entrenamiento en razonamiento.
- Prototipado rapido de agentes: su soporte de tool calling (segun familia) permite construir flujos de agentes con llamadas a APIs externas en entornos de desarrollo.
- Despliegue en edge o on-premise: las versiones GGUF permiten ejecucion en portatiles y servidores sin GPU dedicada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas y no se dispone de datos verificados para esta distribucion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7.6-8 GB (pesos) mas overhead de KV cache, lo que situa el total en torno a 9-11 GB para contextos moderados.
- VRAM estimada en cuantizacion Q4_K_M (GGUF): aproximadamente 2.5-3 GB de pesos, con un total practico de 3.5-5 GB.
- GPU recomendadas: A100 40GB o H100 para despliegues de alta concurrencia y contexto completo; RTX 4090 (24 GB) para inferencia comoda en BF16 con contexto largo; RTX 3060/4060 (8-12 GB) suficientes en cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando GGUF cuantizado; en 16-24 GB se puede ejecutar en BF16.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en servidor; el tag `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-3.5-mini-instruct (este repo) | 3.8B | 128k | apache-2.0 | safetensors, GGUF |
| Microsoft Phi-3.5-mini-instruct (original) | 3.8B | 128k | MIT | safetensors, GGUF |
| Llama 3.2 3B Instruct | 3.2B | 128k | Llama 3.2 Community | safetensors, GGUF |
| Qwen2.5 3B Instruct | 3.1B | 32k | apache-2.0 | safetensors, GGUF |

El modelo compite directamente con Llama 3.2 3B y Qwen2.5 3B en la categoria de modelos pequenos para instrucciones. Frente a ellos, destaca por su contexto de 128k y licencia permisiva, aunque la falta de benchmarks publicados en este repositorio impide una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card esta vacia ("Card in progress"), por lo que no hay garantias documentadas sobre el proceso de entrenamiento ni sobre la integridad de los pesos.
- El repositorio incluye `custom_code`, lo que obliga a revisar el codigo remoto antes de cargar el modelo en produccion (riesgo de ejecucion de codigo no auditado).
- Riesgo de alucinacion inherente a modelos de 3.8B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Sesgos potenciales heredados de los datos de entrenamiento de la familia Phi-3.5, no documentados en este repositorio.
- Soporte multilingue limitado; el rendimiento en castellano puede ser inferior al de modelos especificamente multilingues.
- Aunque la licencia es apache-2.0, conviene verificar que la redistribucion de pesos por parte de kjarni-ai cumple los terminos originales de Microsoft.
- El rendimiento en contextos cercanos a 128k tokens puede degradarse y aumentar considerablemente el uso de memoria KV cache.
- No se dispone de informacion sobre el proceso de cuantizacion mas alla del tag `imatrix`; validar la calidad de los GGUF antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/Phi-3.5-mini-instruct
- Modelo original de Microsoft (referencia de la familia): https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Paper de Phi-3 (referencia tecnica): https://arxiv.org/abs/2404.14219
