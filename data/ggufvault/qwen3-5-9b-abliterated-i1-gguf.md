# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-9B-abliterated, publicada por el usuario ggufvault. Se trata de una versión "abliterated" del modelo Qwen3.5-9B de Qwen, en la que se han eliminado o atenuado los mecanismos de rechazo para reducir la censura del modelo base. El repositorio ofrece únicamente una cuantización IQ4_NL de 6,25 GB generada con llama.cpp e iMatrix, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.953.803.264 parámetros (8,95B), una arquitectura Qwen3_5ForCausalLM (qwen3_5_text) y una ventana de contexto máxima de 262.144 tokens. La licencia declarada es Apache 2.0 y el idioma soportado según los metadatos es únicamente inglés. Es relevante para desarrolladores que necesitan ejecutar un modelo de ~9B con contexto muy largo en hardware de consumo, con un modelo sin restricciones de contenido para casos de uso que requieran menor filtrado, y con integración directa en ecosistemas de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw); única cuantización publicada en el repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal de tipo decoder-only con 8,95B de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base Qwen3.5-9B. La variante "abliterated" de lukey03 implica una modificación de los pesos orientada a suprimir la dirección de rechazo, técnica habitual para reducir la censura en modelos alineados, aunque no se detalla el procedimiento exacto ni los datos empleados.

La cuantización de este repositorio se ha realizado con llama.cpp usando iMatrix (importance matrix), una técnica de cuantización no lineal que mejora la calidad por bit en el rango de 4 a 4,5 bpw. Se protegen las tensores de salida y embedding con Q8_0. Según la model card, la IQ4_NL supera a Q4_K_S con un tamaño similar. El prompt format es ChatML con etiquetas `im_start` e `im_end`, y soporta tool calling mediante bloques `tools` y `tool_call` en el prompt.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Soporte de tool calling / function calling mediante el formato de prompt documentado (bloque `tools` y `tool_call`).
- Capacidad de razonamiento multi-paso y uso como agente, según el formato de tool calling disponible.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Modelo "abliterated" / "uncensored": menor rechazo de contenido que el modelo base alineado.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional local sin filtrado: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, útil para usuarios que necesitan respuestas sin restricciones de contenido en entornos privados.
- Procesamiento de documentos extensos: con una ventana de 262K tokens, puede analizar contratos, informes o libros completos en una sola pasada sin fragmentación, ejecutándose en local con IQ4_NL.
- Generación de código asistida en local: el formato de tool calling permite integrarlo en editores o pipelines que invocan funciones, con despliegue vía llama-server con `--jinja` para tool calling nativo.
- Automatización de agentes con herramientas: el soporte de bloques `tool_call` permite construir agentes que llaman a APIs o ejecutan funciones en flujos multi-paso, usando el servidor compatible con OpenAI de llama.cpp.
- Investigación sobre alineación y censura: la variante abliterated es útil para estudiar el comportamiento del modelo con y sin mecanismos de rechazo, comparando respuestas frente al Qwen3.5-9B original.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo IQ4_NL de 6,25 GB cabe en GPUs de 8-12 GB de VRAM, permitiendo inferencia local en Ollama o LM Studio sin infraestructura en la nube.
- Chatbot de soporte interno sin conexión: al ejecutarse con llama.cpp u Ollama, puede atender consultas internas en entornos aislados donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,7 GB mínimos para IQ4_NL (6,25 GB de archivo más ~1-2 GB de headroom para KV-cache), según la model card.
- GPU recomendadas: no se especifican modelos concretos; la guía de hardware de la model card indica elegir la cuantización cuyo tamaño más headroom de KV-cache quepa en la VRAM.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8GB, RTX 4070, RTX 4080, RTX 4090) usando IQ4_NL; con contexto reducido. Para contexto de 262K completo se requeriría mucha más memoria.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF:IQ4_NL`), llama.cpp CLI y llama-server (compatible OpenAI con `--jinja`), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-i1-GGUF (este) | 8,95B | 262.144 | Apache 2.0 | GGUF IQ4_NL, 6,25 GB | Variante abliterated cuantizada con iMatrix |
| lukey03/Qwen3.5-9B-abliterated | 8,95B (no confirmado) | no disponible | Apache 2.0 (según base) | Pesos completos (formato no disponible) | Modelo base de esta cuantización |
| Qwen/Qwen3.5-9B | 8,95B (no confirmado) | no disponible | Apache 2.0 (según tags) | Pesos completos | Modelo original alineado, sin abliteration |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo abliterated puede presentar respuestas menos filtradas y potencialmente inapropiadas en contextos sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede generar información incorrecta.
- Limitaciones de contexto o idioma: el único idioma declarado es inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La ventana de 262.144 tokens es el máximo teórico, pero el uso práctico con IQ4_NL y VRAM limitada requerirá contextos menores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y la variante abliterated deben verificarse por separado; la model card declara apache-2.0 para este repositorio.
- Caveats para producción: la cuantización IQ4_NL introduce pérdida de precisión frente a los pesos completos; el repositorio solo ofrece una cuantización, sin alternativas de mayor o menor precisión. El modelo está marcado como "uncensored" y "abliterated", lo que puede incumplir políticas de contenido en entornos corporativos o regulados. No se han publicado benchmarks que validen su calidad frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
