# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning, un modelo de 8,03 mil millones de parámetros derivado de la familia Llama 3.3 Instruct y afinado para razonamiento con etiquetas think y para eliminar los mecanismos de rechazo del modelo original (variante abliterated/uncensored). Lo publica el usuario ggufvault, que actúa únicamente como cuantizador: el modelo base no lo entrena ni lo publica este repositorio. El pipeline es text-generation y la arquitectura subyacente es LlamaForCausalLM.

La relevancia práctica de esta publicación es que convierte un fine-tune experimental de 8 B en artefactos listos para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones estáticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y una ventana declarada de 131 072 tokens. Está pensado para desarrolladores que quieren probar razonamiento encadenado y generación creativa sin filtros en hardware de consumo, no para despliegues empresariales sujetos a políticas de contenido.

El modelo está etiquetado con licencia apache-2.0 y declara soporte para ocho idiomas (inglés, francés, alemán, español, italiano, portugués, chino y japonés), aunque la información disponible no aporta evaluaciones cuantitativas de calidad multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (~8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quant estáticas); variantes i1 con iMatrix en repositorio aparte |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 26,9 GB con múltiples cuantizaciones); librería declarada: transformers |

Datos adicionales: plantilla de chat Llama 3 extraída del modelo base (4 713 caracteres, compatible con `--jinja`), tokens de parada `<|eot_id|>` y `<|eom_id|>`, valores por defecto de muestreo del `generation_config.json` del origen: `temperature=0.6`, `top_p=0.9`. Corpus de calibración declarado: `bartowski_v6` (mezcla chat + tool + código + chain-of-thought) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de la familia Llama 3, con 8,03 B de parámetros densos y sin mezcla de expertos. El linaje declarado es `allura-forge/Llama-3.3-8B-Instruct` como origen, sobre el que se ha aplicado un fine-tune posterior (obra de DavidAU) orientado a tres objetivos simultáneos: añadir un modo de razonamiento con etiquetas think, eliminar los comportamientos de rechazo mediante técnica de abliteration, y adaptar el estilo de respuesta con datos de razonamiento de alta verbosidad procedentes del dataset `TeichAI/claude-4.5-opus-high-reasoning-250x`.

Los detalles concretos del entrenamiento no están disponibles: la model card no especifica número de tokens de entrenamiento, composición completa del dataset de fine-tune, uso de RLHF, DPO o cualquier otra etapa de alineamiento posterior. Tampoco se documenta si las etiquetas think se aprendieron mediante destilación de trazas de razonamiento del profesor o mediante ajuste supervisado directo. La cuantización es una conversión estática K-quant realizada con llama.cpp, sin cambio de arquitectura ni de tokenizador.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3.
- Modo de razonamiento: el modelo emplea etiquetas think para producir trazas de razonamiento antes de la respuesta final.
- Soporte de tool calling y function calling mediante el formato Llama 3 con `Environment: ipython` y emisión de llamadas JSON terminadas en `<|eom_id|>`.
- Capacidad declarada de razonamiento matemático en cadena de pensamiento (el corpus de calibración incluye GSM8K, aunque no se reportan métricas).
- Generación de código: el corpus de calibración incorpora `python_code_instructions_18k_alpaca`.
- Generación creativa sin filtros de contenido: el modelo está explícitamente etiquetado como uncensored y abliterated.
- Multilingüismo declarado en ocho idiomas, sin evaluaciones publicadas.
- Compatible con flujos agénticos y razonamiento multi-paso por la combinación de trazas think y tool calling.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Razonamiento estructurado en local: úsalo en un script de línea de comandos con llama.cpp para descomponer problemas lógicos o matemáticos con trazas think visibles, útil para depurar por qué el modelo llega a una conclusión.
- Asistentes de escritura creativa sin restricciones temáticas: el modelo está abliterado, por lo que puede abordar géneros (terror, ficción oscura, narrativa adulta) en los que los modelos alineados rechazan peticiones legítimas de creación literaria.
- Prototipado de agentes con tool calling: la plantilla nativa de Llama 3 emite llamadas JSON a funciones, lo que permite conectar el modelo a un intérprete de herramientas en LM Studio u Open WebUI con `--jinja`.
- Análisis de documentos extensos: con 131 072 tokens de contexto declarados, se puede cargar un informe completo o un repositorio de código de tamaño medio y pedir resúmenes por secciones, midiendo previamente la ventana efectiva.
- Generación y revisión de código en un pipeline local: integrado en un editor o en un pre-commit hook mediante llama.cpp, útil cuando hay requisitos de privacidad que impiden enviar el código a una API externa.
- Banchmarking de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, sirve para medir la degradación de calidad por nivel de cuantización en tareas de razonamiento con etiquetas think.
- Evaluación de seguridad y red-teaming: investigar el efecto de la abliteration sobre las tasas de rechazo y la tendencia a generar contenido problemático comparándolo con el Llama 3.3 Instruct original.
- Pruebas multilingües en escritorio: generar y traducir contenido en español, francés, alemán, italiano, portugués, chino o japonés, siempre validando la calidad con muestras propias porque no hay métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a una figura animada del modelo base pre-cuantización y declara que las cifras se copian del autor original, pero no se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación en los datos proporcionados. Tampoco hay comparaciones cuantitativas entre las distintas cuantizaciones (Q8_0 frente a Q4_K_M).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, con overhead de contexto aparte): Q8_0 aproximadamente 8,5-9 GB; Q6_K aproximadamente 6,5-7 GB; Q5_K_M aproximadamente 5,7-6 GB; Q4_K_M aproximadamente 4,9-5,2 GB. Con contexto de 128 K la caché KV añade varios GB adicionales y crece de forma lineal con la longitud; en GPU de consumo conviene limitar la ventana.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo, RTX 4070/4080 o L40S para Q6_K y Q5_K_M, A10G/L4 para Q4_K_M; en A100/H100 sobra capacidad para Q8_0 con ventanas muy largas o para servir varias peticiones concurrentes.
- Cabe en GPU de consumo: sí. Q4_K_M entra en tarjetas de 8 GB dedicados (~5 GB de pesos más caché KV), y todas las cuantizaciones caben en tarjetas de 12 GB o más. Con 128 K de contexto en 24 GB conviene activar offload de capas o reducir la ventana.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (los cinco explícitamente mencionados en la model card). Para servidor de alto throughput no se provide una configuración verificada de vLLM con este cuantizado; el modelo base sí es utilizable en transformers/vLLM por su arquitectura estándar.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning) | 8,03 B | 131 072 | no disponible | apache-2.0 | Hugging Face (cuantizaciones GGUF) |
| Llama 3.3 8B Instruct (upstream declarado: allura-forge/Llama-3.3-8B-Instruct) | 8 B | 131 072 (declarado en la cadena) | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Llama 3.1 8B Instruct (referencia de la familia) | 8,03 B | 131 072 | no disponible en la información proporcionada | Llama 3.1 Community License | Hugging Face |
| Qwen 2.5 7B Instruct | 7,6 B | 131 072 | no disponible en la información proporcionada | Apache 2.0 (variante 7B) | Hugging Face |

La comparación se limita a parámetros, contexto y licencia: en la información disponible no hay cifras de benchmark de ninguno de estos modelos que permitan contrastar calidad real. La diferencia funcional relevante de este modelo frente a las alternativas genéricas es la combinación de modo thinking y abliteration, que no está presente en los instruct estándar.

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de los mecanismos de rechazo es intencional pero no exhaustiva ni estable. Puede producir contenido sensible o inseguro ante peticiones que los instruct estándar rechazarían, y no hay evaluación publicada de tasas de fallo de seguridad.
- Riesgo de alucinación y trazas think incorrectas: los modelos de razonamiento destilados pueden generar cadenas de pensamiento plausibles pero erróneas; no hay evaluación publicada de fidelidad del razonamiento.
- Ventana de 128 K declarada en la ficha, pero sin pruebas de recuperación en contexto largo publicadas; el comportamiento efectivo más allá de 8-32 K no está verificado.
- Multilingüismo sin evaluar: los ocho idiomas son una declaración y los datos de calibración son predominantemente en inglés, por lo que la calidad en español, chino o japonés puede degradarse, especialmente en el modo thinking.
- Etiquetado y procedencia: el nombre del modelo menciona "Claude-4.5-Opus", pero no hay evidencia de que el modelo sea una destilación verificada de ese sistema; el dataset citado (`TeichAI/claude-4.5-opus-high-reasoning-250x`) es una fuente de datos de terceros cuya calidad no se ha auditado en esta ficha.
- Licencia: la model card declara apache-2.0, pero el linaje incluye pesos de la familia Llama, cuyos términos de uso habituales son restrictivos. Antes de explotación comercial conviene verificar la licencia del modelo base (DavidAU) y del upstream (allura-forge), no solo la del cuantizador.
- Sesgos y contaminación: no hay auditoría de sesgos ni de contaminación de benchmarks del dataset de entrenamiento.
- Uso responsable: no emplear en aplicaciones donde un fallo de filtrado de seguridad tenga consecuencias legales o de salud; el modelo no está diseñado para asesoramiento médico, legal o financiero.
- Contenido de la model card: parte del README aparece truncado en la información disponible, por lo que puede haber detalles de despliegue o de licencia no capturados en esta ficha.
- No se provide garantía de reproducibilidad de las cuantizaciones: las K-quant dependen de la herramienta y de la versión de llama.cpp; la calibración declarada (`bartowski_v6`) es una mezcla de fuentes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Modelo base: https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Upstream declarado: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Variante con iQuant/iMatrix: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de razonamiento citado: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- llama.cpp: https://github.com/ggml-org/llama.cpp
