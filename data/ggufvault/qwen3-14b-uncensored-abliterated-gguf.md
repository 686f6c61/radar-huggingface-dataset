# ggufvault/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

`ggufvault/Qwen3-14B-uncensored-abliterated-GGUF` es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con `llama.cpp` a partir del modelo `yyyy614/Qwen3-14B-uncensored-abliterated`, una variante "abliterated" (eliminación de direcciones de rechazo) del Qwen3-14B de Alibaba. Lo publica el usuario ggufvault, que actúa únicamente como cuantizador; no es el autor del modelo original ni del ajuste.

El modelo base tiene 14.768.307.200 parámetros (14,77B) con arquitectura `Qwen3ForCausalLM` y una ventana de contexto máxima de 40.960 tokens. El repositorio pesa 78,5 GB en total y acumula 1.832 descargas, lo que indica un uso moderado pero real en despliegues locales.

Su relevancia práctica es que permite ejecutar un modelo de 14B con contexto de 40K en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas. La licencia es `other` y no se especifican los idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (también etiquetado como transformers en el Hub) |

Datos adicionales del repositorio: pipeline `text-generation`, biblioteca `transformers`, tamaño del repo 78,5 GB, 1.832 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-21. Modelo base: `yyyy614/Qwen3-14B-uncensored-abliterated`.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-14B: un transformer decoder-only denso de 14,77B parámetros con ventana de contexto de 40.960 tokens. La variante "abliterated" del autor original (yyyy614) aplica una técnica de ortogonalización de direcciones de activación para suprimir el comportamiento de rechazo, lo que altera la distribución de respuestas del modelo respecto al Qwen3 original. No se dispone de información sobre el dataset de abliteración, el número de tokens empleados ni si hubo etapas de RLHF o DPO en el ajuste.

La cuantización sí está documentada con detalle: se usa conversión K-Quant estática mediante `llama.cpp` con corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought). La composición del dataset de calibración es `Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Existe un repositorio hermano con cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Modo de razonamiento: la plantilla Jinja2 embebida en el GGUF gestiona el campo `reasoning_content` y separa el contenido de razonamiento (etiquetas think) del contenido final.
- Soporte de tool calling / function calling: la plantilla admite bloque `<tools>` con firmas JSON y devuelve llamadas dentro de `<tool_call>`, con soporte para multi-step tool use (la plantilla rastrea el índice de la última consulta del usuario).
- Razonamiento matemático y de cadena de pensamiento, reforzado por la inclusión de GSM8K en el corpus de calibración.
- Generación de código, con datos de instrucciones de Python en la calibración.
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en escritorio: con Q4_K_M o Q5_K_M el modelo cabe en una GPU de consumo y ofrece 40.960 tokens de contexto, suficiente para mantener conversaciones largas con historial extenso sin recortar el prompt.
- Automatización de agentes con herramientas: la plantilla ChatML con bloque `<tools>` y `<tool_call>` permite conectarlo a un orquestador que exponga funciones JSON, con soporte explícito de multi-step tool use en la propia plantilla.
- Generación de código en entornos aislados: para tareas de autocompletado y refactorización en pipelines locales donde no se quiere enviar código a la nube; la calibración incluye instrucciones de Python.
- Análisis de documentos largos: los 40K tokens de contexto permiten cargar contratos, informes o expedientes completos y hacer preguntas sobre ellos en local.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar cómo cambia el comportamiento de rechazo tras la ortogonalización, y para comparar respuestas frente al Qwen3 original.
- Despliegue en entornos sin conexión: el formato GGUF con Q8_0/Q6_K se ejecuta en máquinas sin acceso a Internet, útil en entornos industriales o de defensa donde no se permite tráfico saliente.
- Prototipado de modo razonamiento: la plantilla separa el razonamiento (etiquetas think) de la respuesta final, lo que facilita construir interfaces que muestren el proceso de pensamiento por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el corpus de calibración de la cuantización (`bartowski_v6`) y los parámetros de muestreo por defecto (`temperature=0.6`, `top_p=0.95`, `top_k=20`), pero no incluye métricas de evaluación (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (14,77B parámetros): aproximadamente 16 GB en Q8_0, 12-13 GB en Q6_K, 10-11 GB en Q5_K_M y 9-10 GB en Q4_K_M, más overhead de contexto KV (que crece con los 40.960 tokens de ventana).
- GPU recomendadas: A100 40GB, H100, L40S o RTX A6000 para Q8_0 con contexto completo; RTX 4090 (24 GB) para Q8_0 con contexto moderado o Q5_K_M/Q4_K_M con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 (16 GB) con Q5_K_M o inferior, y en RTX 3090 (24 GB) con cualquier cuantización del repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El repositorio completo ocupa 78,5 GB, por lo que conviene descargar solo el archivo de la cuantización elegida y no el repo entero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Cuantización del modelo abliterated de yyyy614 |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 (según base) | pesos originales (no especificado) | other | Modelo base sin cuantizar; requiere más VRAM |
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | 40.960 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, ...) | other | Cuantizaciones iMatrix ponderadas, para VRAM más ajustada |
| Qwen3-14B original (Alibaba) | 14,77B | 40.960 | safetensors, GGUF de terceros | según licencia Qwen | Modelo sin abliterar; comportamiento de rechazo estándar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo: el modelo puede producir contenido dañino, ilegal o inseguro con mucha más facilidad que el Qwen3 original. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- La licencia es `other` y no se detallan sus términos en la información disponible: es imprescindible revisar el archivo de licencia del repositorio y la del modelo base antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 14B, puede inventar hechos, citas y APIs.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe homogéneo sin evaluarlo.
- La cuantización introduce degradación respecto a los pesos originales, especialmente en Q4_K_M; para tareas sensibles conviene Q6_K o Q8_0.
- El contexto de 40.960 tokens es el máximo nominal; el rendimiento en el extremo de la ventana no está verificado en la información disponible.
- El repositorio lo mantiene un tercero (ggufvault) y no el autor del modelo; conviene verificar la integridad de los archivos y la correspondencia con el modelo base.
- La plantilla ChatML asume etiquetas think para el modo razonamiento; si el cliente no las interpreta correctamente, el razonamiento puede filtrarse en la respuesta final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repositorio i1-GGUF (cuantizaciones iMatrix): https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
