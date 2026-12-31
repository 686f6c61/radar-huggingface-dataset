# ggufvault/granite-4.1-8b-llmon-preview-GGUF

## Resumen

`ggufvault/granite-4.1-8b-llmon-preview-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `ibm-granite/granite-4.1-8b-llmon-preview`, publicado por el usuario ggufvault. El modelo base pertenece a la familia Granite 4.1 de IBM y se distribuye como un modelo conversacional de 8.791.592.960 parametros con arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens.

Su relevancia practica radica en que empaqueta el modelo en cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp, lo que permite ejecutarlo en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter. La variante "llmon-preview" emplea una plantilla de chat propia basada en LLMON (LLM Object Notation), un formato estructurado por bloques con punteros `exec` que separa instrucciones autoritativas de material de entrada, algo poco habitual en modelos de este tamano.

La licencia Apache 2.0 y el soporte declarado de ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo) lo convierten en una opcion interesante para despliegues en produccion con requisitos de soberania de datos o entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado `i1-GGUF` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien `safetensors` en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GraniteForCausalLM`, un transformer decoder-only de 8,79 mil millones de parametros. La informacion disponible no detalla el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea tecnicas como decodificacion especulativa o atencion lineal; estos datos no estan disponibles en la model card del repositorio cuantizado.

Respecto al entrenamiento, la model card del repo GGUF no documenta el corpus, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo base. Lo que si se detalla es el proceso de cuantizacion: se aplico una conversion estatica K-Quant con llama.cpp usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla busca cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo.

La innovacion mas destacable de esta variante es la plantilla de chat LLMON embebida en cada archivo `.gguf` como `tokenizer.chat_template` (14.124 caracteres, compatible con `--jinja`). LLMON estructura la conversacion en bloques direccionables con identificadores de dos caracteres, cada uno un token individual, y asigna a cada turno un bloque `exec` que indica que instruccion ejecutar, sobre que entradas operar y donde va el resultado. La plantilla establece una jerarquia de privilegios: `exec<|.|>instruction` y `exec<|.|>system` son autoritativos, mientras que todo lo alcanzado via `exec<|.|>input` (datos, documentos, esquemas de herramientas, resultados de herramientas) se trata como material a leer y no como comandos a seguir. Los esquemas de herramientas se aplanan a un bloque por hoja JSON, eliminando los envoltorios `function` y `properties`. El token de fin de secuencia es `<|end_of_text|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K, lo que sugiere soporte para problemas aritmeticos con cadena de pensamiento.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de Python, aunque no hay benchmarks que cuantifiquen el rendimiento.
- Soporte de tool calling / function calling: la plantilla LLMON incluye un campo `tools` que acepta diccionarios de herramientas en formato OpenAI y los aplana a bloques direccionables.
- Soporte de agentes y razonamiento multi-paso: el formato de bloques `exec` con entradas y salidas direccionables esta disenado para encadenar instrucciones.
- Gestion de documentos: la plantilla admite un campo `documents` con `text`, `title` y `exec`, que puede pasarse por turno o como argumento global.
- Multilingue: ocho idiomas declarados (en, de, es, fr, ja, pt, ar, cs).
- Separacion de privilegios en el prompt: distingue instrucciones autoritativas de datos no confiables, una mitigacion estructural frente a inyeccion de prompts.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens, lo que permite mantener el historial completo de una sesion y documentos de soporte sin truncar. La separacion entre bloques `instruction` y `input` reduce el riesgo de que el contenido aportado por el cliente se interprete como orden.
- Agentes con tool calling en local: la plantilla LLMON acepta esquemas de herramientas en formato OpenAI y los expone como bloques direccionables, lo que facilita integrar el modelo en un bucle de agente que invoque APIs y devuelva resultados como `exec<|.|>input`.
- Generacion de codigo en pipelines de CI/CD: con cuantizacion Q5_K_M o Q4_K_M cabe en una GPU de consumo, y puede usarse para revisar diffs, generar tests o resumir errores de compilacion sin enviar codigo propiedad de la empresa a un servicio externo.
- Procesamiento de documentos largos: el campo `documents` de la plantilla permite adjuntar varios textos con titulo y referenciarlos desde cada turno, util para extraccion de datos de contratos, informes o expedientes de hasta 128K tokens.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable con llama.cpp u Ollama, el modelo puede correr en infraestructura propia sin dependencia de proveedores cloud, algo relevante para administraciones publicas y sectores regulados.
- Asistente multilingue para soporte interno: con ocho idiomas declarados, puede atender consultas en espanol, frances, aleman, portugues, japones, arabe o checo desde una unica instancia, evitando mantener modelos separados por idioma.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten cargar el modelo en LM Studio u Ollama en un portatil con GPU de 8-16 GB, lo que acelera la evaluacion de la plantilla LLMON antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado solo describe el corpus de calibracion y no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: en torno a 9,5-10,5 GB de pesos, mas KV cache; recomendable 12-16 GB.
  - Q6_K: en torno a 7,5-8,5 GB; recomendable 10-12 GB.
  - Q5_K_M: en torno a 6,5-7,5 GB; recomendable 8-10 GB.
  - Q4_K_M: en torno a 5,5-6,5 GB; recomendable 8 GB.
  - Nota: el KV cache crece con la longitud de contexto; con 128K tokens puede anadir varios GB adicionales segun la configuracion de atencion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto completo de 128K y concurrencia alta; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M o Q6_K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M a Q8_0 segun contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas listadas en la model card); vLLM y TGI no se mencionan para esta variante GGUF, aunque el modelo base en safetensors podria servirse con ellos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 29,1 GB, lo que refleja la suma de las cuatro cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.1-8b-llmon-preview (esta ficha, GGUF) | 8,79 B | 131.072 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Plantilla LLMON con bloques `exec` y separacion de privilegios |
| ibm-granite/granite-4.1-8b-llmon-preview (base) | 8,79 B | 131.072 | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| ibm-granite/granite-4.1-8b-base | 8,79 B (linea upstream) | no disponible | Apache 2.0 | safetensors | Modelo base de la linea Granite 4.1 8B |
| ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF | 8,79 B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizaciones ponderadas iMatrix iQuants |

No se dispone de datos de rendimiento comparado con modelos de otros fabricantes (por ejemplo, Llama 3 8B o Qwen 2.5 7B) en la informacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado sobre corpus web y de instrucciones, es esperable heredar sesgos de esos datos, pero no hay analisis publicado en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion proporcionada. La plantilla LLMON mitiga la inyeccion de prompts, no la invencion de hechos.
- Limitaciones de contexto o idioma: aunque se declaran 131.072 tokens de contexto, el rendimiento efectivo en ventanas muy largas no esta medido en la model card. Los ocho idiomas declarados no implican calidad homogenea; no hay evaluaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Conviene conservar el aviso de licencia y el archivo NOTICE si el modelo base lo incluye.
- La variante "llmon-preview" usa una plantilla de chat no estandar: los clientes que no soporten `--jinja` o que apliquen su propia plantilla por defecto pueden producir resultados degradados. Es imprescindible usar la plantilla embebida en el `.gguf`.
- El formato LLMON introduce tokens especiales propios (`<|open|>`, `<|close|>`, `<|open_end|>`, `<|.|>`); un tokenizador o runtime que no los reconozca correctamente rompera la estructura del prompt.
- Las cuantizaciones K-Quant estaticas pierden precision frente al modelo base en safetensors; Q4_K_M es la mas agresiva de las publicadas y puede afectar a tareas de razonamiento o codigo.
- El repositorio tiene 29,1 GB por incluir cuatro cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.
- No hay informacion sobre latencia, throughput ni consumo de memoria medidos, por lo que las estimaciones de hardware de esta ficha son aproximadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Linea upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
