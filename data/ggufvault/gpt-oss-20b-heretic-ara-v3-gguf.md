# ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF

## Resumen

`gpt-oss-20b-heretic-ara-v3-GGUF` es una recopilación de ficheros GGUF cuantizados en K-Quants estáticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada por ggufvault a partir del modelo base `p-e-w/gpt-oss-20b-heretic-ara-v3`. El modelo subyacente deriva de la familia GPT-OSS de OpenAI, una arquitectura causal `gpt_oss` (`GptOssForCausalLM`) de 20.914.757.184 parámetros totales con una ventana de contexto máxima de 131.072 tokens y soporte de razonamiento y llamada a herramientas mediante una plantilla de chat Harmony.

La variante "heretic" es una versión modificada para reducir los rechazos del modelo original: según las cifras publicadas por el autor del modelo base, pasa de 98 rechazos sobre 100 en `openai/gpt-oss-20b` a 3 sobre 100, con una divergencia KL de 0,0554 respecto al original. Ese ajuste es lo que convierte este repositorio en relevante para quienes necesitan un modelo de 20B sin filtros de rechazo y con capacidad de ejecutarse localmente en GPU de consumo o en servidores con vLLM, llama.cpp, Ollama o LM Studio.

La licencia declarada es Apache 2.0, el repositorio ocupa 55,3 GB (suma de todas las cuantizaciones) y acumula 2282 descargas desde su publicación el 20 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`gpt_oss`), transformer causal con plantilla Harmony |
| Parámetros totales | 20.914.757.184 (metadatos del Hub); la model card de la cuantización indica 1,80B, dato inconsistente con el nombre del modelo |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `p-e-w/gpt-oss-20b-heretic-ara-v3`, una modificación de `openai/gpt-oss-20b`, de la familia GPT-OSS. La arquitectura se identifica como `GptOssForCausalLM`, dentro del espacio `gpt_oss`, con 20.914.757.184 parámetros totales según los metadatos del Hub y una ventana máxima de 131.072 tokens. La plantilla de conversación es Harmony (formato de OpenAI / GPT-OSS), copiada del modelo base, lista para `--jinja` en llama.cpp, y admite argumentos adicionales como `builtin_tools` (navegador y Python), `model_identity` y `reasoning_effort`. Los tokens de parada son `<|return|>` y `<|end|>`.

El proceso de cuantización emplea conversión K-Quant estática con llama.cpp. La calibración usa el corpus `bartowski_v6` de GGUFVault, una mezcla estratificada multiturno que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, chat multiturno, llamada a funciones, cadena de pensamiento matemática y fragmentos de código. Respecto al ajuste "heretic" del modelo base, las cifras facilitadas son una divergencia KL de 0,0554 frente al original y 3 rechazos sobre 100 frente a 98 sobre 100 del `openai/gpt-oss-20b` de referencia. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiplica con plantilla Harmony y contexto de 131.072 tokens.
- Razonamiento configurable mediante el parámetro `reasoning_effort` de la plantilla de chat (valor por defecto `medium`), con canal `final` diferenciado en el formato de mensajes.
- Llamada a funciones y herramientas: la plantilla renderiza esquemas de parámetros en formato TypeScript a partir de especificaciones JSON y acepta herramientas integradas de navegador y Python.
- Soporte de agentes y razonamiento multi-paso a través de las herramientas integradas y de la cadena de pensamiento.
- Generación de código, con calibración específica en instrucciones de Python.
- Matemáticas: la calibración incluye GSM8K, lo que indica entrenamiento/calibración orientada a razonamiento aritmético.
- Comportamiento sin censura ("abliterated"/"decensored"): reducción drástica de rechazos según las métricas del modelo base.
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y compatibilidad con vLLM según las etiquetas del repositorio.
- Visión y audio: no disponible.

## Casos de uso

- Asistente de código en local sin filtros: con Q5_K_M o Q4_K_M se ejecuta en una GPU de consumo y permite autocompletar o generar scripts de Python sin las negativas típicas del modelo alineado, útil en entornos de desarrollo aislados.
- Atención al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de soporte adjuntos, con la plantilla Harmony gestionando el rol de sistema.
- Agentes con uso de herramientas: la plantilla renderiza esquemas de funciones en TypeScript y admite `builtin_tools` de navegador y Python, lo que facilita construir agentes que consulten APIs externas y ejecuten cálculos.
- Análisis de documentos largos: 128K de contexto permiten resumir informes, contratos o registros de logs de decenas de miles de tokens en una sola pasada, desplegando el modelo con vLLM en servidor.
- Investigación sobre alineación y red teaming: la variante heretic, con 3 rechazos sobre 100 frente a 98 del original, sirve para estudiar el impacto de la abliteración en la utilidad y en la seguridad de modelos de 20B.
- Prototipado offline en estaciones de trabajo: el paquete GGUF se carga con LM Studio, Jan u Ollama sin dependencias de la nube, adecuado para entornos con datos sensibles que no pueden salir del perímetro.
- Evaluación de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) calibrados con la misma mezcla, lo que permite medir el impacto de la cuantización en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden a las métricas del modelo base frente a su original:

| Métrica | Este modelo (base heretic) | Original `openai/gpt-oss-20b` |
|---|---:|---:|
| Divergencia KL | 0,0554 | 0 (por definición) |
| Rechazos | 3/100 | 98/100 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros) para esta cuantización ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 12-13 GB para 20B parámetros; con Q5_K_M, unos 15-16 GB; con Q6_K, unos 17-18 GB; con Q8_0, unos 22-23 GB. Cálculo orientativo a partir del tamaño del modelo, no publicado en la model card.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para Q8_0 y contexto largo con batching; RTX 3090/4090 (24 GB) cubren Q6_K y Q8_0 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090, 4090, 4080 (16 GB con Q4_K_M o Q5_K_M) y en Apple Silicon con memoria unificada de 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card); vLLM aparece en las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF` | 20,9B (metadatos) | 131.072 | Apache 2.0 | Disponible en GGUF |
| `p-e-w/gpt-oss-20b-heretic-ara-v3` | no disponible | no disponible | no disponible | Modelo base en safetensors |
| `openai/gpt-oss-20b` | 20B (según denominación) | no disponible | no disponible | Modelo original de referencia |
| Otras variantes abliterated de 20B | no disponible | no disponible | no disponible | No confirmadas en la información |

En la documentación consultada no se detallan otros modelos comparables con parámetros y contexto verificados; la comparación pública se limita al par original/heretic con las métricas de rechazos y divergencia KL indicadas.

## Limitaciones y advertencias

- Alucinación: un modelo modificado para reducir rechazos puede responder con más seguridad sobre temas que desconoce; no hay evaluación de veracidad en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo; el ajuste abliterated puede alterar también comportamientos de seguridad ajenos a los rechazos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base original de OpenAI podría tener términos adicionales que no se detallan en la información disponible.
- Idioma: la model card no declara idiomas soportados, por lo que el rendimiento en castellano no está verificado.
- Discrepancia de parámetros: la model card de la cuantización indica 1,80B parámetros mientras que los metadatos del Hub dan 20.914.757.184; conviene verificar el tamaño real antes de provisionar memoria.
- Formato de prompt: es obligatorio respetar la plantilla Harmony (tokens `<|start|>`, `<|message|>`, `<|channel|>`, `<|end|>` y `<|return|>`); un formato incorrecto degrada la calidad de forma notable.
- Cuantizaciones agresivas: Q4_K_M reduce la fidelidad respecto al base (divergencia KL del base 0,0554 ya antes de la cuantización); para tareas sensibles se recomienda Q6_K o Q8_0.
- Contenido: el modelo puede generar respuestas que un despliegue en producción debería filtrar con capas de moderación propias.
- No hay datos de throughput, latencia ni rendimiento en hardware concreto.

## Enlaces

- [ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF](https://huggingface.co/ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF)
- [p-e-w/gpt-oss-20b-heretic-ara-v3 (modelo base)](https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v3)
- [openai/gpt-oss-20b (modelo original)](https://huggingface.co/openai/gpt-oss-20b)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
