# ggufvault/Phi-4-mini-reasoning-i1-GGUF

## Resumen

Phi-4-mini-reasoning-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por el usuario ggufvault bajo licencia MIT. El modelo base es un transformer denso de 3.840 millones de parámetros orientado a razonamiento matemático y generación de código, con una ventana de contexto de 131.072 tokens. Esta edición i1-GGUF aplica cuantización no lineal con calibración por importancia (imatrix) y protección de tensores de entrada/salida en Q8_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 4B parámetros en hardware de consumo: las variantes IQ4_XS (2,39 GB) e IQ3_M (2,17 GB) caben en GPUs con 3 GB de VRAM o en CPUs modernas con llama.cpp. Frente a las cuantizaciones K-quant estándar del mismo autor (Q4_K_M, Q5_K_M, Q6_K, Q8_0, publicadas en ggufvault/Phi-4-mini-reasoning-GGUF), las variantes IQ ofrecen mejor relación calidad/tamaño en rangos de 3 a 4 bits.

El repositorio incluye plantilla de chat Phi con soporte para `--jinja`, etiquetas de herramienta `<|tool|>` y tokens de parada `<|end|>` y `<|endoftext|>`. Está pensado para ejecutarse en Ollama, LM Studio, llama.cpp y Jan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); proteccion Q8_0 en embeddings y output |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (IQuant con imatrix) |
| Plantilla de chat | Phi (copiada de microsoft/Phi-4-mini-reasoning), lista para `--jinja` |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |
| Tamano del repo | 7,0 GB (incluye todas las variantes) |

## Arquitectura y entrenamiento

El modelo base es un Phi-4-mini-reasoning de arquitectura Phi3ForCausalLM, un transformer decoder-only denso con 3,84B parámetros. La model card del repositorio cuantizado no detalla la composición del entrenamiento original del modelo de Microsoft (número de tokens, uso de RLHF/DPO o técnicas de decodificación especulativa), por lo que esos datos deben consultarse en la ficha oficial de microsoft/Phi-4-mini-reasoning.

En cuanto al proceso de cuantización, ggufvault emplea el método IQuant de llama.cpp con una matriz de importancia (imatrix) calibrada sobre el corpus `bartowski_v6`, descrito como una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático CoT y fragmentos de código. La composición concreta citada en la model card incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los tensores de embedding y de salida se mantienen en Q8_0 (`sota_protect`) para preservar precisión en los extremos de la red.

## Capacidades

- Generación de texto conversacional en inglés con plantilla Phi.
- Razonamiento matemático y resolución de problemas paso a paso (capacidad destacada del modelo base).
- Generación y comprensión de código fuente (Python entre los lenguajes presentes en el corpus de calibración).
- Soporte de tool calling / function calling mediante marcadores `<|tool|>` integrados en la plantilla de chat.
- Modo conversacional multi-turno con soporte de mensajes de sistema.
- Ventana de contexto larga de hasta 131.072 tokens para contextos extensos.
- No incluye visión, audio ni capacidades multimodales (el modelo base es solo texto).

## Casos de uso

- Tutor de matemáticas offline: desplegado en local con Ollama sobre un portátil, el modelo puede razonar problemas de aritmética y álgebra paso a paso, con independencia de internet y sin enviar preguntas a servicios en la nube.
- Asistente de código en IDE: integrado mediante llama.cpp server o extensión de LM Studio, puede sugerir y explicar fragmentos de Python en un contexto de programación cotidiano.
- Evaluación de pipelines de razonamiento en laboratorio: los 3,84B parámetros y la cuantización IQ4_XS permiten ejecutar decenas de experimentos por hora en una RTX 4060 para comparar prompts y estrategias CoT.
- Procesamiento de documentos largos en inglés: la ventana de 128K permite resumir o analizar documentos técnicos extensos sin trocearlos, usando el contexto completo en una sola llamada.
- Cadena de herramientas (tool calling): la plantilla Phi con marcadores `<|tool|>` facilita conectar el modelo con funciones locales para automatizar cálculos o consultas a bases de datos en un entorno de escritorio.
- Prototipado en entornos aireados (sin conexión): el repositorio permite descargar una única variante de ~2,4 GB y ejecutarla en máquinas sin GPU dedicada mediante llama.cpp en modo CPU.
- Agentes multi-paso ligeros: el modelo puede encadenar razonamiento y llamadas a herramientas para tareas de automatización personal (agenda, cálculos, extracción de datos), siempre que se gestione la tasa de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares. Cualquier cifra de rendimiento del modelo base deberá consultarse en la ficha oficial de microsoft/Phi-4-mini-reasoning.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (datos del propio repositorio):
  - IQ4_NL: ~3,1 GB (tamaño del archivo 2,49 GB).
  - IQ4_XS: ~3,0 GB (tamaño del archivo 2,39 GB) — recomendado para VRAM ajustada.
  - IQ3_M: ~2,8 GB (tamaño del archivo 2,17 GB) — mayor compresión, mayor pérdida de calidad.
- GPU recomendadas: RTX 3050/4060, RTX 2070, Apple M1/M2 son suficientes con IQ4_XS; en GPUs profesionales (A10, L4, A100, H100) el modelo ocupa una fracción mínima de memoria y se puede ejecutar con lotes grandes.
- Cabe en GPUs de consumo: sí, prácticamente cualquier GPU con al menos 3 GB de VRAM puede cargar IQ4_XS o IQ4_NL; incluso puede ejecutarse en CPU (se recomienda al menos 8 GB de RAM del sistema para margen de contexto).
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama (`hf.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF:IQ4_XS`), LM Studio, Jan y Open WebUI. El repositorio destaca `llama serve --jinja` para el modo chat con tool calling.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependerán de cuantización, GPU y longitud de contexto; con IQ4_XS en una RTX 4060 se esperan decenas de tokens por segundo, pero no hay cifras oficiales en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Phi-4-mini-reasoning-i1-GGUF (este) | 3,84B denso | 128K | MIT | GGUF: IQ4_NL, IQ4_XS, IQ3_M |
| ggufvault/Phi-4-mini-reasoning-GGUF | 3,84B denso | 128K | MIT | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estándar) |
| microsoft/Phi-4-mini-reasoning (modelo base) | 3,84B denso | 128K | MIT | Safetensors; requiere transformers o conversión a GGUF |

La diferencia principal entre esta ficha y las K-quants estándar es el uso de imatrix con corpus híbrido (chat + tools + código + CoT) y los formatos IQ no lineales, que comprimen más que Q4_K_S con calidad comparable según el propio autor. No hay datos en la información disponible para comparar numéricamente con otras familias como Llama-3.2-3B o Qwen2.5-3B.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés; el rendimiento en castellano puede ser sensiblemente inferior y no está validado.
- Riesgo de alucinación: como todo modelo de 3,84B parámetros cuantizado en 3–4 bits, puede inventar hechos, ecuaciones o referencias, especialmente en contextos de razonamiento largos. No es apto para uso médico, legal o financiero sin validación humana.
- Cuantización agresiva: IQ3_M (3,66 bpw) degrada más la calidad que IQ4_XS; en tareas matemáticas o de código conviene preferir IQ4_XS o IQ4_NL.
- Contexto largo y calidad: aunque la ventana es de 128K tokens, en modelos pequeños la calidad del razonamiento decae notablemente en posiciones largas; no está recomendado para tareas de recuperación en contexto extremo sin pruebas.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene conservar el aviso de copyright y el texto de la licencia.
- Modelo base de Microsoft: la model card cuantizada no reproduce los términos de uso del modelo original; consulte microsoft/Phi-4-mini-reasoning antes de producción crítica.
- Repositorio cuantizado por terceros: no es un lanzamiento oficial de Microsoft; la reproducibilidad de las métricas depende del script y del corpus de calibración declarado.
- Advertencia sobre versiones: las K-quants estándar están en un repositorio separado (ggufvault/Phi-4-mini-reasoning-GGUF); no mezclar archivos de ambos al cargar.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Descarga directa recomendada (IQ4_XS): https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF/resolve/main/Phi-4-mini-reasoning.i1-IQ4_XS.gguf
