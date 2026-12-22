# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es una colección de cuantizaciones GGUF del modelo base IFM/K2-Horizon-7B, publicada por el usuario ggufvault. Se trata de un modelo denso de 9.000 millones de parámetros (pese al "7B" del nombre) con arquitectura propietaria K2HorizonForCausalLM, orientado a generación de texto conversacional y con una ventana de contexto declarada de 524.288 tokens.

La relevancia de esta ficha reside en que ofrece el modelo en formatos optimizados para inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) mediante cuantizaciones no lineales IQ con protección de tensores de salida y embeddings en Q8_0. El proceso de calibración emplea un corpus híbrido (bartowski_v6) que mezcla chat multiturno, tool calling, código y razonamiento matemático, lo que busca preservar capacidades funcionales tras la cuantización.

El modelo base está bajo licencia Apache 2.0 y soporta únicamente inglés. La model card incluye una plantilla de chat Jinja2 con soporte explícito de tool calling en formatos json, xml y xml_typed, lo que indica que el modelo está preparado para flujos con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (`k2_horizon`), transformer denso |
| Parametros totales | 9.000 millones (8.999.178.240 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en el repo ggufvault/K2-Horizon-7B-GGUF |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 17,4 GB en total) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-7B emplea una arquitectura transformer densa identificada como `K2HorizonForCausalLM` (etiqueta `k2_horizon`), con código personalizado (`custom_code` en los tags). No se dispone de detalles sobre número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; la información proporcionada no los incluye.

Los datasets de entrenamiento declarados son IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data, pero no se especifica el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO. La cuantización sí está documentada: se realizó con llama.cpp usando iMatrix y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibración) y perfil de protección de tensores `sota_protect`.

## Capacidades

- Generacion de texto conversacional multiturno, con plantilla de chat Jinja2 embebida en el GGUF (`--jinja`).
- Tool calling y function calling: la plantilla admite formatos de presentación de herramientas (json, xml, markdown) y formatos de llamada (json, xml, xml_typed), con validación de esquemas y expansión de referencias `$ref`.
- Razonamiento de cadena de pensamiento: el corpus de calibración incluye datos de CoT, lo que sugiere soporte de razonamiento explícito, aunque no se documenta un modo think formal.
- Generacion de codigo y resolucion de problemas matematicos, dado que el corpus de calibración incluye python_code_instructions y GSM8K.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Sin soporte documentado de vision, audio ni entrada multimodal.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multiturno con contexto muy largo gracias a su ventana de 524.288 tokens, lo que permite incluir historiales extensos o documentación de producto sin truncar.
- Agentes con herramientas en local: la plantilla de chat integrada soporta tool calling en json/xml/xml_typed, por lo que puede integrarse en flujos de agentes que invocan APIs o funciones sin necesidad de un servidor propietario.
- Generacion de codigo en pipelines de desarrollo: el modelo ha sido calibrado con datos de instrucciones de código Python y puede usarse en asistentes de autocompletado o revisión dentro de entornos con restricciones de privacidad.
- Razonamiento matematico asistido: la inclusión de GSM8K en la calibración indica capacidad para resolver problemas aritméticos paso a paso, útil en herramientas educativas o de análisis.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ3_M e IQ4_XS permiten ejecutar el modelo en CPU con llama.cpp u Ollama, reduciendo el consumo de memoria frente a los pesos en precisión completa.
- Prototipado de asistentes conversacionales en LM Studio o Jan: el formato GGUF con plantilla Jinja2 embebida permite cargar el modelo directamente en interfaces de escritorio para pruebas de conversación.
- Analisis de documentos largos en inglés: la ventana de 512K tokens permite procesar informes extensos o transcripciones completas en una sola pasada, siempre que el hardware lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, para 9.000 millones de parámetros):
  - IQ3_M: aproximadamente 4-5 GB.
  - IQ4_XS: aproximadamente 5-6 GB.
  - IQ4_NL: aproximadamente 5,5-6,5 GB.
  - Q8_0 (repo alternativo): aproximadamente 9,5-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para contextos muy largos; las cuantizaciones IQ caben en GPUs consumer de 8 GB o más con contexto moderado.
- Cabe en GPU consumer: sí, en tarjetas de 8-12 GB con cuantizaciones IQ3_M o IQ4_XS, siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con transformers y endpoints compatibles (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponible. El contexto de 524.288 tokens exige memoria KV considerable, por lo que en GPUs consumer será necesario reducir la ventana efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B (i1-GGUF) | 9.000 M | 524.288 | Apache 2.0 | GGUF en HF | Denso, solo ingles, tool calling via plantilla Jinja2 |
| Llama 3.1 8B | 8.000 M | 131.072 | Llama 3.1 Community | Pesos y GGUF en HF | Denso, multilingue, ecosistema amplio |
| Mistral 7B v0.3 | 7.300 M | 32.768 | Apache 2.0 | Pesos y GGUF en HF | Denso, multilingue, sin tool calling nativo en la versión base |
| Qwen2.5 7B | 7.600 M | 131.072 | Apache 2.0 (mayoría de variantes) | Pesos y GGUF en HF | Denso, multilingue, buen rendimiento en código y matemáticas |

La comparativa se basa en características declaradas en las fichas de cada modelo; no se dispone de resultados de benchmarks del K2-Horizon-7B para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la información proporcionada; como todo modelo generativo, requiere validación en producción.
- Limitaciones de contexto o idioma: solo inglés; la ventana de 524.288 tokens es nominal y su uso efectivo depende de la memoria disponible para la caché KV.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base IFM/K2-Horizon-7B y de los datasets de entrenamiento.
- Caveats para producción: la arquitectura usa `custom_code`, lo que puede requerir versiones específicas de transformers o llama.cpp; las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión que puede afectar a tareas de razonamiento complejo; la plantilla de chat Jinja2 es extensa (52.156 caracteres) y debe cargarse con `--jinja`.
- El nombre "7B" no coincide con los 9.000 millones de parámetros reales, lo que puede llevar a estimaciones erróneas de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio de cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
