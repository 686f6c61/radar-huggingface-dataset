# mradermacher/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-GGUF

## Resumen

OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered es un ajuste fino conversacional de Mistral-7B-v0.1, derivado del trabajo de Teknium sobre OpenHermes 2.5 y posteriormente refinado mediante DPO sobre el conjunto de datos mt-bench por el usuario sonthenguyen. Esta ficha corresponde a la version cuantizada en GGUF producida por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp, Ollama y herramientas compatibles.

El modelo conserva la arquitectura transformer decoder-only de Mistral-7B, con 7.241.748.480 parametros totales y una ventana de contexto de 32.768 tokens (heredada de la configuracion de Mistral-7B-v0.1). Su proposito principal es la generacion de texto conversacional y el seguimiento de instrucciones en ingles, con mejoras especificas en la calidad de las respuestas evaluadas por un juez LLM en mt-bench.

Es relevante ahora porque permite ejecutar un modelo de 7B con calidad conversacional aceptable en GPU de consumo (incluso en tarjetas con 6-8 GB de VRAM usando cuantizaciones Q4), y porque la licencia Apache 2.0 facilita su uso comercial sin las restricciones de otras variantes de Mistral. La disponibilidad de 12 cuantizaciones distintas (desde Q2_K hasta f16) permite ajustar el equilibrio entre calidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.1) |
| Parametros totales | 7.241.748.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral-7B-v0.1) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |
| Tamano del repositorio | 63.9 GB (incluye todas las cuantizaciones) |
| Libreria | transformers (metadatos); compatible con llama.cpp/Ollama para GGUF |
| Modelo base | sonthenguyen/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.1: un transformer decoder-only con atencion de ventana deslizante (sliding window attention) y activacion SwiGLU, disenado originalmente por Mistral AI. Sobre esa base, Teknium entreno OpenHermes 2.5 sobre un dataset curado de aproximadamente 1 millon de entradas (principalmente sinteticas y de instrucciones), y posteriormente sonthenguyen aplico un paso de DPO (Direct Preference Optimization) usando el conjunto de datos mt-bench para alinear las respuestas hacia preferencias evaluadas por un juez LLM.

El proceso de cuantizacion realizado por mradermacher genera cuantizaciones estaticas GGUF mediante el formato de llama.cpp, sin aplicar imatrix (las versiones con imatrix estan en un repositorio separado: `mradermacher/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-i1-GGUF`). No se dispone de informacion detallada sobre hiperparametros de entrenamiento, numero exacto de tokens de entrenamiento del ajuste DPO ni composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones (instruction following) con calidad mejorada tras el ajuste DPO sobre mt-bench.
- Razonamiento basico y respuesta a preguntas generales.
- Generacion de codigo basica (heredada de OpenHermes 2.5, aunque no es su especialidad principal).
- No dispone de soporte nativo de tool calling o function calling documentado en la model card.
- No dispone de modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`).

## Casos de uso

- Chatbot conversacional en ingles para atencion al cliente: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales largos de soporte tecnico o consultas recurrentes.
- Asistente de escritura y redaccion: generar borradores, resumir documentos y reformular textos en ingles aprovechando su ajuste conversacional.
- Despliegue en local para prototipado: con cuantizaciones Q4_K_M (4.5 GB) puede ejecutarse en portatiles con GPU de 6-8 GB de VRAM mediante llama.cpp u Ollama, ideal para desarrolladores que quieren probar un asistente conversacional sin infraestructura cloud.
- Educacion y tutoria basica: responder preguntas de conocimiento general y explicar conceptos en ingles, con la ventaja de que el modelo corre en hardware asequible.
- Generacion de codigo asistida en entornos sin conexion: aunque no es su fuerte, puede generar snippets simples de Python, JavaScript o SQL en entornos air-gapped.
- Evaluacion comparativa de tecnicas de alineacion: investigadores pueden usar este modelo (con ajuste DPO) frente a OpenHermes 2.5 original para medir el impacto del DPO en mt-bench.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para ajustes especificos de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de mt-bench, aunque el nombre del modelo sugiere que fue optimizado para este ultimo. No se deben asumir cifras concretas sin datos verificables.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K (2.8 GB): ~3.5 GB VRAM total con contexto corto.
  - Q3_K_M (3.6 GB): ~4.5 GB VRAM.
  - Q4_K_S / Q4_K_M (4.2-4.5 GB): ~5.5-6 GB VRAM, recomendado para GPU de consumo.
  - Q5_K_M (5.2 GB): ~6.5 GB VRAM.
  - Q6_K (6.0 GB): ~7.5 GB VRAM.
  - Q8_0 (7.8 GB): ~9.5 GB VRAM.
  - f16 (14.6 GB): ~16 GB VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo si se necesita alto throughput o contexto completo de 32K.
- Cabe en GPU de consumo: si, desde Q2_K en tarjetas de 4 GB hasta Q8_0 en tarjetas de 10-12 GB. En CPU con RAM suficiente (16 GB) tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (solo con el modelo base en safetensors, no con GGUF), TGI (con safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En una RTX 4090 con Q4_K_M se puede esperar del orden de decenas de tokens por segundo, pero no hay cifras publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-GGUF (este) | 7.24B | 32.768 | Apache 2.0 | GGUF | Ajuste DPO sobre OpenHermes 2.5; solo ingles |
| OpenHermes-2.5-Mistral-7B (original, Teknium) | 7.24B | 32.768 | Apache 2.0 | safetensors/GGUF | Sin ajuste DPO; referencia base |
| Mistral-7B-Instruct-v0.2 | 7.24B | 32.768 | Apache 2.0 | safetensors/GGUF | Modelo oficial de Mistral AI, mejor soporte multilingue |
| Zephyr-7B-beta | 7.24B | 32.768 | MIT | safetensors/GGUF | Ajuste DPO sobre Mistral-7B, referencia en alineacion |

La comparativa se basa en caracteristicas publicas conocidas de los modelos; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada para este modelo concreto.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado principalmente con datos en ingles y de fuentes sinteticas, puede reflejar sesgos presentes en esos datos; no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: como todo modelo de 7B, tiende a inventar hechos cuando no tiene informacion suficiente, especialmente en preguntas factuales especializadas.
- Limitaciones de contexto e idioma: solo ingles segun metadatos; aunque la arquitectura soporta 32.768 tokens, el rendimiento en contextos muy largos puede degradarse y no hay evaluaciones publicadas al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Mistral-7B-v0.1) tiene su propia licencia Apache 2.0, por lo que no hay conflicto. Aun asi, conviene revisar la licencia del modelo base de sonthenguyen.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. Las cuantizaciones son estaticas (sin imatrix), por lo que las versiones i1 del repositorio hermano pueden ofrecer mejor calidad al mismo tamano.
- El modelo no tiene soporte documentado de tool calling ni de modo de razonamiento, lo que limita su uso en pipelines de agentes.
- El repositorio ocupa 63.9 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-GGUF
- Modelo base: https://huggingface.co/sonthenguyen/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#OpenHermes-2.5-Mistral-7B-mt-bench-DPO-recovered-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
