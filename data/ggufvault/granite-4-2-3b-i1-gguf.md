# ggufvault/granite-4.2-3b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-3b-i1-GGUF` es la edición cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por el usuario ggufvault. Se trata de una cuantización con calibración iMatrix (`IQ4_NL` e `IQ4_XS`) pensada para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Granite 4.2, con arquitectura `GraniteForCausalLM`, 3.659.737.600 parámetros (aproximadamente 3,66 mil millones) y una ventana de contexto máxima de 131.072 tokens.

El modelo está orientado a generación de texto conversacional con soporte de razonamiento (etiquetas think), tool calling y uso en agentes. Soporta ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo. La licencia Apache 2.0 facilita su uso comercial y su redistribución sin restricciones significativas.

Su relevancia radica en que permite desplegar un modelo de 3,66B con contexto de 128K y capacidades de razonamiento y llamadas a herramientas en hardware de consumo, gracias a las cuantizaciones de 4 bits con protección de tensores de salida y embeddings en `Q8_0`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parámetros totales | 3.659.737.600 (~3,66B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (calibración iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 9.012 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=1.0, top_p=0.95 |
| Tamaño del repositorio | 4,6 GB |
| Perfil de cuantización | `sota_protect`, corpus de referencia `bartowski_v6` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `GraniteForCausalLM`, un transformer decoder-only denso de 3,66B parámetros. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. La línea de ascendencia indicada es `ibm-granite/granite-4.1-3b-base`.

La innovación destacable de esta publicación concreta es el proceso de cuantización: cuantizaciones no lineales compactas `IQ*` con protección de los tensores de salida y de embeddings en `Q8_0`, calibradas con un corpus híbrido denominado `bartowski_v6` (GGUFVault v6 Hybrid). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando una mezcla estratificada de chat multi-turno, function calling, razonamiento matemático (chain-of-thought) y fragmentos de código. La plantilla de chat incluye soporte para modo thinking, `reasoning_effort` y truncado del historial de razonamiento en turnos previos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explícito mediante etiquetas think, con control de esfuerzo de razonamiento (`reasoning_effort`, `low_effort`).
- Tool calling / function calling con formato JSON `<tool_call>` y definición de herramientas en el prompt de sistema.
- Uso en agentes y razonamiento multi-paso, con historial de razonamiento truncable entre turnos.
- Capacidades multilingües en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Generación de código (el corpus de calibración incluye instrucciones de Python).
- Razonamiento matemático (el corpus de calibración incluye GSM8K).
- Compatible con `--jinja` en llama.cpp para aplicar la plantilla embebida en el GGUF.
- No dispone de capacidades de visión ni audio según la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo gestiona diálogos multi-turno con una ventana de 131.072 tokens, lo que permite mantener conversaciones extensas o procesar documentos largos sin truncar el contexto, ejecutándose en un portátil o estación de trabajo con GPU de consumo.
- Agente con herramientas en entornos de escritorio: mediante el formato `<tool_call>` y la plantilla ChatML con sección `# Tools`, el modelo puede invocar funciones JSON en aplicaciones locales (Ollama, LM Studio) para automatizar tareas como consultas a bases de datos locales o ejecución de scripts.
- Generación de código asistida en IDE local: el soporte de código en el corpus de calibración y el tamaño de 3,66B permiten usarlo como autocompletado o generador de funciones en entornos con recursos limitados, integrándolo en extensiones que hablen con llama.cpp.
- Atención al cliente multilingüe: al cubrir ocho idiomas, puede gestionar conversaciones en español, inglés, alemán, francés, japonés, portugués, árabe y checo con un único modelo desplegado, reduciendo la necesidad de modelos por idioma.
- Razonamiento matemático y resolución de problemas paso a paso: el modo thinking con etiquetas think y el entrenamiento con GSM8K lo hacen adecuado para tutores o asistentes educativos que muestran el razonamiento antes de la respuesta final.
- Procesamiento de documentos largos en local: con 128K de contexto, puede resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos sin enviar datos a la nube, lo que resulta relevante para entornos con requisitos de privacidad.
- Prototipado rápido de pipelines de agentes: al ser compatible con Ollama y Open WebUI, permite validar flujos de tool calling y razonamiento multi-paso en cuantización de 4 bits antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización IQ4_NL o IQ4_XS (aproximadamente 4 bits por peso), el modelo ocupa del orden de 2,0 a 2,5 GB de pesos, más overhead de contexto KV; con 131.072 tokens de contexto el consumo de KV crece de forma significativa y puede superar los 8-16 GB según la configuración de caché.
- GPU recomendadas: para contexto corto, cualquier GPU con 4-6 GB de VRAM es suficiente; para contexto largo (más de 32K tokens) se recomienda una GPU con 16-24 GB (RTX 4090, RTX 3090, A10, L4). En entornos de servidor, A100 o H100 permiten contexto completo con alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores para contexto moderado; en GPUs de 8 GB cabe con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja embebida compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b (este, i1-GGUF) | 3,66B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Razonamiento, tool calling, 8 idiomas |
| ibm-granite/granite-4.2-3b (base) | 3,66B | 131.072 | Apache 2.0 | Safetensors | Modelo original sin cuantizar |
| ggufvault/granite-4.2-3b-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma base, cuantizaciones K-quants estándar |
| ibm-granite/granite-4.1-3b-base | 3,66B (línea base) | No disponible | Apache 2.0 | Safetensors | Modelo predecesor de la línea Granite 4.1 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente con datos en inglés, el rendimiento en los otros siete idiomas puede ser desigual.
- Riesgo de alucinación: como todo modelo de 3,66B, tiene mayor propensión a inventar hechos que modelos de mayor tamaño; conviene validar salidas en aplicaciones críticas.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, el uso de contexto muy largo en cuantizaciones de 4 bits incrementa el consumo de memoria KV y puede degradar la calidad de la atención en posiciones lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales conocidas.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa de la calidad de esta cuantización concreta; se recomienda evaluar la fidelidad frente al modelo base antes de desplegarlo.
- La cuantización IQ4_NL e IQ4_XS requiere versiones recientes de llama.cpp con soporte de iMatrix; versiones antiguas pueden no cargar estos formatos.
- El tamaño del repositorio (4,6 GB) incluye varios archivos de cuantización; cada archivo individual es más pequeño, pero conviene descargar solo el que se vaya a usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Línea de ascendencia: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
