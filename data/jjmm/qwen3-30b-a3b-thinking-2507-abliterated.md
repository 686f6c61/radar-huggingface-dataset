# jjmm/Qwen3-30B-A3B-Thinking-2507-abliterated

## Resumen

`jjmm/Qwen3-30B-A3B-Thinking-2507-abliterated` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3-30B-A3B-Thinking-2507 de Alibaba Qwen, alojada en Hugging Face por el usuario jjmm. Se trata de un fine-tune derivado del modelo abliterado de huihui-ai, que aplica tecnicas de abliteration para eliminar las direcciones de activacion asociadas a las negativas a responder, sin reentrenar los pesos originales.

El modelo conserva la arquitectura MoE (Mixture of Experts) de Qwen3, con 30.532.122.624 parametros totales y un subconjunto activo por token (segun la nomenclatura A3B del modelo base). La variante "Thinking-2507" incorpora un modo de razonamiento explicito mediante etiquetas think, orientado a tareas de razonamiento multi-paso, matematicas y codigo.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido sobre un modelo MoE de ~30B con licencia Apache 2.0, lo que facilita su uso en investigacion sobre seguridad de LLM, evaluacion de sesgos y aplicaciones donde los rechazos del modelo original resultan limitantes. El repositorio ocupa 61,1 GB en safetensors y declara soporte de transformers y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (qwen3_moe), transformer con mezcla de expertos |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; existe una version GGUF Q4_K_M publicada en Ollama por huihui_ai |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_moe` del Qwen3-30B-A3B-Thinking-2507: un transformer con capas de mezcla de expertos (MoE) dispersa, donde solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El modo "Thinking" activa etiquetas think para generar cadenas de razonamiento antes de la respuesta final.

El proceso de abliteration, segun la model card del modelo original de huihui-ai, es una implementacion "cruda y de prueba de concepto" para eliminar rechazos sin usar TransformerLens, empleando un metodo mas rapido que, segun el autor, produce mejores resultados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base o en el derivado. La model card no documenta detalles del proceso de ablation mas alla de la referencia al repositorio `remove-refusals-with-transformers`.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito (etiquetas think).
- Razonamiento multi-paso, matematicas y resolucion de problemas complejos, heredado del Qwen3-30B-A3B-Thinking-2507.
- Generacion de codigo (capacidad del modelo base, no verificada en la informacion disponible para el derivado).
- Soporte de conversaciones multi-turno mediante chat template (`enable_thinking` configurable).
- Capacidad de "uncensored": reduccion deliberada de negativas a responder, orientada a investigacion y casos donde el filtrado del modelo base es un obstaculo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun los metadatos; no se confirma soporte de otros idiomas.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad de LLM: evaluar como la abliteration afecta a las tasas de rechazo, la coherencia y la utilidad en comparacion con el modelo original, usando el chat template con `enable_thinking` activado o desactivado.
- Red teaming y fuzzing de prompts: generar respuestas a entradas que el modelo original rechazaria, para construir datasets de ataques y analizar vulnerabilidades antes de desplegar sistemas en produccion.
- Generacion de contenido creativo sin restricciones moderadas: escritura de ficcion con tematicas sensibles (violencia en narrativa, dialogos controvertidos) donde los filtros del modelo base interrumpen el flujo creativo, siempre con revision humana.
- Razonamiento matematico y logica: aprovechar el modo Thinking para problemas de varios pasos, verificando la cadena de razonamiento generada entre etiquetas think.
- Prototipado rapido de asistentes en ingles: despliegue con transformers y cuantizacion 4-bit (BitsAndBytes) segun el codigo de ejemplo de la model card, para iterar sobre prompts sin fricciones de rechazo.
- Evaluacion comparativa de tecnicas de ablation: usar este modelo junto a otros derivados abliterated para medir degradacion de capacidades (benchmarks de razonamiento y codigo) y elegir el mejor compromiso utilidad/filtrado.
- Inferencia local con Ollama: mediante la imagen `huihui_ai/qwen3-abliterated:30b-a3b-thinking-2507-q4_K_M`, adecuada para entornos de desarrollo sin GPU de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la ficha del repositorio de jjmm ni la model card del modelo original de huihui-ai incluyen tablas de MMLU, HumanEval, GSM8K u otros. No se deben asumir los resultados del Qwen3-30B-A3B-Thinking-2507 original como validos para esta variante, ya que la abliteration puede degradar capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB de pesos, por lo que se recomienda un entorno con 64-80 GB de VRAM (A100 80GB, H100 80GB, H200) o descarga a CPU/offload.
- Cuantizacion 4-bit (BitsAndBytes, segun el codigo de la model card con `load_in_4bit`, `bnb_4bit_use_double_quant` y `llm_int8_enable_fp32_cpu_offload`): reduce los pesos a unos 15-17 GB, lo que permite ejecucion en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con offload parcial.
- La version GGUF Q4_K_M de Ollama (`huihui_ai/qwen3-abliterated:30b-a3b-thinking-2507-q4_K_M`) esta pensada para ejecucion local; el tamano exacto del archivo no se detalla en la informacion disponible.
- Opciones de despliegue documentadas: transformers (con BitsAndBytes) y Ollama. No se mencionan vLLM, TGI ni llama.cpp directamente, aunque el formato GGUF de la version Ollama sugiere compatibilidad con llama.cpp.
- Latencia y throughput estimados: no disponible. La model card incluye un streamer personalizado que mide `first_token_latency` y `tokens_per_second`, pero no publica valores de referencia.
- Al ser un modelo MoE con ~3B parametros activos (segun la nomenclatura A3B), el coste por token es inferior al de un denso de 30B, lo que favorece el throughput en GPUs con suficiente memoria para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jjmm/Qwen3-30B-A3B-Thinking-2507-abliterated | 30,5B totales (MoE) | no disponible | Apache 2.0 | Derivado abliterated de huihui-ai; idioma en |
| huihui-ai/Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated | 30,5B totales (MoE) | no disponible | Apache 2.0 | Modelo fuente del que deriva el de jjmm; disponible en Ollama |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30,5B totales (MoE) | no disponible en esta ficha | Apache 2.0 | Modelo oficial de Alibaba Qwen, con filtros de rechazo |
| Modelos densos abliterated de ~30B (p. ej. variantes de Llama) | ~30B | no disponible | varía | No disponible en la informacion proporcionada; comparacion no verificada |

El diferenciador principal frente al modelo oficial es la eliminacion de rechazos; frente a su modelo fuente (huihui-ai) no se documentan diferencias tecnicas en la ficha, salvo que jjmm es un re-hospedaje o derivado directo.

## Limitaciones y advertencias

- La abliteration es un metodo "crudo y de prueba de concepto" segun la propia model card; puede degradar la coherencia, el razonamiento y la calidad del codigo respecto al modelo original. No hay benchmarks que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion y de generar contenido danino, ilegal o eticamente problematico: el modelo ha sido manipulado para no rechazar peticiones, por lo que requiere moderacion externa obligatoria en cualquier despliegue.
- Sesgos conocidos: no disponibles en la informacion; al estar entrenado principalmente en ingles, puede presentar sesgos culturales anglosajones y un rendimiento deficiente en otros idiomas.
- Limitacion de idioma: los metadatos declaran unicamente ingles (`language: en`), aunque el modelo base Qwen3 es multilingue; la abliteration y el fine-tune pueden haber reducido el soporte de otros idiomas.
- Longitud de contexto: no documentada en la ficha; no asumir valores del modelo base sin verificacion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas (Hugging Face, Ollama) o legislacion sobre contenido danino; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27; no existe validacion comunitaria de su calidad ni de su integridad.
- El autor del repositorio (jjmm) no es el autor original de la abliteration (huihui-ai); no se documenta si jjmm introdujo cambios adicionales respecto al modelo fuente.
- La model card del repositorio es una copia de la de huihui-ai y su codigo de ejemplo apunta a `huihui-ai/Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated`, no al modelo de jjmm.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jjmm/Qwen3-30B-A3B-Thinking-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Modelo fuente de la abliteration: https://huggingface.co/huihui-ai/Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated
- Licencia: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/blob/main/LICENSE
- Repositorio de la tecnica de ablation: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/qwen3-abliterated:30b-a3b-thinking-2507-q4_K_M
