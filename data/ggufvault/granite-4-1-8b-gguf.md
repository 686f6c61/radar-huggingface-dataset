# ggufvault/granite-4.1-8b-GGUF

## Resumen

`ggufvault/granite-4.1-8b-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.1-8b`, publicado por el usuario ggufvault el 24 de diciembre de 2026. El modelo base lo desarrolla IBM dentro de la familia Granite 4.1 y esta orientado a generacion de texto conversacional, con soporte explicito de plantillas de chat para llamadas a herramientas y uso de documentos en contexto.

El repositorio ofrece cuatro variantes estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp, pensadas para despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp. El modelo cuenta con 8.791.592.960 parametros, una ventana de contexto maxima de 131.072 tokens y arquitectura `GraniteForCausalLM`, todo bajo licencia Apache 2.0.

Su relevancia practica radica en que permite ejecutar un modelo de 8,8 B con contexto de 128 K en hardware de consumo, manteniendo el soporte de tool calling y de respuestas ancladas a documentos que define la plantilla de chat original de IBM. El repositorio acumula 1.692 descargas y un tamano total de 29,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal, clase de Hugging Face Transformers) |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repositorio hermano i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |
| Metodo de cuantizacion | Conversion K-Quant estatica con llama.cpp |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT) |
| Plantilla de chat | Jinja2 embebida en el GGUF, compatible con `--jinja` (6.099 caracteres, copiada del tokenizador del base) |
| Token EOS | `<\|end_of_text\|>` |
| Libreria declarada | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 29,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 8,79 B de parametros identificado como `GraniteForCausalLM`, la clase de modelo de la familia Granite de IBM implementada en Transformers. La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa; tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se conoce es la ventana de contexto maxima de 131.072 tokens y el diseno de la plantilla de chat.

La plantilla Jinja2 embebida en los archivos GGUF define tres modos de operacion: conversacion estandar, modo herramientas (las firmas de funciones se inyectan entre etiquetas XML `tools` y el modelo devuelve objetos JSON con nombre y argumentos dentro de etiquetas XML `tool_call`) y modo documentos (el contenido se inyecta entre etiquetas XML `documents` y se instruye al modelo a responder alineado estrictamente con los hechos proporcionados, avisando cuando la respuesta no esta en los documentos). Esta plantilla es la del modelo base y se replica sin cambios en el GGUF.

La cuantizacion se realizo con llama.cpp mediante el metodo de K-Quant estaticas. El corpus de calibracion empleado es `bartowski_v6`, una mezcla estratificada de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`; la mezcla cubre chat multi-turno, llamadas a funciones, razonamiento matematico con cadena de pensamiento y fragmentos de codigo Python. Esta calibracion multidisciplinar es relevante porque las K-Quant dependen del corpus usado para estimar la importancia de los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de mensajes de sistema.
- Llamadas a funciones y herramientas: la plantilla admite firmas de funciones y el modelo emite llamadas en JSON dentro de etiquetas XML `tool_call`.
- Respuestas guiadas por documentos: el modo documentos fuerza al modelo a ceñirse a los hechos aportados y a declarar cuando la informacion no esta disponible.
- Capacidad de agente multi-paso derivada del soporte de tool calling y del razonamiento con cadena de pensamiento contemplado en el corpus de calibracion.
- Razonamiento matematico y resolucion de problemas, respaldado por la inclusion de `openai/gsm8k` en la calibracion.
- Generacion de codigo, en particular Python, respaldada por `iamtarun/python_code_instructions_18k_alpaca` en la calibracion.
- Contexto largo de hasta 131.072 tokens, adecuado para tareas de recuperacion sobre muchos documentos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo maneja conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite arrastrar el historial completo de un cliente, politicas de la empresa y documentacion de producto sin truncar. El modo documentos de la plantilla obliga a que las respuestas se apoyen en la documentacion aportada y avisen cuando la consulta queda fuera de ella.
- Agentes con llamadas a herramientas: la plantilla define el formato exacto de `tool_call` con nombre y argumentos JSON, de modo que el modelo puede encadenar consultas a APIs internas, bases de datos o sistemas de ticketing dentro de un bucle de agente gestionado por el orquestador.
- Asistentes RAG sobre documentacion tecnica: con 128 K de contexto se pueden inyectar decenas de fragmentos recuperados de un indice vectorial en una sola peticion; el modo documentos del chat template instruye al modelo a ceñirse a esos fragmentos, reduciendo respuestas inventadas fuera de contexto.
- Generacion de codigo en local para entornos con requisitos de privacidad: las variantes Q4_K_M y Q5_K_M pueden ejecutarse en GPU de consumo o en CPU con llama.cpp u Ollama, lo que permite autocompletado y generacion de scripts Python sin enviar codigo a servicios externos, y clasificar con licencia Apache 2.0 incluso en entornos corporativos.
- Resolucion de problemas matematicos y razonamiento paso a paso: el modelo fue calibrado incluyendo GSM8K, y su tamano de 8,8 B lo hace util para tutoria o verificacion de calculos en pipelines de datos, siempre con revision humana.
- Analisis de documentos largos en procesos internos: contratos, informes tecnicos o transcripciones de hasta 128 K tokens se pueden procesar en una unica peticion para extraer resumenes, obligaciones o campos estructurados, sin necesidad de fragmentar y recomponer.
- Despliegue embebido en estaciones de trabajo de desarrolladores: la disponibilidad en GGUF junto con la plantilla Jinja2 permite cargarlo en Ollama, LM Studio o Jan y exponer una API compatible con OpenAI mediante llama.cpp server, integrarlo en IDE o en scripts de automatizacion local.

## Benchmarks y rendimiento

El autor del repositorio GGUF no publica resultados de benchmarks propios, y la model card del base cuantizado no los reproduce. La unica seccion relacionada es la de calibracion, que indica el corpus usado para generar las K-Quant y no cifras de evaluacion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos): Q8_0 aproximadamente 9,5-10 GB; Q6_K aproximadamente 7,5-8 GB; Q5_K_M aproximadamente 6,5-7 GB; Q4_K_M aproximadamente 5,5-6 GB. Hay que sumar la memoria del contexto KV cache, que crece con la longitud de secuencia; con 128 K tokens el cache es considerable y puede añadir varios GB segun la configuracion de llama.cpp.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128 K y carga concurrente; RTX 4090 (24 GB) para Q8_0 con margen amplio y contexto largo; RTX 3090, RTX 4080 o RTX 4070 Ti (12-16 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- En GPU de consumo: si cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores con Q4_K_M y contextos de 8 K a 32 K; en tarjetas de 8 GB solo cabe ejecutando parcialmente en CPU o con cuantizaciones de menor calidad disponibles en el repositorio i1-GGUF.
- Opciones de despliegue: llama.cpp (CLI y server), Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints. Tambien es posible usarlo a traves de Transformers tras convertir el GGUF, aunque lo natural es el ecosistema llama.cpp.
- Latencia y throughput: no se han publicado mediciones de latencia ni tokens por segundo en la informacion disponible; dependen de la cuantizacion elegida, del hardware y del modelo de offload.

## Comparativa con modelos similares

No se dispone de datos de benchmarks verificables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas objetivas de repositorio y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato de distribucion | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-8b-GGUF (ggufvault) | 8,79 B | 131.072 | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Quantizacion comunitaria del base |
| ibm-granite/granite-4.1-8b (base) | 8,79 B | 131.072 | apache-2.0 | Safetensors (no indicado en la info) | Repositorio oficial |
| granite-4.1-8b-i1-GGUF (ggufvault) | 8,79 B | 131.072 | apache-2.0 | GGUF con imatrix (IQ4_NL, IQ4_XS, IQ3_M, ...) | Variante alternativa del mismo cuantizador |
| Otros modelos de ~8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal entre el repositorio de cuantizaciones estaticas y el repositorio `i1-GGUF` del mismo autor es el metodo de cuantizacion: K-Quant estaticas con calibracion bartowski_v6 frente a cuantizaciones ponderadas con iMatrix. La eleccion depende de la relacion calidad/espacio que requiera el despliegue.

## Limitaciones y advertencias

- No se han publicado evaluaciones de rendimiento ni de calidad para las cuantizaciones de este repositorio; la perdida de calidad por cuantizacion no ha sido medida por el autor.
- Ausencia de datos sobre idiomas soportados: la plantilla de chat esta en ingles y la informacion disponible no confirma un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo causal, puede emitir hechos incorrectos; el modo documentos de la plantilla mitiga el problema pero no lo elimina, puesto que el modelo puede ignorar la instruccion de ceñirse a las fuentes.
- Las llamadas a herramientas se emiten como texto XML/JSON dentro de etiquetas `tool_call`; el orquestador debe parsearlas y validar los argumentos antes de ejecutarlas, y debe gestionar los casos en que el modelo llama a una herramienta inexistente.
- El contexto de 131.072 tokens exige un KV cache grande; usarlo completo en GPU de consumo puede provocar OOM o ralentizacion severa.
- El token EOS declarado es `<\|end_of_text\|>`; no configurar correctamente los parametros de parada puede producir generaciones desbordadas.
- La cuantizacion no tiene por que ser compatible con todas las versiones de llama.cpp; conviene verificar la version del runtime antes de desplegar en produccion.
- El repositorio esta mantenido por un cuantizador comunitario (ggufvault), no por IBM; para cuestiones de licencia, seguridad o trazabilidad conviene referirse al repositorio oficial del modelo base.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero conviene conservar los avisos de licencia y no usar marcas o nombres de IBM de forma que sugiera endorsement (la informacion disponible no detalla condiciones adicionales de marca, por lo que conviene revisar los terminos oficiales del modelo base).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio hermano con cuantizaciones iMatrix: https://huggingface.co/ggufvault/granite-4.1-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Otros enlaces (papers, blog de IBM, demos): no disponibles en la informacion proporcionada.
