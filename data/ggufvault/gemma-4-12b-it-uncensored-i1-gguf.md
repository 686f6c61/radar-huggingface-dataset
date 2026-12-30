# ggufvault/gemma-4-12B-it-uncensored-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-uncensored-i1-GGUF` es una redistribución en formato GGUF de los pesos de `TrevorJS/gemma-4-12B-it-uncensored`, una variante "uncensored" (abliterada) del modelo `google/gemma-4-12B-it` de Google, publicada por el usuario ggufvault el 24 de diciembre de 2026. El modelo original tiene 11.907.350.576 parámetros (aproximadamente 11,96 B) y emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), con capacidad declarada de *image-text-to-text* en las etiquetas del repositorio, aunque la cuantización se orienta a generación de texto conversacional en inglés.

El problema que resuelve es doble: por un lado, ofrecer una versión del modelo con las capas de rechazo reducidas mediante abliteration (de 99/100 rechazos en el modelo base a 6/100 según la model card del autor original, con una divergencia KL de 0,0556), y por otro lado, entregar pesos cuantizados con método iMatrix (`IQ4_NL`, `i1-GGUF`) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI en hardware de consumo.

Es relevante ahora porque el repo se actualizó el 29 de diciembre de 2026, acumula 2.980 descargas y la licencia declarada es Apache 2.0, lo que facilita su uso comercial sin las restricciones habituales de la familia Gemma. No obstante, la documentación disponible es escasa en cuanto a contexto, idiomas y benchmarks propios post-cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), transformer con capacidad image-text-to-text declarada |
| Parametros totales | 11.907.350.576 (≈11,96 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ4_NL` con importance matrix (iMatrix); el repo hermano ofrece estaticos `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio); librería declarada `transformers` |
| Tamano del repositorio | 7,4 GB |
| Chat template | Gemma 4 Turn Format (Jinja2 embebida, compatible con `--jinja`), 17.466 caracteres |
| Tokens EOS/stop | `<turn|>`, `<eos>` |
| Defaults de muestra | `temperature=1.0`, `top_p=0.95`, `top_k=64` |
| Modelo base | `TrevorJS/gemma-4-12B-it-uncensored` (linaje: `google/gemma-4-12B-it`) |
| Descargas / likes | 2.980 descargas · 0 likes |
| Fecha de creacion | 24/12/2026 (actualizado 29/12/2026) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `gemma4_unified`, implementada en la clase `Gemma4UnifiedForConditionalGeneration` y clasificada en el Hub como `image-text-to-text`, lo que sugiere un modelo multimodal de la familia Gemma 4 en el que una torre de imagen y una torre de texto se combinan bajo una cabeza condicional de generación. Los metadatos no detallan número de capas, dimensión de atención, tipo de atención (full vs. local/linear) ni método de fusión de modalidades, por lo que esos datos deben considerarse no disponibles. La variante de TrevorJS aplica abliteration (supresión direccional de las representaciones responsables del rechazo) sobre los pesos originales de Google; la model card indica una divergencia KL de 0,0556 respecto al base y una reducción de rechazos del 99/100 al 6/100 en el benchmark de mlabonne, con 14/686 (2,0%) en un conjunto cruzado de 686 prompts, sin degradación de coherencia declarada tras auditoría de respuestas e inferencia en Q8.

La cuantización i1-GGUF de ggufvault se realizó con llama.cpp empleando una importance matrix (`imatrix.dat` incluida en el repo) calibrada con el corpus `bartowski_v6`, que los metadatos describen como una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, tool calling, razonamiento matemático CoT y código. El proceso aplica ponderación por importancia con "tensor-locked `sota_protect`", una política que fija tensores sensibles para evitar su degradación durante la cuantización a `IQ4_NL`. No se especifica el número de tokens de entrenamiento del modelo original ni la composición exacta del dataset de `gemma-4-12B-it`, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de turnos propia (Gemma 4 Turn Format).
- Razonamiento matemático y cadenas de pensamiento, reforzado en la calibración de la imatrix con GSM8K.
- Generación de código, con calibración específica sobre instrucciones Python (18.000 pares aproximados del dataset de Alpaca).
- Tool calling / function calling: la plantilla Jinja2 incluye macros de formateo de parámetros (descripción, tipo, enum, array con items, properties anidadas) para firma de funciones.
- Conversaciones en modo "uncensored": menos rechazados, orientado a tareas donde el modelo base se niega por política.
- Capacidad multimodal (image-text-to-text) declarada en las etiquetas del Hub; las cuantizaciones GGUF están pensadas para uso textual en llama.cpp, sin que la model card documente el flujo de entrada de imagen.
- Idioma: inglés únicamente.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo soporta conversaciones multi-turno con plantilla de turnos y function calling, lo que permite conectar herramientas internas (consulta de pedidos, tickets) mediante el formato de parámetros embebido en la Jinja2; la cuantización IQ4_NL reduce el coste de servir en GPU de consumo.
- Generación de código asistida en local: los pesos GGUF de 7,4 GB encajan en una RTX 4090 o equivalente y la imatrix se calibró con Python instruct, por lo que es adecuado para autocompletado y refactorización offline sin enviar código a la nube.
- Investigación sobre alineamiento y seguridad: la variante abliterada permite estudiar la reducción de rechazos (99/100 a 6/100) y su efecto sobre utilidad, sirviendo como sujeto experimental reproducibles en llama.cpp.
- Redacción creativa en inglés sin filtros: escenarios editoriales o de generación de ficción donde el modelo base aplica rechazos, con el modelo actuando como generador de borradores en flujos híbridos con revisión humana.
- Asistentes personales locales y privados (Ollama/LM Studio): despliegue en portátil o estación de trabajo para resúmenes, extracción de entidades y Q&A sobre documentos propios, sin telemetría externa.
- Prototipado de agentes multi-paso: como cabecera de un pipeline de agentes tool-augmented en entornos donde no interesa depender de APIs externas; se requiere orquestación (Open WebUI o scripts propios con llama.cpp) para encadenar llamadas a funciones.
- Investigación multimodal exploratoria: aunque la cuantización no documenta el flujo de imagen, las etiquetas del repo declaran `image-text-to-text`, lo que permite probar variantes cuantizadas con flujos de imagen si el runtime lo soporta.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al modelo base antes de la cuantización, copiados de la model card de `TrevorJS/gemma-4-12B-it-uncensored`:

| Metrica | Antes (base) | Despues (abliterado) |
|---|---|---|
| Rechazos (mlabonne, 100 prompts) | 99/100 | 6/100 |
| Rechazos (cross-dataset, 686 prompts) | — | 14/686 (2,0%) |
| Divergencia KL respecto al original | 0 (referencia) | 0,0556 |
| Calidad (coherencia) | — | Sin degradación (auditoría de respuestas + verificación de inferencia en Q8) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni mediciones específicas de la variante cuantizada `i1-GGUF` en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,4 GB, por lo que la cuantización principal `IQ4_NL` ronda 7,4 GB de pesos; a ello hay que sumar KV cache, que depende de la longitud de contexto (no documentada). Como referencia orientativa, caber en 8 GB exige contexto corto (4K–8K), y 12–16 GB permiten contextos más amplios.
- GPU recomendadas: RTX 4090 (24 GB) para `IQ4_NL` con contexto largo, RTX 4070 Ti / RTX 3080 (12–16 GB) con contexto moderado, RTX 3060 (12 GB) para contextos reducidos. En gama profesional, A100 o H100 son sobredimensionados para IQ4_NL salvo que se necesite serving concurrente.
- Cabe en GPU de consumo: sí, con cuantizaciones de 4 bits en tarjetas de 8–16 GB; las versiones Q8_0 (en el repo hermano) requieren en torno a 13–14 GB y, por tanto, 16 GB o más para dejan margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos listados en los tags); el chat template es compatible con `--jinja`.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens/s en la documentación del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-uncensored-i1-GGUF (este) | ≈11,96 B | No disponible | Apache 2.0 | GGUF en HF | Cuantización iMatrix IQ4_NL, runtimes locales |
| ggufvault/gemma-4-12B-it-uncensored-GGUF | ≈11,96 B | No disponible | Apache 2.0 | GGUF en HF | Mismos pesos, cuantizaciones estáticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) |
| TrevorJS/gemma-4-12B-it-uncensored | ≈11,96 B | No disponible | Apache 2.0 (según repo derivado) | Pesos completos en HF | Base de este GGUF; incluye benchmarks de rechazados y KL |
| google/gemma-4-12B-it | ≈11,96 B (por linaje) | No disponible | No disponible en la información proporcionada | Modelo original en HF | Sin abliteration; rechazos 99/100 según auditoría del derivado |

Los metadatos no incluyen las fichas técnicas de los modelos comparados, por lo que los valores de contexto y rendimiento no se pueden contrastar con rigor.

## Limitaciones y advertencias

- Sesgos conocidos: no hay análisis de sesgo publicado en la información disponible; al ser una variante abliterada puede presentar sesgos o salidas problemáticas que el modelo base filtraba.
- Riesgo de alucinación: no hay benchmark de veracidad ni de groundedness; la cuantización a 4 bits con iMatrix reduce la pérdida, pero no elimina el riesgo intrínseco de alucinación.
- Limitaciones de idioma: declarado solo `en`; el rendimiento en castellano no está verificado y puede degradarse.
- Contexto: la longitud máxima no está documentada en la información proporcionada, por lo que la planificación de producción debe validarse empíricamente.
- Licencia: se declara Apache 2.0 tanto en la tarjeta como en los metadatos del Hub, pero el derivado proviene de un modelo base de Google cuya licencia original no aparece en la información disponible; conviene verificar el linaje antes de uso comercial.
- Contenido: el modelo es "uncensored"; se recomienda red-teaming y un filtro de salida en entornos expuestos a usuarios externos.
- Multimodalidad: las etiquetas declaran `image-text-to-text`, pero la cuantización GGUF no documenta el flujo de entrada de imagen; no asumir que el pipeline funciona de extremo a extremo en llama.cpp.
- Sin cuentas de calidad propias: no hay mediciones de degradación tras la cuantización IQ4_NL, solo la afirmación de "sin degradación" tras la abliteration verificada en Q8.
- Repositorio con 0 likes y solo 2.980 descargas: señal de adopción todavía baja; no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF
- Arquivo de calibración imatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Repositorio hermano con K-quants estaticos: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-GGUF
- Modelo base abliterado (autor TrevorJS): https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
