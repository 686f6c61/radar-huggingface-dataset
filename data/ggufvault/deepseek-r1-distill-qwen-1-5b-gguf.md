# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

`ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario `ggufvault`. Se trata de un modelo de generación de texto de 1,78 mil millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1 sobre la base de Qwen2 (arquitectura `Qwen2ForCausalLM`), que hereda la ventana de contexto de 128K tokens del modelo original.

El repositorio no contiene el modelo base sino versiones cuantizadas con `llama.cpp` en los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, pensadas para ejecución local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantización estática K-Quant permite reducir el peso del modelo de forma notable manteniendo una calidad razonable, lo que lo hace relevante para desarrolladores que quieren probar razonamiento de tipo chain-of-thought en hardware de consumo sin depender de APIs en la nube.

La licencia MIT del modelo base facilita su uso comercial y su redistribución. El repositorio incluye además una plantilla de chat ChatML compatible con el modo de razonamiento del modelo original, y una nota que remite a una colección separada de cuantizaciones iQuants (IQ4_NL, IQ4_XS, IQ3_M y similares).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal) |
| Parámetros totales | 1.777.088.000 (1,78B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estático); iQuants en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen2 (`Qwen2ForCausalLM`) con 1,78B de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. La destilación traslada capacidades de razonamiento paso a paso (chain-of-thought) a un modelo mucho más pequeño, de modo que el modelo produce trazas de razonamiento antes de la respuesta final. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset de destilación ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La cuantización se realizó con `llama.cpp` mediante K-Quant estático en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibración es `bartowski_v6`, descrito como un mix híbrido de chat, tool calling, código y chain-of-thought, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo base, con 2.090 caracteres y compatible con `--jinja`. Los valores por defecto de muestreo del modelo base son `temperature=0.6` y `top_p=0.95`.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Razonamiento paso a paso (chain-of-thought) heredado de la destilación de DeepSeek R1, con etiquetas think en la salida.
- Resolución de problemas matemáticos y de lógica, con entrenamiento de calibración que incluye GSM8K.
- Generación y comprensión de código, con datos de calibración de instrucciones de Python.
- Soporte de tool calling / function calling en el corpus de calibración (no se detalla el formato exacto en la model card).
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).
- Ventana de contexto de 128K tokens para conversaciones y documentos largos.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de razonamiento local en portátil: el modelo puede ejecutarse con Q4_K_M en GPUs de consumo o incluso en CPU con llama.cpp u Ollama, resolviendo problemas matemáticos y de lógica paso a paso sin enviar datos a la nube.
- Generación de código en entornos de desarrollo: con la plantilla ChatML y el soporte de tool calling del corpus de calibración, puede integrarse en asistentes de IDE o pipelines de CI/CD para autocompletar y revisar fragmentos de Python.
- Chat multi-turno con contexto largo: la ventana de 128K tokens permite mantener conversaciones extensas o analizar documentos largos en una sola pasada, útil en atención al cliente o análisis de contratos.
- Prototipado de agentes: el modelo puede actuar como planificador en bucles multi-paso con llamadas a herramientas, aunque su tamaño de 1,78B limita la fiabilidad en tareas complejas.
- Educación y tutoría: explicaciones paso a paso de problemas de matemáticas y ciencias, aprovechando el modo de razonamiento y el bajo coste de inferencia local.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant del mismo modelo, lo que permite medir el compromiso entre calidad y tamaño en un caso real antes de elegir una cuantización para producción.
- Despliegue en entornos con restricciones de privacidad: al ser MIT y ejecutarse localmente con llama.cpp, Ollama o LM Studio, es adecuado para entornos sanitarios, legales o industriales donde no se permite salida de datos.

## Benchmarks y rendimiento

La model card incluye tablas de benchmarks copiadas del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, pero esas tablas comparan modelos de gran escala (Claude-3.5-Sonnet, GPT-4o, DeepSeek V3, o1, DeepSeek R1) y no contienen filas con los resultados del modelo destilado de 1,5B. La segunda tabla aparece truncada tras la fila de GPT-4o-0513. No se han publicado en la información disponible resultados de benchmarks específicos para el modelo de 1,78B ni para sus cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada según el tamaño del repositorio de 6,2 GB y los niveles K-Quant): Q8_0 en torno a 1,9-2,0 GB, Q6_K en torno a 1,5-1,6 GB, Q5_K_M en torno a 1,3-1,4 GB y Q4_K_M en torno a 1,1-1,2 GB, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeño para no necesitar GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en todas las RTX modernas desde 4 GB de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags incluyen `endpoints_compatible` y `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (GGUF, este repo) | 1,78B | 128K | MIT | GGUF en Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,78B | 128K | MIT | Pesos safetensors en Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 128K (según modelo base) | MIT | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según versión) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamaño; no se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo destilado de un modelo grande, puede heredar sesgos del modelo profesor.
- Riesgo de alucinación: presente, como en cualquier modelo de 1,78B; el modo de razonamiento no elimina la posibilidad de respuestas incorrectas.
- Limitaciones de contexto o idioma: la ventana es de 128K tokens, pero no se documentan los idiomas soportados; el rendimiento fuera del inglés y del chino no está garantizado.
- Restricciones de licencia: licencia MIT, permite uso comercial y redistribución con atribución; conviene revisar los términos del modelo base por si hubiera condiciones adicionales no reflejadas en el repositorio.
- Caveats para producción: las cuantizaciones K-Quant introducen pérdida de calidad frente a los pesos originales; el repositorio no publica métricas de degradación por nivel de cuantización. La model card está parcialmente truncada en las tablas de benchmarks, por lo que no se pueden verificar resultados del modelo de 1,78B. El repositorio tiene 0 likes y 1.289 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de iQuants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
