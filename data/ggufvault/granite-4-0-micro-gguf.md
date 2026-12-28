# ggufvault/granite-4.0-micro-GGUF

## Resumen

`ggufvault/granite-4.0-micro-GGUF` es una coleccion de cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `ibm-granite/granite-4.0-micro` de IBM, generadas con llama.cpp y publicadas por el usuario ggufvault el 21 de diciembre de 2026. El objetivo es permitir el despliegue local del modelo en entornos de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter.

El modelo base tiene 3.402.836.480 parametros (3,40B) y emplea la arquitectura `GraniteMoeHybridForCausalLM`, un diseno hibrido con componentes de mezcla de expertos, con una ventana de contexto maxima de 131.072 tokens. La licencia Apache 2.0 y la disponibilidad en formato GGUF lo convierten en una opcion practica para desarrollo local, prototipado de agentes y despliegue en hardware modesto.

La relevancia de esta ficha radica en que ofrece una alternativa de codigo abierto, con licencia permisiva, de tamano compacto y contexto largo, orientada a tareas conversacionales, uso de herramientas (tool calling) y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer hibrido con componentes MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); versiones iQuant IQ en repo separado |
| Idiomas soportados | no disponible (la model card no declara listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo complementario en transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GraniteMoeHybridForCausalLM`, un diseno hibrido que combina mecanismos de atencion con capas de mezcla de expertos (MoE). La informacion disponible no detalla la configuracion interna (numero de expertos, dimension de capas, atencion lineal o sliding window) ni el numero total de tokens de entrenamiento del modelo base.

En cuanto al proceso de cuantizacion, ggufvault utiliza un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla esta disenada para cubrir chat multi-turno, tool calling, razonamiento matematico (chain-of-thought) y codigo, lo que busca reducir perdida de calidad en esas tareas tras la cuantizacion. La conversacion sigue la plantilla Jinja2 del tokenizador del modelo base, con soporte de `--jinja` y tokens de parada `<|end_of_text|>`. Se dispone tambien de variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en el repositorio `ggufvault/granite-4.0-micro-i1-GGUF`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con Jinja2.
- Razonamiento y matematica: el corpus de calibracion incluye gsm8k, y la model card menciona cadena de pensamiento (chain-of-thought).
- Tool calling / function calling: la plantilla Jinja2 define un formato XML con etiquetas `<tools>` y `<tool_call>` para invocar funciones con argumentos JSON.
- Soporte de agentes y razonamiento multi-paso, segun los tags y la plantilla de herramientas.
- Uso de documentos en contexto: la plantilla admite etiquetas `<documents>` para que el modelo responda "estrictamente" segun las fuentes proporcionadas.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de Python.
- No se declaran capacidades de vision, audio ni listado explicito de idiomas.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite integrar historicos largos y documentos en el prompt sin truncar. Es adecuado para aplicaciones de escritorio o intranet donde no se quiere enviar datos a la nube.
- Agentes de automatizacion con tool calling: la plantilla XML permite al modelo invocar funciones externas con argumentos JSON; podria integrarse en pipelines que consulten calendarios, bases de datos o APIs internas.
- Generacion de codigo asistida en local: al estar cuantizado a Q4_K_M o Q5_K_M, cabe en GPUs de consumo y puede usarse con editores tipo Continue o plugins de VS Code mediante LM Studio u Ollama.
- Analisis de documentacion larga: con 128K tokens, es apto para resumir, consultar y extraer informacion de informes extensos usando la seccion `<documents>` de la plantilla.
- Prototipado rapido de agentes en investigación: el tamano 3,40B y la licencia Apache 2.0 permiten experimentar con razonamiento multi-paso y evaluar pipelines de agentes sin coste de API.
- Base de modelos especializados por fine-tuning: la licencia permisiva acepta fine-tuning y posterior distribucion, lo que simplifica crear asistentes verticales sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente describe la composicion del corpus de calibracion y las cuantizaciones ofrecidas; no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (3,40B parametros, aproximaciones):
  - Q8_0: en torno a 3,5-4 GB de VRAM (pesos mas overhead de contexto-KV).
  - Q6_K: en torno a 2,8-3,3 GB.
  - Q5_K_M: en torno a 2,5-3 GB.
  - Q4_K_M: en torno a 2-2,5 GB.
- GPUs recomendadas: cualquier GPU con 4-6 GB VRAM (GTX 1660 Super, RTX 3060, RTX 4060 Ti, RTX 4090) puede ejecutar la version Q4_K_M o Q5_K_M en local; modelos mayores como A100, H100 o A10 no son necesarios para este tamano, pero pueden serlo si se usa el contexto completo de 128K.
- Cabe en GPU consumer: si, en GPUs de 4-8 GB; la variante Q8_0 puede requerir 6 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro (este GGUF) | 3,40B | 131.072 | Apache 2.0 | HF (GGUF) | Hibrido MoE, tool calling y documentos |
| granite-4.0-micro (base) | 3,40B | 131.072 | Apache 2.0 | HF | Pesos originales en transformers |
| Llama 3.2 3B | 3,2B | 128K | Llama Community License | HF | No permite uso comercial libre sin condiciones |
| Qwen2.5 3B | 3,09B | 32K | Apache 2.0 (segun version) | HF | Contexto mucho menor |
| Phi-3.5-mini | 3,8B | 128K | MIT | HF | Licencia permisiva, contexto largo |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos ni evaluaciones de seguridad del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion no cuantificado; el modelo no incluye un modo "thinking" explicito, por lo que razonamientos largos pueden ser menos fiables en contextos sin documentos.
- El listado de idiomas no se declara; el rendimiento fuera del ingles no esta verificado, aunque la plantilla del tokenizador es multiidioma.
- La cuantizacion Q4_K_M puede degradar ligeramente el rendimiento en tareas de codigo y razonamiento matematico respecto al modelo original; para evaluaciones criticas conviene usar Q8_0 o los pesos originales.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener avisos de licencia y atribucion.
- El repositorio GGUF es de terceros (ggufvault) y no esta respaldado por IBM; conviene verificar el checksum de los ficheros antes de desplegarlos.
- Las cuantizaciones IQ no estan en este repositorio, sino en `ggufvault/granite-4.0-micro-i1-GGUF`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Variantes iQuant: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
