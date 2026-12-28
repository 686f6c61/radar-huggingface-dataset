# ggufvault/IBM-granite-4.1-8b-heretic-GGUF

## Resumen

`ggufvault/IBM-granite-4.1-8b-heretic-GGUF` es la conversion a formato GGUF de la familia de cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) del modelo `heretic-org/IBM-granite-4.1-8b-heretic`, una variante "abliterated" o decensored de `ibm-granite/granite-4.1-8b` de IBM. La publica el usuario `ggufvault` el 21 de diciembre de 2026 y esta pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo tiene 8.380.551.168 parametros (8,38B) con arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens (128K). La transformacion heretic reduce drasticamente los rechazos del modelo original: segun los datos copiados del modelo base, pasa de 409/416 rechazos en `ibm-granite/granite-4.1-8b` a 5/416, con una divergencia KL de 0,0285 respecto al original.

Su relevancia practica radica en que ofrece un modelo de 8B con contexto de 128K, plantilla de chat Jinja2 preparada para tool calling y documentos, y cuantizaciones listas para consumo en hardware de consumo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Granite (`GraniteForCausalLM`) con 8,38B de parametros densos y soporte de contexto de 128K tokens. La variante heretic se obtiene modificando el modelo `ibm-granite/granite-4.1-8b` mediante tecnicas de "abliteration" o decensoring, que reducen los comportamientos de rechazo (refusals) manteniendo la capacidad generativa; los datos del modelo base indican una divergencia KL de 0,0285 respecto al modelo original. No se dispone de informacion detallada sobre el corpus de entrenamiento original de Granite 4.1 8B ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

La cuantizacion se realiza con llama.cpp en modalidad estatica K-Quant. El autor indica que la calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja2 embebida en el GGUF (`--jinja`).
- Tool calling / function calling: la plantilla admite listas de herramientas en XML `<tools>...</tools>` y respuestas en `<tool_call>...</tool_call>` con JSON de nombre y argumentos.
- Uso de documentos: soporte de documentos proporcionados en `<documents>...</documents>` con instruccion de alineacion estricta a los hechos.
- Contexto largo de hasta 131.072 tokens, adecuado para tareas de recuperacion y analisis sobre documentos extensos.
- Capacidades de razonamiento y matematicas inferidas del corpus de calibracion (GSM8K), aunque no hay benchmarks especificos del modelo quantizado.
- Comportamiento "uncensored" / "abliterated": reduce los rechazos frente al modelo original (5/416 vs. 409/416 segun el modelo base).
- No se indica soporte de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Asistente local en estaciones de trabajo: despliegue en Ollama o llama.cpp con cuantizacion Q4_K_M para un chatbot personal con contexto de 128K y sin dependencia de la nube.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales largos de conversacion y documentacion de producto en una sola sesion.
- Agentes de automatizacion con tool calling: la plantilla Jinja2 documenta el formato exacto de llamadas a herramientas, facilitando la integracion con frameworks de agentes que consuman el template embebido.
- Analisis de documentos extensos: aprovechando el bloque `<documents>`, el modelo puede responder preguntas sobre contratos, manuales tecnicos o informes largos sin trocear el contenido.
- Generacion de codigo asistida en editores locales (LM Studio, Jan, Open WebUI): el modelo puede instalarse como backend de completado y chat en el IDE.
- Investigacion sobre decensoring y seguridad: util para estudiar el efecto de tecnicas de abliteration comparando el comportamiento del modelo heretic frente al Granite original bajo la misma plantilla.
- Servicios on-premise con requisitos de privacidad: la licencia Apache 2.0 y el formato GGUF permiten ejecutar el modelo en infraestructura propia sin envio de datos a terceros.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden a las cifras del modelo base (pre-cuantizacion), copiadas de la model card:

| Metrica | Este modelo (heretic) | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definicion) |
| Rechazos | 5/416 | 409/416 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) del modelo cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (orientativa, segun tamano de pesos): Q8_0 aproximadamente 9 GB, Q6_K cerca de 6,8 GB, Q5_K_M alrededor de 5,7 GB, Q4_K_M en torno a 4,9 GB, mas KV cache proporcional a la longitud de contexto usada.
- GPU recomendadas para Q8_0: A100 40GB, H100, RTX 4090 24GB o RTX A6000.
- Cabe en GPU de consumo: si, en RTX 3090/4090 24GB para todas las cuantizaciones; las variantes Q4_K_M y Q5_K_M pueden caber en GPUs de 8-12 GB si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8,38B | 131.072 | apache-2.0 | Variante heretic cuantizada en GGUF |
| heretic-org/IBM-granite-4.1-8b-heretic | 8,38B | 131.072 | apache-2.0 (segun modelo base) | Modelo base sin cuantizar |
| ibm-granite/granite-4.1-8b | 8,38B | 131.072 | apache-2.0 | Modelo original de IBM, con politicas de rechazo activas |
| ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF | 8,38B | 131.072 | apache-2.0 | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) |

El rendimiento comparativo no esta medido con benchmarks publicos en la informacion disponible.

## Limitaciones y advertencias

- El modelo es una variante "abliterated"/"uncensored"; puede generar contenido que el Granite original rechazaria, con implicaciones de seguridad y cumplimiento normativo en produccion.
- La reduccion de rechazos (5/416) no garantiza ausencia total de filtros ni elimina riesgos de contenido inapropiado.
- No hay datos de benchmarks del modelo cuantizado; el comportamiento bajo cuantizaciones agresivas (Q4_K_M) puede degradar respecto al modelo en precision completa.
- Los idiomas soportados no estan declarados; aunque Granite suele ser multilingue, no se confirma en esta ficha.
- Posible riesgo de alucinacion inherente a modelos de 8B y a respuestas en contextos largos; se recomienda evaluacion especifica antes de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (`ibm-granite/granite-4.1-8b`) para asegurar cumplimiento.
- La calidad final depende del runtime (llama.cpp, Ollama, LM Studio) y de la cuantizacion elegida; conviene validar el prompt format con la plantilla Jinja2 embebida.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Linea original: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repositorio con iQuants: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
