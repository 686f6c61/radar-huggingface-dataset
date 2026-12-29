# luminas-ai/Luminas-Aether

## Resumen

Luminas Aether es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso, de caracter experimental, desarrollado por Luminas AI. Se distribuye como un ajuste fino de instrucciones orientado a asistencia conversacional, programacion, razonamiento y resolucion estructurada de problemas. Su arquitectura parte de un transformer de 20 capas con 19 capas MoE, 64 expertos enrutados y 1 experto compartido por capa, con enrutamiento top-8 y una dimension oculta de 1024.

El modelo cuenta con aproximadamente 1.039 millones de parametros totales y un vocabulario de 50.304 tokens. Su relevancia actual es limitada pero ilustrativa: se presenta como una exploracion accesible y de bajo coste de arquitecturas MoE ligeras, con pesos en FP32 y formato safetensors, bajo licencia Apache-2.0. El ajuste se realizo sobre un subconjunto de hasta 3.000 ejemplos de HuggingFaceH4/ultrachat_200k (split train_sft), con secuencias de hasta 256 tokens.

Es importante senalar que se trata de una liberacion experimental: los pesos de los expertos permanecieron congelados durante el ajuste, solo se adaptaron las proyecciones de atencion mediante LoRA y las matrices de enrutamiento de las 19 capas MoE. No hay resultados publicados de benchmarks ni validacion independiente de rendimiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Mixture-of-Experts) |
| Parametros totales | Aproximadamente 1.039 B (1.037.122.752 segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con maximo de 256 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

Aether emplea un transformer de tipo Mixture-of-Experts disperso con 20 capas, de las cuales 19 son capas MoE. Cada capa MoE dispone de 64 expertos enrutados y 1 experto compartido, con seleccion top-8. La dimension oculta es de 1024 y el vocabulario de 50.304 tokens. El modelo combina adaptacion LoRA en las proyecciones de atencion (Q, K, V y O) con matrices de enrutamiento MoE entrenables; los pesos de los expertos permanecieron congelados. No es un modelo entrenado desde inicializacion aleatoria, sino un ajuste fino sobre una base previa.

El entrenamiento se realizo en dos fases. La primera, de ajuste general de instrucciones, uso hasta 3.000 ejemplos del split train_sft de HuggingFaceH4/ultrachat_200k, con longitud maxima de secuencia de 256 tokens, optimizador AdamW, tasa de aprendizaje 5e-5, acumulacion de gradientes de 8 y 150 actualizaciones del optimizador. La segunda, una etapa separada de adaptacion de identidad, reforzo el comportamiento como asistente de IA de Luminas AI, con enfasis en comunicacion clara, asistencia de codigo, depuracion, razonamiento estructurado y manejo honesto de la incertidumbre. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia multi-turno.
- Asistencia de programacion y depuracion segun la identidad declarada por el desarrollador.
- Razonamiento estructurado y resolucion de problemas paso a paso.
- Seguimiento de instrucciones en un formato de chat (chat template).
- Identidad de asistente definida y manejo explicito de la incertidumbre.
- El uso de herramientas (tool calling) no esta integrado; requiere una aplicacion o runtime externo.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento especial.
- No se documenta soporte de agentes ni razonamiento multi-paso avanzado.

## Casos de uso

- Asistencia conversacional de proposito general: el modelo puede mantener dialogos de corta duracion en ingles y responder a instrucciones directas, adecuado por su formato de chat y su ajuste sobre ultrachat_200k, aunque su ventana de contexto no esta validada.
- Prototipado de aplicaciones de chat: sirve como base para experimentar con arquitecturas MoE ligeras en entornos de investigacion, dado su tamano de aproximadamente 1.039 B de parametros y licencia permisiva.
- Generacion de texto en pipelines de investigacion: util para pruebas de inferencia con transformers, evaluacion de enrutamiento MoE y experimentos de adaptacion LoRA.
- Asistencia basica de codigo en entornos controlados: puede emplearse para sugerencias y explicaciones de fragmentos cortos, siempre con revision humana y sin garantias de rendimiento en tareas complejas.
- Educacion y demostraciones tecnicas: apropiado para ilustrar el funcionamiento interno de un MoE disperso con expertos compartidos y enrutamiento top-8.
- Experimentacion con ajuste fino: su licencia Apache-2.0 y formato safetensors facilitan reentrenar routers o adaptadores LoRA para tareas especificas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 4,2 GB solo para pesos (1.037.122.752 parametros x 4 bytes), mas el overhead de activaciones y cache KV, que en la practica puede elevar el consumo por encima de 5-6 GB segun la longitud de secuencia.
- El modelo cabe en GPU de consumo con 8 GB o mas (por ejemplo, RTX 3070, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) si se ejecuta en FP32 con margen suficiente para activaciones.
- Para despliegues mayores, son adecuadas GPU de datacenter como A100 o H100, aunque el modelo es pequeno para ellas.
- Opciones de despliegue: la model card documenta carga con transformers 4.46.3, torch, huggingface_hub y safetensors, usando trust_remote_code (codigo personalizado). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; dado el uso de custom_code, la conversion a GGUF o su integracion en motores de inferencia alternativos no esta verificada.
- Latencia y throughput estimados: no disponibles.
- El repositorio ocupa 12,2 GB, lo que sugiere la presencia de artefactos adicionales ademas de los pesos FP32.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con modelos de la misma categoria y tamano; no hay benchmarks publicados ni alternativas documentadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Luminas-Aether | Aproximadamente 1.039 B | No disponible | Apache-2.0 | Experimental |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Liberacion experimental: ajustada sobre un subconjunto muy reducido (hasta 3.000 ejemplos) y con solo 150 actualizaciones del optimizador.
- Los pesos de los expertos permanecieron congelados, por lo que la capacidad efectiva de los expertos no se adapto a la tarea de instrucciones.
- Longitud de contexto no validada independientemente; el entrenamiento se realizo con un maximo de 256 tokens, por lo que el rendimiento en secuencias largas es incierto.
- No existen benchmarks de codigo ni de razonamiento establecidos.
- Soporte exclusivo de ingles; no se documentan capacidades multilingues.
- El uso de herramientas requiere un runtime externo y no viene integrado.
- Riesgo de alucinacion y de respuestas imprecisas inherente a un ajuste tan limitado.
- Sesgos conocidos: no documentados, aunque la fuente de datos (ultrachat_200k) puede introducir sesgos propios de conversaciones sinteticas.
- Sin declaracion de paridad con modelos comerciales frontera.
- La carga requiere trust_remote_code, lo que implica ejecutar codigo personalizado del repositorio y debe evaluarse en entornos de produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion segun los archivos LICENSE y NOTICE incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/luminas-ai/Luminas-Aether
- Dataset de ajuste: HuggingFaceH4/ultrachat_200k (disponible en Hugging Face)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
