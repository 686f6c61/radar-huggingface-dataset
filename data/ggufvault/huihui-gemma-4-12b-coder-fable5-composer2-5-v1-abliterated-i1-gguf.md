# ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated (i1-GGUF) es una cuantización en formato GGUF del modelo del mismo nombre publicado por huihui-ai, realizada por el usuario ggufvault mediante cuantización ponderada con matriz de importancia (imatrix) y el tipo IQ4_XS. El modelo original deriva de yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1, una variante de la familia Gemma 4 orientada a generación de código y razonamiento, que a su vez ha sido sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo y producir una variante sin censura (uncensored).

El modelo cuenta con 11,96 mil millones de parámetros y utiliza la arquitectura `Gemma4UnifiedForConditionalGeneration` (etiqueta `gemma4_unified`), con la etiqueta adicional `image-text-to-text`, lo que sugiere capacidad multimodal de entrada de imagen y texto. Su relevancia práctica reside en que esta cuantización IQ4_XS reduce el peso a aproximadamente 6,9 GB, lo que permite ejecutar un modelo de casi 12B parámetros en equipos de consumo mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPUs de centro de datos.

La licencia declarada es Apache 2.0. El repositorio fue publicado el 27 de diciembre de 2026 y actualizado el mismo día, con cero descargas y cero "likes" en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parámetros totales | 11.907.350.576 (≈11,96 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (imatrix, tensor-locked `kaggle_27b_q8`); la colección estática Q8_0, Q6_K, Q5_K_M y Q4_K_M está en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `Gemma4UnifiedForConditionalGeneration`, etiquetada como `gemma4_unified`, con pipeline `text-generation` y etiqueta `image-text-to-text`, lo que apunta a un modelo multimodal que acepta entradas de imagen y texto. El modelo es una derivación de `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1` (linaje de la familia Gemma 4, con enfoque específico en código y razonamiento según los tags `coding`, `code`, `reasoning` y `thinking`), posteriormente sometido a abliteration por huihui-ai para eliminar rechazos y producir la variante "uncensored".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF, DPO o RL con retroalimentación verificable. Lo que sí está documentado en la model card es el proceso de cuantización: se aplicó cuantización ponderada por matriz de importancia (imatrix) mediante llama.cpp con una matriz de calibración de corpus híbrido denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron 40 chunks de 512 tokens (≈20.480 tokens). La cuantización utiliza la técnica tensor-locked `kaggle_27b_q8`. Cada archivo GGUF incorpora la plantilla de chat (`tokenizer.chat_template`, 17.466 caracteres) en formato "Gemma 4 Turn Format", con tokens de parada `<turn|>` y `<eos>`. Los valores por defecto de generación son temperatura 1.0, top_p 0.95 y top_k 64.

Como innovación técnica destacable en el proceso de cuantización se señala el uso de una calibración estratificada multidominio (conversación multiturno, function/tool calling, razonamiento matemático CoT y fragmentos de código) y el bloqueo de tensores críticos a una precisión fija (`tensor-locked`) para preservar la calidad de capas sensibles.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento (tags `reasoning`, `thinking`), con etiquetas think integradas en la plantilla.
- Generación y asistencia de código (tags `coding`, `code`), con datos de calibración que incluyen instrucciones de Python.
- Razonamiento matemático, reforzado por la inclusión de `gsm8k` en el corpus de calibración.
- Soporte de function/tool calling: la plantilla Jinja2 embebida formatea parámetros de funciones, tipos, enumeraciones y arrays, lo que indica soporte nativo de herramientas.
- Capacidades multimodales de entrada imagen-texto (etiqueta `image-text-to-text`), aunque no se detallan las tareas concretas soportadas.
- Modo conversacional multi-turno (pipeline `conversational`, formato de turnos Gemma 4).
- Variante sin censura (abliterated / uncensored): el modelo no aplica rechazos estándar en determinados temas.
- Capacidades multilingües: no disponible (los idiomas no están documentados).

## Casos de uso

- Asistente de programación local en estaciones de trabajo sin GPU dedicada: con IQ4_XS (≈6,9 GB) se puede ejecutar en LM Studio o Ollama con RAM/VRAM moderada para autocompletado, explicación de código y refactorización.
- Generación de código en pipelines de desarrollo integrados en un entorno privado: la variante GGUF con plantilla de function calling permite integrar el modelo en asistentes que invocan herramientas (linters, ejecutores de tests, APIs internas) sin enviar datos a la nube.
- Resolución de problemas matemáticos y razonamiento encadenado (CoT): el modelo está calibrado con `gsm8k` y soporta etiquetas think, adecuado para prototipos de tutores matemáticos o validación de razonamiento paso a paso.
- Desarrollo de agentes conversacionales con múltiples turnos: la plantilla Gemma 4 Turn Format con tokens `<turn|>` y soporte de tool calling facilita la construcción de agentes multi-paso en entornos locales.
- Experimentación con modelos sin censura para estudios de seguridad y alineación: la versión abliterada permite que investigadores analicen comportamiento en temas restringidos y comparen mecanismos de rechazo, tarea para la que un modelo con alineación estándar no sería adecuado.
- Evaluación reproducible de cuantizaciones: el repositorio incluye el `imatrix.dat` con el corpus y parámetros de calibración (`--chunks 40 --chunk 512`), lo que permite reproducir o comparar técnicas de cuantización IQ4_XS frente a K-quants estáticos.
- Prototipos de aplicaciones multimodal de imagen y texto: la etiqueta `image-text-to-text` sugiere capacidad de entrada de imagen que puede usarse para descripción de capturas o asistencia sobre diagramas, aunque sin documentación detallada del soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta parámetros de calibración (corpus, número de chunks, técnica de cuantización) y valores por defecto de generación, pero no incluye resultados de MMLU, HumanEval, GSM8K ni métricas comparativas de perplexity o calidad tras la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,9 GB para el archivo IQ4_XS (tamaño del repositorio), con overhead adicional de contexto KV; se estima un requisito práctico de 8-10 GB de memoria total según longitud de contexto, no confirmado en la documentación.
- GPU recomendadas: no documentadas explícitamente por el autor; por tamaño del modelo es ejecutable en GPUs de consumo con 8-12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de centro de datos como A100/H100 sin problemas de memoria.
- ¿Cabe en GPU de consumo?: sí, en GPUs con 8 GB o más (siendo 6,9 GB el peso del archivo), aunque el uso de contexto prolongado puede requerir 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (documentadas en el repositorio); también compatible con endpoints tipo OpenAI según el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated (i1-GGUF, IQ4_XS) | 11,96 B | No disponible | GGUF (IQ4_XS) | Apache 2.0 | Hugging Face (ggufvault) |
| Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated (versión K-quants) | 11,96 B | No disponible | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Apache 2.0 | Hugging Face (ggufvault, repo separado) |
| yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1 (original sin abliterar) | 11,96 B (derivado) | No disponible | No disponible (retenido en HF) | No disponible | Hugging Face (yuxinlu1) |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias (por ejemplo, otros modelos de código de 12B) en la información proporcionada, por lo que no se puede comparar rendimiento cuantitativamente.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una abliteración (uncensored) de un modelo base, puede producir contenido en dominios restringidos sin rechazo y podría mostrar sesgos de alineación debilitada; no se han evaluado sesgos de forma documentada.
- Riesgo de alucinación: no hay evaluación publicada; modelos ablitarados pueden presentar mayor propensión a respuestas incorrectas por la eliminación de mecanismos de rechazo y por el proceso de cuantización a 4 bits.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no están listados, por lo que no se recomienda asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza uncensored del modelo puede implicar problemas de cumplimiento regulatorio en entornos productivos con requisitos de seguridad.
- Caveat de cuantización: IQ4_XS es una cuantización de 4 bits que introduce pérdida de precisión respecto al modelo original; la calidad puede degradarse en tareas de código complejo o razonamiento largo, y no se han publicado evaluaciones específicas de pérdida de calidad.
- Repositorio sin validación: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia comunitaria de que la cuantización funcione correctamente en todos los runtimes.
- La plantilla de chat (17.466 caracteres) está embebida; usarla manualmente o con runtimes que no la lean puede degradar los resultados.
- La etiqueta `image-text-to-text` sugiere multimodalidad, pero la documentación no detalla qué tipos de imagen o tareas soporta; no asumir capacidades de visión avanzadas.

## Enlaces

- [Repositorio Hugging Face de la cuantización (ggufvault)](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF)
- [Modelo base (huihui-ai)](https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated)
- [Modelo base original (yuxinlu1)](https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1)
- [Versión K-quants estáticos (ggufvault)](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF)
- [Archivo imatrix.dat de calibración](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF/resolve/main/imatrix.dat)
- [llama.cpp (GitHub)](https://github.com/ggml-org/llama.cpp)
- [Perfil de ggufvault en Hugging Face](https://huggingface.co/ggufvault)
