# ggufvault/Qwen3-4B-i1-GGUF

## Resumen

Qwen3-4B-i1-GGUF es una cuantización en formato GGUF publicada por el usuario ggufvault sobre el modelo Qwen/Qwen3-4B, un modelo de lenguaje causal de 4.022 millones de parámetros desarrollado por el equipo Qwen (Alibaba). El repositorio ofrece únicamente variantes IQ4_XS generadas con llama.cpp mediante el método iMatrix (perfil de cuantización denominado internamente i1-GGUF), pensadas para despliegue local en entornos con recursos limitados.

El modelo mantiene la arquitectura original Qwen3ForCausalLM, con una ventana de contexto máxima de 40.960 tokens y una plantilla de chat ChatML compatible con razonamiento explícito (etiquetas think) y con llamadas a funciones. La cuantización protege las capas de embedding y de salida en Q8_0 y utiliza un corpus de calibración estratificado que mezcla conversación multi-turno, tool calling, razonamiento matemático y código.

Su relevancia radica en que permite ejecutar un modelo de 4.000 millones de parámetros con contexto de 40K en equipos de consumo, sin necesidad de GPU dedicada de gama alta, con licencia Apache 2.0 y compatibilidad directa con Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio ocupa 2,4 GB y acumula 882 descargas desde su creación el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS con proteccion Q8_0 en tensores de embedding y salida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B, derivado de Qwen/Qwen3-4B-Base. Se trata de un transformer decoder-only de 4,02B parámetros con una ventana de contexto de 40.960 tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esa información corresponde a la ficha del modelo base y no se reproduce aquí.

Esta publicación es una cuantización, no un modelo entrenado desde cero. Se ha generado con llama.cpp aplicando cuantización no lineal IQ4_XS con método iMatrix, que asigna bits de forma no uniforme según la importancia de cada tensor, y se han protegido en Q8_0 las capas de embedding y de salida. El corpus de calibración es «bartowski_v6», descrito como un híbrido de chat, tool calling, código y cadena de pensamiento, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización se identifica como `kaggle_27b_q8` con corpus de referencia `bartowski_v6`.

El chat template incluido en el GGUF (ChatML con soporte de razonamiento y de tool calling) se copió del modelo original con 4.168 caracteres y es compatible con la opción `--jinja` de llama.cpp. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del `generation_config.json` original son temperature 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explícito mediante etiquetas think (modo thinking nativo de Qwen3), con el campo `reasoning_content` gestionado por la plantilla Jinja.
- Tool calling y function calling: la plantilla admite un bloque `<tools>` con firmas JSON y respuestas en etiquetas `<tool_call>` con `name` y `arguments`.
- Razonamiento de varios pasos, con detección de consultas de usuario y respuestas a herramientas (`<tool_response>`) para cadenas de llamadas múltiples.
- Capacidad matemática y de resolución de problemas, reforzada por la inclusión de GSM8K en el corpus de calibración.
- Generación de código Python, con instrucciones de código Python en el corpus de calibración.
- Contexto largo de hasta 40.960 tokens para documentos extensos o conversaciones prolongadas.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de atención al cliente local: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite adjuntar historiales largos o manuales de producto sin truncar, y su cuantización IQ4_XS cabe en equipos sin GPU dedicada.
- Automatización de flujos con herramientas: la plantilla ChatML con soporte de `<tools>` y `<tool_call>` permite integrar el modelo en agentes que invocan APIs externas (consultas a bases de datos, envío de correos, búsqueda) y encadenan varias llamadas mediante `<tool_response>`.
- Generación de código en local para desarrolladores: con un tamaño de 2,4 GB en disco y 4,02B parámetros, se puede ejecutar en portátiles para autocompletado, refactorización o generación de scripts Python, integrándolo en editores vía Ollama o llama.cpp.
- Análisis de documentos largos en entornos con privacidad: la ventana de 40K tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes sin enviar datos a la nube.
- Razonamiento matemático asistido: el modo thinking nativo y el ajuste de calibración con GSM8K lo hacen adecuado para tutoría o resolución paso a paso de problemas, mostrando el razonamiento en el campo `reasoning_content`.
- Prototipado de agentes multi-paso en investigación: la combinación de razonamiento explícito, tool calling y contexto largo permite experimentar con arquitecturas de agentes (ReAct, planificación y ejecución) en máquinas modestas antes de escalar a modelos mayores.
- Despliegue en aplicaciones de escritorio con LM Studio o Jan: la disponibilidad en formato GGUF con metadatos completos permite distribuir el modelo como parte de una aplicación local para Windows, macOS o Linux sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_XS (aproximadamente 4,5 bits por peso), el archivo ocupa unos 2,4 GB en disco; en memoria se necesitan aproximadamente 2,5-3 GB para los pesos más 1-2 GB adicionales para la caché KV, que crece linealmente con la longitud de contexto hasta 40.960 tokens.
- GPU recomendadas: el modelo es manejable en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; también funciona en GPUs de gama media con 6-8 GB como RTX 3060 de 6 GB o RTX 2060 si se limita el contexto. No requiere A100 ni H100, aunque puede ejecutarse en ellas sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también en CPU con 8-16 GB de RAM mediante llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp (binario `llama-cli` o servidor `llama-server`), Ollama, LM Studio, Jan y Open WebUI, según los tags del repositorio. La plantilla Jinja con soporte de tool calling requiere `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-i1-GGUF (este) | 4,02B | 40.960 | apache-2.0 | GGUF IQ4_XS | Cuantización iMatrix de Qwen3-4B |
| ggufvault/Qwen3-4B-GGUF | 4,02B | 40.960 | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Variante K-quant estática del mismo modelo base, mencionada en la model card |
| Qwen/Qwen3-4B | 4,02B | 40.960 | apache-2.0 | safetensors | Modelo original en precisión de entrenamiento |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible | apache-2.0 | safetensors | Modelo base previo al ajuste conversacional |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantización con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una cuantización IQ4_XS (aproximadamente 4,5 bits por peso), existe una pérdida de precisión frente al modelo original en safetensors; aunque iMatrix mitiga el impacto, la degradación en tareas sensibles (matemáticas de precisión, código complejo) no está medida ni documentada.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación específicas para esta cuantización.
- Los idiomas soportados no están declarados en la información disponible; aunque Qwen3 es multimlingüe, no se puede confirmar el alcance real en esta ficha.
- La plantilla de chat depende de la correcta activación de `--jinja` en llama.cpp; sin ella, el formato de tool calling y el bloque de razonamiento pueden no funcionar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3-4B y su procedencia en la ficha original, así como las condiciones de uso del corpus de calibración bartowski_v6.
- El archivo ocupa 2,4 GB (tamaño del repo); la caché KV para el contexto máximo de 40.960 tokens puede consumir memoria adicional significativa y debe dimensionarse antes de desplegar en GPUs de 6-8 GB.
- El repositorio tiene 882 descargas y 0 likes; no existe validación comunitaria ni informes de calidad independientes.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base previo Qwen/Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante K-quant del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
