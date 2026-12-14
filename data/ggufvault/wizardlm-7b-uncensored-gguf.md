# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es una cuantización en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicada por el usuario ggufvault. Se trata de una conversión estática mediante llama.cpp en precisión Q8_0, pensada para su despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan o KoboldCpp sin necesidad de GPU de gama alta ni de infraestructura en la nube.

El modelo subyacente es un LlamaForCausalLM de 7B parámetros (6.738.423.808 pesos según los metadatos del Hub) con una ventana de contexto máxima de 2.048 tokens. La variante "Uncensored" deriva de un ajuste fino sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, orientado a reducir los rechazos y filtros de contenido del modelo original.

Su relevancia actual es limitada pero concreta: ofrece una opción reproducible y ligera para experimentación con modelos sin censura en hardware de consumo, con un único archivo Q8_0 de 7,16 GB que cabe en GPUs de 8-12 GB. No obstante, el repositorio no presenta descargas ni likes, la licencia es "other" sin detalle y no se publican benchmarks, por lo que debe tratarse como un artefacto de uso experimental más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (disponible en el repo); la model card menciona Q6_K, Q5_K_M y Q4_K_M como métodos de conversión, pero solo Q8_0 aparece como archivo publicado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (Q8_0); el repo también declara librería transformers y pesos pytorch en los tags |
| Tamano del archivo principal | 7,16 GB (Q8_0) |
| Tamano del repositorio | 12,8 GB |
| Modelo base | QuixiAI/WizardLM-7B-Uncensored |
| Dataset de ajuste | ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Llama (LlamaForCausalLM) con 7B parámetros. La cuantización se ha realizado con llama.cpp mediante K-Quants estáticos en Q8_0, lo que según la model card produce una calidad "prácticamente indistinguible de BF16". No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

El ajuste fino del modelo original (QuixiAI/WizardLM-7B-Uncensored) se realizó sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una versión sin filtrar del conjunto WizardLM alpaca evol-instruct de 70.000 instrucciones. No se dispone de detalles sobre hiperparámetros, duración del entrenamiento ni metodología de evaluación.

## Capacidades

- Generación de texto en inglés (idiomas soportados no especificados).
- Instrucciones conversacionales de un solo turno y multiturno dentro de la ventana de 2.048 tokens.
- Razonamiento básico y respuesta a preguntas de conocimiento general, heredado de la familia Llama 1 de 7B.
- Generación de código y matemáticas a nivel básico-intermedio, propio de un modelo de 7B de primera generación.
- Estilo de respuesta menos restrictivo que el modelo base gracias al ajuste sin filtrar.
- No se documenta soporte de tool calling ni function calling nativo.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documenta modo thinking ni capacidades de visión o audio.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso

- Experimentación con modelos sin censura en local: el archivo Q8_0 de 7,16 GB permite probar respuestas sin filtros en un portátil con GPU de 8-12 GB usando Ollama o LM Studio, útil para investigación sobre alineación y sesgos.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones o diálogos donde el modelo base rechazaría contenido sensible, ejecutado en llama.cpp con `-ngl 99` para descarga completa en GPU.
- Evaluación comparativa de cuantizaciones: al ser un Q8_0 de referencia, sirve para medir la pérdida de calidad frente a Q4_K_M o Q5_K_M en tareas de instrucciones, usando el mismo modelo base.
- Prototipado de asistentes conversacionales offline: integración en Open WebUI mediante el servidor OpenAI-compatible de llama.cpp (`llama-server --port 8080`) para entornos sin conexión a internet.
- Fine-tuning posterior sobre el modelo cuantizado o sobre el base: los tags indican pesos pytorch además del GGUF, lo que permite reutilizar el repositorio como punto de partida para ajustes con transformers.
- Educación y divulgación sobre cuantización GGUF: el repositorio incluye guías de hardware-a-cuant y comparativas K-Quant frente a I-Quant, útil como material didáctico sobre despliegue local de LLM.
- Análisis de riesgos de contenido: investigadores que estudian la eficacia de los filtros de seguridad pueden usar esta variante "uncensored" como caso de estudio controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima para Q8_0: aproximadamente 8,8 GB (7,16 GB de archivo más 1-2 GB de headroom para KV-cache, según la model card).
- GPU recomendadas: cualquier GPU con 10-12 GB o más de VRAM (RTX 3080 12GB, RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4); también funciona con descarga parcial en GPU y resto en RAM.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 3080 12GB, RTX 4070 y superiores. En GPUs de 8 GB requeriría cuantizaciones menores (Q4_K_M o Q5_K_M), no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/WizardLM-7B-Uncensored-GGUF:Q8_0`), LM Studio, Jan, KoboldCpp, Open WebUI (vía API OpenAI-compatible), llama-swap.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | ~7B | 2.048 | other | GGUF Q8_0 en HF | Cuantización de QuixiAI/WizardLM-7B-Uncensored |
| QuixiAI/WizardLM-7B-Uncensored | ~7B | no disponible | other | Pesos originales en HF | Modelo base sin cuantizar |
| WizardLM-7B (original de Microsoft) | ~7B | 2.048 | no disponible | HF | Modelo con filtros de seguridad estándar |
| Llama-2-7B-chat | ~7B | 4.096 | Llama 2 Community | HF, GGUF ampliamente disponible | Contexto mayor y comunidad más amplia, pero con filtros |

La comparativa con modelos de la misma categoría (7B de primera generación) muestra que este repositorio ofrece una variante sin censura, mientras que alternativas como Llama-2-7B-chat tienen contexto más largo (4.096 tokens) y licencia más clara. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar ajustado sobre un dataset sin filtrar, puede reproducir sesgos, estereotipos y contenido ofensivo presentes en los datos de entrenamiento.
- Riesgo de alucinación: elevado, como en cualquier modelo de 7B de primera generación; no se documentan evaluaciones de fidelidad.
- Limitación de contexto: 2.048 tokens es insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Idioma: no se especifican idiomas soportados; probablemente el inglés sea el único con calidad aceptable.
- Licencia "other": no se detallan los términos; es imprescindible revisar la model card del modelo base antes de cualquier uso comercial o redistribución.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Cuantización Q8_0: aunque de alta calidad, el archivo de 7,16 GB exige más VRAM que cuantizaciones menores; no se publican Q4_K_M ni Q5_K_M en este repo pese a mencionarse en la model card.
- Sin benchmarks: no hay datos objetivos de rendimiento que permitan comparar con alternativas.
- Uso responsable: la naturaleza "uncensored" implica que el modelo puede generar contenido dañino; debe desplegarse con supervisión y filtros externos si se expone a usuarios finales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Archivo Q8_0: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q8_0.gguf
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del cuantizador: https://huggingface.co/ggufvault
