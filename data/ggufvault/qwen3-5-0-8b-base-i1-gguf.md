# ggufvault/Qwen3.5-0.8B-Base-i1-GGUF

## Resumen

Qwen3.5-0.8B-Base-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario ggufvault. No es un modelo entrenado desde cero, sino una conversión a formatos cuantizados de tipo iMatrix (`IQ4_NL`, `IQ4_XS` e `IQ3_M`) generada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene 772.845.888 parámetros según los metadatos del Hub (la model card cita 873M) y una arquitectura identificada como `Qwen3_5ForConditionalGeneration`. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribución. El repositorio ocupa 1,8 GB e incluye una plantilla de chat ChatML compatible con herramientas y con etiquetas think, además de marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).

La relevancia de esta ficha radica en que permite ejecutar un modelo de menos de mil millones de parámetros en hardware muy modesto, incluidas CPU y GPU de gama de entrada, con cuantizaciones de 3 y 4 bits optimizadas mediante imatrix. Es una opción práctica para prototipado local, aplicaciones embebidas y pipelines con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, detalles internos no disponibles) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors en Qwen/Qwen3.5-0.8B-Base |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una clase de modelo condicional que, según la plantilla Jinja incluida en el GGUF, admite entradas de texto, imagen y vídeo mediante tokens especiales de visión. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea atención lineal o decodificación especulativa.

En cuanto al entrenamiento, esta ficha corresponde a una cuantización, no a un entrenamiento. El proceso de cuantización emplea calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica protección de tensores de salida y de embeddings en `Q8_0` y un perfil `sota_protect`. No se detallan los datos de preentrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato conversacional con plantilla ChatML.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parámetros XML, según la plantilla incluida.
- Compatibilidad con modo de razonamiento (etiquetas think) en la plantilla de chat.
- Capacidad multimodal declarada en la plantilla (imagen y vídeo) mediante tokens de visión, aunque no se especifica el codificador visual ni el soporte efectivo en los GGUF.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil: con cuantizaciones IQ3_M o IQ4_XS el modelo cabe en pocos cientos de megabytes de RAM, lo que permite ejecutar un chatbot en CPU sin GPU dedicada.
- Prototipado de agentes con tool calling: la plantilla ChatML incluye el formato `<tool_call>` con parámetros, adecuado para probar flujos de llamada a funciones en entornos de desarrollo antes de escalar a modelos mayores.
- Clasificación y etiquetado de texto en pipelines embebidos: al ser un modelo de 0,8B, puede integrarse en servicios con presupuesto de memoria reducido para tareas de extracción o resumen corto.
- Generación de código asistida en IDE local: el corpus de calibración incluye instrucciones de Python (`python_code_instructions_18k_alpaca`), lo que sugiere cierta competencia en código, útil para autocompletado en entornos sin conexión.
- Educación y experimentación: modelo pequeño y con licencia Apache 2.0, adecuado para estudiar cuantización iMatrix, comparar IQ4_NL frente a IQ4_XS o analizar el impacto de la protección de tensores.
- Despliegue en dispositivos de borde: el tamaño reducido y los formatos GGUF permiten ejecución en Raspberry Pi, mini-PC o móviles con llama.cpp.
- Evaluación de plantillas multimodales: la plantilla Jinja con tokens de visión permite experimentar con entradas imagen-texto si el runtime lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (1,8 GB) y las cuantizaciones IQ3_M/IQ4_XS, se espera un consumo en torno a 0,5-1 GB en inferencia, aunque no se confirma en la información.
- GPU recomendadas: no disponibles; al tratarse de un modelo de menos de mil millones de parámetros, es ejecutable en GPU consumer de gama baja y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM, aunque no se detalla.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-i1-GGUF | 772.845.888 (873M segun card) | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix de Qwen3.5-0.8B-Base |
| Qwen3.5-0.8B-Base-GGUF (ggufvault) | mismos | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos del mismo modelo base |
| Qwen/Qwen3.5-0.8B-Base | mismos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al tratarse de una cuantización de 3 y 4 bits, es esperable cierta pérdida de calidad frente al modelo base en tareas de razonamiento y código, aunque no se cuantifica.
- El modelo base es de tipo "Base", no ajustado con instrucciones; el comportamiento conversacional depende de la plantilla ChatML y de prompts adecuados.
- No se especifican sesgos conocidos, idiomas soportados ni riesgo de alucinación en la información disponible.
- La capacidad multimodal (imagen/vídeo) aparece en la plantilla, pero no se confirma que los GGUF incluyan el codificador visual ni que los runtimes la soporten.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se indica la longitud de contexto, dato crítico para planificar aplicaciones de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
