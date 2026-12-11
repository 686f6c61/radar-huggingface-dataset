# mradermacher/Llama-3-Open-Ko-8B-GGUF

## Resumen

Llama-3-Open-Ko-8B-GGUF es la version cuantizada en formato GGUF del modelo beomi/Llama-3-Open-Ko-8B, un ajuste fino del modelo base Llama-3-8B de Meta orientado al coreano. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, manteniendo la licencia original Llama 3. El modelo resuelve el problema de desplegar un modelo de 8.000 millones de parametros con capacidades mejoradas en coreano sobre hardware de consumo, ofreciendo una bateria de cuantizaciones estaticas que van desde 3,3 GB (Q2_K) hasta 16,2 GB (f16).

La arquitectura subyacente es un transformer decoder-only de la familia Llama 3, con 8.030.261.248 parametros totales segun los safetensors del modelo base. El ajuste fino original de beomi esta disenado para mejorar el rendimiento en coreano manteniendo competencia en ingles, y esta version GGUF conserva ambas capacidades linguisticas. La relevancia actual radica en que permite ejecutar un modelo bilingue en/ko de 8B en GPUs consumer mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de infraestructura de datacenter.

El repositorio incluye tanto cuantizaciones estaticas (este repo) como cuantizaciones ponderadas/imatrix en un repositorio hermano, lo que da al usuario opciones de calidad frente a tamano segun sus restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 soporta 8K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base beomi/Llama-3-Open-Ko-8B es un ajuste fino de Llama-3-8B de Meta. La arquitectura es un transformer decoder-only estandar de la familia Llama 3, con 8.030 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del ajuste fino, la composicion exacta del dataset coreano utilizado, ni si se emplearon tecnicas de RLHF o DPO en el proceso de alineamiento. El modelo esta etiquetado como "conversational", lo que indica que fue ajustado para uso dialogico.

La contribucion de este repositorio es exclusivamente la cuantizacion: mradermacher aplica cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) sobre el modelo base en formato Hugging Face y lo convierte a GGUF. No se modifica la arquitectura ni los pesos mas alla de la reduccion de precision. El repositorio hermano i1-GGUF ofrece cuantizaciones ponderadas con imatrix, que suelen preservar mejor la calidad en tamanos pequenos.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y respuesta a instrucciones heredadas del ajuste de Llama 3.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no verificada especificamente para el ajuste coreano).
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Capacidades multilingues limitadas a en y ko segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano gracias a su ajuste fino especifico, desplegado via llama.cpp u Ollama en servidores con GPU modesta.
- Traduccion en/ko asistida: util para pre-traducir o generar borradores en pares ingles-coreano, con revision humana posterior, aprovechando el bilingüismo del ajuste.
- Procesamiento de documentos coreanos en local: resumen y extraccion de informacion de textos en coreano sin enviar datos a APIs externas, usando la cuantizacion Q4_K_M en una GPU consumer.
- Prototipado rapido de chatbots bilingues: al caber en 5 GB (Q4_K_M), permite iterar en portatiles con GPU de 8 GB de VRAM.
- Educacion y tutoria en coreano: generacion de explicaciones y material didactico en coreano con despliegue on-premise.
- Investigacion en NLP coreano: base cuantizada para experimentos de evaluacion comparativa de cuantizaciones (Q4 vs Q8 vs f16) sobre tareas en coreano.
- Despliegue en entornos con restricciones de red: al ser un archivo GGUF unico, se puede distribuir y ejecutar offline en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 con contextos largos o alto throughput.
- Cabe en GPU consumer: si, desde una GTX 1060 6 GB (Q3_K_M) o RTX 3060 12 GB (Q4-Q5 con contexto amplio).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de la publicacion (verificar version).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3-Open-Ko-8B-GGUF (este) | 8,03B | no disponible | en, ko | llama3 | GGUF |
| beomi/Llama-3-Open-Ko-8B (base) | 8,03B | no disponible | en, ko | llama3 | safetensors |
| Llama-3-8B-Instruct (Meta) | 8,03B | 8K (segun documentacion de Meta) | multilingue | llama3 | safetensors/GGUF |
| EXAONE-3.5-7.8B-Instruct (LG AI) | 7,8B | 32K (segun documentacion de LG) | en, ko | EXAONE license | safetensors |

La comparativa se limita a datos estructurales; no hay benchmarks publicados en la informacion disponible para comparar rendimiento real entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del corpus de entrenamiento de Llama 3 y del ajuste fino coreano.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; no se documenta mitigacion especifica.
- Limitaciones de contexto o idioma: solo se declaran en y ko; el rendimiento en otros idiomas puede degradarse notablemente. La longitud de contexto no se confirma en esta ficha.
- Restricciones de licencia: licencia Llama 3 Community License; requiere cumplir la politica de uso aceptable de Meta y, para usuarios con mas de 700 millones de usuarios mensuales, solicitar licencia comercial adicional. Verificar el archivo LICENSE del modelo base.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. Las cuantizaciones i1 (imatrix) del repositorio hermano suelen ofrecer mejor relacion calidad/tamano.
- El modelo esta etiquetado como "conversational" pero no se documenta un formato de prompt especifico en la informacion disponible; verificar la plantilla de chat del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3-Open-Ko-8B-GGUF
- Repositorio i1-GGUF (imatrix): https://huggingface.co/mradermacher/Llama-3-Open-Ko-8B-i1-GGUF
- Modelo base: https://huggingface.co/beomi/Llama-3-Open-Ko-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3-Open-Ko-8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
