# harsha-vizzhy/Vizzhy-BioLLM-14B

## Resumen

Vizzhy BioLLM 14B es un modelo de lenguaje de 14.700 millones de parametros publicado por harsha-vizzhy como base de la plataforma Vizzhy Bio Intelligence, orientada a construir un modelo unico y evolutivo de salud humana. Se trata de un ajuste fino (finetune) del modelo Qwen2.5-14B-Instruct de Alibaba Cloud, distribuido en formato GGUF cuantizado en 4 bits (Q4_K_M) con un tamano aproximado de 9 GB, y con una ventana de contexto de hasta 32.000 tokens.

El modelo esta pensado como nucleo linguistico para responder preguntas sobre genes, variantes, biomarcadores, enfermedades, farmacos y ensayos clinicos dirigidas a pacientes, medicos, investigadores y sistemas sanitarios. En esta version v0.1 se trata de un modelo base previo al entrenamiento bioespecializado: la hoja de ruta del autor contempla en v0.2 el ajuste fino con datos biomedicos curados, en v0.3 el uso de herramientas contra bases de datos vivas (ClinVar, UniProt, Open Targets, Europe PMC, ClinicalTrials.gov, openFDA, ChEMBL) y en v1.0 el entrenamiento con datos consentidos y anonimizados de Vizzhy junto con la integracion de BioTwin.

Su relevancia actual es limitada pero clara: ofrece un punto de partida reproducible y ligero (licencia Apache 2.0, ejecutable con llama.cpp en 10-12 GB de RAM o en una GPU de 12 GB o superior) para quien quiera construir o evaluar un asistente biomedico en ingles, aunque todavia no incorpora el entrenamiento especializado que da sentido al proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.000 tokens |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M); no se indican otras variantes |
| Idiomas soportados | Ingles y otros 29 idiomas (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14.700 millones de parametros con atencion completa y ventana de contexto de hasta 32.000 tokens. El autor no publica detalles adicionales sobre la configuracion interna (numero de capas, dimensiones, cabezas de atencion) ni sobre posibles modificaciones estructurales.

En cuanto al entrenamiento, la informacion disponible indica unicamente que se trata de un finetune sobre Qwen2.5-14B-Instruct, que la cuantizacion GGUF la realizo bartowski y que esta version v0.1 es un modelo base previo al entrenamiento bioespecializado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas propias como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y otros 29 idiomas, con capacidad conversacional multi-turno.
- Respuesta a preguntas sobre genes, variantes, biomarcadores, enfermedades, farmacos y ensayos clinicos (objetivo declarado, aunque el ajuste bioespecializado llega en v0.2).
- Razonamiento y generacion de codigo heredados de Qwen2.5-14B-Instruct.
- Soporte de chat mediante plantilla de mensajes (role/content) a traves de llama.cpp.
- Capacidad de ejecucion local en CPU o GPU con cuantizacion de 4 bits.
- No se documenta soporte de tool calling, uso de agentes, modo de razonamiento explicito, vision ni audio en esta version.

## Casos de uso

- Asistente de consulta genetica para investigacion: el modelo puede responder preguntas sobre la funcion de genes concretos (por ejemplo, BRCA1) en un entorno de laboratorio, aprovechando la ventana de 32.000 tokens para incluir fragmentos de literatura o anotaciones.
- Apoyo a la educacion biomedica: explicar conceptos clinicos complejos (por ejemplo, una puntuacion de calcio coronario) en lenguaje llano para estudiantes o pacientes, con la advertencia de que no sustituye el juicio clinico.
- Prototipado de asistentes sanitarios en ingles: servir como nucleo linguistico de un chatbot que luego se conectara a bases de datos publicas en la fase v0.3 de la hoja de ruta.
- Generacion de resumenes de literatura biomedica: con 32.000 tokens de contexto se pueden procesar articulos o revisiones extensas y producir resumenes estructurados.
- Evaluacion comparativa de modelos biomedicos: al estar disponible en GGUF y bajo Apache 2.0, sirve como referencia base frente a la que medir el efecto del ajuste fino bioespecializado de versiones posteriores.
- Despliegue en entornos con recursos limitados: ejecutable con 10-12 GB de RAM o en una GPU de 12 GB, es adecuado para pruebas locales en estaciones de trabajo de investigacion sin infraestructura de servidor.
- Integracion en pipelines de extraccion de informacion: clasificacion y normalizacion de entidades biomedicas (genes, farmacos, enfermedades) en textos en ingles, siempre que se valide la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 10-12 GB de RAM o una GPU de 12 GB o superior para la cuantizacion Q4_K_M (unos 9 GB de pesos).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). No se aportan mediciones especificas por modelo.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con la cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf` o la libreria `llama_cpp` de Python); no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vizzhy BioLLM 14B | 14,7B | 32K | Apache 2.0 | GGUF Q4_K_M | Finetune base de Qwen2.5-14B-Instruct, sin entrenamiento bioespecializado aun |
| Qwen2.5-14B-Instruct | 14,7B | 32K (hasta 128K en variantes) | Apache 2.0 | Safetensors, GGUF | Modelo original del que deriva; capacidades generales |
| BioMistral-7B | 7B | 4K-8K (segun variante) | Apache 2.0 | Safetensors, GGUF | Modelo biomedico de menor tamano, entrenado sobre Mistral |
| Meditron-7B/70B | 7B/70B | 4K-8K | Llama 2 (uso restringido) | Safetensors | Modelo medico basado en Llama 2, con licencia mas restrictiva |

La comparativa se limita a caracteristicas estructurales y de licencia: no hay datos de benchmarks publicados para Vizzhy BioLLM 14B que permitan comparar rendimiento.

## Limitaciones y advertencias

- La version v0.1 es un modelo base sin el ajuste fino bioespecializado prometido para v0.2, por lo que su calidad en tareas biomedicas especificas no esta demostrada.
- Riesgo de alucinacion en contenidos clinicos: el propio autor advierte de que las salidas no constituyen diagnostico, prescripcion ni sustituto del juicio clinico.
- Uso declarado solo para investigacion y educacion; aunque la licencia Apache 2.0 permite uso comercial, el autor restringe explicitamente el proposito a investigacion y educacion.
- Idiomas: la model card indica ingles y otros 29 idiomas, pero no se documenta el nivel de calidad por idioma ni se garantiza el rendimiento en castellano.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Sin soporte documentado de tool calling ni de conexion a bases de datos en esta version (previsto para v0.3).
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia comunitaria de uso ni validacion independiente.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales en safetensors; no se publican comparativas de degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/harsha-vizzhy/Vizzhy-BioLLM-14B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
