# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion en formato GGUF es una reedición cuantizada del modelo base Zyphra/ZAYA1.5-8B-Diffusion, publicada por ggufvault el 14 de diciembre de 2026. El repositorio ofrece ficheros GGUF estáticos en cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo declara 8.840.069.624 parámetros en los metadatos del Hub (la model card indica 9,51B en sus insignias) y una ventana de contexto máxima de 131.072 tokens. La arquitectura figura como ZayaForCausalLM y las etiquetas del autor mencionan decodificación especulativa y mixture-of-experts, aunque la ficha no detalla cuántos parámetros permanecen activos por token. El nombre del modelo hace referencia a una variante "Diffusion", sin más detalle técnico en la información disponible.

Su relevancia práctica es la habitual de las reediciones GGUF: permite ejecutar un modelo de aproximadamente 9B con contexto de 128K en hardware de consumo, con plantilla de chat ChatML compatible con herramientas y un conjunto de cuantizaciones calibrado con un corpus híbrido de chat, tool calling, código y razonamiento. La licencia Apache 2.0 facilita el uso comercial, sujeto a las condiciones del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; las etiquetas del autor citan mixture-of-experts y decodificación especulativa, sin detalle) |
| Parámetros totales | 8.840.069.624 según metadatos del Hub; la model card indica 9,51B |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en transformers/safetensors |

## Arquitectura y entrenamiento

El repositorio es una conversión, no un entrenamiento. Los ficheros GGUF se han generado mediante K-quants estáticos de llama.cpp con un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (razonamiento matemático) e `iamtarun/python_code_instructions_18k_alpaca` (código). La calibración emplea `--chunks 40 --chunk 512`, es decir, unos 20.480 tokens de calibración, lo que da una muestra pequeña pero estratificada por dominio.

Sobre la arquitectura interna del modelo base no hay información detallada en la ficha: se indica el identificador de clase ZayaForCausalLM, la ventana de 131.072 tokens y etiquetas que aluden a decodificación especulativa y mixture-of-experts, pero no se documentan número de capas, dimensión oculta, número de expertos, tokens de entrenamiento, composición del dataset original ni si hubo RLHF, DPO u otra fase de alineamiento. La plantilla de chat incrustada en los GGUF es ChatML (Qwen / Thinking-Ready), con soporte de `--jinja` y tokens de parada `<|im_start|>` e `<|im_end|>`; asimismo admite bloques de herramientas `<tools>` y llamadas `<tool_call>` en formato JSON.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada explícitos.
- Tool calling y function calling mediante bloques `<tools>` y `<tool_call>` con argumentos en JSON, según la plantilla Jinja incluida.
- Razonamiento en modo híbrido: la plantilla define las variables `enable_thinking` (valor por defecto `hybrid`) y `preserve_thinking`, lo que indica soporte de etiquetas think gestionadas por el chat template.
- Generación de código, con calibración específica en instrucciones de Python (`python_code_instructions_18k_alpaca`).
- Razonamiento matemático, calibrado con `gsm8k`.
- Contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones con historial amplio.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- No se declaran capacidades de visión, audio ni generación de imágenes, pese al sufijo "Diffusion" del nombre.

## Casos de uso

- Asistente de código en local: el modelo se integra en editores o CLIs mediante llama.cpp u Ollama, aprovechando la calibración en instrucciones Python y la plantilla con tool calling para invocar linters, ejecutar tests o consultar documentación.
- Atención al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y contexto de producto sin truncar, con el chat template ChatML listo para servir con `--jinja`.
- Agentes con herramientas: el soporte de `<tools>` y `<tool_call>` en JSON facilita pipelines de varios pasos donde el modelo decide llamadas a APIs, consulta bases de datos o encadena acciones, siempre que el runtime respete la plantilla Jinja.
- Razonamiento matemático asistido: la inclusión de gsm8k en la calibración y el modo thinking híbrido permiten usarlo en resolución de problemas paso a paso en entornos educativos o de análisis financiero interno.
- Procesamiento de documentación técnica extensa: resúmenes, extracción de entidades y preguntas y respuestas sobre manuales o repositorios de hasta 128K tokens en una sola pasada, ejecutado en estación de trabajo con GPU de consumo.
- Prototipado y evaluación offline: al ser una reedición GGUF de un modelo Apache 2.0, sirve para pruebas de concepto en LM Studio o Jan sin depender de APIs externas ni de conexión a internet.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, encaja en escenarios donde los datos no pueden salir de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el proceso de calibración (corpus `bartowski_v6`, 40 chunks de 512 tokens) y no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, calculada a partir de los parámetros y la cuantización; no publicada por el autor): Q8_0 en torno a 9-10 GB, Q6_K en torno a 7-8 GB, Q5_K_M en torno a 6-7 GB y Q4_K_M en torno a 5-6 GB, más overhead de contexto KV que crece con los 131.072 tokens de ventana.
- GPU recomendadas para uso cómodo: A100 40/80 GB o H100 para contexto completo y lotes grandes; RTX 4090 (24 GB) para contexto largo y Q8_0 sin problemas.
- GPU de consumo: cabe en RTX 3080/3090, RTX 4070 Ti y superiores con Q4_K_M o Q5_K_M; en GPUs de 8 GB conviene Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según declara la model card; también es posible servir con vLLM o TGI si se dispone de los pesos del modelo base en safetensors, no de los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 46,5 GB, que incluye las cuatro cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/ZAYA1.5-8B-Diffusion-GGUF | 8,84B (metadatos) / 9,51B (card) | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Reedición cuantizada del modelo Zyphra |
| Zyphra/ZAYA1.5-8B-Diffusion | No disponible en la información | No disponible en la información | Apache 2.0 (según el repo derivado) | Transformers/safetensors | Modelo base original |
| ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF | No disponible en la información | No disponible en la información | No disponible en la información | GGUF iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantización iMatrix del mismo autor |
| Otros modelos de ~8-9B | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de alternativas comparables |

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano no está garantizado ni documentado.
- El nombre incluye "Diffusion" y las etiquetas citan mixture-of-experts y decodificación especulativa, pero no hay documentación técnica que confirme qué implica cada uno en inferencia; conviene verificar el comportamiento real antes de asumir prestaciones.
- Discrepancia de parámetros: los metadatos del Hub indican 8.840.069.624 y la model card 9,51B; hay que validar el tamaño efectivo al planificar memoria.
- Riesgo de alucinación propio de un modelo generativo de ~9B sin datos de evaluación publicados; no se han publicado benchmarks que respalden su calidad.
- La cuantización K-quant introduce pérdida de precisión; Q4_K_M es la opción más agresiva publicada y puede degradar tool calling y razonamiento matemático respecto al modelo base.
- La calibración se hizo con unos 20.480 tokens, una muestra reducida que puede no representar dominios muy alejados de chat, código y matemáticas.
- El contexto de 131.072 tokens exige mucha memoria KV; en GPUs de consumo habrá que reducir la ventana o usar cuantización de KV cache.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Zyphra/ZAYA1.5-8B-Diffusion por si añaden restricciones.
- El repositorio ocupa 46,5 GB; la descarga de todas las cuantizaciones no es necesaria para usar una sola variante.
- No se documenta soporte de visión, audio ni otras modalidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
