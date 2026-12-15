# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen

`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es una recopilación de cuantizaciones GGUF en formato `i1` (generadas con matrices de importancia, iMatrix) del modelo `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, que a su vez deriva de `Qwen/Qwen2.5-7B-Instruct`. El modelo base pertenece a la familia Qwen2.5 de Alibaba, con arquitectura `Qwen2ForCausalLM`, 7.615.616.512 parámetros (7,62 B) y una ventana de contexto máxima de 32.768 tokens. La variante "abliterated" aplica una técnica de modificación de pesos orientada a eliminar los mecanismos de rechazo del modelo instruct original, lo que da lugar a un modelo conversacional sin las restricciones habituales de contenido.

Este repositorio concreto no entrena ni modifica el modelo: únicamente publica dos archivos cuantizados en 4 bits no lineal (`IQ4_NL` e `IQ4_XS`) con protección de tensores de salida y embeddings en `Q8_0`, pensados para ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. Es relevante porque permite desplegar un modelo de 7,62 B en GPU de consumo con un consumo de memoria estimado de entre 5,7 y 6,0 GB, manteniendo la ventana completa de 32K tokens y el soporte de tool calling mediante plantilla ChatML.

La licencia declarada es Apache 2.0, heredada del modelo Qwen2.5 original, y el modelo soporta ocho idiomas: chino, inglés, francés, español, portugués, alemán, italiano y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw), con tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | chino (zho), inglés (eng), francés (fra), español (spa), portugués (por), alemán (deu), italiano (ita), ruso (rus) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con posible división en shards `00001-of-0000N.gguf` |
| Tamano del repositorio | 9,5 GB |
| Modelo base | huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 |
| Linaje upstream | Qwen/Qwen2.5-7B-Instruct |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen2ForCausalLM`, un transformer decoder-only denso de 7,62 B parámetros, sin mezcla de expertos. El modelo original Qwen2.5-7B-Instruct fue entrenado por Alibaba sobre un corpus multilingüe extenso y posteriormente ajustado con instrucciones y preferencias; sin embargo, la model card de este repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro método de alineamiento. Tampoco se documenta el procedimiento exacto de "abliteration" aplicado por `huihui-ai` más allá de la etiqueta `abliterated` y `uncensored`.

La innovación técnica de este repositorio es la cuantización con matrices de importancia (`i1`, iMatrix) mediante llama.cpp: se emplean formatos no lineales `IQ4_NL` e `IQ4_XS` con protección en `Q8_0` para los tensores de salida y de embedding, lo que reduce el impacto de la cuantización en capas sensibles. La model card indica que `IQ4_NL` supera a `Q4_K_S` con un tamaño similar. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento general, matemáticas y generación de código heredados del modelo Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON y sección `# Tools` en el mensaje de sistema.
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño de 7,62 B y la ventana de 32K tokens.
- Multilingüismo en ocho idiomas: chino, inglés, francés, español, portugués, alemán, italiano y ruso.
- Comportamiento "uncensored": el ajuste de abliteración reduce los rechazos ante solicitudes que el modelo instruct original bloquearía.
- Sin capacidades de visión, audio ni modo de razonamiento extendido documentadas.
- Compatible con servidores OpenAI-compatible (`llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.

## Casos de uso

- Asistente local de propósito general en estación de trabajo: con `IQ4_XS` (4,67 GB) el modelo cabe en una GPU de consumo de 8 GB y ofrece conversación multi-turno con 32K tokens de contexto, adecuado para uso personal sin conexión a servicios en la nube.
- Atención al cliente automatizada: la ventana de 32.768 tokens permite mantener historiales largos de conversación y documentos de referencia en el mismo prompt, con tool calling para consultar sistemas internos vía `<tool_call>`.
- Generación de código en pipelines locales: integrable en `llama-server` con API compatible con OpenAI para autocompletado o revisión de código en entornos de desarrollo sin salida a internet.
- Procesamiento de documentos multilingües: los ocho idiomas soportados permiten resumir, traducir o extraer información de documentos en español, inglés, francés, alemán, italiano, portugués, ruso y chino con un único modelo.
- Investigación sobre seguridad y alineamiento: la variante abliterated sirve para estudiar cómo la eliminación de mecanismos de rechazo afecta al comportamiento, la utilidad y los sesgos del modelo en comparación con Qwen2.5-7B-Instruct original.
- Agentes locales con herramientas: el soporte de `# Tools` y `<tool_call>` permite construir agentes que invoquen funciones definidas por el usuario (búsqueda, cálculo, acceso a ficheros) ejecutándose íntegramente en local.
- Prototipado de chatbots especializados: la plantilla ChatML y la compatibilidad con Open WebUI y LM Studio facilitan desplegar asistentes de dominio con system prompt personalizado sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma de forma cualitativa que `IQ4_NL` supera a `Q4_K_S` con un tamaño similar, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB con `IQ4_NL` (4,87 GB de fichero) y 5,7 GB con `IQ4_XS` (4,67 GB de fichero), según los mínimos indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para descarga completa en GPU; RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Con 8 GB el modelo cabe holgadamente en `IQ4_XS`; con 6 GB sería necesario offload parcial de capas a CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con cuantización `IQ4_XS` o `IQ4_NL`.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/...`), LM Studio, Jan, KoboldCpp y Open WebUI mediante conexión OpenAI-compatible. La model card recomienda `-ngl 99` para descarga completa en GPU y `--jinja` para la plantilla nativa.
- Latencia y throughput estimados: no disponible; la model card no proporciona cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62 B | 32.768 | GGUF (IQ4_NL, IQ4_XS) | Apache 2.0 | Cuantización iMatrix del modelo abliterated; sin benchmarks publicados |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62 B | 32.768 | safetensors | Apache 2.0 | Modelo base sin cuantizar; requiere más VRAM (~15 GB en fp16) |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 | safetensors | Apache 2.0 | Modelo original con alineamiento estándar; rechaza contenido que la variante abliterated no |
| Otros GGUF de Qwen2.5-7B-Instruct (p. ej. Q4_K_M) | 7,62 B | 32.768 | GGUF | Apache 2.0 | Cuantizaciones lineales estándar; la model card afirma que IQ4_NL supera a Q4_K_S en tamaño similar, sin cifras |

## Limitaciones y advertencias

- La abliteración elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro que el Qwen2.5-7B-Instruct original bloquearía. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 7,62 B; no se han publicado evaluaciones de fidelidad factual.
- La cuantización a 4 bits no lineal introduce pérdida de precisión frente al modelo en fp16; no se documenta la degradación exacta en benchmarks.
- La ventana de 32K tokens puede degradar la calidad en posiciones muy lejanas al inicio del contexto, comportamiento típico de transformers de esta escala.
- El soporte multilingüe está declarado para ocho idiomas, pero no hay evaluaciones por idioma; el rendimiento en español, ruso o italiano puede ser inferior al de inglés y chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated no incluye garantías ni evaluaciones de seguridad; el usuario asume la responsabilidad del filtrado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia comunitaria de validación.
- La model card no documenta el procedimiento de abliteración ni el dataset de entrenamiento del modelo base, lo que dificulta auditar sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo upstream original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF/resolve/main/Qwen2.5-7B-Instruct-abliterated-v2.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF/resolve/main/Qwen2.5-7B-Instruct-abliterated-v2.i1-IQ4_NL.gguf
