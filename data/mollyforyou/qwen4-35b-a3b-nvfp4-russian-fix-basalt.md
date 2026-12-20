# MollyForYou/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt es una compilación cuantizada en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MollyForYou para su uso con el runtime Basalt. Se trata de un modelo base de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del propio identificador. La compilación integra un adaptador LoRA denominado Russian Fix, orientado a mejorar la calidad de generación en ruso y a reducir la aparición de fragmentos en inglés o chino.

El modelo resuelve un problema concreto: los modelos multilingües de gran tamaño tienden a degradar la coherencia cuando se les fuerza a escribir en ruso, mezclando idiomas o produciendo traducciones literales. La LoRA se aplicó con factor de escala 1,0 sobre los pesos BF16 originales de la capa de salida, y tras la fusión esa capa se cuantizó a INT8 y se integró en el artefacto final de 34,38 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en GPUs con soporte NVFP4 (Blackwell y posteriores) con una huella de memoria notablemente reducida, y con una mejora documentada por el autor en pruebas en ruso frente a otras soluciones Multilingual Fix para Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B), segun el sufijo A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (cuerpo del modelo) e INT8 (capa de salida tras fusionar la LoRA) |
| Idiomas soportados | ru (ruso), segun la model card; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | basalt (runtime propietario del ecosistema Basalt); tamano del repositorio 34,4 GB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica principal de esta compilación es el pipeline de fusión y cuantización: se partió de los pesos BF16 originales de la capa de salida del modelo base, se aplicó el adaptador Qwen4-35B-A3B Russian Fix LoRA con factor de escala 1,0, se fusionó el resultado y se cuantizó la capa fusionada a INT8 antes de integrarla en el artefacto NVFP4 final. El autor indica que se verificaron las sumas de comprobación de todas las secciones del archivo. La cuantización NVFP4 reduce el peso en memoria a aproximadamente 4 bits por parámetro en el cuerpo del modelo, lo que explica que un modelo de 35B ocupe 34,38 GB.

## Capacidades

- Generación de texto en ruso con coherencia mejorada respecto al modelo base, según la model card.
- Reducción casi total de inserciones en inglés y chino durante la generación en ruso.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (capacidades concretas no detalladas en la información disponible).
- Soporte multilingüe del modelo base, aunque la compilación está optimizada para ruso.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de contenido en ruso para medios y marketing: el adaptador Russian Fix elimina las inserciones en inglés y chino que degradan la calidad del texto, por lo que la compilación es adecuada para redactar artículos, descripciones de producto y publicaciones en ruso sin postprocesado lingüístico.
- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno en ruso con una coherencia superior a la del modelo base; la ventana de contexto exacta no está disponible, pero el modelo base Qwen4-35B-A3B pertenece a una familia con contexto amplio.
- Asistentes de código para desarrolladores rusohablantes: el modelo base conserva capacidades de generación de código y la compilación mantiene la coherencia en ruso en las explicaciones y comentarios, lo que resulta útil en equipos que documentan en ruso.
- Traducción y localización de contenidos hacia ruso: la reducción de mezcla de idiomas hace que el modelo sea adecuado para tareas de traducción automática asistida donde la salida debe ser exclusivamente en ruso.
- Despliegue en infraestructura con GPUs Blackwell: al estar cuantizado en NVFP4, el modelo cabe en GPUs con soporte de cuantización de 4 bits nativa, lo que permite servir un MoE de 35B en un único acelerador de gama alta.
- Evaluación comparativa de adaptadores multilingües: el autor indica que esta compilación supera a otras soluciones Multilingual Fix para Basalt en pruebas en ruso, por lo que sirve como referencia en experimentos de ajuste lingüístico.
- Procesamiento de documentos en ruso con razonamiento: el modelo puede resumir, extraer información y responder preguntas sobre textos en ruso, aprovechando la arquitectura MoE para mantener un coste de inferencia bajo (3B parámetros activos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma que, en pruebas en ruso, la compilación muestra un mejor resultado frente a otras soluciones Multilingual Fix para Basalt, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 34,38 GB en disco; en NVFP4 el cuerpo del modelo ronda los 4 bits por parámetro, por lo que se estima un uso de VRAM en torno a 20-24 GB para los pesos, más la caché KV y el overhead del runtime (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: GPUs con soporte nativo de NVFP4, es decir, arquitectura Blackwell (B200, RTX 50xx). En GPUs sin soporte NVFP4 la ejecución requeriría de-cuantización o kernels de emulación, con penalización de rendimiento.
- Cabe en consumer GPU: previsiblemente en RTX 5090 (32 GB) si el runtime Basalt soporta la cuantización; no cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: runtime Basalt (formato propietario del ecosistema). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt | 35B totales / 3B activos | no disponible | Mejora en ruso segun el autor, sin cifras | Apache 2.0 | Hugging Face (formato basalt) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Referencia base | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | Compilacion Basalt sin adaptador ruso | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-Soviet.basalt | 35B totales / 3B activos | no disponible | Correcciones mas avanzadas segun el autor | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La compilación está optimizada exclusivamente para ruso; en otros idiomas puede degradar respecto al modelo base.
- El formato basalt es propietario del ecosistema Basalt, lo que limita la portabilidad a otros runtimes de inferencia.
- La cuantización NVFP4 e INT8 introduce pérdida de precisión respecto a los pesos BF16 originales; no se han publicado evaluaciones cuantitativas del impacto.
- Riesgo de alucinación inherente a los modelos de lenguaje de 35B; no hay datos específicos de evaluación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales no detalladas en la información disponible.
- El autor recomienda probar también la variante Soviet.basalt con correcciones más avanzadas, lo que sugiere que esta compilación no es la versión final del ajuste.
- No se dispone de información sobre sesgos, longitud de contexto efectiva ni rendimiento en tareas de código o matemáticas.
- El modelo tiene solo 1 like y 1.390 descargas en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MollyForYou/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilación Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Adaptador LoRA Russian Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Variante Soviet: https://huggingface.co/softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt
