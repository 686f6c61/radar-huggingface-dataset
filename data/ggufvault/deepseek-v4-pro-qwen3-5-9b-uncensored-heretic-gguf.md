# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario ggufvault a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, que a su vez deriva de `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`. Se trata de un modelo de generacion de texto de 9.410 millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a conversacion, razonamiento y llamada a herramientas, con soporte declarado para seis idiomas (ingles, chino, coreano, japones, espanol y ruso).

El repositorio pone a disposicion cuantizaciones estaticas K-Quant en cuatro niveles (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Ademas, existe un repositorio hermano con cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M` y similares). Por tanto, el modelo no es una creacion original del autor del repositorio, sino un artefacto de distribucion de pesos en un formato consumible por motores locales.

Su relevancia practica radica en que empaqueta un modelo de ~9B parametros con plantilla de chat ChatML compatible con modos de razonamiento y herramienta en un unico repositorio con cuantizaciones listas para descargar, lo que reduce la friccion para desplegarlo en GPU de consumo. Los metadatos del Hub indican 2900 descargas, un tamano de repositorio de 31,7 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.410 millones (9,41B); el Hub reporta 9.197.093.888 parametros en los metadatos de pesos completos |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); cuantizaciones iMatrix adicionales en repositorio hermano |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), japones (ja), espanol (es), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generados con llama.cpp); etiquetado tambien como libreria `transformers` |

Datos complementarios del repositorio: plantilla de chat ChatML con soporte `--jinja`, tokens de parada `<|im_end|>` y `<|im_start|>`, pipeline de tipo text-generation, y tamano total del repositorio de 31,7 GB (incluyendo todas las variantes de cuantizacion).

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es `Qwen3_5ForConditionalGeneration`, una clase típica de modelo causal de generacion de texto con plantilla ChatML. La model card embebida en el GGUF incluye una plantilla Jinja2 que contempla mensajes vacios, fusion de system/developer y marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), pero no se confirma en la informacion disponible si el modelo base monta realmente un encoder visual. No se indica el tamano de contexto, el numero de tokens de entrenamiento ni la composicion del dataset de pretraining.

Respecto al proceso de alineamiento y refinamiento, los tags y metadatos mencionan `distillation`, `sft`, `rl` y `gspo` (Generalized Sequence Preference Optimization), lo que sugiere que hubo una fase de destilacion (presumiblemente desde un modelo mayor de la familia DeepSeek-V4-Pro hacia la base Qwen3.5-9B), seguida de supervisado y optimizacion por preferencias. El sufijo `UNCENSORED-heretic` indica que el autor del modelo base aplico una modificacion orientada a reducir rechazos/negativas en conversacion, en linea con tecnicas de abliteration o edicion de pesos. Sin embargo, la model card no detalla la metodologia exacta ni los datasets empleados.

En cuanto al proceso de cuantizacion, el autor de este repositorio (ggufvault) documenta un corpus de calibracion denominado `bartowski_v6` — "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Esta eleccion busca preservar calidad en chat multiturno, llamada a herramientas, razonamiento matematico encadenado y codigo.

## Capacidades

- Generacion de texto en modo conversacional multiturno con la plantilla ChatML.
- Modo de razonamiento (thinking-ready) segun la propia denominacion de la plantilla; los tags incluyen `reasoning` y `distillation`.
- Llamada a herramientas / function calling: la plantilla de chat documenta una estructura `# Tools` con `<tools>` y salida `<tool_call>` en formato JSON.
- Capacidades multilingues declaradas para ingles, chino, coreano, japones, espanol y ruso.
- Generacion de codigo, orientada por la inclusion de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Aritmetica y razonamiento matematico por pasos, reforzados por `gsm8k` en la calibracion.
- Compatible con despliegues locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- La plantilla Jinja2 sugiere marcadores para vision (imagen y video), pero no se confirma que el modelo tenga capacidad multimodal real.
- Perfil "uncensored/heretic": orientado a menor tasa de rechazo y mayor apertura en conversacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversacion multiturno con plantilla ChatML y modo de razonamiento, lo que permite gestionar consultas encadenadas e invocar herramientas (consultas a CRM, comprobacion de pedidos) mediante function calling. La ventana de contexto no esta documentada, por lo que el dimensionamiento dependera del despliegue.
- Asistente de codigo en local: integrable con editores o pipelines de desarrollo via llama.cpp o Ollama, aprovechando las cuantizaciones Q4_K_M y Q5_K_M para correr en GPU de 16–24 GB. Ademas, se documenta entrenamiento mixto con instrucciones de Python en la calibracion.
- Automatizacion en agentes multi-paso: la etiqueta `<tool_call>` en la salida del modelo y la plantilla con bloque `<tools>` habilitan bucles de razonamiento con ejecucion de acciones externas (busqueda, APIs HTTP, calculadoras).
- Asistencia matematica con razonamiento: el modelo ha sido calibrado con GSM8K y las etiquetas sugieren modo de cadena de pensamiento, util para resolucion guiada de problemas escolares o verificacion aritmetica.
- Asistencia de escritura multilingue: soporte para seis idiomas permite redactar borradores, resumir y traducir entre EN, ZH, KO, JA, ES y RU en un unico despliegue.
- Chatbot con postura permisiva para investigacion: el perfil `UNCENSORED-heretic` es util en entornos de investigacion donde se necesita comportamiento menos restrictivo en dominios sensibles (analisis de seguridad, red-teaming, generacion de contenido tecnico).
- Despliegue soberano en estacion de trabajo: al ofrecer cuantizaciones GGUF listas para descargar y una licencia Apache 2.0, es adecuado para entornos que requieren ejecucion offline sin dependencia de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas numericas sobre MMLU, HumanEval, GSM8K u otras pruebas; unicamente describe el corpus de calibracion utilizado para generar las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, calculada a partir de 9,41B parametros):
  - Q8_0: ~10 GB de pesos + overhead de KV cache; estimado en 11–13 GB de VRAM para contextos cortos.
  - Q6_K: ~7,7 GB + overhead; estimado 9–11 GB.
  - Q5_K_M: ~6,7 GB + overhead; estimado 8–10 GB.
  - Q4_K_M: ~5,7 GB + overhead; estimado 6,5–8 GB.
  - Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) reducen aun mas el pecho de memoria, potencialmente por debajo de 5 GB con IQ3_M.
- GPU recomendadas:
  - NVIDIA A100/H100: sobradas para todas las cuantizaciones, con throughput alto y soporte de contextos largos.
  - RTX 4090 (24 GB): ejecuta comodamente Q8_0 con contexto amplio; util para produccion local.
  - RTX 4080/4070 Ti (12–16 GB): ejecutan Q5_K_M y Q4_K_M con contexto medio.
  - RTX 4060 Ti (16 GB): ejecuta Q6_K o Q5_K_M.
  - Consumer GPU de 8 GB (RTX 3060/4060): solo las cuantizaciones mas agresivas (IQ3_M o Q4_K_M con contexto corto).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI son los motores documentados en la model card. vLLM y TGI no aparecen referenciados en la informacion disponible.
- Latencia y throughput: no disponibles. Dependeran del motor, la cuantizacion y la GPU; los modelos de ~9B suelen ofrecer decenas de tokens/s en RTX 4090 con cuantizaciones K-Quants, pero no hay cifras oficiales para este repositorio.
- El repositorio completo ocupa 31,7 GB, por lo que la descarga inicial es sustancial y conviene seleccionar un unico fichero GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (este) | 9,41B | No disponible | Apache 2.0 | Derivado de xtools-at; cuantizaciones K-Quant e iMatrix; perfil uncensored |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,41B (mismo esqueleto) | No disponible | Apache 2.0 | Modelo base en formato Transformers; GGUF es la version cuantizada |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | No disponible | No disponible | No disponible | Linea upstream; presumiblemente sin las modificaciones heretic |
| Modelos Qwen3.x 8B/9B de la familia oficial | ~8–9B | No disponible | Apache 2.0 (segun familia Qwen) | Referencia de comparacion por arquitectura Qwen3_5ForConditionalGeneration, si bien no se dispone de datos oficiales del repositorio |

La informacion disponible no proporciona detalles suficientes para comparar resultados numericos frente a otros modelos del mismo rango (no hay benchmarks publicados en la model card). La comparativa se limita, por tanto, a metadatos estructurales. Los repositorios relacionados explicitamente enlazados son `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` y el hermano `ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF`.

## Limitaciones y advertencias

- Perfil `uncensored/heretic`: el autor ha eliminado o reducido rechazos, por lo que puede producir contenido que otros modelos de la misma familia filtrarian; no es adecuado para despliegues sin moderacion externa en entornos expuestos al publico.
- Ausencia de benchmarks publicados: no hay validacion numerica en la model card sobre MMLU, HumanEval u otras tareas; el rendimiento real debe medirse en el caso de uso concreto.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas (documentos extensos, historiales largos).
- Riesgo de alucinacion: al ser un modelo derivado por destilacion y SFT/RL sin informacion sobre el proceso, las tasas de alucinacion no estan cuantificadas; en produccion conviene complementar con RAG y verificacion.
- Sesgos: como todo modelo entrenado con datos masivos multilingues, es probable que presente sesgos de genero, culturales y geograficos; la model card no documenta evaluaciones de sesgo.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene revisar la licencia del modelo base `xtools-at/...` y la del linaje `Jackrong/...` por si impusieran restricciones adicionales; la informacion disponible no detalla estas posibles restricciones.
- Idioma: aunque se declaran seis idiomas, no se indica la calidad relativa por idioma; espanol y ruso podrian rendir por debajo de ingles y chino.
- Repositorio grande (31,7 GB): hay que seleccionar un unico fichero GGUF; no descargar todas las variantes.
- Multiples cuantizaciones: las diferencias de calidad entre Q4_K_M y Q8_0 pueden ser notables en tareas de razonamiento o generacion de codigo; se recomienda validar la cuantizacion elegida.
- Posible vision declarada en la plantilla Jinja2: la plantilla contempla `<|vision_start|>`, pero no se confirma que el modelo soporte realmente entrada multimodal; no asumir capacidad de vision sin verificacion.
- No se declara la metodologia de la modificacion "heretic": la ausencia de detalles sobre el proceso de abliteration/edicion limita la evaluacion de riesgos y de reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio hermano con cuantizaciones iMatrix: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
