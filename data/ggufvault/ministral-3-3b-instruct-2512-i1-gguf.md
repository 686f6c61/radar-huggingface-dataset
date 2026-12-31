# ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-i1-GGUF es una versión cuantizada en formato GGUF del modelo Ministral-3-3B-Instruct-2512 de Mistral AI, publicada por el usuario ggufvault. Se trata de una cuantización de tipo i1 (iMatrix) generada con llama.cpp que emplea perfiles no lineales IQ* (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un modelo de 3.429.006.336 parámetros (3.85B según la model card) con arquitectura Mistral3ForConditionalGeneration, desarrollado por Mistral AI y distribuido bajo licencia Apache 2.0. Soporta ocho idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés y chino) y está orientado a generación de texto conversacional y uso de herramientas (tool calling), con formatos de prompt específicos de Mistral.

Su relevancia radica en que ofrece una alternativa de bajo coste computacional (3B parámetros) cuantizada agresivamente para ejecutarse en hardware modesto, manteniendo el soporte de tool calling y el chat template de Mistral, lo que facilita su integración en aplicaciones de agentes y pipelines locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer denso, no MoE) |
| Parámetros totales | 3.429.006.336 (~3,85B según model card) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); también disponibles Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también transformers compatible según tags) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral3ForConditionalGeneration de Mistral AI. Se trata de un transformer denso de 3,85B parámetros, sin mezcla de expertos (no MoE), pensado para inferencia eficiente y para conversación con soporte de herramientas. La model card indica que la cuantización se realizó con llama.cpp usando el método i1 (iMatrix) con protección de tensores de salida y embeddings en Q8_0, con perfil `sota_protect` y corpus de referencia `bartowski_v6`.

El corpus de calibración es el GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada combina chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código, lo que busca preservar el comportamiento del modelo original en esas áreas tras la cuantización. No se dispone en la información proporcionada de detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno con chat template de Mistral.
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.
- Capacidades multilingües en ocho idiomas (en, fr, es, de, it, pt, nl, zh).
- Razonamiento matemático (el corpus de calibración incluye gsm8k).
- Generación de código (corpus de calibración con instrucciones de código Python).
- Razonamiento con cadena de pensamiento (CoT) según el corpus de calibración.
- Modo conversacional orientado a agentes con prompt de sistema con fecha dinámica.
- Compatibilidad declarada con transformers, llama.cpp, Ollama, LM Studio, vLLM y mistral-common.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con el chat template de Mistral y, gracias a su soporte de tool calling, invocar funciones para consultar datos externos (pedidos, stock, soporte) sin fabricar respuestas cuando falte información.
- Asistentes de código en local: con el corpus de calibración que incluye instrucciones de Python, puede generar y completar código en entornos de escritorio con recursos limitados mediante llama.cpp u Ollama.
- Agentes multi-paso con herramientas: el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` permite orquestar pipelines donde el modelo decide cuándo llamar a una API y con qué argumentos.
- Resolución de problemas matemáticos: el corpus incluye gsm8k y cadena de pensamiento, útil para tutoría o verificación de cálculos en aplicaciones educativas.
- Despliegue en dispositivos de gama media: las cuantizaciones IQ3_M e IQ4_XS reducen notablemente el peso, permitiendo ejecutar el modelo en GPU consumer o incluso CPU con llama.cpp/Ollama.
- Aplicaciones multilingües europeas: el soporte de es, fr, de, it, pt y nl lo hace adecuado para asistentes en entornos corporativos europeos con requisitos de idioma.
- Integración en LM Studio y Open WebUI: al estar en formato GGUF con chat template Jinja2 embebido, se puede cargar directamente en interfaces locales sin configuración adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,85B parámetros, las cuantizaciones IQ4_* rondan los ~2-2,5 GB de pesos y las IQ3_M ~1,5-2 GB, más overhead de contexto.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, modelo compatible con GPU consumer como RTX 3060/4060/4090, y con A100/H100 para mayor throughput.
- Compatibilidad con consumer GPU: sí, por tamaño es adecuado para GPUs de gama media con 6-8 GB de VRAM en cuantizaciones IQ4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (según tags) y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-i1-GGUF | 3,429B | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Ministral-3-3B-Instruct-2512 (base) | 3,429B | No disponible | Apache 2.0 | Hugging Face |
| ggufvault/Ministral-3-3B-Instruct-2512-GGUF (K-quants) | 3,429B | No disponible | Apache 2.0 | Hugging Face |
| No disponible | — | — | — | — |

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 3B; la model card incluye en el prompt de sistema instrucciones para usar herramientas antes de inventar, pero no elimina el riesgo.
- La cuantización IQ3_M e IQ4_XS introduce pérdida de precisión frente al modelo original en fp16/bf16, especialmente en tareas sensibles como matemáticas y código.
- La longitud de contexto no se especifica en la información proporcionada, por lo que no se puede garantizar el manejo de contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI por si existieran términos adicionales no reflejados en la model card.
- El modelo es de tipo text-generation/conditional generation; no se detallan capacidades de visión o audio en la información disponible.
- La fecha de conocimiento del modelo base declarada en el prompt de sistema es 2023-10-01, por lo que puede estar desactualizado en hechos recientes.
- El repositorio tiene 0 likes y 3.771 descargas; es una cuantización de terceros (ggufvault) no oficial de Mistral AI.

## Enlaces

- [Hugging Face: ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF](https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF)
- [Modelo base: mistralai/Ministral-3-3B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512)
- [Modelo base upstream: mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- [Cuantizaciones K-quants: ggufvault/Ministral-3-3B-Instruct-2512-GGUF](https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Perfil del autor ggufvault](https://huggingface.co/ggufvault)
