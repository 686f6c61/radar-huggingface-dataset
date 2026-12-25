# ggufvault/granite-4.0-micro-i1-GGUF

## Resumen

Granite-4.0-micro (i1-GGUF) es la version cuantizada en formato GGUF del modelo base ibm-granite/granite-4.0-micro de IBM, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 3.402.836.480 parametros (3,40B) con arquitectura GraniteMoeHybridForCausalLM y una ventana de contexto maxima de 131.072 tokens (128K), disenado para despliegue local en entornos de consumo mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion reside en que ofrece cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS e IQ3_M) generadas con tecnicas de imatrix y protegidas con tensores de salida y embedding en Q8_0, lo que reduce el peso del modelo hasta aproximadamente 5,8 GB de repositorio manteniendo una calidad cercana al original. El modelo base esta bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

El modelo esta orientado a generacion conversacional, razonamiento tipo chain-of-thought, codigo y llamadas a herramientas (tool calling), con una plantilla de chat Jinja2 embebida en cada archivo GGUF que incluye soporte nativo para herramientas y documentos en etiquetas XML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer hibrido con componentes MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); los K-quants estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GraniteMoeHybridForCausalLM, una variante hibrida de tipo transformer con componentes de mezcla de expertos (MoE) propia de la familia Granite 4.0 de IBM. Se identifica como modelo causal de generacion de texto con capacidad de contexto extendida hasta 131.072 tokens. Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset y si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

En lo que respecta a esta version cuantizada, el autor ha aplicado cuantizacion no lineal IQ* con proteccion de tensores de salida y embedding en Q8_0. La calibracion se realizo sobre un corpus propio denominado bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, tool, code y CoT), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado de esta mezcla es estratificar multiples dominios: conversacion multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Soporte de tool calling / function calling mediante bloques XML de herramientas y llamadas JSON.
- Integracion de documentos en el prompt para respuestas ancladas a hechos (grounding documental).
- Razonamiento tipo chain-of-thought, incluyendo matematicas (el corpus de calibracion incluye GSM8K).
- Generacion y asistencia de codigo (corpus de calibracion incluye instrucciones de Python).
- Contexto extendido de 128K tokens para documentos largos o conversaciones extensas.
- Compatibilidad con sistemas de agentes multi-paso a traves del formato de llamada a herramientas.
- Compatibilidad directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se ha documentado soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno extensas aprovechando sus 128K tokens de contexto, con plantilla de chat preparada para gestionar roles de sistema, usuario y asistente.
- Asistentes con acceso a herramientas (tool calling): la plantilla embebida define explicitamente el formato XML para invocar funciones, ideal para agentes que consultan APIs internas o bases de datos.
- Resumen y respuestas sobre documentos largos (RAG): el soporte de bloques de documentos en el prompt permite anclar las respuestas a hechos proporcionados, reduciendo alucinaciones en tareas documentales.
- Generacion de codigo asistida en local: el modelo se ha calibrado con instrucciones de Python y puede integrarse en IDEs o editores mediante LM Studio o llama.cpp para autocompletado y generacion de funciones.
- Razonamiento matematico basico en entornos de bajo recurso: su tamano de 3,4B y cuantizaciones IQ permiten ejecutar problemas de aritmetica y problemas de palabras directamente en portatiles.
- Evaluacion y prototipado de pipelines LLM sin contenedores gestionados: gracias a la licencia Apache 2.0 y al formato GGUF, es adecuado para pruebas en estaciones de trabajo antes de migrar a modelos mayores.
- Generacion de codigo en CI/CD con validacion automatica: el modelo puede producir parches o tests en pipelines que consumen el GGUF a traves de Ollama y posteriores comprobaciones con linters o suites de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB para el conjunto de archivos del repositorio; en la practica, el uso de memoria depende de la cuantizacion seleccionada (IQ3_M sera el archivo mas pequeno, IQ4_NL el mas grande dentro de este repositorio).
- GPU recomendadas: GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones IQ3_M e IQ4_XS; A100 o H100 disponibles pero innecesarias dado el tamano.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB de VRAM para IQ3_M y 8 GB para IQ4_NL, dependiendo de la longitud de contexto utilizada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.0-micro-i1-GGUF | 3,40B | 128K | Apache 2.0 | GGUF en Hugging Face | Cuantizacion imatrix IQ de IBM Granite 4.0 Micro |
| ibm-granite/granite-4.0-micro (base) | 3,40B | 128K | Apache 2.0 | Pesos originales en Hugging Face | Modelo base del que se deriva la cuantizacion |
| ggufvault/granite-4.0-micro-GGUF | 3,40B | 128K | Apache 2.0 | GGUF en Hugging Face | K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo autor |

Rendimiento y benchmarks comparativos: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion proporcionada; el modelo base proviene de IBM, pero no se detallan sesgos especificos.
- Riesgo de alulcinacion: inherente a modelos de 3,4B y no cuantificado en esta ficha; conviene validar salidas en produccion, especialmente en tool calling.
- Limitaciones de idioma: la model card no especifica la lista de idiomas soportados; el castellano no esta confirmado como idioma de entrenamiento preferente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base ibm-granite/granite-4.0-micro por si anaden condiciones adicionales.
- Caveat de produccion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de calidad frente a pesos BF16/F16, especialmente en tareas de codigo y matematicas; para evaluaciones criticas conviene usar Q5_K_M o superiores.
- Los archivos IQ* requieren versiones recientes de llama.cpp u Ollama que soporten este tipo de cuantizacion no lineal.
- El modelo esta pensado para generacion de texto; no se documenta soporte multimodal, por lo que no debe usarse en tareas de vision o audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Repositorio de K-quants estandar del mismo autor: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
