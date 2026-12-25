# ggufvault/cellgemma-e4b-GGUF

## Resumen

cellgemma-e4b-GGUF es una redistribución cuantizada en formato GGUF del modelo google/cellgemma-e4b, un modelo de lenguaje de 7.730.531.626 parámetros (7,73B) orientado a biología computacional, concretamente a datos de célula única (single-cell), transcriptómica, predicción de perturbaciones y expresión génica. La publicación corre a cargo de ggufvault, que genera cuantizaciones estáticas K-Quant con llama.cpp a partir de los pesos originales de Google.

El interés inmediato de esta ficha no está en el modelo base en sí, sino en la disponibilidad de versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Esto permite desplegar localmente un modelo de 7,73B con una ventana de contexto de 131.072 tokens sin depender de infraestructura de Google ni de servidores remotos, algo relevante en entornos bioinformáticos con datos sensibles o en investigación replicable.

La arquitectura declarada es Gemma4ForCausalLM (familia gemma4_text), con plantilla de conversación Gemma 4 Turn Format heredada de google/gemma-4-E4B-it, licencia Apache 2.0 y pesos en GGUF. El repositorio ocupa 28,8 GB y acumula 2.235 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parametros totales | 7.730.531.626 (7,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos vía llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en repo separado ggufvault/cellgemma-e4b-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card de esta ficha describe el modelo como Gemma4ForCausalLM, miembro de la familia gemma4_text, con 7,73B de parámetros densos y una ventana máxima de 131.072 tokens. La plantilla de chat (Gemma 4 Turn Format, 18.566 caracteres, compatible con `--jinja`) se copia de google/gemma-4-E4B-it e incluye soporte de tool calling con bucles corregidos, cierre de turnos y ordenación de contenido de etiquetas think. Los tokens de parada declarados son `<turn|>` y `<eos>`.

No se aportan datos sobre el número de tokens de entrenamiento, la composición del corpus original de Google, ni sobre el proceso de alineación (RLHF, DPO u otras técnicas). El único detalle de entrenamiento disponible corresponde a la calibración de la cuantización: corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought) compuesto a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Los valores de muestreo por defecto son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generación de texto autorregresiva con familia gemma4, base declarada para tareas biológicas de célula única y transcriptómica.
- Predicción de perturbaciones y modelado de expresión génica, según las etiquetas del repositorio (population-perturbation-prediction, gene-expression).
- Soporte de tool calling y function calling en la plantilla Jinja2 embebida (formato de parámetros con tipos, enums, arrays, required y nullable).
- Soporte de etiquetas think para contenido de razonamiento, con ordenación explícita de contenido en la plantilla de chat.
- Ventana de contexto de 131.072 tokens, apta para documentos largos o múltiples perfiles de expresión concatenados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo visión, audio o multimodal: no disponibles en la información proporcionada.

## Casos de uso

- Análisis local de perfiles de expresión génica: cargar matrices o resúmenes tabulares en texto dentro de los 131.072 tokens de contexto y pedir interpretación, agrupación de genes o hipótesis de vías afectadas, sin salir del servidor.
- Predicción de perturbaciones en pantalla de fármacos o CRISPR: el modelo puede recibir descripciones de la perturbación y el contexto celular y proponer respuestas transcripcionales, siempre con validación experimental obligatoria.
- Automatización de pipeline bioinformático mediante function calling: la plantilla Jinja2 soporta definición de herramientas con parámetros tipados, lo que permite al modelo invocar consultas a bases de datos o lanzar scripts de anotación.
- Documentación y extracción estructurada de artículos científicos: con 128K de contexto, procesar artículos completos y devolver JSON con genes, condiciones y resultados, usando tool calling para el formato de salida.
- Asistencia en entornos aislados con datos clínicos o propietarios: al ser GGUF y Apache 2.0, se despliega en máquinas sin salida a Internet con llama.cpp u Ollama, cumpliendo restricciones de confidencialidad.
- Evaluación comparativa de cuantizaciones en tareas biológicas: ejecutar Q8_0 frente a Q4_K_M sobre el mismo conjunto de preguntas de transcriptómica para medir la degradación de calidad antes de elegir un tamaño de producción.
- Investigación reproducible: publicar resultados con el hash exacto de la cuantización utilizada, algo facilitado al estar los ficheros GGUF versionados en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta parámetros de calibración y valores de muestreo por defecto (temperature=1.0, top_p=0.95, top_k=64); no incluye MMLU, HumanEval, GSM8K ni evaluaciones biológicas específicas.

## Requisitos de hardware

- VRAM estimada para inferencia (7,73B parámetros): alrededor de 8,5 GB en Q8_0, 6,6 GB en Q6_K, 5,6 GB en Q5_K_M y 4,8 GB en Q4_K_M, más overhead de contexto KV; con 128K de contexto activo el consumo de KV puede añadir varios GB adicionales en función de la arquitectura de atención.
- GPU recomendadas: A100 80GB, H100 o L40S para contexto completo de 128K o lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia interactiva con contexto amplio.
- GPU de consumo: Q4_K_M y Q5_K_M caben en GPUs de 8-12 GB (RTX 4060 Ti 16 GB, RTX 4070, RTX 3060 12 GB) si se limita el contexto; Q8_0 requiere al menos 12 GB libres.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; etiqueta endpoints_compatible en el Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño total del repositorio: 28,8 GB, ya que incluye simultáneamente las cuatro cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-GGUF | 7,73B | 131.072 | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Cuantizacion comunitaria de google/cellgemma-e4b |
| google/cellgemma-e4b | 7,73B (según metadatos del Hub) | no disponible en la informacion proporcionada | Pesos Transformers (safetensors presumible, no confirmado) | apache-2.0 | Modelo base original; requiere GPU/VRAM completa |
| ggufvault/cellgemma-e4b-i1-GGUF | 7,73B | no disponible | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) | apache-2.0 | Mismo modelo base, cuantizaciones con iMatrix ponderada |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible | Lineaje declarado del upstream; plantilla de chat copiada |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas de la misma categoría (modelos biológicos open source).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de dominio biológico, no hay evidencia de evaluación sobre sesgos demográficos o genómicos.
- Riesgo de alucinación: alto en un contexto de uso científico; cualquier predicción de expresión génica o de respuesta a perturbaciones debe tratarse como hipótesis, no como resultado experimental.
- Contexto: pese a los 131.072 tokens, no hay datos sobre la calidad de la atención en posiciones largas ni sobre recuperación de información en el extremo de la ventana.
- Idiomas: no disponibles. No se puede asumir un rendimiento multilingüe equivalente al de los modelos generalistas de Gemma 4.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/cellgemma-e4b y de su upstream Gemma 4, ya que la cuantización no elimina restricciones adicionales que pudieran aplicar al modelo original.
- Calidad tras cuantización: la calibración se realizó con un corpus híbrido generalista (chat, tool calling, código y matemáticas), no con textos de transcriptómica; esto puede introducir una degradación específica en tareas biológicas, más acusada en Q4_K_M.
- Reproducción del chat template: el uso correcto requiere respetar el formato Gemma 4 Turn Format con los tokens `<turn|>` y `<eos>`; un template genérico provoca degradación de la calidad de salida.
- Procedencia: es una cuantización de terceros; no hay garantía de equivalencia exacta con el modelo de Google ni validación oficial publicada.
- No se ha especificado si existe un modo visión o multimodal funcional en este repositorio, por lo que no debe asumirse.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Repositorio de iQuants: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Lineaje upstream: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
