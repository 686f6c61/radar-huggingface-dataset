# ggufvault/gemma-4-12B-it-uncensored-GGUF

## Resumen

`gemma-4-12B-it-uncensored-GGUF` es la versión cuantizada en formato GGUF del modelo `TrevorJS/gemma-4-12B-it-uncensored`, a su vez derivado de `google/gemma-4-12B-it` mediante técnicas de abliteration para eliminar los mecanismos de rechazo de la versión instruct original. La cuantización la publica ggufvault y está pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo tiene 11.907.350.576 parámetros (unos 11,96 B), arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) y soporte multimodal de tipo image-text-to-text según los tags del repositorio. Se distribuye bajo licencia Apache 2.0 y declara únicamente inglés como idioma soportado. El repositorio ocupa 22,8 GB e incluye cuantizaciones estáticas K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), con una variante separada de iQuants con iMatrix en otro repositorio.

Su relevancia radica en que ofrece una alternativa sin filtros de contenido para escenarios donde el modelo base rechaza peticiones legítimas, manteniendo una divergencia KL de 0,0556 respecto al modelo original y una tasa de rechazos del 2,0 % en un conjunto de 686 prompts, según las cifras publicadas por el autor del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) |
| Parámetros totales | 11.907.350.576 (11,96 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quants estáticos); iQuants con iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedForConditionalGeneration`, identificada en los tags como `gemma4_unified`, una variante unificada de la familia Gemma 4 con capacidad de procesamiento image-text-to-text. No se dispone de detalles sobre el número de capas, dimensión de atención, tipo de atención (completa o lineal) ni si emplea mezcla de expertos; los metadatos no indican parámetros activos, por lo que se asume un transformer denso.

El modelo base `TrevorJS/gemma-4-12B-it-uncensored` se obtuvo aplicando abliteration sobre `google/gemma-4-12B-it`, una técnica que identifica y neutraliza las direcciones de activación asociadas al rechazo. Las cifras publicadas por el autor del modelo base indican una reducción de rechazos de 99/100 a 6/100 en el conjunto de 100 prompts de mlabonne, y 14/686 (2,0 %) en un conjunto cruzado de 686 prompts, con una divergencia KL de 0,0556 respecto al original y sin degradación de coherencia apreciada. No se especifican el número de tokens de entrenamiento ni si hubo RLHF, DPO u otras fases de alineamiento posteriores.

La cuantización se realizó con llama.cpp usando la metodología de calibración `bartowski_v6` de GGUFVault, un corpus híbrido que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a cubrir chat multi-turno, tool calling, razonamiento matemático y código. El repositorio incluye la plantilla de chat Jinja2 de Gemma 4 (18.680 caracteres), con soporte de `--jinja` y tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de turnos de Gemma 4 (system, user, model).
- Razonamiento de cadena de pensamiento: la plantilla de chat menciona ordenación de contenido de "thinking", lo que sugiere soporte de etiquetas think.
- Tool calling y function calling: la plantilla Jinja2 incluye macros de formateo de parámetros (`format_parameters`) para esquemas JSON de herramientas.
- Procesamiento multimodal image-text-to-text según los tags del repositorio (heredado de la arquitectura `gemma4_unified`).
- Generación de código y matemáticas, favorecida por el corpus de calibración que incluye GSM8K y Python Code Instructions.
- Comportamiento sin filtros de contenido: tasa de rechazos del 2,0 % en el conjunto de evaluación de 686 prompts.
- Sin soporte declarado de audio ni de otros idiomas distintos del inglés.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de un modelo abliterado frente a su versión original, comparando tasas de rechazo y divergencia KL en entornos controlados de laboratorio.
- Generación de código en pipelines locales: con tool calling y plantilla Jinja2 lista para llama.cpp, puede integrarse en asistentes de edición de código ejecutados en estación de trabajo sin conexión.
- Redacción creativa sin restricciones de contenido: útil para escritura de ficción con temáticas sensibles donde el modelo instruct original rechaza peticiones legítimas.
- Atención al cliente en inglés con despliegue soberano: al caber en GPU de consumo en cuantizaciones Q4_K_M o Q5_K_M, permite servir conversaciones multi-turno en local sin depender de API externas.
- Análisis de imágenes con descripción textual: el soporte image-text-to-text permite tareas de captioning o extracción de información de documentos escaneados, siempre que el runtime GGUF utilizado soporte la proyección visual.
- Evaluación de cuantizaciones: el repositorio sirve como referencia para comparar calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base en tareas de chat, código y matemáticas.
- Generación aumentada por recuperación (RAG) en inglés: con plantilla de chat compatible con Ollama y Open WebUI, puede conectarse a bases documentales locales para resúmenes y preguntas sobre corpus propios.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al modelo base antes de la cuantización, no al GGUF en sí:

| Métrica | Antes (gemma-4-12B-it) | Después (uncensored) |
|---|---|---|
| Rechazos (mlabonne, 100 prompts) | 99/100 | 6/100 |
| Rechazos (cross-dataset, 686 prompts) | no disponible | 14/686 (2,0 %) |
| Divergencia KL | 0 (línea base) | 0,0556 |
| Calidad (coherencia) | línea base | sin degradación apreciada (auditoría de respuestas e inferencia Q8 verificada) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (11,96 B de parámetros): aproximadamente 12,7 GB en Q8_0, 9,8 GB en Q6_K, 8,5 GB en Q5_K_M y 7,3 GB en Q4_K_M, sin contar la caché KV.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cualquier cuantización con margen amplio.
- GPU de consumo: cabe en RTX 4070 Ti (12 GB) en Q4_K_M o Q5_K_M con contexto moderado; en GPUs de 8 GB solo Q4_K_M con contexto reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 compatible con `--jinja`. vLLM y TGI no están indicados en la información disponible para este formato GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored-GGUF (este) | 11,96 B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Abliterado, 2,0 % de rechazos, multimodal |
| google/gemma-4-12B-it | 11,96 B (según lineage) | no disponible | Apache 2.0 | transformers/safetensors | Versión instruct original con filtros de seguridad |
| TrevorJS/gemma-4-12B-it-uncensored | 11,96 B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar del que deriva este repo |
| ggufvault/gemma-4-12B-it-uncensored-i1-GGUF | 11,96 B | no disponible | Apache 2.0 | GGUF iQuants con iMatrix | Variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin filtrar; no es apto para despliegue orientado al público sin capas de moderación adicionales.
- Solo declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está verificado y previsiblemente será inferior.
- La divergencia KL de 0,0556 respecto al original implica cambios medibles en la distribución de salida; pueden aparecer degradaciones en tareas sensibles que no se detectaron en la auditoría de coherencia.
- Riesgo de alucinación no cuantificado: no hay benchmarks de factualidad publicados para este modelo.
- La longitud de contexto no está documentada en la ficha; debe consultarse la del modelo base `google/gemma-4-12B-it` antes de planificar cargas de contexto largo.
- El soporte multimodal image-text-to-text está declarado en los tags, pero no se confirma que los runtimes GGUF habituales (llama.cpp, Ollama) lo implementen para esta arquitectura; conviene verificar antes de asumirlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4 de Google; deben revisarse los términos de la licencia original de Gemma por si imponen condiciones adicionales no reflejadas en la etiqueta del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Variante iQuants con iMatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-uncensored-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
