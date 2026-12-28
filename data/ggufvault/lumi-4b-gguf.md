# ggufvault/lumi-4b-GGUF

## Resumen

lumi-4b-GGUF es una colección de cuantizaciones GGUF en formato k-quant estático (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo ceia-research/lumi-4b, generada por el usuario ggufvault con llama.cpp. El modelo original es un transformer de tipo SSM/híbrido con arquitectura NemotronHForCausalLM (nemotron_h), 3.973.556.832 parámetros (~3,97 B) y una ventana de contexto declarada de 262.144 tokens. Está especializado en portugués y deriva, según la model card, de la línea de modelos nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16.

El propósito de esta publicación es facilitar el despliegue local del modelo mediante runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. Incluye una plantilla de chat ChatML compatible con herramientas ("tool calling") y con modo de razonamiento (etiquetas think). La cuantización reduce el peso del repositorio a 10,2 GB en total, repartidos entre las distintas variantes.

Su relevancia radica en que ofrece un modelo conversacional de casi 4 B de parámetros, entrenado con datos académicos, web y de razonamiento en portugués, con contexto de 256 K y cuantizaciones listas para consumidores. Es una opción práctica para equipos que quieren un LLM en portugués ejecutable en hardware modesto, aunque con la advertencia de que la licencia se declara como "other" y deben revisarse sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (nemotron_h), híbrida SSM/transformer según la model card; parámetros exactos de arquitectura no disponibles |
| Parametros totales | 3.973.556.832 (~3,97 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (k-quant estático); existe otro repositorio con IQ4_NL, IQ4_XS, IQ3_M |
| Idiomas soportados | Portugués (pt); no se declaran otros idiomas oficialmente |
| Licencia | other |
| Formato de pesos | GGUF (repositorio etiquetado también con librería transformers) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es ceia-research/lumi-4b, con arquitectura `nemotron_h` (clase `NemotronHForCausalLM`), 3,97 B de parámetros y contexto máximo de 262.144 tokens. La línea de origen se atribuye a nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. No se detallan el número exacto de capas, la dimensión oculta ni la proporción de capas SSM frente a atención, por lo que esos datos quedan como no disponibles.

En cuanto al entrenamiento, las etiquetas del repositorio hacen referencia a "continual-pretraining" y "knowledge-distillation", y se listan los datasets HuggingFaceFW/finepdfs-edu, HuggingFaceFW/fineweb-2, Polygl0t/gigaverbo-v2, nvidia/Nemotron-CC-v2.1, nvidia/Nemotron-Pretraining-Specialized-v1.1 y nvidia/Nemotron-Pretraining-SFT-v1. No se publican el número total de tokens, la composición porcentual del corpus ni la existencia de etapas de RLHF o DPO. La model card menciona un ajuste conversacional y una plantilla de chat ChatML "thinking-ready", pero no describe el procedimiento de alineamiento. Los datos de calibración de las cuantizaciones son un corpus propio de ggufvault (bartowski_v6) que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generación de texto conversacional en portugués con plantilla ChatML y tokens EOS `<|im_end|>` e `<|im_start|>`.
- Soporte de function calling y tool calling mediante bloques `<tools>` y `<tool_call>` en la plantilla.
- Modo de razonamiento ("thinking-ready") con las etiquetas think y control de `enable_thinking` en la plantilla Jinja2.
- Uso en contexto largo: hasta 262.144 tokens declarados.
- Capacidad de generación de código y matemáticas inferida de los datasets de calibración (gsm8k, python_code_instructions), aunque no se documenta de forma específica en la model card.
- Multilingüe limitado: los idiomas oficialmente declarados solo incluyen portugués; los benchmarks incluyen figuras en inglés y portugués, pero no hay confirmación de soporte oficial para otros idiomas.
- No se documenta soporte de visión, audio ni modalidades adicionales.

## Casos de uso

- Asistente conversacional en portugués en local: desplegado con Ollama o llama.cpp, puede gestionar diálogos multi-turno con contexto largo (hasta 256 K), lo que encaja en escenarios de atención al cliente o asistencia interna en organizaciones lusófonas.
- Soporte técnico automatizado con herramientas: gracias al formato ChatML con tool calling, se puede conectar a APIs internas para consultar tickets, bases de conocimiento o sistemas de facturación sin modificar el modelo.
- Generación y asistencia de código en portugués: la integración en LM Studio o llama.cpp permite un asistente de programación local que explica código o completa funciones a partir de Python o JavaScript, aunque con un límite de calidad inferior al de modelos de 7 B o más.
- Resumen y extracción de información de documentos largos: los 262.144 tokens de contexto permiten pasar informes extensos, expedientes judiciales o artículos académicos en portugués y obtener resúmenes o respuestas puntuales.
- Clasificación y enrutado de consultas de usuario en un pipeline de agentes: el modelo puede actuar como primer filtro de un flujo multiagente, devolviendo decisiones estructuradas y llamadas a herramientas; su tamaño de 4 B mantiene baja la latencia en CPU o GPU de gama media.
- Chat interno sobre conjuntos de datos privados con RAG: con contexto largo y cuantizaciones Q4_K_M (~2,5-3 GB), cabe en una GPU consumer como RTX 3060 o 4060 Ti de 8-16 GB junto con el índice vectorial.
- Traducción y tutoría idiomática en portugués: útil para plataformas educativas o de análisis de sentimiento sobre redes sociales en portugués, siempre con validación humana por el riesgo de alucinación.

## Benchmarks y rendimiento

La model card incluye dos figuras (pt_benchmarks.svg y en_benchmarks.svg) copiadas del modelo base ceia-research/lumi-4b, pero no se han proporcionado los valores numéricos en la información disponible. No se han publicado resultados concretos de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible. Tampoco se aportan mediciones de latencia o throughput para las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada (solo pesos): Q4_K_M ~2,5-3 GB, Q5_K_M ~3-3,5 GB, Q6_K ~3,5-4 GB, Q8_0 ~4,5 GB; a esto se suma la caché KV, que crece linealmente con el contexto (importante con 256 K tokens).
- GPU recomendadas: cualquier GPU con 6-8 GB (RTX 3060, RTX 4060, RTX 2060) para las cuantizaciones Q4_K_M y Q5_K_M con contexto moderado; 12-16 GB (RTX 4070 Ti, RTX 4080) para Q6_K y Q8_0; para el contexto máximo de 256 K se recomienda hardware con 24 GB o más (RTX 3090/4090, L40S, A10, A100).
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB) con Q4_K_M y contexto reducido; también puede ejecutarse en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio se declara compatible con endpoints estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/lumi-4b-GGUF | 3,97 B | 256 K | pt | other | GGUF (Q4-Q8) |
| ceia-research/lumi-4b (base) | 3,97 B | 256 K | pt | other | pesos completos (transformers) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4 B (según nombre) | no disponible | no disponible | no disponible | BF16 |
| GGUF equivalentes de 4 B en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de comparativas cuantitativas publicadas para estos modelos en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos exactos de uso comercial en la información disponible. Debe revisarse el repositorio base antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente a los modelos de 4 B, especialmente en contexto muy largo y en tareas factuales sin herramientas externas.
- Soporte oficial únicamente declarado para portugués; el rendimiento en castellano, inglés u otros idiomas no está verificado aunque se cite el inglés en las figuras de benchmarks.
- La cuantización Q4_K_M y similares degradan ligeramente la precisión frente al modelo BF16 original; conviene validar la calidad en la tarea concreta antes de producción.
- Contexto de 256 K: un contexto tan amplio multiplica el uso de memoria de la caché KV y puede minorar la calidad en el seguimiento de instrucciones remotas.
- La model card incluye una plantilla Jinja2 extensa con lógica de razonamiento y tool calling; si el runtime no soporta `--jinja` o versiones recientes de llama.cpp, la plantilla puede no interpretarse correctamente.
- El modelo se ofrece como GGUF pero mantiene la etiqueta `custom_code` y la librería `transformers`: algunos entornos pueden requerir configuración adicional.
- No hay información sobre sesgos específicos ni sobre mecanismos de seguridad implementados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Variante con iMatrix iQuants: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo de origen: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Preprint relacionado (uso de builds GGUF Q4_K_M en experimentos de erasure requests): https://www.preprints.org/frontend/manuscript/15df4f5ed5b4d37867dca92f2df0515b/download_pub
