# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es una cuantización GGUF oficial, realizada con llama.cpp, del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, que a su vez deriva de google/gemma-4-26B-A4B-it. El autor es mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona que publica bajo la marca Tenet. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, de ahí la denominación A4B.

El objetivo declarado del fine-tune es quirúrgico: eliminar rechazos (de-refusal) y reducir el estilo redundante o "slop" mediante el motor Lancet, manteniendo las capacidades del modelo original. La versión publicada aquí no es un checkpoint en precisión completa, sino un conjunto de cuantizaciones GGUF producidas con una receta de precisión mixta protegida por CKA, que preserva los routers del MoE en F16 y ciertas capas sensibles en Q6_K o Q8_0 para no reintroducir rechazos a 4 bits.

Es relevante ahora porque permite ejecutar un MoE multimodal de 26B con visión y soporte de tool calling en hardware de consumo mediante Ollama, llama.cpp, LM Studio o Jan, con licencia Apache 2.0 y compatibilidad con endpoints. El repositorio acumula más de 13.000 descargas y un tamaño de 103,2 GB, lo que refleja el interés por alternativas locales a modelos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, base google/gemma-4-26B-A4B-it |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | aproximadamente 4B (denominación A4B) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan -c 16384) |
| Tipos de cuantización | GGUF con receta mixta CKA: routers MoE en F16, capas quirúrgicas en Q6_K / Q8_0, resto en Q4_K_M y otras variantes; mmproj en F16 para visión |
| Idiomas soportados | en, zh, ru (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj separado para el proyector visual |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B: un transformer con capas de mezcla de expertos en las que se activan aproximadamente 4.000 millones de parámetros por token sobre un total de 25.230 millones. Incorpora una torre de visión y un proyector multimodal, lo que permite entrada image-text-to-text. La model card menciona soporte de MTP (multi-token prediction) y de pesos de drafter para decodificación especulativa, que la cuantización intenta preservar.

Sobre el entrenamiento del fine-tune no se detallan cifras de tokens ni composición completa del dataset. La model card cita tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un pipeline de ajuste con datos de contraste, evaluación de estilo y refuerzo sobre tareas SQL. El proceso Lancet actúa sobre el subespacio de rechazo y de estilo redundante. La cuantización se calibró con matrices de importancia (imatrix) y aplica protección CKA en capas seleccionadas, además de mantener los pesos del router de expertos (ffn_gate_inp) en F16 para no degradar el enrutamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas, con resultados declarados en MATH-500 y GSM8K.
- Generación de código y tareas de tipo agentic, según las etiquetas coding y agentic.
- Soporte de tool calling y function calling, con etiqueta tool-use explícita.
- Capacidades de agente y razonamiento multi-paso.
- Visión e inferencia image-text-to-text mediante el proyector mmproj en F16.
- Modo de razonamiento con etiquetas think, según la práctica habitual de la familia y la mención a drafter de decodificación especulativa.
- Ejecución local en llama.cpp, Ollama, LM Studio y Jan, con compatibilidad de endpoints.

## Casos de uso

- Asistencia conversacional multi-turno en local: el modelo mantiene diálogos largos en inglés, chino o ruso y puede desplegarse con Ollama en una sola máquina, sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Automatización de soporte técnico con imágenes: gracias a la torre de visión y al proyector mmproj, puede interpretar capturas de pantalla o diagramas adjuntos por el usuario y responder con contexto, usando llama-mtmd-cli o LM Studio.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y su naturaleza agentic permiten integrarlo como agente que consulta repositorios, ejecuta herramientas y propone parches dentro de un flujo automatizado.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR apunta a un ajuste específico para tareas de diagnóstico y generación de consultas, útil en equipos de operaciones que necesitan asistencia sobre bases de datos.
- Agentes de investigación multi-paso: con razonamiento encadenado y etiquetas think, puede descomponer tareas, llamar a herramientas externas y sintetizar resultados, siempre que se gestione el contexto dentro de la ventana disponible.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y similares permiten ejecutar un MoE de 26B en tarjetas de 16-24 GB, lo que habilita prototipado rápido y evaluación comparativa sin infraestructura dedicada.
- Evaluación de seguridad y estilos de respuesta: al ser un modelo de-refusal, sirve para estudiar cómo cambia el comportamiento de rechazo tras un fine-tune quirúrgico y para comparar estilos de respuesta frente al Gemma base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, medidos sobre el checkpoint padre en FP8 con Tenet OpenEvals (vLLM). No están verificados de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

El autor indica que la escalera de cuantización CKA mantiene estos valores dentro del ruido de medición. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 103,2 GB, pero una cuantización Q4_K_M de un MoE de 26B suele situarse en el rango de 15-17 GB; las variantes Q6_K y Q8_0 requieren bastante más. El dato exacto por archivo no está disponible en la información proporcionada.
- GPU recomendadas: A100 o H100 para precisión alta y contexto largo; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; RTX 4080/4070 Ti Super (16 GB) para cuantizaciones más agresivas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con Q4_K_M y contexto reducido; el autor remite a modelos más pequeños (Gemma-4-14B-A4B o Gemma-4-E4B) para presupuestos de 6-16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para visión), Ollama, LM Studio, Jan y servidores compatibles con endpoints; el autor menciona además pesos Strata-MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 4B de parámetros activos, el coste por token es inferior al de un denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,2B totales, ~4B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales, ~4B activos | no disponible | Gemma (no Apache 2.0) | Pesos originales |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B (aproximado) | no disponible | no disponible | GGUF, ~9,7 GiB |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (aproximado) | no disponible | no disponible | GGUF, ~9,7 GiB |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada; los benchmarks solo cubren el modelo descrito.

## Limitaciones y advertencias

- El fine-tune de-refusal elimina rechazos de forma deliberada; esto puede reducir las barreras de seguridad del modelo base y facilitar respuestas a solicitudes que Gemma rechazaría. No es apto para despliegues públicos sin filtros adicionales.
- Los benchmarks son declarados por el autor y no están verificados; GSM8K (0,43 estricto), GPQA Diamond (0,32) y MMLU-Pro (0,25) son valores bajos que sugieren limitaciones notables en razonamiento factual y matemático complejo.
- Riesgo de alucinación inherente a los modelos de lenguaje; la naturaleza agentic y de tool calling amplifica el impacto de errores si las herramientas se ejecutan sin validación.
- Idiomas limitados a inglés, chino y ruso según la model card; el castellano no figura como soportado y su rendimiento no está documentado.
- La ventana de contexto no está especificada; los ejemplos usan 16384 tokens, por lo que contextos mayores deben validarse empíricamente.
- Aunque la licencia es Apache 2.0, el modelo base Gemma tiene sus propios términos; conviene revisar la compatibilidad para uso comercial.
- El repositorio tiene 0 likes y procede de un laboratorio unipersonal, sin validación independiente de la comunidad; la reproducibilidad de los resultados no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo padre del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización Tenet: https://huggingface.co/tenet-lab
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
