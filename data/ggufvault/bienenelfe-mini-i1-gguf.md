# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es la version cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un empaquetado listo para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, distribuido bajo licencia Apache 2.0 y con soporte para aleman e ingles.

El modelo original cuenta con 11.924.513.024 parametros (aproximadamente 11,92B), arquitectura `Bienenelfe1ForCausalLM` con estructura de mezcla de expertos (MoE), y una ventana de contexto maxima de 262.144 tokens. El repositorio ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con iMatrix y proteccion de tensores de salida/embedding en Q8_0, lo que permite desplegar un modelo de casi 12B y contexto muy extendido en hardware de consumo.

Su relevancia practica radica en que la cuantizacion de un modelo MoE de este tamano facilita ejecutarlo en GPU consumer, con plantilla de chat ChatML compatible con tool calling y modo de razonamiento configurable (reasoning_effort), lo que lo hace util para agentes locales, generacion de codigo y conversacion tecnica en entornos con privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); version K-quant estandar en repo separado |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja embebida en `tokenizer.chat_template` |

Datos adicionales: el repositorio ocupa 22,8 GB en total (suma de todos los archivos cuantizados), la cuantizacion usa el perfil de proteccion de tensores `sota_protect` con corpus de calibracion `bartowski_v6`, y el modelo base es Aleph-Alpha/Bienenelfe-Mini.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Bienenelfe1ForCausalLM`, que segun las etiquetas del repositorio corresponde a un diseno de tipo mixture of experts (MoE). Con casi 12B de parametros totales y contexto de 262.144 tokens, esta pensado para tareas conversacionales de largo alcance. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplico RLHF, DPO u otro metodo de alineamiento; esos datos figuran como no disponibles.

La cuantizacion i1-GGUF se ha generado con llama.cpp mediante el metodo iMatrix y un proceso de calibracion estratificado. El corpus de calibracion, denominado `bartowski_v6` (GGUFVault v6 Hybrid), combina chat multiturno, llamadas a funciones/tools, razonamiento matematico de cadena de pensamiento y fragmentos de codigo. Las fuentes concretas son `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. Las cuantizaciones IQ aplican proteccion Q8_0 a los tensores de salida y embedding, y los ficheros IQ3_M eliminan capas menos sensibles para reducir el tamano en disco.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con plantilla ChatML (estilo Qwen).
- Modo de razonamiento configurable mediante parametros `reasoning_effort` y `enable_thinking`, con niveles minimal, low, medium, high y desactivado. Las plantillas usan etiquetas think internamente.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Compatible con agentes y razonamiento de varios pasos, gestionado mediante el historial de mensajes del chat template.
- Capacidad multilingue limitada a aleman e ingles segun los metadatos (`language: de, en`).
- Contexto muy largo (262.144 tokens) para conversaciones y documentos extensos.
- Integracion con llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiquetas del repositorio).
- Compatibilidad con endpoints estandar (`endpoints_compatible`).
- No se indica soporte de vision, audio ni ejecucion de codigo; esas capacidades no aparecen en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historial completo de incidencias, politicas y documentos de soporte sin truncar el contexto.
- Agentes locales con tool calling: el chat template incluye el bloque `<tools>` y genera llamadas `<tool_call>` en JSON, por lo que puede orquestar APIs internas, busquedas o automatizaciones en un entorno local sin enviar datos a la nube.
- Asistente de codigo en IDE o terminal: la calibracion incorpora codigo Python y tool calling; el modelo puede generar fragmentos de codigo y proponer acciones sobre repositorios a traves de herramientas, ejecutandose via Ollama o llama.cpp en una workstation.
- Analisis de documentos legales o tecnicos largos en aleman: con 256K tokens de contexto, se puede cargar un contrato, manual o normativa completa y hacer preguntas de detalle sin trocear en fragmentos, reduciendo perdida de contexto.
- Chatbot on-premise para sector regulado: la licencia Apache 2.0 y la ejecucion local con GGUF permiten desplegar en servidor sin exponer datos a terceros, cumpliendo requisitos de privacidad de empresas alemanas o europeas.
- Prototipado de razonamiento con niveles de esfuerzo: se pueden comparar respuestas con `reasoning_effort` low frente a high en tareas de matematicas o decisiones tecnicas para medir latencia frente a calidad sin cambiar de modelo.
- Generacion asistida de trazas de razonamiento y documentacion tecnica en ingles, aprovechando el modo thinking con plantillas ChatML y los stop tokens `<|im_start|>` y `<|im_end|>`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; solo describe el corpus de calibracion.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantizacion, 11,92B de parametros): IQ3_M aproximadamente 5-6 GB, IQ4_XS aproximadamente 6-7 GB, IQ4_NL aproximadamente 7-8 GB. Son estimaciones derivadas del tamano de parametros, no cifras publicadas en la model card.
- GPU recomendadas: NVIDIA RTX 4070 Ti Super o RTX 4090 (16-24 GB) para IQ4_NL con contexto largo; A100 40 GB o H100 80 GB para despliegues con contexto completo de 262K tokens y concurrencia.
- GPU consumer: cabe en RTX 3060 12 GB con IQ3_M o IQ4_XS y contexto moderado; en RTX 4090 cabe sin problemas con IQ4_NL. En GPU de 8 GB solo cabe IQ3_M con contexto corto o parcialmente en RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM segun las etiquetas del repositorio. El repo tambien indica `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura MoE sugiere que el numero de parametros activos por token puede ser sustancialmente inferior a los 12B totales, pero el dato concreto de parametros activos no esta publicado en la model card.
- Para uso con contexto completo de 262K tokens se recomienda vLLM o llama.cpp con memoria amplia y, preferiblemente, GPU con 24 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini-i1-GGUF (esta ficha) | 11,92B (MoE) | 262.144 | Apache 2.0 | GGUF en HF; base Aleph-Alpha/Bienenelfe-Mini |
| Aleph-Alpha/Bienenelfe-Mini | 11,92B (MoE) | 262.144 | Apache 2.0 | Modelo base en HF |
| ggufvault/Bienenelfe-Mini-GGUF | 11,92B (MoE) | 262.144 | Apache 2.0 | Variante K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos de otros autores con los que realizar una comparativa de rendimiento. La comparativa relevante se limita a las variantes del mismo modelo: la base sin cuantizar, esta edicion i1-GGUF con cuantizaciones IQ y la edicion K-quant compatible por el mismo autor.

## Limitaciones y advertencias

- Solo soporta aleman e ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado ni medido.
- No hay datos de benchmarks ni de parametros activos publicados, por lo que las estimaciones de calidad y latencia son limitadas.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de codigo o tool calling conviene validar las salidas antes de ejecutarlas.
- Las cuantizaciones IQ3_M pueden degradar la precision frente a cuantizaciones de mayor bit, especialmente en tareas de razonamiento largo o de matematicas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones originales del modelo base.
- La plantilla ChatML y los stop tokens `<|im_start|>` y `<|im_end|>` deben respetarse; usar otra plantilla puede romper el formato de tool calling.
- Los archivos GGUF no suelen funcionar igual en vLLM que en llama.cpp con contextos muy largos; comportamientos de cache y attention pueden variar entre runtimes.
- El nombre del modelo (`Bienenelfe-Mini`) y la etiqueta `bienenelfe1` no corresponden a arquitecturas ampliamente documentadas fuera de este repositorio, por lo que la compatibilidad con herramientas externas debe probarse.
- No se indican politicas de seguridad, filtros de contenido ni evaluaciones de sesgo en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Variante K-quant estandar: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenHermes-2.5 (dataset de calibracion): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K (dataset de calibracion): https://huggingface.co/datasets/openai/gsm8k
- Python code instructions (dataset de calibracion): https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
