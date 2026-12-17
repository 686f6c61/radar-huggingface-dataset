# Grimxlock/OMH-AlphaX

## Resumen

OMH-AlphaX es un ajuste fino mediante LoRA del modelo OMH-Alpha, desarrollado por el usuario Grimxlock y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 120.000 millones de parametros (segun la model card) construido sobre la arquitectura gpt_oss, con pesos en formato BF16 safetensors distribuidos en 73 shards que ocupan aproximadamente 233,7 GB en el repositorio.

El ajuste consiste en una epoca de LoRA sobre 15.000 ejemplos de entrenamiento, con 90 pasos completados y 5.717.195 tokens entrenados segun la model card. La mezcla de datos se centra en generacion de codigo Python, tareas de SQL, uso de herramientas (tool calling) y aritmetica. El modelo no cuenta con resultados de benchmarks ni evaluaciones de inferencia publicados, y el propio autor recomienda evaluarlo en cargas de trabajo independientes antes de confiar en el.

Su relevancia actual es limitada: se trata de un experimento de ajuste comunitario con cero descargas y cero likes en el momento de la consulta, sin validacion publica de rendimiento. Resulta util como referencia para quienes quieran reproducir el pipeline de merge de LoRA a BF16 o estudiar la mezcla de datos empleada, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (transformer, segun tags del repositorio) |
| Parametros totales | 120B (segun la model card; recuento sin verificar por Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (73 shards BF16 en el subdirectorio BF16-shards) y adaptador LoRA en la raiz del repositorio |

## Arquitectura y entrenamiento

El modelo parte de Grimxlock/OMH-Alpha (commit d4758eef20b15cad0b6827909c64318c98b3a754) y aplica un ajuste LoRA durante una epoca sobre 15.000 ejemplos. Segun la model card, el entrenamiento se ejecuto en Nebius con 90 pasos completados y 5.717.195 tokens procesados. No se detalla la configuracion del LoRA (rango, alpha, modulos objetivo) ni hiperparametros de optimizacion.

La mezcla de datos de entrenamiento comprende 10.500 ejemplos de Python procedentes de NVIDIA OpenCodeInstruct, 1.800 ejemplos de uso de herramientas y 1.500 de instrucciones adaptados de Gretel synthetic_text_to_sql y NVIDIA When2Call, y 1.200 ejemplos de aritmetica de DeepMind math_dataset. Las tareas de herramientas e instrucciones enfatizan SQL. El split de evaluacion contiene 750 ejemplos. El repositorio incluye tanto el adaptador LoRA original en la raiz como los pesos fusionados en BF16 dentro de BF16-shards, con su propio indice, tokenizador, licencia, SHA256SUMS y manifiesto de merge. La model card advierte explicitamente de no aplicar el adaptador separado sobre los pesos fusionados.

## Capacidades

- Generacion de texto conversacional en ingles (el resto de idiomas no esta documentado).
- Generacion de codigo Python, con enfasis en el dominio de OpenCodeInstruct.
- Generacion y manipulacion de SQL, incluyendo text-to-SQL.
- Uso de herramientas y function calling, entrenado con datos de When2Call.
- Razonamiento aritmetico basico, entrenado con math_dataset.
- Seguimiento de instrucciones, con 1.500 ejemplos especificos en la mezcla.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni soporte de agentes multi-paso mas alla del tool calling.

## Casos de uso

- Generacion de consultas SQL a partir de lenguaje natural: el modelo fue ajustado con 1.500 ejemplos de Gretel synthetic_text_to_sql y 1.800 de When2Call, por lo que es adecuado para prototipos de asistentes que traduzcan preguntas de negocio a consultas SQL sobre esquemas conocidos.
- Asistencia en programacion Python: los 10.500 ejemplos de OpenCodeInstruct lo orientan a completar funciones, generar tests y explicar codigo, siempre que se valide la salida en un entorno de ejecucion aislado.
- Integracion en pipelines de tool calling: puede actuar como planificador que decide que funcion invocar y con que argumentos en flujos de automatizacion, aunque requiere validacion estricta de esquemas porque no hay benchmarks publicados.
- Tutoria de aritmetica basica: los 1.200 ejemplos de math_dataset permiten usarlo en demos de resolucion de problemas numericos sencillos, no en razonamiento matematico avanzado.
- Base para experimentos de ajuste comunitario: al publicar el adaptador LoRA, los pesos fusionados y el manifiesto de merge, sirve como referencia reproducible para estudiar el pipeline de merge y la mezcla de datos.
- Evaluacion comparativa de tecnicas de fine-tuning: investigadores pueden medir el efecto de una epoca de LoRA sobre un modelo base de 120B en tareas de codigo y SQL usando el split de 750 ejemplos como punto de partida.
- Chat conversacional de dominio tecnico en ingles: el tag conversational indica que el modelo esta orientado a dialogos, aunque sin evaluacion publicada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han establecido mejoras de benchmark ni resultados de inferencia para esta version.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 fusionados ocupan mas de 234 GB segun la model card, por lo que la inferencia en BF16 requiere al menos 234 GB de memoria de GPU mas memoria adicional de runtime (KV cache, activaciones). No se publican pesos cuantizados.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU con H100 80GB (al menos 3-4 unidades) o A100 80GB (al menos 3-4 unidades). No es viable en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en BF16. No hay versiones GGUF ni cuantizadas publicadas, por lo que no se puede ejecutar en consumer GPU sin cuantizacion propia.
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype=torch.bfloat16` segun el ejemplo de la model card. vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo; llama.cpp requeriria conversion a GGUF no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo deriva de OMH-Alpha, que a su vez se basa en la familia gpt_oss, pero no se han encontrado cifras de rendimiento que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OMH-AlphaX | 120B (segun model card) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| OMH-Alpha (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos gpt_oss | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones de inferencia publicados: el rendimiento real es desconocido y el autor recomienda evaluar en cargas de trabajo independientes.
- El recuento de parametros de 120B esta sin verificar por Hugging Face y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo esta ajustado exclusivamente en ingles y en dominios concretos (Python, SQL, tool calling, aritmetica); el rendimiento fuera de esos dominios es incierto.
- Riesgo de alucinacion no cuantificado: al ser un ajuste LoRA de una epoca sobre 15.000 ejemplos, no hay garantia de fidelidad en tareas generales.
- Riesgo de sobreajuste a los formatos de los datasets de entrenamiento (OpenCodeInstruct, When2Call, synthetic_text_to_sql, math_dataset), lo que puede degradar el comportamiento conversacional general.
- La model card advierte de no aplicar el adaptador LoRA sobre los pesos fusionados de BF16-shards; cargar solo por el ID del repositorio puede seleccionar el adaptador de la raiz en lugar de los pesos fusionados.
- Requiere mas de 234 GB solo para los pesos, lo que limita su uso a infraestructura multi-GPU de gama alta.
- Aunque la licencia es Apache 2.0, el modelo base OMH-Alpha y la familia gpt_oss pueden tener condiciones adicionales no documentadas en esta ficha; conviene revisar las licencias de los modelos base antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Grimxlock/OMH-AlphaX
- Modelo base: https://huggingface.co/Grimxlock/OMH-Alpha
- Subdirectorio de pesos fusionados: https://huggingface.co/Grimxlock/OMH-AlphaX/tree/main/BF16-shards
- NVIDIA OpenCodeInstruct: no disponible en la informacion proporcionada
- NVIDIA When2Call: no disponible en la informacion proporcionada
- Gretel synthetic_text_to_sql: no disponible en la informacion proporcionada
- DeepMind math_dataset: no disponible en la informacion proporcionada
