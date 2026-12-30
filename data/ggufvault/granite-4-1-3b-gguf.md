# ggufvault/granite-4.1-3b-GGUF

## Resumen

`ggufvault/granite-4.1-3b-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `ibm-granite/granite-4.1-3b`, publicado por el usuario ggufvault el 27 de diciembre de 2026. No es un modelo entrenado desde cero: es una conversión de cuantización estática K-Quant realizada con llama.cpp sobre el modelo base de IBM, orientada a despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 3.402.836.480 parámetros (3,40B), arquitectura `GraniteForCausalLM` y una ventana de contexto máxima de 131.072 tokens (128K). Se distribuye bajo licencia Apache 2.0 y conserva la plantilla de chat Jinja2 del tokenizador original, lista para `--jinja`, con soporte explícito de herramientas (tool calling) y de documentos en el contexto.

Su relevancia práctica es inmediata: ofrece un modelo conversacional de 3,4B con contexto de 128K en cuantizaciones que caben cómodamente en GPU de consumo y en CPU, lo que permite ejecutar casos de uso de agentes, RAG y atención al cliente sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 11,2 GB (conjunto de todas las cuantizaciones) |
| Modelo base | ibm-granite/granite-4.1-3b |
| Token EOS | `<|end_of_text|>` |
| Plantilla de chat | Jinja2 embebida en cada GGUF, compatible con `--jinja` |
| Descargas / likes | 1.094 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `GraniteForCausalLM`, un transformer causal de 3,40B parámetros. La cuantizacion de este repositorio se ha realizado mediante conversion estatica K-Quant con llama.cpp, generando cuatro niveles: Q8_0, Q6_K, Q5_K_M y Q4_K_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original, ni sobre si el modelo base incorporó RLHF o DPO; esos datos no aparecen en la información proporcionada.

Lo que sí detalla la model card es el corpus de calibración empleado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada multidominio compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es cubrir chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código, de modo que la pérdida de calidad en las cuantizaciones bajas se distribuya de forma equilibrada entre esos dominios.

La plantilla de chat embebida (6.099 caracteres, copiada del tokenizador del modelo base) define el protocolo de herramientas mediante etiquetas XML `<tools>` y `<tool_call>` con argumentos en JSON, y el protocolo de documentos mediante etiquetas `<documents>`, con instrucción explícita de responder solo con hechos contenidos en los documentos proporcionados.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 131.072 tokens.
- Tool calling / function calling mediante plantilla Jinja2 con firmas de herramientas en XML y llamadas en JSON.
- Soporte de agentes y razonamiento multi-paso, incluyendo cadenas de pensamiento (el corpus de calibración incluye CoT matemático).
- Generación de código: el corpus de calibración incorpora instrucciones de código Python.
- Razonamiento matemático: el corpus de calibración incluye GSM8K.
- Uso de documentos en contexto (RAG): la plantilla admite una lista de documentos serializados en JSON dentro de etiquetas XML.
- Capacidades multilingües: no disponible.
- Visión, audio o modo de razonamiento extendido: no disponibles según la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de 131.072 tokens, lo que permite arrastrar historiales largos y documentación de producto sin truncar. La plantilla de chat incluye un modo de documentos que fuerza respuestas ancladas al contenido proporcionado.
- Asistentes con acceso a herramientas: la plantilla embebida define el formato `<tool_call>` con nombre de función y argumentos JSON, de modo que el modelo puede invocar APIs externas (consultas a bases de datos, cálculo, búsqueda) en flujos de agente de varios pasos.
- RAG sobre documentación interna: la sección `<documents>` del template instruye al modelo a responder estrictamente con los hechos de los documentos suministrados y a declarar cuándo la pregunta no puede responderse con los datos disponibles, lo que reduce respuestas inventadas en entornos corporativos.
- Generación y revisión de código en local: con 3,40B parámetros y cuantización Q5_K_M o Q4_K_M puede ejecutarse en una GPU de consumo para autocompletado, generación de scripts Python y revisión de fragmentos, integrándose en editores mediante Ollama o LM Studio.
- Procesamiento de documentos largos en estación de trabajo: la ventana de 128K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes completos sin fragmentación previa.
- Despliegue en entornos sin GPU: las cuantizaciones Q4_K_M y Q5_K_M son ejecutables en CPU con llama.cpp, lo que habilita prototipos, demos y pruebas de integración en portátiles o servidores sin acelerador.
- Resolución de problemas matemáticos paso a paso: el modelo fue calibrado con GSM8K, por lo que es adecuado para asistencia educativa con razonamiento explícito en problemas aritméticos de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results` y una sección de calibración, pero no se proporcionan puntuaciones numéricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar caché KV): Q8_0 en torno a 3,6 GB; Q6_K en torno a 2,8 GB; Q5_K_M en torno a 2,4 GB; Q4_K_M en torno a 2,1 GB. Estas cifras son estimaciones a partir de los 3,40B parámetros y los bits por peso de cada cuantización, no datos publicados en la model card.
- La caché KV para 131.072 tokens añade memoria adicional significativa; para contextos largos conviene cuantizar la caché KV o reducir la ventana efectiva.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar Q5_K_M o Q4_K_M con contexto moderado. Para contexto completo de 128K se recomienda una GPU de 24 GB o superior (RTX 4090, A10G, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y equivalentes, usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. La compatibilidad con vLLM o TGI no está indicada para estos ficheros GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-3b-GGUF | 3,40B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de ibm-granite/granite-4.1-3b; plantilla con tools y documents |
| ibm-granite/granite-4.1-3b | 3,40B | 131.072 | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar; requiere mas memoria |
| ggufvault/granite-4.1-3b-i1-GGUF | 3,40B | 131.072 | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo base, cuantizaciones ponderadas iMatrix mas agresivas |
| Alternativas de ~3B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion suministrada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La información proporcionada no documenta sesgos del modelo base.
- Riesgo de alucinación: inherente a un modelo de 3,40B parámetros; la plantilla incluye un modo de documentos que mitiga parcialmente este riesgo al exigir respuestas ancladas al contenido, pero no lo elimina en modo conversacional abierto.
- Idioma: no se detalla la lista de idiomas soportados; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Contexto: aunque la ventana es de 131.072 tokens, el uso efectivo de contextos muy largos en un modelo de 3,40B puede degradar la calidad y encarecer la memoria de la caché KV.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- Cuantización: las variantes Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo base; para tareas sensibles a exactitud conviene evaluar Q8_0 o el modelo original.
- Calidad de la conversión: el repositorio lo publica un tercero (ggufvault), no IBM; la trazabilidad del proceso de cuantización depende de la documentación de ese autor.
- Uso en producción: no hay datos publicados de latencia, throughput ni benchmarks que respalden afirmaciones de rendimiento; realizar una evaluación propia antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/granite-4.1-3b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
